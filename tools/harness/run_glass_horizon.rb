#===============================================================================
# Prismfall - the Glass Horizon's checks (Trials 146/147, Bosses 131; Claude, 2026-12-22)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_glass_horizon.rb
#
#   data      every section has its lines and a log text; every legend of the plan is in exactly one section; every fight's
#             and every trainer's team exists; the voice pack's fight numbers and ours agree
#   walk      all nine episodes and the four chains from the Registry to the epilogue, with battles stubbed (what is
#             fought, with whom, where, in which order), a loss, a "not yet" and a legend settled elsewhere on the way
#   guards    nothing before the Registry opens, none of it in the Ruin world; no line, reward or legend twice
#   battle    three real fights through the runner: a Quorum single, a tag battle, and Falk with the Ledger done
#   log       the main objective follows; the Registry's cards after the episodes don't fight a legend again
#   services  the Mint stall, the caps, the egg moves, Core Enforcer: shut until their part is done
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
$said = []
$picks = []
def pbMessage(message, commands = nil, cancel = 0, _s = nil, default_cmd = 0, &_b)
  $said << message.to_s
  return 0 if !commands
  return $picks.empty? ? 0 : $picks.shift
end
def pbConfirmMessage(m, &_b); $said << m.to_s; return true; end
def pbSEPlay(*_a); end
def pbMEPlay(*_a); end
def pbNickname(_p); end
Harness.new_game_state
$prismfall = Prismfall::SaveState.new if !$prismfall
GH = Prismfall::GlassHorizon
CH = GH::Chains
TR = Prismfall::Trials
EM = Prismfall::EventMons
REG = TR::Registry
VO = Prismfall::GlassHorizonVoice
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok, detail]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

# --- data -------------------------------------------------------------------------------------------------------
bad = []
GH::SECTIONS.each do |k, s|
  ep, sec = k.split(".").map(&:to_i)
  v = VO.episode_section(ep, sec)
  (bad << "#{k}: no lines"; next) if !v
  [:opening, :climax, :aftermath].each { |p| bad << "#{k}: no #{p}" if Array(v[p]).empty? }
  bad << "#{k}: no log text" if s[:log].to_s.empty?
  bad << "#{k}: #{s[:split]} of #{v[:climax].length} lines before" if s[:split].to_i > v[:climax].length
  bad << "#{k}: a dash the font can't draw" if s[:log] =~ /[\u2014\u2013]/
end
check("56 sections, each with its lines and its log text", bad.empty? && GH::SECTIONS.length == 56, bad.first(5).join(" | "))

planned = GH::SECTIONS.values.flat_map { |s| Array(s[:first]) + Array(s[:legends]) + [s[:gift]] }.compact
ours = EM.ids.select { |id| id.to_s.start_with?("PG_") }
check("every post-game legend and gift is in one section, and only one (#{planned.length})",
      planned.uniq.length == planned.length && (ours - planned).empty? && (planned - ours).empty?,
      "missing #{(ours - planned).inspect}, unknown #{(planned - ours).inspect}, twice #{planned.tally.select { |_k, n| n > 1 }.keys}")

bad = []
load_ok = lambda { |t, nm, ver| [0, 100, 200].all? { |o| GameData::Trainer.exists?(t, nm, ver + o) || GameData::Trainer.try_get(t, nm, ver + o) } }
GH::FIGHTS.each do |n, f|
  v = VO.quorum_battle(n)
  bad << "##{n}: no lines" if !v
  k = GH::SECTIONS.find { |_k, s| s[:fight] == n }&.first
  bad << "##{n}: the voice pack has it in #{v[:ep]}, we in #{k}" if v && v[:ep] != k
  f[:foes].each { |s| bad << "##{n}: no team for #{s.inspect}" if !load_ok.call(*s) }
  bad << "##{n}: no team for #{f[:partner].inspect}" if f[:partner] && !load_ok.call(*f[:partner])
