#===============================================================================
# Prismfall Core - what a new save can read, chapter by chapter, that belongs to the old story (Claude, 2026-12-24)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_new_story_text.rb [--all-text FILE] [--map 343] [--list]
# tools/audit/reboot_old_lines.py reads the specs and guesses. This one asks the plugins: for every chapter of the new
# story (and after the credits) it sets the save up as it would stand, leaves out what Core 053/057 leaves out, picks the
# page the engine would pick, and follows the page's commands (conditions are evaluated, every answer of a choice is read).
# Nothing in a condition can be guessed wrong quietly: one that raises is read down both sides and counted.
#
# Then all of it again half way through each chapter, with the old story's switches that something live still throws (a Gym's
# win, a quest) turned on: that is how a scene of the old Chapter 10 was waiting behind Brother Wick. And last the quests: every
# line of each one a new save can be offered, what its people say when they have nothing for you, and the Main tab.
#
# A line is wrong when it says the old story's plot is going on: its people as if they were about (Voss, Valen, Kestrel,
# Rowan's trial ...), its events (the Fault, the Conclave), or its idea of you (the scar, the tint, the missing piece). Names of
# places and things that both stories have are fine: new_story_text_allowed.rb says which, and why.
# To fix one: a line goes in mapgen/layouts/story_zzz_new_story_lines.py, a whole scene in reboot_retire.py's SCENES.
#===============================================================================
require "timeout"
require "rbconfig"
# What a new save can set by playing (map flags, choices, carried things), asked before this one boots: the two never
# use the run copy at once. A condition on one of these is read down both sides (test, below).
SETTABLE = IO.popen([RbConfig.ruby, File.join(__dir__, "new_story_settable.rb")], err: File::NULL, &:read)[/^SETTABLE (.*)$/, 1].to_s.split
abort "run_new_story_text: new_story_settable.rb gave nothing" if SETTABLE.empty?
load File.join(__dir__, "boot.rb")
load File.expand_path("../../maps_out/Plugins/Prismfall Maps/006_MapStory.rb", __dir__) if !respond_to?(:pfm_set, true)

DATA = File.expand_path("../../maps_out/Data", __dir__)
def iv(o, n); return o.instance_variable_get(n); end
def opt(k); i = ARGV.index(k); return i && ARGV[i + 1]; end
ONLY = opt("--map") && opt("--map").split(",").map(&:to_i)

# The old plot's people, and what happened in it.
OLD = /Kestrel|\bVoss\b|\bValen\b|\bDask\b|\bMorwen\b|\bWenlow\b|\bCalla\b|\bQuent\b|\bMarchetti\b|\bThistle\b|\bTeo\b|Uncle\sRowan|Rowan\sAshby|old\sRowan|
       Hesper\sVane|\bCaedmon\b|\bAurelius\b|the\sMourner|Mourner-|the\sConclave|\bConclave\b|Lantern\sHollow|the\sHollow\sfor|Hollow\s(?:Scout|Aid)|about\sthe\sHollow|
       the\sFault\b|\bFallmorn\b|the\sTuning\b|every\sTuning|Lattice|Fellowship|Forest\sCompact|the\sGlassfall\b|AF\s290|the\sFixed\b|Fixed\ssleepers|
       (?:the|dying|last|every|next|past)\sSovereign\b(?!'s\sAscent)|Sovereign(?:'s)?\s(?:Wing|broadcast|white|Crown\b)|Prism\sChoir|Type:\sNull|came\sout\sat\sIronreach|the\sone\sfrom\sIronreach|
       the\sShatter\b|
       (?<!West\s|East\s)\bMeridian\b|(?<![:_])\bMERIDIAN\b(?![_+\-])/x     # the company's name is gone from everything a player reads (Reuben, 2026-12-25; REVIEW 52)
# ... and what it said was true: eighteen Plates and a nineteenth, a piece of one in the player, people with an Imprint.
# The new story has seventeen, one empty shrine, and nobody special (PROPOSAL.md 1, 2).
IDEAS = /\byour\schest\b|the\sscar\sgoes|[Yy]our\sscar|missing\spiece|\btint\b(?!ed)|colou?rless\swalker|the\sBoon\b|Unimprinted|Legend\sPlate|\b[Nn]ineteenth\b(?!\sDais|\sPlate)|five-year-old|Concordance\sRing|Blank\sPlate|
         [Ee]ighteen\sPlates|every\sWarden's\sPlate|Tribunal|Hymn\sPage|Imprint\sscan|you\sare\sNULL|Ellery|Chancellor\sHollis|Lucent\sFault|the\sFracture\b|eighteen\sImprints|Swearing\sof|
         The\sCrown\s(?:sings|cracked)|the\syear\sthe\sCrown\sbroke|woke\swith\sthe\srain/x
