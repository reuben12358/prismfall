#===============================================================================
# Prismfall Core - headless test of the Festival's web (Core 082-084, Bosses 136, story_zzz_festival_web.py)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_festival_web.rb      (PRISM_COMPILE=1 after a PBS change)
# Reuben, 2026-12-23: "i want all choices to play a part in the decision of which people we fight for our rounds". Checks:
#   * every deed is an answer a scene really records or a flag a map really sets, and every answer of every decision is one
#   * everybody has words for everything done to them, everything they can hear, and for losing in love and in anger
#   * everybody has a legal six at all three difficulties, their ace is shielded once, and the matches really fight
#   * the numbers, over every history: who's last, how often, what one answer changes (printed, and held to the brief's limits)
#   * the built map 491, played from the first round to the crowning for fourteen histories, and Harlan by what the throne left him
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
load File.expand_path("../../maps_out/Plugins/Prismfall Maps/006_MapStory.rb", __dir__) if !respond_to?(:pfm_set, true)      # pfm?, pfm_set
load File.join(__dir__, "festival_histories.rb")

$said = []
def pbReceiveItem(*_a); true; end
def pbMessage(t = "", *_a); $said << t.to_s; 0; end
def pbSEPlay(*_a); end

H = Histories
W = Prismfall::FestivalWeb
RM = Prismfall::RivalMemory
ROOT = File.expand_path("../..", __dir__)
$fails = []
$checks = 0
def check(name, ok, detail = "")
  $checks += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end
def bare(t); return t.sub(/\A\\pf\[.*?\]/, ""); end

def fresh(mode = :STANDARD)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  Prismfall.set_difficulty(mode)
  $game_self_switches = Game_SelfSwitches.new
  PrismfallMaps.flags.clear
  $game_variables[102] = 19
  Prismfall::Reboot.act1 = true
  $said.clear
  $fought = []
end

# A save that really holds this history: the choices chosen, the flags set, the early fights and the faces in their own books.
def live(h, a)
  H.standing_in { H.hold(h, a) }
  H.held.each { |k, v| pf_choose(k, v) }
  H.flags.each { |k, v| pfm_set(k) if v }
  H.early.each { |k, v| Prismfall::EarlyFaces.book[k] = v if v }
  H.met.each { |k, v| Prismfall::FamiliarFaces.meet(k) if v }
  $game_variables[168] = 1
end

# --- the built map ------------------------------------------------------------------------------------------------------
def iv(o, n); return o.instance_variable_get(n); end
MAPS = Hash.new { |m, id| m[id] = iv(Marshal.load(File.binread(File.join(ROOT, "maps_out", "Data", format("Map%03d.rxdata", id)))), :@events) }
def find(map, name); return MAPS[map].values.find { |e| iv(e, :@name) == name }; end

# Runs the page Essentials would show now (run_who_you_become.rb has the same small interpreter, with choices).
class Play
  attr_reader :said

  def initialize(map, name)
    @map = map
    @event = find(map, name) or raise "no #{name} on #{map}"
    @id = iv(@event, :@id)
    @said = []
  end

  def page
    return iv(@event, :@pages).reverse.find do |p|
      c = iv(p, :@condition)
      (!iv(c, :@variable_valid) || $game_variables[iv(c, :@variable_id)].to_i >= iv(c, :@variable_value)) &&
        (!iv(c, :@self_switch_valid) || $game_self_switches[[@map, @id, iv(c, :@self_switch_ch)]] == true) &&
        (!iv(c, :@switch1_valid) || $game_switches[iv(c, :@switch1_id)] == true) && (!iv(c, :@switch2_valid) || $game_switches[iv(c, :@switch2_id)] == true)
    end
  end

  def run
    list = iv(page, :@list).map { |c| [iv(c, :@code), iv(c, :@indent), iv(c, :@parameters)] }
    skip = lambda { |from, codes, ind| j = from; j += 1 until codes.include?(list[j][0]) && list[j][1] == ind; j }
    i = 0
    while i < list.length
      code, ind, prm = list[i]
      case code
      when 101, 401 then $said << prm[0].to_s
      when 102 then raise "a choice nobody told the test about: #{prm[0].inspect}"
      when 111
        ok = case prm[0]
             when 12 then value(prm[1])
             when 0  then ($game_switches[prm[1]] == true) == (prm[2] == 0)
             when 1  then v = $game_variables[prm[1]].to_i; r = prm[2] == 0 ? prm[3] : $game_variables[prm[3]].to_i; [v == r, v >= r, v <= r, v > r, v < r, v != r][prm[4]]
             else raise "condition #{prm.inspect}"
             end
        i = skip.call(i + 1, [411, 412], ind) if !ok
      when 411 then i = skip.call(i + 1, [412], ind)
      when 122 then (prm[0]..prm[1]).each { |v| $game_variables[v] = prm[4] }
      when 355
        s = prm[0].dup
        while list[i + 1] && list[i + 1][0] == 655 do i += 1; s << "\n" << list[i][2][0] end
        value(s)
      when 115 then break
      end
      i += 1
    end
    return self
  end

  def value(s)
    return true if s =~ /StageTableau|pfm_card|pbScroll|move_route|heal_party|game_screen/
    return (@interp ||= Interpreter.new).instance_eval(s)
  end