end
GH::TRAINERS.each_value { |list| list.each { |t, nm, ver, *_r| bad << "no team for #{t} #{nm}" if !load_ok.call(t, nm, ver) } }
check("the 20 fights and the #{GH::TRAINERS.values.sum(&:length)} trainers all have a team in the three difficulties", bad.empty?, bad.first(6).join(" | "))

# --- the maps ------------------------------------------------------------------------------------------------------
# Every section, legend, chain part and service has an event on a built map that calls it, with a page condition the
# game can read (mapgen/layouts/quorum_encounters.py, story_zzz_glass_horizon.py, and the Registry cards' spots).
root = File.expand_path("../../maps_out/Data", __dir__)
calls = Hash.new { |h, k| h[k] = [] }
bad = []
Dir[File.join(root, "Map[0-9][0-9][0-9].rxdata")].sort.each do |f|
  raw = File.binread(f)
  next if raw !~ /pf_(glass|quorum_fight|trial_talk|registry_roamer|pavilion|champion|mint|bottle|egg_move|core_enf)/
  mid = f[/Map(\d+)/, 1].to_i
  iv = lambda { |o, n| o.instance_variable_get(n) }      # the harness's RPG classes don't read what they load
  iv.call(Marshal.load(raw), :@events).each_value do |ev|
    iv.call(ev, :@pages).each do |pg|
      list = iv.call(pg, :@list).map { |c| [iv.call(c, :@code), iv.call(c, :@parameters)] }
      cond = list[0][0] == 108 ? list[0][1][0].to_s[/\ACondition:\s*(.+)/, 1] : nil
      bad << "#{mid} #{iv.call(ev, :@name)}: #{cond}" if cond && cond =~ /glass/ && !Prismfall::Conditions.valid?(cond)
      list.each { |code, pr| pr[0].to_s.scan(/pf_[a-z_]+(?:\([^)]*\))?/) { |x| calls[x] << mid } if [355, 655].include?(code) }
    end
  end
end
spots = GH::HOSTS.select { |k, _r| calls.key?("pf_trial_talk(:#{k})") }.values.flatten(1).map { |e, c, _h| "#{e}.#{c}" }
lost = GH::SECTIONS.keys.reject do |k|
  e, c = k.split(".")
  calls.key?("pf_glass(#{e}, #{c})") || spots.include?(k) || (GH::SECTIONS[k][:fight] && calls.key?("pf_quorum_fight(#{GH::SECTIONS[k][:fight]})"))
end
check("every section starts somewhere on a built map", lost.empty? && bad.empty?, "no event: #{lost.join(' ')}; conditions: #{bad.first(3)}")
lost = GH::SECTIONS.flat_map do |k, s|
  hosted = GH::HOSTS.values.flatten(1).any? { |e, c, h| "#{e}.#{c}" == k && h == :here }
  (hosted ? [] : Array(s[:first]) + (s[:apart] ? s[:legends] : [])).reject do |id|
    calls.key?("pf_glass_legend(:#{id})") || calls.key?("pf_registry_roamer(:#{id.to_s.sub('PG_ROAM_', '')})") ||
      (GH::LEGEND_SPOTS.key(id) && calls.key?("pf_trial_talk(:#{GH::LEGEND_SPOTS.key(id)})"))
  end
end
check("every legend that lives somewhere stands there", lost.empty?, lost.inspect)
CHAIN_CALLS = CH::PARTS.keys.map { |id| "pf_glass_chain(:#{id})" } + %w[pf_mint_stall pf_bottle_cap_exchange pf_egg_move_tutor
               pf_core_enforcer_tutor pf_champion_defence pf_pavilion_counter pf_pavilion_tutor pf_pavilion_rush]
finds = CH::PARTS.select { |_id, ps| ps[1][:find] }.to_h { |id, ps| [id, ps.values.sum { |x| x[:find] }] }
check("the chains' givers, everything there is to find, and what they open", CHAIN_CALLS.all? { |c| calls.key?(c) } &&
      finds.all? { |id, n| calls["pf_glass_find(:#{id})"].length == n }, [CHAIN_CALLS.reject { |c| calls.key?(c) }, finds.map { |id, n| [id, n, calls["pf_glass_find(:#{id})"].length] }].inspect)

