#===============================================================================
# Main Quest self-test (plain ruby, no engine):  ruby tools/harness/mainquest/selftest.rb
#-------------------------------------------------------------------------------
# Loads plugins/Prismfall Trials/014_MainQuest.rb + 015_MainQuest_Objectives.rb against a few stubs and checks:
#   1. every chapter 0-23 resolves to a non-empty objective at any step value (below, at, past its range)
#   2. every step value design/FLAGS.md lists for CHn_STEP / PG_STEP has its OWN line, on the right variable
#   3. Prologue to Chapter 3: every milestone count has its own line
#   4. the derivation from the variables (Ch14 step 12 points to Hindmoor; headings; finished rows; interludes)
#   5. every line fits what the Main tab draws: the title on one line, the text in TEXT_LINES lines of TEXT_W
#      (the engine's own wrap rule, with the engine's glyph widths: font_widths.txt), finished rows and chapter
#      rows within ROW_W, the heading and the banner on screen
#   6. the chapter titles match the opening cards (Cutscenes 020)
#   7. "Eighteen Roads" folds into Main; side errands do not
#   8. the banner: silent on load, shown on a change, held back in a battle / message box / running event
#===============================================================================
ROOT = File.expand_path("../../..", __dir__)
$failures = 0
$checks = 0
def check(name, ok, detail = nil)
  $checks += 1
  return if ok
  $failures += 1
  puts "FAIL #{name}#{detail ? ": #{detail}" : ""}"
end

#--- stubs ---------------------------------------------------------------------
class PokemonGlobalMetadata; end
class Scene_Map; end
def _INTL(str, *args)
  out = str.dup
  args.each_with_index { |a, i| out = out.gsub("{#{i + 1}}", a.to_s) }
  out
end
StubPlayer = Struct.new(:badge_count)
StubTemp = Struct.new(:in_battle, :in_menu, :message_window_showing, :player_transferring, :transition_processing)
module System
  class << self; attr_accessor :uptime; end
  self.uptime = 0.0
end
$interpreter_running = false
def pbMapInterpreterRunning?; $interpreter_running; end

def reset_state
  $game_variables = Hash.new(0)
  $game_switches = Hash.new(false)
  $player = StubPlayer.new(0)
  $game_temp = StubTemp.new(false, false, false, false, false)
  $game_player = Object.new
  $scene = Scene_Map.new
  $PokemonGlobal = PokemonGlobalMetadata.new
end
reset_state

load File.join(ROOT, "plugins/Prismfall Trials/014_MainQuest.rb")
load File.join(ROOT, "plugins/Prismfall Trials/015_MainQuest_Objectives.rb")
MQ = Prismfall::MainQuest

#--- glyph widths and the engine's wrap rule -----------------------------------
WIDTHS = {}
File.readlines(File.join(__dir__, "font_widths.txt"), :encoding => "UTF-8").each do |line|
  next if line.start_with?("#") || line.strip.empty?
  font, *pairs = line.split(" ")
  WIDTHS[font] = pairs.to_h { |p| cp, w = p.split(":"); [cp.to_i, w.to_i] }
end
$unknown_glyphs = {}
def glyph(font, ch)
  w = WIDTHS[font][ch.ord]
  $unknown_glyphs[ch] = true if !w
  return w || 0
end

def text_width(font, str)
  return str.each_char.sum { |c| glyph(font, c) }
end

# getFormattedText's rule (087_DrawText): widths add up glyph by glyph; when a word runs past the width (x + 2 >
# width) and it is not the first word of its line, the whole word moves to a new line.
def wrapped_lines(font, str, width)
  x = 0
  lines = 1
  word_x = 0      # where the current word began (0: it is the line's first word)
  word_w = 0
  hadspace = true
  str.each_char do |c|
    space = (c =~ /\s/) ? true : false
    if hadspace && !space
      word_x = x
      word_w = 0
      hadspace = false
    elsif space
      hadspace = true
    end
    w = glyph(font, c)
    x += w
    word_w += w
    if x + 2 > width && word_x != 0 && !hadspace
      lines += 1
      x = word_w
      word_x = 0
    end
  end
  return [lines, x]