# the same names on a sign or a door
SIGN = /\bKESTREL\b|\bVOSS\b|\bVALEN\b|\bCALLA\b|\bQUENT\b|\bMARCHETTI\b|\bTHISTLE\b|\bTEO\b|\bTHE\sFAULT\b|\bCONCLAVE\b|LANTERN\sHOLLOW|UNIMPRINTED|\bLEGEND\sPLATE|EIGHTEEN\sPLATES/x
load File.join(__dir__, "new_story_text_allowed.rb")                          # read and judged: ALLOWED_WORDS, ALLOWED
def old?(id, name, t)
  bare = t.gsub(ALLOWED_WORDS, "")
  return false if bare !~ OLD && bare !~ IDEAS && bare !~ SIGN
  return ALLOWED.none? { |m, n, w| m == id && (n.nil? || name.start_with?(n)) && (w.nil? || t.include?(w)) }
end

STEP = (1..20).map { |n| [n, 149 + n] }.to_h
def save_at(chapter)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  $game_self_switches = Game_SelfSwitches.new
  Prismfall::Reboot.act1 = true
  ch = [chapter, 20].min
  $game_variables[102] = ch
  $game_variables[101] = ch <= 4 ? 1 : (ch <= 8 ? 2 : (ch <= 12 ? 3 : (ch <= 16 ? 4 : 5)))
  STEP.each { |n, v| $game_variables[v] = 9 if n < ch || chapter > 20 }
  $game_switches[160] = true if chapter > 20                               # S160: the credits have rolled
  $player.badges = Array.new(18) { |i| i < [ch - 1, 18].min } rescue nil
  Prismfall::Reboot.sync_world                                             # the Thaw, the dry well, the war: Core 053
end
load File.join(__dir__, "new_story_reach_allowed.rb")                         # WOKEN, GONE