# --- guards -----------------------------------------------------------------------------------------------------
$player.party = [[:GARCHOMP, 100], [:SCIZOR, 100], [:ROTOM, 100], [:TOGEKISS, 100], [:TYRANITAR, 100], [:MILOTIC, 100]].map { |sp, l| Pokemon.new(sp, l) }
18.times { |i| $player.badges[i] = true }
check("nothing before the story ends", pf_glass(1, 1) == false && GH.current.nil? && GH.objective.nil?)
$game_switches[160] = true
check("the Registry first: its board is the objective, the episode still waits",
      pf_glass(1, 1) == false && GH.objective && GH.objective[:title] == "The Registry", GH.objective.inspect)
$game_switches[270] = true
$game_switches[265] = true
check("none of it in the Ruin world", GH.current.nil? && pf_glass(1, 1) == false)
$game_switches[265] = false
check("then Episode 1 is the objective", GH.current == [1, 1] && Prismfall::MainQuest.current[:heading] == "Episode 1 · The Open Harbor",
      Prismfall::MainQuest.current.inspect)
check("a section out of turn is refused", pf_glass(1, 3) == false && pf_glass(9, 4) == false && $said.empty?)

# --- the walk, battles stubbed ------------------------------------------------------------------------------------
$fought = []
$lose = []
module Prismfall
  module GlassHorizon
    class << self
      alias_method :real_battle, :battle
      def battle(foes, field, partner: nil, lose_text: nil, speech: nil, double: false)
        $fought << [foes.map { |f| f[1] }.join("+"), field, partner && partner[1], speech && speech.length, lose_text]
        return false if $lose.delete($fought.last[0])
        return true
      end
    end
  end
  module EventMons
    class << self
      alias_method :real_battle, :battle
      def battle(id)
        $fought << [id]
        r = $lose.delete(id) ? :lost : ($ko || []).delete(id) ? :won : :joined
        set_status(id, r)
        return r
      end
    end
  end
end

$hosted = []
def play(ep, sec)
  s = GH::SECTIONS["#{ep}.#{sec}"]
  # where a map already has the spot (the Registry card's), the section is played from there
  key, row = GH::HOSTS.find { |_k, rows| rows.any? { |e, c, _h| [e, c] == [ep, sec] } }&.then { |k, rows| [k, rows.find { |e, c, _h| [e, c] == [ep, sec] }] }
  if key && !(ep == 8 && sec == 6)
    ready = TR.talk_ready?(key)
    TR.talk(key)
    if (Array(s[:first]) + (s[:apart] && row[2] != :here ? s[:legends] : [])).any?
      (Array(s[:first]) + (s[:apart] ? s[:legends] : [])).each do |id|
        spot = GH::LEGEND_SPOTS.key(id)
        spot ? TR.talk(spot) : pf_glass_legend(id)
      end
      TR.talk(key) if GH.current?(ep, sec)
    end
    $hosted << "#{ep}.#{sec}" if ready && !GH.current?(ep, sec)
    return GH.current?(ep, sec) ? :"stuck at #{key}" : :done
  end
  r = pf_glass(ep, sec)
  if r == :stopped && (s[:apart] || s[:first])
    (Array(s[:first]) + (s[:apart] ? s[:legends] : [])).each { |id| pf_glass_legend(id) }
    r = pf_glass(ep, sec) if GH.current?(ep, sec)
    r = :done if !GH.current?(ep, sec)
  end
  return r
end