end

#--- 1. every chapter resolves ----------------------------------------------------
(0..23).each do |ch|
  table = MQ::OBJECTIVES[ch]
  check("chapter #{ch} has objectives", table.is_a?(Hash) && !table.empty?)
  next if !table
  check("chapter #{ch} starts at step 0", table.key?(0))
  check("chapter #{ch} steps are contiguous", table.keys.sort == (0..table.keys.max).to_a, table.keys.sort.inspect)
  (-2..(table.keys.max + 4)).each do |st|
    o = MQ.objective(ch, st)
    check("chapter #{ch} step #{st} resolves", o.is_a?(Array) && !o[0].to_s.strip.empty? && !o[1].to_s.strip.empty?)
  end
  check("chapter #{ch} has a title", !MQ.chapter_title(ch).empty?)
end
check("a chapter value past the end is clamped", begin
  $game_variables[102] = 99
  c = MQ.current
  c[:chapter] == 23 && !c[:text].empty?
end)
reset_state

#--- 2. FLAGS.md: every listed step value has its own line -------------------------
flags = File.read(File.join(ROOT, "design/FLAGS.md"), :encoding => "UTF-8")
listed = {}
flags.each_line do |line|
  m = line.match(/^\|\s*V(\d+)\s*\|\s*(CH(\d+)_STEP|PG_STEP)\s*\|(.*)\|\s*$/)
  next if !m
  ch = (m[2] == "PG_STEP") ? 23 : m[3].to_i
  values = m[4].scan(/(?:^|·)\s*(?:\([^)]*\)\s*)?(?:\*\*)?(\d+) = /).flatten.map(&:to_i)
  listed[ch] = { :var => m[1].to_i, :values => values }
end
check("FLAGS.md lists the step counters of chapters 4-21 and the post-game",
      listed.keys.sort == ((4..21).to_a + [23]), listed.keys.sort.inspect)
flag_steps = 0
listed.each do |ch, info|
  check("chapter #{ch} reads V#{info[:var]}", MQ::STEP_VARS[ch] == info[:var], "plugin has #{MQ::STEP_VARS[ch].inspect}")
  check("chapter #{ch}: FLAGS.md values parsed", info[:values] == (0..info[:values].max).to_a, info[:values].inspect)
  info[:values].each do |st|
    flag_steps += 1
    own = MQ::OBJECTIVES[ch] && MQ::OBJECTIVES[ch][st]
    check("chapter #{ch} step #{st} has its own objective", own && !own[0].to_s.empty? && !own[1].to_s.empty?)
    $game_variables[102] = ch
    $game_variables[info[:var]] = st
    cur = MQ.current
    check("chapter #{ch} step #{st} is derived from V#{info[:var]}", own && cur[:title] == own[0] && cur[:text] == own[1])
    check("chapter #{ch} step #{st}: #{st} finished rows", MQ.completed.length == st)
    reset_state
  end
  check("chapter #{ch} has no line FLAGS.md does not list", MQ::OBJECTIVES[ch].keys.max == info[:values].max,
        "#{MQ::OBJECTIVES[ch].keys.max} vs #{info[:values].max}")
end

#--- 3. Prologue to Chapter 3: milestones ------------------------------------------
MQ::MILESTONES.each do |ch, list|
  check("chapter #{ch}: one line per milestone count", MQ::OBJECTIVES[ch].keys.sort == (0..list.length).to_a,
        MQ::OBJECTIVES[ch].keys.sort.inspect)
  (0..list.length).each do |n|
    reset_state
    $game_variables[102] = ch
    list.first(n).each { |m| m.is_a?(Array) ? $player.badge_count = m[1] : $game_switches[m] = true }
    check("chapter #{ch}: #{n} milestones -> step #{n}", MQ.step == n, MQ.step.inspect)
    check("chapter #{ch}: step #{n} objective", MQ.current[:title] == MQ::OBJECTIVES[ch][n][0])
  end