STATE_NAMES = /pfm\?\(\s*:(\w+)|pfm_get\(\s*:(\w+)|pfm_count\(\s*:(\w+)|pfm_has\?\(\s*:(\w+)|(?:pf_)?choice\(\s*:(\w+)|pf_chose\?\(\s*:(\w+)|Choices\.(?:get|chose\?)\(\s*:(\w+)|bag\.has\?\(\s*:(\w+)/
STATE_ASKS  = /badge_count|pfm_gym_won\?|quest_(?:step|done|active)|pfm_quest|Tallies\.|Beliefs\.|pf_standing|able_pokemon_count|party\.|has_species\?|game_self_switches\[\[/
class Reader
  attr_reader :said, :unsure, :goes

  def initialize(map, ev)
    @map, @ev, @id = map, ev, iv(ev, :@id)
    @said, @unsure, @goes = [], 0, []
  end

  def page
    return iv(@ev, :@pages).reverse.find do |p|
      c = iv(p, :@condition)
      ok = true
      ok &&= $game_variables[iv(c, :@variable_id)].to_i >= iv(c, :@variable_value) if iv(c, :@variable_valid)
      ok &&= $game_self_switches[[@map, @id, iv(c, :@self_switch_ch)]] == true if iv(c, :@self_switch_valid)
      ok &&= on?(iv(c, :@switch1_id)) if iv(c, :@switch1_valid)
      ok &&= on?(iv(c, :@switch2_id)) if iv(c, :@switch2_valid)
      ok
    end
  end

  # A script switch ("s:...") asks its own question.
  def on?(id)
    name = $data_system ? $data_system.switches[id].to_s : ""
    return !!ask(name[2..-1]) if name =~ /\As\:/
    return $game_switches[id] == true
  end

  def ask(s)
    @interp ||= Interpreter.new.tap { |x| x.instance_variable_set(:@map_id, @map); x.instance_variable_set(:@event_id, @id) }
    return @interp.instance_eval(s)
  end

  def played?(s)
    return s.scan(STATE_NAMES).flatten.compact.any? { |k| SETTABLE.include?(k) } || s =~ STATE_ASKS
  end

  # true, false, or nil when it can't be told without playing it
  def test(prm)
    case prm[0]
    when 0 then on?(prm[1]) == (prm[2] == 0)
    when 1
      v = $game_variables[prm[1]].to_i
      r = prm[2] == 0 ? prm[3] : $game_variables[prm[3]].to_i
      [v == r, v >= r, v <= r, v > r, v < r, v != r][prm[4]]
    when 12
      s = prm[1].to_s
      return nil if s =~ /Battle|battle|pbReceive|pbItemBall|pbConfirm|rand|pbMessage|pf_choose|pbAsk|TrainerBattle|heal|pbAdd|pbTrade|pbHidden|=(?!=|~)(?<![=!<>]=)/
      # Something the player does decides it: a flag, choice or thing a new save can come by, a badge, a quest, who's
      # in the party. Either side may be read. (A name nothing live sets is the old story's: that one stays as it stands.)
      # Joined by "and", one part that is the story's own and off settles it (an old chapter's step, a flag nothing sets).
      if played?(s)
        if s.include?("||")                 # joined by "or": one part that is the story's own and on settles it
          return nil if s.include?("&&")
          return true if s.split("||").any? { |t| !played?(t) && ((!!ask(t)) rescue false) == true }
          return nil
        end
        return false if s.split("&&").any? { |t| !played?(t) && ((!!ask(t)) rescue true) == false }
        return nil
      end
      !!ask(s)
    end
  rescue StandardError, ScriptError
    @unsure += 1
    nil
  end

  # Every page of the event a player can get to: the one that shows now, and those its own self switches open from there
  # (a switch counts only if a page that really shows throws it).
  def read
    seen, @threw = {}, []
    loop do
      pg = page
      break if !pg || seen[pg.object_id]
      seen[pg.object_id] = true
      walk(pg)
      ways_out(pg)
      sw = @threw.find { |x| $game_self_switches[[@map, @id, x]] != true }
      break if !sw
      $game_self_switches[[@map, @id, sw]] = true
    end
    ("A".."D").each { |x| $game_self_switches[[@map, @id, x]] = false }
    return self
  end

  # What a script says: run for real, once saying yes and once no, with the save put back after each. One that needs the
  # screen, a fight or the quest system isn't run; its strings are read instead, all of them.
  STRINGS = lambda { |s| s.scan(/"((?:[^"\\]|\\.)*)"/).map(&:first).select { |t| t.include?(" ") && t.length > 12 } }
  STUCK = {}                                # scripts that opened something and waited for a button
  def says(s)
    return [] if s !~ /"/
    return STRINGS.call(s) if STUCK[s] || s =~ /Battle|battle|pf_trial|pf_glass|pfp_|pbPokemonMart|loop do|while |Graphics\.|pbBattlePoint|pbStartTrade|pbGenerateEgg|ShowMap|TownMap|RegionMap|(?:Scene|Screen)\.new|pbChoose|pbEnter|Cutscene|pf_boss|pbSave/
    out = []
    [true, false].each do |yes|
      keep = [$game_switches, $game_variables, $game_self_switches].map { |o| [o, iv(o, :@data).dup] }
      $say, $yes = [], yes
      begin
        Timeout.timeout(0.4) { ask(s) }
      rescue Timeout::Error
        STUCK[s] = true
        $say = STRINGS.call(s)
      rescue StandardError, ScriptError, SystemStackError
        @unsure += 1
        $say = STRINGS.call(s) if $say.empty?
      end
      keep.each { |o, d| o.instance_variable_set(:@data, d) }
      out |= $say
    end
    return out
  end

  # Every door on the page, whatever it asks before it opens (a badge, a yes): only used to say what can't be reached.
  def ways_out(pg)
    iv(pg, :@list).each do |c|
      prm = iv(c, :@parameters)
      case iv(c, :@code)
      when 201 then @goes << prm[1] if prm[0] == 0
      when 355, 655, 111 then prm.grep(String).each { |s| s.scan(/(?<!\d)(\d{3})(?!\d)/) { |m| @goes << m[0].to_i } if s =~ /new_map_id|ransfer|warp|goto|go_to|travel|ferry|fly/i }
      end
    end
  end

  def walk(pg)
    list = iv(pg, :@list).map { |c| [iv(c, :@code), iv(c, :@indent), iv(c, :@parameters)] }
    skip = lambda { |from, codes, ind| j = from; j += 1 while j < list.length && !(codes.include?(list[j][0]) && list[j][1] == ind); j }
    stop = nil                       # an "exit event" ends the branch it stands in, and what follows if nothing guards it
    i = 0
    text = nil
    while i < list.length
      code, ind, prm = list[i]
      if stop && ind >= stop && ![402, 403, 404, 411, 412].include?(code) then i += 1; next end
      stop = nil if stop && [402, 403, 404, 411, 412].include?(code) && ind < stop
      if code != 401 && text then @said << text; text = nil end
      case code
      when 101 then text = prm[0].to_s.dup
      when 401 then text = (text || "") + " " + prm[0].to_s
      when 102 then @said << prm[0].join(" / ")
      when 111
        ok = test(prm)
        if ok == false
          i = skip.call(i + 1, [411, 412], ind)
        elsif ok == true
          e = skip.call(i + 1, [411, 412], ind)
          list = list[0...e] + list[skip.call(e, [412], ind)..-1] if list[e] && list[e][0] == 411
        end
      when 115 then stop = ind
      when 123 then @threw << prm[0] if prm[1] == 0
      when 355
        s = prm[0].to_s.dup
        while list[i + 1] && list[i + 1][0] == 655
          i += 1
          s << "\n" << list[i][2][0].to_s
        end
        s.scan(/pbSetSelfSwitch\([^,]+,\s*"([A-D])"/) { |m| @threw << m[0] }
        s.scan(/setTempSwitchOn\("([A-D])"/) { |m| @threw << m[0] }
        @said.concat(says(s))
      end
      i += 1
    end
    @said << text if text
  end
end

def pbMessage(text, cmds = nil, *_a)
  $say << text.to_s
  $say << cmds.join(" / ") if cmds.is_a?(Array) && !cmds.empty?
  yield if block_given?
  return $yes ? 0 : [(cmds || []).length - 1, 0].max
end
def pbConfirmMessage(text, *_a); $say << text.to_s; return $yes; end
def pbConfirmMessageSerious(text, *_a); return pbConfirmMessage(text); end
def pbReceiveItem(*_a); return $yes; end
def pbItemBall(*_a); return $yes; end
def pbFadeOutIn(*_a); yield if block_given?; end
def pbWait(*_a); yield 0 if block_given?; end

def plain(t); return t.gsub(/\\+pf\[[^\]]*\]/, "").gsub(/\\+[a-zA-Z]+(\[[^\]]*\])?/, "").gsub(/\s+/, " ").strip; end

names = (load_data("Data/MapInfos.rxdata") rescue {})
found = Hash.new { |h, k| h[k] = [] }
all = Hash.new { |h, k| h[k] = [] }
unsure = 0
ways = Hash.new { |h, k| h[k] = [] }                                       # map => the maps you can go to from it
ids = Dir[File.join(DATA, "Map*.rxdata")].map { |f| f[/Map(\d+)\.rxdata/, 1].to_i }.select { |i| i > 0 }.sort
ids &= ONLY if ONLY
maps = ids.map { |id| [id, Marshal.load(File.binread(File.join(DATA, format("Map%03d.rxdata", id))))] }.to_h
(1..42).each do |turn|
  chapter = (turn - 1) % 21 + 1
  save_at(chapter)
  if turn > 21                                                               # the second reading
    WOKEN.each { |x| $game_switches[x] = true }
    $game_variables[STEP[chapter]] = 4 if STEP[chapter]
  end
  maps.each do |id, map|
    kept = iv(map, :@events).reject { |_i, ev| Prismfall::Reboot.left_out?(id, iv(ev, :@name)) || Prismfall::Reboot.giver_waiting?(ev) }
    $game_map.instance_variable_set(:@map_id, id) if $game_map
    kept.each_value do |ev|
      r = Reader.new(id, ev).read
      unsure += r.unsure
      ways[id] |= r.goes
      r.said.uniq.each do |t|
        t = plain(t)
        key = [id, iv(ev, :@name), t]
        all[key] << chapter if opt("--all-text")
        found[key] << chapter if old?(id, iv(ev, :@name), t)
      end
    end
  end
end

# Which maps a new save can get to at all: doors, warps and edges, from the first pier on. Walls inside a map aren't looked
# at, so it only ever says "can't" when nothing leads there (the old story's own rooms: its interludes, its Ruin).
Dir[File.join(DATA, "../PBS/map_connections*.txt")].each do |f|
  File.foreach(f, encoding: "bom|utf-8") do |l|
    a = l.sub(/#.*/, "").split(",").map(&:strip)
    next if a.length < 4
    x, y = a[0].to_i, a[3].to_i
    ways[x] |= [y]; ways[y] |= [x]
  end
end
start = (ENV["START"] || 100).to_i
open_maps = { start => true }
queue = [start]
while (m = queue.shift)
  ways[m].each { |n| (open_maps[n] = true; queue << n) if !open_maps[n] && maps[n] }
end
# That count is rough (a door behind a puzzle's switch isn't seen), so it is only printed. What is left out of the
# verdict is what run_new_story_reach.rb's SHUT names, each with its reason: the manor's attic, the Tidelock's upper
# basins and the Ossuary's vault were being dropped with the old story's rooms, unread.
rough = maps.keys - open_maps.keys
shut = maps.keys.select { |m| SHUT.key?(m) }
if !ONLY
  found.delete_if { |(id, _n, _t), _c| !open_maps[id] }
  puts "left out (SHUT): #{shut.sort.join(' ')}; no door seen to: #{(rough - shut).sort.join(' ')}"
end

# The quests: Trials and its talk rows. The ones a new save doesn't have are in new_story_reach_allowed.rb's GONE.
if !ONLY
  tr = Prismfall::Trials
  strings = lambda do |o, acc|
    case o
    when String then acc << o if o.include?(" ")
    when Array then o.each { |x| strings.call(x, acc) }
    when Hash then o.each_value { |x| strings.call(x, acc) }
    end
    acc
  end
  lines = tr.quest_ids.reject { |q| GONE.key?(q) || tr.get(q)[:stub] }.map { |q| [q.to_s, strings.call(tr.get(q).reject { |k, _v| [:touches, :unlock, :tags, :design].include?(k) }, [])] }
  lines += tr::TALK.reject { |_k, t| !t[:rows].empty? && t[:rows].all? { |r| GONE.key?(r[0]) } }.map { |k, t| ["talk #{k}", strings.call(t[:idle], [])] }
  # the Main tab: what it tells you to do, every chapter and every step of it, then after the credits
  if defined?(Prismfall::MainQuest)
    main = []
    (1..21).each do |ch|
      save_at(ch)
      (0..(ch > 20 ? 0 : 12)).each do |st|
        $game_variables[149 + ch] = st if ch <= 20
        c = Prismfall::MainQuest.current
        main |= [c[:heading], c[:title], c[:text]]
        main |= Prismfall::MainQuest.completed | Prismfall::MainQuest.earlier.flatten
      end
    end
    lines << ["main quest", main]
  end
  lines.each do |q, ts|
    ts.uniq.each do |t|
      t = plain(t)
      all[[0, q, t]] = (1..21).to_a if opt("--all-text")
      found[[0, q, t]] = (1..21).to_a if old?(0, q, t)
    end
  end
end

def span(a); a = a.uniq.sort; return a == (1..21).to_a ? "always" : (a.length > 1 && a == (a[0]..a[-1]).to_a ? "ch #{a[0]}-#{a[-1]}" : "ch #{a.join(',')}"); end
if (f = opt("--all-text"))
  File.write(f, all.map { |(id, n, t), ch| "#{id}\t#{n}\t#{span(ch)}\t#{t}\n" }.join)
end
found.sort_by { |(id, n, _t), _c| [id, n] }.each { |(id, n, t), ch| puts format("%4d  %-30s %-9s %s", id, n[0, 30], span(ch), t[0, 330]) }
$stderr.puts "#{Reader::STUCK.length} script(s) read, not run: they wait for a button" if !Reader::STUCK.empty?
puts "#{found.length} line(s) of the old story on #{found.keys.map(&:first).uniq.length} maps; #{maps.length} maps read at 21 points; #{unsure} conditions read both ways"
exit(found.empty? || ARGV.include?("--list") ? 0 : 1)