# 1.1: "not yet" at the legend, then a loss, then won; nothing said twice
$picks = [1]
r1 = pf_glass(1, 1)
opening = VO.episode_section(1, 1)[:opening][0]
$lose = [:PG_MELOETTA]
r2 = pf_glass(1, 1)
$said_before = $said.count(opening)
r3 = pf_glass(1, 1)
check("1.1: 'not yet' and a loss both wait there; the opening is said once",
      [r1, r2, r3] == [:stopped, :stopped, :done] && $said.count(opening) == 1 && GH.current == [1, 2], [r1, r2, r3, GH.current, $said.count(opening)].inspect)

# 1.2: apart. The log says who is left; one of them is settled some other way (an older event); the last closes it
pf_glass(1, 2)
left = GH.objective[:text]
TR.talk(:PG_STONE_NORTH)                          # the stone the Registry's card already has on the map
$ko = [:PG_MUNKIDORI]
pf_glass_legend(:PG_MUNKIDORI)
again = pf_glass_legend(:PG_MUNKIDORI)           # knocked out: it can be met again, and caught
gone = pf_glass_legend(:PG_OKIDOGI)              # caught: it isn't there any more
EM.set_status(:PG_FEZANDIPITI, :caught)
due = GH.settle_due
GH.settle
check("1.2: three stones, one met outside the runner; the last closes the section",
      left.include?("Okidogi") && left.include?("north stone") && left.include?("2 more") && again == true && gone == false && due && GH.current == [1, 3], [left, again, gone, due, GH.current].inspect)
later = pf_glass_legend(:PG_GROUDON)
check("a legend whose section hasn't come yet doesn't answer", later == false && EM.status(:PG_GROUDON).nil?)

# 1.3: a lost fight comes back at the fight. Its event (Gemini's quorum_encounters.py) stands there until it is won
due = lambda { |n| Prismfall::Conditions.evaluate("glass_fight(#{n})") }
before = [due.call(1), due.call(2), pf_quorum_fight(2)]
$lose = ["Calista"]
r1 = pf_quorum_fight(1) ? :done : :stopped
between = due.call(1)
$picks = [1]                                     # Ogerpon: not yet
r2 = pf_quorum_fight(1)
gone = due.call(1)
r2 = pf_quorum_fight(1) ? :done : :stopped
check("the villain's event: there from the section's turn until the fight is won, and no other's before its own",
      before == [true, false, false] && between == true && gone == false, [before, between, gone].inspect)
check("1.3: Calista, lost once, then Ogerpon", r1 == :stopped && r2 == :done && $fought.last(3).map(&:first) == ["Calista", "Calista", :PG_OGERPON], $fought.last(3).inspect)

chain_talk = lambda do |id, want|
  n = CH.part(id)
  ok = pf_glass_chain(id)
  taken = CH.accepted?(id, n)
  if CH::PARTS[id][n][:find]
    CH::PARTS[id][n][:find].times { |i| pf_glass_find(id, [1, i]); pf_glass_find(id, [1, i]) }
  end
  pf_glass_chain(id)
  ok && taken && (n == 4 ? TR.done?(id) : CH.part(id) == want)
end
$owned = 0
$player.pokedex.define_singleton_method(:owned_count) { |*_a| $owned }