end
reset_state

#--- 4. derivation -----------------------------------------------------------------
$game_variables[102] = 14
$game_variables[135] = 12
cur = MQ.current
check("Ch14 step 12 points to Hindmoor", cur[:text].include?("Hindmoor") && cur[:title].include?("Hindmoor"), cur.inspect)
check("Ch14 heading", cur[:heading] == "Act IV · Chapter 14 · The Deep Seams", cur[:heading])
check("Ch14 step 12: twelve finished rows, newest first",
      MQ.completed.length == 12 && MQ.completed.first == MQ::OBJECTIVES[14][11][0] &&
      MQ.completed.last == MQ::OBJECTIVES[14][0][0])
check("Ch14: earlier chapters newest first", MQ.earlier.length == 14 &&
      MQ.earlier.first == ["Chapter 13 · Behind the Glass", "Act III"] &&
      MQ.earlier.last == ["Prologue · The Last Ferry", "Act I"], MQ.earlier.first.inspect)
$game_variables[135] = 13
check("Ch14 step 13 (before the chapter turns) still points on", MQ.current[:text].include?("Gravenmoor"))
$game_variables[135] = 40
check("a step past the range uses the last line", MQ.current[:title] == MQ::OBJECTIVES[14][13][0])
reset_state
check("New Game: the Prologue's first line", MQ.current[:heading] == "Act I · Prologue · The Last Ferry" &&
      MQ.current[:title] == MQ::OBJECTIVES[0][0][0] && MQ.completed.empty? && MQ.earlier.empty?)
$game_variables[102] = 22
check("epilogue heading", MQ.current[:heading] == "Epilogue · Homecoming" && MQ.earlier.length == 22)
$game_variables[102] = 23
$game_variables[143] = 3
check("post-game reads PG_STEP", MQ.current[:heading] == "Post-game · Fallmorn" &&
      MQ.current[:title] == MQ::OBJECTIVES[23][3][0])
reset_state
(1..5).each do |i|
  $game_variables[102] = 5
  $game_variables[125] = 12
  $game_variables[119] = i
  cur = MQ.current
  il = MQ::INTERLUDES[i]
  check("interlude #{i} is the objective while V119 = #{i}",
        il && cur[:interlude] == i && cur[:title] == il[1] && cur[:text] == il[2] && !il[2].empty? &&
        cur[:heading] == "Interlude #{MQ::INTERLUDE_NUMERALS[i]} · #{il[0]}", cur.inspect)
end
$game_variables[119] = 0
check("after the interlude the chapter's line is back", MQ.current[:title] == MQ::OBJECTIVES[5][12][0])
reset_state

#--- 5. everything fits what the Main tab draws ---------------------------------------
screen_w = 512
lines_all = MQ::OBJECTIVES.flat_map { |ch, t| t.map { |st, o| ["chapter #{ch} step #{st}", o[0], o[1]] } } +
            MQ::INTERLUDES.map { |i, o| ["interlude #{i}", o[1], o[2]] }
longest = [0, ""]
lines_all.each do |where, title, text|
  tw = text_width("system", title)
  check("#{where}: title fits (#{tw} px of #{MQ::TITLE_W})", tw <= MQ::TITLE_W, title)
  rw = text_width("small", title)
  check("#{where}: finished row fits (#{rw} px of #{MQ::ROW_W})", rw <= MQ::ROW_W, title)
  check("#{where}: banner fits", rw + 34 <= screen_w - 16, title)
  n, = wrapped_lines("small", text, MQ::TEXT_W)
  check("#{where}: text is #{n} lines (#{MQ::TEXT_LINES} at most)", n <= MQ::TEXT_LINES, text)
  check("#{where}: text ends with a full stop or bracket", text =~ /[.!?)]\z/, text)
  longest = [text_width("small", text), text] if text_width("small", text) > longest[0]
end
(0..23).each do |ch|
  check("chapter #{ch}: list row fits", text_width("small", MQ.chapter_label(ch)) <= MQ::ROW_W, MQ.chapter_label(ch))
  check("chapter #{ch}: heading fits", text_width("small", MQ.heading(ch)) <= MQ::TITLE_W, MQ.heading(ch))