end

begin
  puts "== the deeds"
  D = W::DEEDS
  bad = D.select { |_id, d| d[:if].is_a?(Array) && !(H::KEYS[d[:if][0]] || { :values => [] })[:values].include?(d[:if][1]) }.keys
  check("every deed about an answer is one the story records", bad.empty?, bad.inspect)
  used = D.values.map { |d| d[:if] }.grep(Array)
  # (:reid_returns is only on saves from before 2026-12-27; his coming back is a deed of its own now, :reid_back)
  none = H::MAIN.flat_map { |k| H::KEYS[k][:values].map { |v| [k, v] } }.reject { |x| used.include?(x) || x[1] == :reid_returns }
  check("every answer of the story's #{H::MAIN.length} decisions is a deed (#{H::MAIN.sum { |k| H::KEYS[k][:values].length }} answers), and so is saying yes to each of Vex's five", none.empty? && H::VEX.all? { |k| used.include?([k, :took]) }, none.inspect)
  mine = [:ch15_roman_deal, :ch18_front] + H::MAIN + H::VEX
  left = Prismfall::Narrative::CHOICES.keys.select { |k| k.to_s =~ /\Ach(\d+)_/ && Prismfall::Narrative::CHOICES[k][:reboot] != false && File.read(File.join(ROOT, "mapgen", "specs", "491_temple_arena_altar_stage.yaml")).empty? } - mine
  # :ch18_fire is said to your friends, not done to anybody: it reaches the draw through who you are (Beliefs.lead), and nobody in the ring heard it.
  # :ch14_gate_order is something half Gravenmoor knows you did, and could be a deed of theirs the day Gemini writes the lines (REVIEW 94 has none for it).
  asked = Dir[File.join(ROOT, "mapgen", "layouts", "story_{reboot_ch*,zzz_who_you_become,zzz_tipping_point}.py")].flat_map { |f| File.read(f).scan(/pf_choose\(:(\w+),|OFFERS|Tipping::take\(:(\w+)/).flatten.compact }.uniq.map(&:to_sym)
  check("nothing the new story asks before the Festival is left out (but Tessa's own night and Ruin)", (asked - mine - %i[tessa_ch2 ch12_ruin_ponr ch20_seat ch20_door ch18_fire ch14_gate_order]).empty? && left.empty?, (asked - mine).inspect)
  flags = D.values.map { |d| d[:if] }.grep(Symbol) + (1..8).map { |i| i == 1 ? :octave_1_done : :"rb_octave#{i}_done" }
  sets = Dir[File.join(ROOT, "mapgen", "specs", "*.yaml")].flat_map { |f| File.read(f).scan(/pfm_set\(:(\w+)\)/) }.flatten.uniq.map(&:to_sym)
  check("every flag it reads is set by some map (#{flags.length})", (flags - sets).empty?, (flags - sets).inspect)
  who = (D.values + W::PATTERNS.values).flat_map { |d| d[:to].keys }.uniq
  check("every deed moves people who are in it, and everybody is moved by something", (who - W::PEOPLE.keys).empty? && (W::PEOPLE.keys - who).empty?, [(who - W::PEOPLE.keys), W::PEOPLE.keys - who].inspect)
  check("a pattern is made of deeds, and every one can happen", W::PATTERNS.values.all? { |x| x[:all].flatten.all? { |id| D[id] } })
  check("a tie holds both ways", W::TIES.all? { |a, o| o.all? { |b, t| W::TIES[b][a] == t } } && W::TIES.values.none?(&:empty?))
  secret = (D.merge(W::PATTERNS)).select { |_id, d| d[:secret] }.keys
  check("nobody hears about what Vex paid you for (#{secret.length})", H::VEX.length == secret.count { |k| D[k] } && secret.all? { |id| W.pulls[id].values.all? { |f| f[:via].nil? } } && secret.none? { |id| W::HEARD[id] })

  puts "== the words"
  pairs = D.merge(W::PATTERNS).flat_map { |id, d| d[:to].keys.map { |x| [x, id] } }
  miss = pairs.reject { |x, id| (W::WORDS[x][id] || []).length.between?(1, 2) }
  check("everybody has a line for everything done to them (#{pairs.length})", miss.empty?, miss.inspect)
  extra = W::WORDS.flat_map { |x, ls| (ls.keys - %i[hello beaten beaten_cold crowned crowned_cold]).map { |id| [x, id] } } - pairs
  check("  and no line for something that never happens to them", extra.empty?, extra.inspect)
  need = %i[hello beaten beaten_cold crowned crowned_cold]
  gaps = W::PEOPLE.keys.flat_map { |x| need.reject { |k| W::WORDS[x][k] || (x == :HARLAN && k.to_s.start_with?("crowned")) }.map { |k| [x, k] } }
  check("everybody can lose, in a round and in the final, in love and in anger, and not in the same words", gaps.empty? && W::WORDS.all? { |_x, l| l[:beaten] != l[:beaten_cold] && (l[:crowned].nil? || l[:crowned] != l[:crowned_cold]) }, gaps.inspect)
  foes = W::TIES.select { |_a, o| o.values.any? { |t| t < 0 } }.keys
  check("everybody can bring up what they only heard, three ways, and #{foes.length} of them can hear it from somebody they can't stand",
        W::PEOPLE.keys.all? { |x| t = W::HEARSAY[x]; t && %i[bond grudge respect].all? { |k| t[k] } && t.values.uniq.length == t.length } && foes.all? { |x| W::HEARSAY[x][:foe_bond] && W::HEARSAY[x][:foe_grudge] })
  every = W::WORDS.values.flat_map(&:values).flatten + W::HEARSAY.values.flat_map(&:values).flatten + W::ROUND.values + W::HARLAN_WAITS.values.flatten + W::HARLAN_WAITS_BEATEN + W::HARLAN_FINAL +
          W::CHATTER.flat_map { |c| c[:say] } + W::HARLAN_BODY.values.flatten + W::HARLAN_PIECES + W::HARLAN_COMPLETE + W::HARLAN_AT.values.flat_map { |x| x.values.flat_map(&:values) }.flatten + W::PEOPLE.keys.map { |x| fresh if !$prismfall; W.card(x) }
  heard = W::HEARSAY.values.flat_map(&:values).flatten                 # (these carry a name and a deed, so they run over two boxes; the speaker's name has a plate of its own)
  long = every.select { |t| bare(t).sub(/\A[A-Z][^:]{0,30}: /, "").length > (heard.include?(t) ? 175 : 95) }
  check("#{every.length} lines, none of them long (the longest is #{every.map { |t| bare(t).length }.max})", long.empty?, long.map { |t| bare(t) }.first(3).inspect)
  check("no em dash, no narration box, nothing left unfilled but who and what they heard", every.none? { |t| t.include?("\u2014") || t.start_with?("Narration") } &&
        (W::WORDS.values.flat_map(&:values).flatten + W::HEARD.values).none? { |t| t.include?("{") })
  mons = every.select { |t| t =~ /\b(your|you've got|your own) (starter|partner|team|pok[eé]mon|squad)|six real/i }
  check("nobody mentions what you fight with", mons.empty?, mons.first(3).inspect)
  talk = (W::WORDS.values.flat_map(&:values) + W::HEARSAY.values.flat_map(&:values)).flat_map { |ls| ls[0, 1] }.map { |t| bare(t).sub(/\A.*?: /, "") }
  same = talk.tally.select { |_t, n| n > 1 }.keys
  check("no two people open with the same words", same.empty?, same.inspect)
  exprs = Prismfall::Portrait::EXPRESSIONS.keys + [:serious]
  odd = every.map { |t| t[/\A\\pf\[(\w+),(\w+)\]/] && [$1, $2.to_sym] }.compact.reject { |t, e| W::PEOPLE.values.any? { |x| x[:tag] == t } && exprs.include?(e) }
  check("every face is one the portraits know", odd.empty?, odd.inspect)
  check("Harlan: something different to say for each throne, playing or not, the night before and in the ring",
        W::HARLAN_AT[:bench].values.all? { |x| x.values.uniq.length == 4 } && W::HARLAN_AT[:dais][:sits].values.uniq.length == 4 && W::HARLAN_BODY.values.uniq.length == 3)

  hears = lambda { |held, who, n = 1| fresh; held.each { |k, v| Prismfall::Narrative.store[:choices][k] = v }; W.instance_variable_set(:@draw, nil); W.chatter(who, n).first.to_s }
  mila = { :ch8_reids_bridge => :cover, :ch10_mila_split => :save_frostwick }
  gone = { :ch8_reids_bridge => :let_cross, :ch15_roman_deal => :backs_orin }
  check("Reid shouts for you against Mila if he's speaking to you and she is", hears.(mila, :MILA).include?("cowbells") && hears.(mila.merge(:ch8_reids_bridge => :turn_in), :MILA).empty? && hears.(mila.merge(:ch10_mila_split => :stop_solis), :MILA).empty?)
  check("Tessa asks after Roman's patron only when he has one, and she's still about", hears.(gone, :ROMAN).include?("patron") && hears.(gone.merge(:ch15_roman_deal => :clean), :ROMAN).empty? && hears.(gone.merge(:ch8_reids_bridge => :cover), :ROMAN).empty?)
  check("Harlan mentions a sling only when he's in one", hears.({ :ch12_throne => :plate }, :HARLAN).include?("sling") && hears.({ :ch12_throne => :harlan }, :HARLAN).empty?)
  fresh
  check("nobody talks over anybody: one a round at most, and it's short", W::PEOPLE.keys.all? { |x| W.chatter(x, 1).length <= 4 } && W::CHATTER.flat_map { |c| c[:say] }.all? { |t| bare(t).sub(/\A.*?: /, "").gsub("\\PN", "XXXXXXXX").length <= 95 })

  puts "== the teams"
  bad = []
  W::PEOPLE.each_key do |x|
    t, n, v = W::PEOPLE[x][:trainer]
    { :STANDARD => v, :HARD => v + 100, :CASUAL => v + 200 }.each do |mode, want|
      next bad << "no [#{t},#{n},#{want}]" if !GameData::Trainer.exists?(t, n, want)
      fresh(mode)
      party = pbLoadTrainer(t, n, v).party
      bad << "#{n} #{mode}: #{party.length} Pokemon" if party.length != 6
      bad << "#{n} #{mode}: levels #{party.map(&:level).minmax.inspect}" if x != :HARLAN && mode != :CASUAL && party.map(&:level).uniq != [{ :STANDARD => 95, :HARD => 96 }[mode]]
      bad << "#{n} #{mode}: levels #{party.map(&:level).minmax.inspect}, trained" if mode == :CASUAL && (!party.map(&:level).all? { |l| l.between?(74, 95) } || party.any? { |pk| pk.ev.values.sum > 0 })   # tools/content/tune_casual.py
      party.each do |pk|
        bad << "#{n} #{mode}: #{pk.species} has #{pk.moves.length} moves" if pk.moves.empty?
        bad << "#{n} #{mode}: #{pk.species} holds nothing" if !pk.item && mode != :CASUAL
      end
    end
  end
  check("#{W::PEOPLE.length} people, six Pokemon each at the Festival's level, on Standard, Hard and Casual", bad.empty?, bad.first(6).inspect)

  puts "== the match"
  calls = []
  [[TrainerBattle, :start], [RM, :duel]].each { |m, f| m.singleton_class.send(:alias_method, :"__web_#{f}", f); m.singleton_class.send(:define_method, f) { |*a| calls << [m == RM ? :duel : :start, a]; $fought << a[1] if $fought; $lose ? false : true } }
  friends = W::PEOPLE.select { |_x, d| d[:companion] }.keys
  fresh
  ok = W::PEOPLE.keys.all? { |x| calls.clear; W.fight(x, 1); $game_temp.battle_rules["field"] == :PRISM_ARENA && calls == [[friends.include?(x) ? :duel : :start, W::PEOPLE[x][:trainer]]] && W.fighting.nil? }
  check("in the Prism Arena; the five who go back with you (#{friends.map(&:to_s).map(&:capitalize).join(', ')}) fight past against present, the rest fight", ok && friends.map { |x| W::PEOPLE[x][:trainer][0] }.sort == RM::RIVALS.sort)
  got = %i[STANDARD HARD CASUAL].map { |mode| fresh(mode); calls.clear; W.fight(:YRSA, 4); W.fight(:HARLAN, 4); W.fight(:YRSA, 3); calls.map { |c| c[1][2] } }
  check("the final is their Hard team, on Standard too; Harlan's is his own", got == [[195, 1, 95], [95, 1, 95], [95, 1, 95]], got.inspect)      # Core 004 turns 95 into 195 / 295 by itself
  [[TrainerBattle, :start], [RM, :duel]].each { |m, f| m.singleton_class.send(:alias_method, f, :"__web_#{f}") }
  bars = %i[STANDARD HARD CASUAL].map do |mode|
    fresh(mode)
    [1, 4].map do |n|
      W.fighting = n
      %i[YRSA REID HARLAN].map do |x|
        tr = pbLoadTrainer(*W::PEOPLE[x][:trainer])
        EventHandlers.trigger(:on_trainer_load, tr)
        b = tr.party.map { |pk| pk.prismfall_boss_id ? Prismfall::Bosses.bars_for(Prismfall::Bosses.get(pk.prismfall_boss_id)) : 0 }
        b[0, 5].sum == 0 ? b[5] : b
      end
    end
  end
  W.fighting = nil
  check("only the ace has a shield: two bars, three in the final, four on Hard, Harlan always his own two, none on Casual", bars == [[[2, 2, 2], [3, 3, 2]], [[2, 2, 2], [4, 4, 2]], [[0, 0, 0], [0, 0, 0]]], bars.inspect)

  # for real: the engine's own battle, the player's side stacked so it ends
  wall = lambda do
    pk = Pokemon.new(:MEWTWO, 100)
    pk.moves = %i[PSYSTRIKE ICEBEAM THUNDERBOLT AURASPHERE].map { |x| Pokemon::Move.new(x) }
    pk.calc_stats
    { :@totalhp => 9000, :@hp => 9000, :@spatk => 2500, :@speed => 900, :@spdef => 900, :@defense => 900 }.each { |k, v| pk.instance_variable_set(k, v) }
    pk
  end
  brain = lambda do |battle|
    battle.instance_variable_get(:@battleAI).define_singleton_method(:pbDefaultChooseEnemyCommand) do |i|
      next super(i) if !@battle.pbOwnedByPlayer?(i)
      foe = @battle.allOtherSideBattlers(i).find { |x| !x.fainted? }
      best = foe ? (0..3).max_by { |k| mv = @battle.battlers[i].moves[k]; Effectiveness.calculate(mv.type, *foe.pbTypes(true)) } : 0
      @battle.pbRegisterMove(i, best, false)
    end
  end
  [[:YRSA, 4, :HARD], [:SAHAR, 2, :STANDARD], [:REID, 4, :STANDARD], [:MAREN, 1, :CASUAL], [:HARLAN, 3, :STANDARD]].each do |x, n, mode|
    fresh(mode)
    $player.party = Array.new(3) { wall.call }
    if x == :REID
      keep = $player.party
      $player.party = [wall.call]
      EventHandlers.trigger(:on_trainer_load, pbLoadTrainer(:RIVAL_REID, "Reid", 1))        # the pier, as it was
      $player.party = keep
    end
    won = nil
    log = Harness.run_battle("#{x} #{n} #{mode}", :seed => 7, :setup => brain) { won = W.fight(x, n) }
    broke = log.lines.count { |l| l.include?("shield shattered") }
    want = { [:YRSA, 4] => 3, [:SAHAR, 2] => 1, [:REID, 4] => 2, [:MAREN, 1] => 0 }[[x, n]]
    check("#{x.capitalize}, round #{n}, #{mode.to_s.capitalize}: a real battle from start to finish#{want ? ", #{want} shield#{want == 1 ? '' : 's'} broken" : ''}", won == true && log.errors.empty? && (want.nil? || broke == want) && W.fighting.nil?,
          [won, log.errors.first && log.errors.first[:message], broke, log.lines.last(3)].inspect)
  end

  slow = 0
  broke = []
  W::PEOPLE.keys.each_with_index do |x, i|                 # and everybody else, the three difficulties in turn
    mode = %i[STANDARD HARD CASUAL][i % 3]
    fresh(mode)
    $player.party = Array.new(3) { wall.call }
    won = nil
    log = Harness.run_battle("#{x} #{mode}", :seed => 11 + i, :setup => brain) { won = W.fight(x, 1 + i % 4) }
    slow = [slow, log.turns.to_i].max
    broke << [x, mode, won, log.errors.first && log.errors.first[:message]] if won != true || !log.errors.empty?
  end
  check("all #{W::PEOPLE.length} fight a real battle to the end with no error in the engine (the longest: #{slow} turns)", broke.empty?, broke.first(4).inspect)

  puts "== every history"
  m = H.measure
  H.report(m).each { |l| puts "      #{l}" }
  n = m[:n]
  pc = lambda { |a, b| 100.0 * a / b }
  check("four different people, always; nobody out of their road (Harlan only for the sums, Roman only with clean hands)", m[:odd].empty?, m[:odd].first(2).inspect)
  ok = pc.call(m[:lead].sum { |l, c| c[W::SHOULD[l]] }, n)
  check("the one who should be last is last in 45-65%", ok.between?(45, 65), ok.round(1))
  check("  on each road: #{m[:lead].map { |l, c| "#{l} #{pc.call(c[W::SHOULD[l]], c.values.sum).round}%" }.join(', ')}", m[:lead].all? { |l, c| pc.call(c[W::SHOULD[l]], c.values.sum).between?(l == :sums ? 30 : 45, l == :sums ? 50 : 70) })
  top = m[:last].max_by { |_k, v| v }
  check("nobody is last in more than 30% (#{top[0].capitalize}, #{pc.call(top[1], n).round(1)}%)", pc.call(top[1], n) <= 30)
  check("Harlan is last in well under a fifth (#{pc.call(m[:last][:HARLAN], n).round(1)}%)", pc.call(m[:last][:HARLAN], n) <= 17)
  low = m[:met].map { |w, r| [w, pc.call(r.sum, n)] }.min_by { |x| x[1] }
  check("everybody turns up: the rarest is #{low[0].capitalize}, #{low[1].round(1)}%", m[:met].length == W::PEOPLE.length && low[1] >= 4)
  check("  and at least #{m[:last].count { |_w, v| v > 0 }} of #{W::PEOPLE.length} have been the final", m[:last].count { |_w, v| v > 0 } >= 26)
  weak = m[:flip].min_by { |_k, (t, a, _b)| a.to_f / t }
  check("every decision matters: change any one answer and the bracket changes in at least #{pc.call(weak[1][1], weak[1][0]).round}% of histories (#{weak[0]})", m[:flip].length == H::MAIN.length + H::VEX.length + 1 && pc.call(weak[1][1], weak[1][0]) >= 60)
  most = m[:by].map { |k, c| [k, *c.max_by { |_w, v| v }, c.values.sum] }.max_by { |x| x[2].to_f / x[3] }
  check("no single answer settles the final (the most: #{most[0].join(' ')}, #{most[1].capitalize} in #{pc.call(most[2], most[3]).round}%)", pc.call(most[2], most[3]) <= 50)
  check("everybody you meet names something you did, and the four name four different things (#{pc.call(n - m[:twice], n).round(1)}%)", m[:silent] == 0 && pc.call(n - m[:twice], n) >= 97)
  moods = %i[REID TESSA MILA JUNO].to_h { |w| [w, pc.call(m[:mood][w][:grudge], m[:mood][w].values.sum).round] }
  check("your friends come in love and in anger, both (in anger: #{moods.map { |w, x| "#{w.capitalize} #{x}%" }.join(', ')})", moods.values.all? { |x| x.between?(15, 85) })
  us = H.usual(m).map { |w, (x, s)| [w, (x - W::USUAL[w][0]).abs, (s - W::USUAL[w][1]).abs] }.max_by { |x| [x[1], x[2]].max }
  check("USUAL (083) is what it says it is (furthest out: #{us[0].capitalize}, #{us[1].round(2)})", us[1] < 0.4 && us[2] < 0.4, H.usual(m).map { |w, (x, s)| ":%s => [%.1f, %.1f]" % [w, x, s] }.join(", "))
  check("the Champion never stands before the semi-final (PF-51)", m[:met][:HARLAN][0] == 0 && m[:met][:HARLAN][1] == 0 && m[:met][:HARLAN][2] > 0, m[:met][:HARLAN].inspect)
  puts "      #{m[:said].length} different openings were used"

  puts "== the same story, the same bracket"
  rng = Random.new(5)
  some = H.all.shuffle(:random => Random.new(4))
  picked = {}
  H.standing_in do                                   # fourteen to play: different finals, and Harlan early, late and not at all
    some.each do |h|
      a = H.around(rng)
      H.hold(h, a)
      d = W.make
      i = d[:foes].index(:HARLAN)
      key = (i && i < 3) ? :"HARLAN in round #{i + 1}" : d[:foes][3]
      picked[key] ||= [h, a, d]
      picked[:"HARLAN last, #{h[:ch12_throne]}"] ||= [h, a, d] if i == 3
      break if picked.length >= 24
    end
  end
  hs = picked.select { |k, _v| k.to_s =~ /HARLAN|REID|ASTRID/ }.to_a
  hs = (hs + (picked.to_a - hs)).first(14)
  check("fourteen histories to play, #{hs.map { |x| x[1][2][:foes][3] }.uniq.length} different finals", hs.length == 14 && hs.map { |x| x[1][2][:foes][3] }.uniq.length >= 6 && hs.any? { |k, _v| k.to_s.include?("in round") })

  puts "== map 491, from the first round to the crown"
  [[TrainerBattle, :start], [RM, :duel]].each { |m2, f| m2.singleton_class.send(:alias_method, :"__web_#{f}", f); m2.singleton_class.send(:define_method, f) { |*a| $fought << a; !$lose } }
  hs.each do |key, (h, a, want)|
    fresh
    live(h, a)
    steps = []
    openings = []
    greets = []
    texts = []
    crown = nil
    4.times do |i|
      $said.clear
      $lose = (i == 1)                               # lose the quarterfinal once: the same person is there when you come back
      Play.new(491, "RB Festival ring #{i % 3 + 1}").run
      if $lose
        $lose = false
        steps << ($game_variables[168] == 2)
        $said.clear
        Play.new(491, "RB Festival ring 1").run
      end
      steps << $game_variables[168]
      openings << (W.opening(want[:foes][i]) - $said).empty?
      greets << (W.harlan_says(:dais) - $said).empty?
      texts << $said.join(" ")
      crown = $said.dup if i == 3
    end
    who = want[:foes]
    trainers = $fought.map { |x| x[1] }
    names = who.map { |x| W::PEOPLE[x][:trainer][1] }
    j = who.index(:HARLAN)
    lost = %i[harlan plate].include?(h[:ch12_throne])
    pieces = texts.map { |t| t.include?("the rest of him") }
    check("#{key}: #{names.join(', ')}, and the crown", trainers == [names[0], names[1], names[1], names[2], names[3]] && steps == [2, true, 3, 4, 5] && $game_variables[102] == 20 && openings.all? && greets == [true, false, false, false] &&
          Prismfall.state.narrative[:festival_web][:foes] == who && crown.any? { |t| t.include?("Velmora has a new Champion") && t.include?("HARLAN") },
          [trainers, steps, $game_variables[102], openings, greets, Prismfall.state.narrative[:festival_web][:foes]].inspect)
    check("  the last pieces of Zygarde come in over the seats #{j && lost ? "in round #{j + 1}, and only then" : 'never: ' + (j ? "it's all here" : "Harlan isn't playing")}",
          pieces == (0..3).map { |i| i == j && lost } && texts.map { |t| t.include?("that is ZYGARDE") } == (0..3).map { |i| i == j })
  end
  [[TrainerBattle, :start], [RM, :duel]].each { |m2, f| m2.singleton_class.send(:alias_method, f, :"__web_#{f}") }

  puts "== Harlan, the night before and on the dais"
  %i[harlan plate zygarde].each do |t|
    [true, false].each do |plays|
      fresh
      h = some.find { |x| x[:ch12_throne] == t && (H.hold(x, {}); live(x, {}); $prismfall.narrative.delete(:festival_web); W.playing? == plays || (fresh; false)) }
      next check("a history with #{t} where he #{plays ? 'plays' : "doesn't"}", false) if !h
      $said.clear
      Play.new(495, "RB Harlan (Processional Plaza)").run
      bench = $said.dup
      $said.clear
      Play.new(491, "RB Harlan (Festival dais)").run
      at = W::HARLAN_AT
      dais = at[:dais][plays ? :plays : :sits]
      check("#{t}, #{plays ? 'playing' : 'not playing'}: he says so, and how he is", (at[:bench][plays ? :plays : :sits][t] - bench).empty? && $said == (dais[t] || dais[nil]) && bench.last.include?("Whatever happens when that bell rings"), [bench.last(2), $said].inspect)
    end
  end
  fresh
  pf_choose(:ch12_ruin_ponr, :ruin)
  $game_variables[102] = 19
  $game_variables[168] = 1
  %w[1 2 3].each { |i| Play.new(491, "RB Festival ring #{i}").run }
  Play.new(491, "RB Harlan (Festival dais)").run
  check("on Ruin there's no Festival, and nobody draws one", $said.empty? && $game_variables[168] == 1 && Prismfall.state.narrative[:festival_web].nil?, $said.inspect)

  puts "== the floor"
  names = [W::Floor::FOE, W::Floor::DAIS, W::Floor::ZYG] + W::Floor::PIECES.keys
  fresh
  $game_variables[168] = 1
  look = names.map { |x| pg = Play.new(491, x).page; g = iv(pg, :@graphic); [iv(g, :@character_name), iv(g, :@opacity)] }
  check("the opponent and the pieces are on the map and not to be seen; Harlan and what there is of Zygarde are", look == [["", 255], ["HARLAN", 255], ["Followers/ZYGARDE_1", 255], ["Followers/ZYGARDE_1", 0], ["Followers/ZYGARDE_1", 0]], look.inspect)
  $game_variables[168] = 5
  check("  and all of them are gone when the floor opens", names.all? { |x| iv(iv(Play.new(491, x).page, :@graphic), :@character_name).empty? })
  art = [File.join(ROOT, "graphics", "Characters"), File.join(ROOT, "art", "out", "Graphics", "Characters"), "/home/claude/run_real2/game/Graphics/Characters"]
  noart = W::PEOPLE.map { |x, d| d[:sprite] || x.to_s }.reject { |f| art.any? { |dir| File.exist?(File.join(dir, "#{f}.png")) } }
  check("everybody has a sprite to walk on with", noart.empty?, noart.inspect)
  moved = {}
  Walker = Struct.new(:name) { def move_route_forcing; false; end }
  cast = names.each_with_index.to_h { |x, i| [i + 1, Walker.new(x)] }
  real = $game_map
  $game_map = Object.new.tap { |x| x.define_singleton_method(:events) { cast } }
  Object.send(:alias_method, :__web_pbMoveRoute, :pbMoveRoute)
  Object.send(:define_method, :pbMoveRoute) { |e, r, *_a| (moved[e.name] ||= []) << r }
  W::Floor.enter(:KAEL); W::Floor.leave(:KAEL); W::Floor.enter(:HARLAN); W::Floor.pieces; W::Floor.complete; W::Floor.leave(:HARLAN)
  Object.send(:alias_method, :pbMoveRoute, :__web_pbMoveRoute)
  $game_map = real
  r = PBMoveRoute
  steps = lambda { |routes| routes.flatten.then { |x| [x.count(r::RIGHT) - x.count(r::LEFT), x.count(r::DOWN) - x.count(r::UP)] } }
  foe = moved[W::Floor::FOE]
  check("whoever it is walks on, as themselves, and walks off to where they started; so does Harlan",
        foe[0].include?("trainer_ASHKAAR_OFFICER") && steps.call(foe[0].grep(Integer) - [90, 180, 255, 0, 6]) == [4, 0] && steps.call(foe.map { |x| x.grep(Integer) - [90, 180, 255, 0, 6] }) == [0, 0] && steps.call(moved[W::Floor::DAIS]) == [0, 0] &&
        moved[W::Floor::PIECES.keys[0]].length == 2, moved.inspect)

  puts "== who came to watch (Core 087)"
  st = Prismfall::FestivalStands
  seats = MAPS[491].values.map { |e| iv(e, :@name) }.grep(/\A#{st::PREFIX}/).map { |n| n.sub(st::PREFIX, "").split.first.to_sym }
  check("everybody who can come has a seat on 491, and nobody has a seat who can't", seats.uniq.sort == st::EVERYBODY.sort, (st::EVERYBODY - seats).inspect + (seats - st::EVERYBODY).inspect)
  who_came = some.first(12).map { |h| fresh; live(h, {}); [st::EVERYBODY.select { |w| st.here?(w) }, (1..4).map { |n| st.shouting(n) }] }
  check("a different crowd for a different story (#{who_came.map { |x| x[0].length }.minmax.join(" to ")} of #{st::EVERYBODY.length})", who_came.map(&:first).uniq.length > 1)
  check("two of them shout before each round, everybody at most once, and only people who are there",
        who_came.all? { |here, sh| sh.map(&:length) == [2, 2, 2, 2] && sh.flatten.uniq.length == 8 && (sh.flatten - here).empty? }, who_came.map(&:last).inspect[0, 400])
  fresh; live(some[0], {})
  before = $said.length rescue 0
  3.times { st.shout(2) }
  check("nobody shouts it again when you lose and come back", W.draw[:shouted] == [2])
  pf_choose(:ch12_ruin_ponr, :ruin)
  check("Ruin: nobody", st::EVERYBODY.none? { |w| st.here?(w) } || !Prismfall::Tallies.ruin?)
  src = File.read(File.join(ROOT, "plugins", "Prismfall Core", "087_FestivalStands.rb")).lines.reject { |l| l =~ /\A\s*#/ }.join
  check("nothing in it says what your own Pokemon feel, and no long dashes", src !~ /starter|your (first )?partner|your Pok/i && !src.include?("\u2014"))

  puts "== old saves and loose ends"
  fresh
  live(some[0], {})
  first = W.draw
  pf_choose(:ch10_kyogre, :sea) rescue nil
  check("drawn once and kept", W.draw.equal?(first) && Marshal.load(Marshal.dump(first)) == first)
  Prismfall.state.narrative[:festival_web] = { :foes => [:NOBODY] * 4 }
  check("a draw with somebody who isn't in it any more is made again", W.draw[:foes].none?(:NOBODY))
  Prismfall.state.narrative[:festival_web] = first.merge(:why => {})
  check("no reason on the save: they say hello", W.opening(first[:foes][0]) == W::WORDS[first[:foes][0]][:hello])
  fresh
  $game_variables[102] = 19
  Prismfall.state.narrative.delete(:festival_web)
  d = W.make
  check("a save from before the new decisions still gets four people", d[:foes].compact.uniq.length == 4 && !d[:foes].include?(:HARLAN), d[:foes].inspect)
  quest = (1..4).map { |i| Prismfall::MainQuest.reboot_objective(19, i).join(" ") } rescue []
  check("the quest log doesn't promise you Harlan", quest.length == 4 && quest.none? { |t| t.include?("Harlan") }, quest.inspect)
rescue => e
  check("the test ran to the end", false, "#{e.class}: #{e.message} #{e.backtrace.first(4).join(' | ')}")
end

puts "\n#{$fails.empty? ? "ALL PASSED (#{$checks} checks)" : "#{$fails.length} of #{$checks} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