ok_order = true
stuck = []
vigil_block = nil
(1..9).each do |ep|
  (1..GH.last_section(ep)).each do |sec|
    next if GH.done?(ep, sec)
    if [ep, sec] == [2, 1]
      check("the chains: Atlas and Vigil open after 1.6, the Ledger not yet",
            CH.open?(:PG_CHAIN_ATLAS, 1) && CH.open?(:PG_CHAIN_VIGIL, 1) && !CH.open?(:PG_CHAIN_LEDGER, 1) && pf_glass_chain(:PG_CHAIN_LEDGER) == false)
      pf_glass_chain(:PG_CHAIN_ATLAS)
      short = $said.last
      $owned = 150
      pf_glass_chain(:PG_CHAIN_ATLAS)
      check("the Atlas: 150 pages, the count said, then paid", short !~ /900/ && CH.part(:PG_CHAIN_ATLAS) == 2 && $bag.has?(:EXPCHARM) && $bag.quantity(:ULTRABALL) == 30, short)
      check("the Vigil's first Core", chain_talk.call(:PG_CHAIN_VIGIL, 2))
    end
    if [ep, sec] == [2, 6]
      check("the Ledger's first cache is guarded", chain_talk.call(:PG_CHAIN_LEDGER, 2) && $fought.last[0] == "Ansgar" && $bag.has?(:CHOICESCARF), $fought.last.inspect)
      shut = [CH.opened?(:mints), CH.opened?(:caps), CH.opened?(:eggmoves), CH.opened?(:coreenforcer)]
      check("the Hearths: three lengths of timber, each once, and the Mint stall opens",
            chain_talk.call(:PG_CHAIN_HEARTHS, 2) && shut.none? && CH.opened?(:mints) && !CH.opened?(:caps), shut.inspect)
    end
    $owned = 500 if ep == 6
    if [ep, sec] == [8, 6]
      vigil_block = pf_glass(8, 6)
      ok = true
      [[:PG_CHAIN_VIGIL, [2, 3, 4]], [:PG_CHAIN_LEDGER, [2, 3, 4]], [:PG_CHAIN_HEARTHS, [2, 3, 4]]].each { |id, ns| ns.each { |n| ok &&= chain_talk.call(id, n + 1) } }
      check("8.6 waits for the four Cores; the other parts run", vigil_block == :stopped && ok && [:PG_CHAIN_VIGIL, :PG_CHAIN_LEDGER, :PG_CHAIN_HEARTHS].all? { |id| TR.done?(id) },
            [vigil_block, [:PG_CHAIN_VIGIL, :PG_CHAIN_LEDGER, :PG_CHAIN_HEARTHS].map { |id| CH.part(id) }].inspect)
      check("Falk has lost a barrier; the party wears the ribbon; every service is open",
            Prismfall::Bosses::Quorum.ledger_done? && $player.party.all? { |pk| pk.hasRibbon?(:PRISM) } && [:mints, :caps, :eggmoves, :coreenforcer].all? { |w| CH.opened?(w) })
    end
    before = GH.current
    r = play(ep, sec)
    (stuck << "#{ep}.#{sec}: #{r.inspect} (#{before.inspect})") if r != :done
    break if r != :done
  end
end
check("all nine episodes to the end", stuck.empty? && GH.finished?, stuck.first(3).join(" | "))
hosted = GH::HOSTS.values.flatten(1).map { |e, c, _h| "#{e}.#{c}" }.uniq - ["1.3", "8.6"]      # 1.3 was played above
check("the spots the maps already have play their sections (#{hosted.length})", (hosted - $hosted).empty?, (hosted - $hosted).inspect)
order = $fought.map(&:first).select { |x| x.is_a?(String) }
quorum = %w[Kellen Calista Mireya Dax Dax Halstead+Verity Kellen Kellen Calista Mireya Kellen Dax Falk Dax Mireya Kellen+Calista Dax+Borin Falk]
want = quorum.dup
order.each { |x| want.shift if want.first == x }
check("the Quorum in the blueprint's order, Falk last of all", want.empty? && $fought.count { |f| f[0] == "Falk" } == 3, want.inspect)
partners = $fought.select { |f| f[2] }.map { |f| [f[0], f[2]] }
check("a partner in every double", partners == [["Dax", "Roman"], ["Halstead+Verity", "Astrid"], ["Kellen", "Marisol"], ["Kellen+Calista", "Reid"], ["Dax+Borin", "Mireya"]], partners.inspect)
check("every fight's own line on the loss, without the portrait command",
      $fought.select { |f| f[4] }.length >= 19 && $fought.none? { |f| f[4].to_s =~ /\\pf|\A(Falk|Kellen|Calista|Dax|Mireya):/ })
legends = $fought.map(&:first).select { |x| x.is_a?(Symbol) }
check("each legend was met (#{legends.uniq.length})", ours.reject { |id| [:PG_TYPENULL, :PG_KUBFU, :PG_FEZANDIPITI].include?(id) }.all? { |id| legends.include?(id) } &&
      EM.status(:PG_TYPENULL) == :gifted && EM.status(:PG_KUBFU) == :gifted)