end
(1..5).each { |i| check("interlude #{i}: heading fits", text_width("small", MQ.heading(5, i)) <= MQ::TITLE_W) }
check("every glyph used has a measured width", $unknown_glyphs.empty?, $unknown_glyphs.keys.join(" "))

#--- 6. chapter titles match the opening cards ---------------------------------------
cards = File.read(File.join(ROOT, "plugins/Prismfall Cutscenes/020_ChapterOpeningCards.rb"), :encoding => "UTF-8")
card_titles = cards.scan(/:CH(\d\d) => \{.*?title:\s+"([^"]+)"/m).to_h { |n, t| [n.to_i, t] }
(0..21).each do |ch|
  check("chapter #{ch} title matches its opening card", card_titles[ch] == MQ::TITLES[ch],
        "#{card_titles[ch].inspect} vs #{MQ::TITLES[ch].inspect}")
end

#--- 7. the scene-written main quest folds into Main ----------------------------------
check("Eighteen Roads (by id) is main story", MQ.main_story_quest?(:ch11_eighteen_roads, { :title => "x" }) &&
      MQ.main_story_quest?(:eighteen_roads))
check("Eighteen Roads (by title) is main story", MQ.main_story_quest?(:some_id, { :title => "Eighteen Roads" }))
check("side errands are not main story", !MQ.main_story_quest?(:biscuit, { :title => "Biscuit" }) &&
      !MQ.main_story_quest?(:ch15_the_taken, { :title => "The Taken" }))

#--- 8. the banner ----------------------------------------------------------------------
shown = []
MQ.define_singleton_method(:show_banner) { |title| shown << title; @banner = :stub; @banner_title = title; @banner_start = System.uptime }
MQ.define_singleton_method(:update_banner) { @banner = nil if @banner && System.uptime - @banner_start >= 2.5 }
MQ.define_singleton_method(:dispose_banner) { @banner = nil }
reset_state
$game_variables[102] = 14
$game_variables[135] = 11
MQ.update
check("banner: nothing on load", shown.empty? && $PokemonGlobal.pf_mainquest_seen == MQ::OBJECTIVES[14][11][1])
MQ.update
check("banner: nothing while the objective is unchanged", shown.empty?)
$game_variables[135] = 12
$game_temp.in_battle = true
MQ.update
check("banner: held back in a battle", shown.empty?)
$game_temp.in_battle = false
$game_temp.message_window_showing = true
MQ.update
check("banner: held back while a message box is up", shown.empty?)
$game_temp.message_window_showing = false
$interpreter_running = true
MQ.update
check("banner: held back while an event runs", shown.empty?)
$interpreter_running = false
MQ.update
check("banner: shown once the player has control", shown == ["Hindmoor"] && MQ.banner_showing?, shown.inspect)
System.uptime += 0.3
$game_temp.message_window_showing = true
MQ.update
check("banner: hidden the moment a message box opens", !MQ.banner_showing?)
$game_temp.message_window_showing = false
MQ.update
check("banner: shown again if it was cut short", shown == ["Hindmoor", "Hindmoor"], shown.inspect)
System.uptime += 3.0
MQ.update
MQ.update
check("banner: gone after its two seconds, and not repeated", !MQ.banner_showing? && shown.length == 2)
$game_variables[102] = 15
MQ.update
check("banner: a new chapter's first objective", shown.last == MQ::OBJECTIVES[15][0][0], shown.inspect)
$PokemonGlobal = PokemonGlobalMetadata.new      # another save is loaded
$game_variables[136] = 4
MQ.update
check("banner: a loaded save starts silent", shown.length == 3 && !MQ.banner_showing?)

puts "main quest self-test: #{$checks} checks, #{$failures} failed " \
     "(#{lines_all.length} objectives, #{flag_steps} FLAGS.md step values; widest text #{longest[0]} px)"
exit(($failures == 0) ? 0 : 1)