twice = VO::EPISODES.values.flat_map { |e| (e[:sections] || e).values.flat_map { |s| s.is_a?(Hash) ? Array(s[:opening]) + Array(s[:aftermath]) : [] } rescue [] }
twice = GH::SECTIONS.keys.flat_map { |k| v = VO.episode_section(*k.split(".").map(&:to_i)); v[:opening] + v[:climax] + v[:aftermath] }
rep = twice.uniq.select { |l| $said.count(l) > twice.count(l) }
miss = twice.uniq.reject { |l| $said.include?(l) }
atlas = VO.episode_section(7, 7).values_at(:opening, :climax).flatten
check("no line twice, none left out (7.7 has its own lines while the Atlas has blank pages)", rep.empty? && (miss - atlas).empty? && (atlas - miss).empty?, "twice #{rep.first(2)}, missing #{(miss - atlas).first(3)}")

# --- a card after the episodes ------------------------------------------------------------------------------------
n = $fought.length
[:PG_TAPUS, :PG_TAO_TRIO, :PG_BOX_LEGENDS].each do |q|
  TR.start(q, false)
  TR::Script.run_scene(q, :resolve)
end
check("the Registry's cards close without fighting the same legends again", $fought.length == n && [:PG_TAPUS, :PG_TAO_TRIO, :PG_BOX_LEGENDS].all? { |q| TR.done?(q) },
      [$fought.length - n, [:PG_TAPUS, :PG_TAO_TRIO].map { |q| TR.state(q) }].inspect)

# --- the Atlas, full; Larch's own bout; the title defended -----------------------------------------------------------
$owned = 499
pf_glass_chain(:PG_CHAIN_ATLAS) if CH.part(:PG_CHAIN_ATLAS) == 2
$owned = 900
3.times { pf_glass_chain(:PG_CHAIN_ATLAS) }
check("the Atlas full: Larch's bout, the Shiny Charm, the Atlas itself", TR.done?(:PG_CHAIN_ATLAS) && $fought.last[0] == "Larch" && $bag.has?(:SHINYCHARM) && $bag.has?(:LIVINGATLAS), CH.part(:PG_CHAIN_ATLAS).inspect)
bp = $game_variables[623].to_i
$picks = [0]
pf_champion_defence
check("the Champion Defence again after the epilogue: five bouts, BP", $fought.last(5).first(4).map(&:first) == %w[Reid Tessa Mila Roman] && $game_variables[623].to_i == bp + GH::DEFENCE_BP, $fought.last(5).inspect)
check("the log is back to the story's own line once it's over", GH.objective.nil?)

# --- services ----------------------------------------------------------------------------------------------------
check("egg moves: a line's own, not the ones it knows", GH.egg_moves(Pokemon.new(:GARCHOMP, 100)).length > 3 && GH.egg_moves(Pokemon.new(:DITTO, 100)).empty?)
# Fernveil's Electivire (531): one egg move for one Heart Scale, and the scale stays yours if nothing was learned
%i[pbChoosePokemon pbLearnMove pbConfirmMessage].each { |m| Object.send(:alias_method, :"__was_#{m}", m) rescue nil }
$party_was = $player.party.dup
tutor = lambda do |party, scales, learns, choose = 0|
  $player.party.replace(party)
  $bag.remove(:HEARTSCALE, $bag.quantity(:HEARTSCALE)) if $bag.has?(:HEARTSCALE)
  $bag.add(:HEARTSCALE, scales) if scales > 0
  taught = []
  Object.send(:define_method, :pbChoosePokemon) { |*_a| $game_variables[1] = choose }
  Object.send(:define_method, :pbConfirmMessage) { |*_a| true }
  Object.send(:define_method, :pbLearnMove) { |pk, mv, *_a| taught << [pk.species, mv]; learns }
  was = Prismfall::Trials.method(:pick)
  Prismfall::Trials.define_singleton_method(:pick) { |*_a| 0 }
  r = pf_electivire_tutor
  Prismfall::Trials.define_singleton_method(:pick, was)
  [r, taught.length, $bag.quantity(:HEARTSCALE)]
end
chomp, ditto = Pokemon.new(:GARCHOMP, 50), Pokemon.new(:DITTO, 50)
got = [tutor.call([chomp], 0, true), tutor.call([chomp], 2, true), tutor.call([chomp], 2, false), tutor.call([ditto], 2, true), tutor.call([chomp], 2, true, -1)]
check("Fernveil's Electivire: an egg move for a Heart Scale, and only if it's learned", got == [[false, 0, 0], [true, 1, 1], [false, 1, 2], [false, 0, 2], [false, 0, 2]], got.inspect)
%i[pbChoosePokemon pbLearnMove pbConfirmMessage].each { |m| Object.send(:alias_method, m, :"__was_#{m}") rescue nil }
$player.party.replace($party_was)

# --- real battles ------------------------------------------------------------------------------------------------
module Prismfall
  module GlassHorizon
    class << self
      alias_method :battle, :real_battle
    end
  end
end
def strong
  $player.party = [[:GARCHOMP, %i[EARTHQUAKE DRAGONCLAW STONEEDGE SWORDSDANCE]], [:TYRANITAR, %i[CRUNCH STONEEDGE EARTHQUAKE ICEPUNCH]],
                   [:SCIZOR, %i[BULLETPUNCH XSCISSOR UTURN SUPERPOWER]], [:HYDREIGON, %i[DARKPULSE DRAGONPULSE FLAMETHROWER EARTHPOWER]],
                   [:TOGEKISS, %i[AIRSLASH DAZZLINGGLEAM THUNDERWAVE ROOST]], [:MILOTIC, %i[SCALD ICEBEAM RECOVER TOXIC]]].map do |sp, mv|
    pk = Pokemon.new(sp, 100); pk.nature = :HARDY; GameData::Stat.each_main { |x| pk.iv[x.id] = 31 }
    pk.ev[:HP] = 252; pk.ev[:SPEED] = 252; pk.item = :LEFTOVERS; pk.forget_all_moves; mv.each { |m| pk.learn_move(m) }; pk.calc_stats; pk.heal; pk
  end
end
[[1, :FLOWER_GARDEN, 1, 6, 2], [7, :WATER_SURFACE, 2, 6, 2], [18, :NEON_GRID, 2, 6, 3], [20, :PRISM_ARENA, 1, 6, 3]].each do |n, field, foes, mons, bars|
  strong
  won = nil
  seen = nil
  log = Harness.run_battle("Quorum ##{n} through the runner", seed: 5) { won = GH.fight(n); $game_variables[1] }
  b = log.battle
  ok = log.errors.empty? && b && b.opponent.length == foes && b.pbParty(1).length == mons && [true, false].include?(won) && won == (log.outcome == 1)
  boss = GH::FIGHTS[n][:foes].map do |t, nm, v|
    tn = pbLoadTrainer(t, nm, v)
    EventHandlers.trigger(:on_trainer_load, tn)
    Prismfall::Bosses.get(tn.party.last.prismfall_boss_id)[:bars]
  end.max
  check("##{n} for real: #{foes} against #{b && b.player.length}, #{mons} of theirs, #{bars} bars, no error (#{won ? 'won' : 'lost'}, #{log.turns} turns)",
        ok && boss == bars && $PokemonGlobal.partner.nil?, [log.errors.first(1), boss, b && b.opponent.map(&:name), $PokemonGlobal.partner.inspect].inspect[0, 400])
end

fails = RESULTS.reject { |r| r[1] }
puts "\nGlass Horizon: #{RESULTS.length - fails.length} / #{RESULTS.length} passed"
exit(fails.empty? ? 0 : 1)
