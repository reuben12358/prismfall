#===============================================================================
# Prismfall Core - headless test of the decisions of Acts I to III (Core 085 + 052, story_zzz_who_you_become.py)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_who_you_become.rb
# Reuben, 2026-12-23: "fix these first". Plays the built scenes: a small interpreter runs each event page's own commands
# (text, choices, conditions, scripts, variables) against the real plugins, down every answer. Fights are won. Checks:
#   * every answer is recorded, every scene ends, and nobody dies or gets stuck
#   * Back never answers for you
#   * each decision is talked about again at least twice, in different words for each answer
#   * the Ch16 Game Over is only for the player nobody comes for, over every combination (tools/audit/plate_ledger.py)
#   * the three beliefs come out about even, and a tie is always settled
#   * nobody mentions what's on your team, nobody warns you, and none of it is in the old story
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")

load File.expand_path("../../maps_out/Plugins/Prismfall Maps/006_MapStory.rb", __dir__) if !respond_to?(:pfm_set, true)      # pfm?, pfm_set

def pbReceiveItem(*_a); true; end
def pbMessage(*_a); 0; end
def setBattleRule(*_a); true; end

T = Prismfall::Tallies
B = Prismfall::Beliefs
$fails = []
$checks = 0
def check(name, ok, detail = "")
  $checks += 1
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
  $fails << name if !ok
end

def fresh(choices = {}, vars = {})
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  $game_self_switches = Game_SelfSwitches.new
  Prismfall::Reboot.act1 = true
  $played = []
  $over = nil
  choices.each { |k, v| pf_choose(k, v) }
  vars.each { |k, v| $game_variables[k] = v }
end

# --- built maps, as plain data ------------------------------------------------------------------------------------------
DATA = File.expand_path("../../maps_out/Data", __dir__)
def iv(o, n); return o.instance_variable_get(n); end
MAPS = Hash.new { |h, id| h[id] = iv(Marshal.load(File.binread(File.join(DATA, format("Map%03d.rxdata", id)))), :@events) }
def find(map, name); return MAPS[map].values.find { |e| iv(e, :@name) == name }; end
def list_of(page); return iv(page, :@list).map { |c| [iv(c, :@code), iv(c, :@indent), iv(c, :@parameters)] }; end

# --- a small interpreter ------------------------------------------------------------------------------------------------
class Play
  attr_reader :said, :asked

  def initialize(map, event, picks)
    @map, @event, @picks, @said, @asked = map, event, picks.dup, [], []
    @event_id = iv(event, :@id)
  end

  # The page Essentials would show now: the last one whose conditions hold.
  def page
    return iv(@event, :@pages).reverse.find do |p|
      c = iv(p, :@condition)
      ok = true
      ok &&= $game_variables[iv(c, :@variable_id)].to_i >= iv(c, :@variable_value) if iv(c, :@variable_valid)
      ok &&= $game_self_switches[[@map, @event_id, iv(c, :@self_switch_ch)]] == true if iv(c, :@self_switch_valid)
      ok &&= $game_switches[iv(c, :@switch1_id)] == true if iv(c, :@switch1_valid)
      ok &&= $game_switches[iv(c, :@switch2_id)] == true if iv(c, :@switch2_valid)
      ok
    end
  end

  def sprite; return iv(iv(page, :@graphic), :@character_name).to_s; end

  def run
    catch(:game_over) { go }
    return self
  end

  def go
    list = list_of(page)
    i = 0
    skip = lambda { |from, codes, ind| j = from; j += 1 until codes.include?(list[j][0]) && list[j][1] == ind; j }
    steps = 0
    while i < list.length
      code, ind, prm = list[i]
      raise "stuck in #{iv(@event, :@name)}" if (steps += 1) > 5000
      case code
      when 101, 401 then @said << prm[0].to_s
      when 102
        want = @picks.find { |p| prm[0].include?(p) }
        raise "nobody told the test what to say to #{prm[0].inspect} (#{iv(@event, :@name)})" if !want
        @picks.delete_at(@picks.index(want))
        @asked << [prm[0], prm[1]]
        n = prm[0].index(want)
        i += 1 until list[i][0] == 402 && list[i][1] == ind && list[i][2][0] == n
      when 402, 403 then i = skip.call(i, [404], ind)
      when 111
        ok = case prm[0]
             when 12 then value(prm[1])
             when 0  then ($game_switches[prm[1]] == true) == (prm[2] == 0)
             when 1  then compare(prm)
             when 2  then ($game_self_switches[[@map, @event_id, prm[1]]] == true) == (prm[2] == 0)
             else raise "condition #{prm.inspect}"
             end
        if !ok
          i = skip.call(i + 1, [411, 412], ind)
        end
      when 411 then i = skip.call(i + 1, [412], ind)
      when 121 then (prm[0]..prm[1]).each { |s| $game_switches[s] = (prm[2] == 0) }
      when 122 then raise "variable op #{prm.inspect}" if prm[2] != 0 || prm[3] != 0
                    (prm[0]..prm[1]).each { |v| $game_variables[v] = prm[4] }
      when 123 then $game_self_switches[[@map, @event_id, prm[0]]] = (prm[1] == 0)
      when 355
        s = prm[0].dup
        while list[i + 1] && list[i + 1][0] == 655
          i += 1
          s << "\n" << list[i][2][0]
        end
        value(s)
      when 115 then break
      end
      i += 1
    end
  end

  def compare(p)
    v = $game_variables[p[1]].to_i
    r = p[2] == 0 ? p[3] : $game_variables[p[3]].to_i
    return [v == r, v >= r, v <= r, v > r, v < r, v != r][p[4]]
  end

  # A script or a condition, run for real. Fights are won, pictures and followers left out.
  def value(s)
    $game_map.instance_variable_set(:@map_id, @map) if $game_map
    if s.include?("game_over")
      $over = s[/:GO_\w+/]
      throw :game_over
    end
    if s =~ /TrainerBattle\.start|wild_battle|partner_battle|RivalMemory/
      $played << s
      return true
    end
    return true if s =~ /StageTableau|pfm_card|pbScroll|pfm_face|move_route|pbMoveRoute|heal_party|Trials\.complete|game_screen|start_ruin_route|pfm_flash|pfm_shake|fog_|autoplay|pbTurnTowardEvent/
    if s.include?("$game_map.events")             # who is on this map, by name (the harness's own map is an empty one)
      who = MAPS[@map].map { |id, e| [id, Struct.new(:id, :name, :opacity) { def moveto(*_a); end }.new(id, iv(e, :@name), 0)] }.to_h
      $game_map.define_singleton_method(:events) { who }
      $game_map.define_singleton_method(:need_refresh=) { |v| v }
    end
    if $game_player
      $game_player.define_singleton_method(:passable?) { |*_a| true }
      $game_player.define_singleton_method(:moveto) { |*_a| nil }
    end
    @interp ||= Interpreter.new.tap { |x| x.instance_variable_set(:@map_id, @map); x.instance_variable_set(:@event_id, @event_id) }
    return @interp.instance_eval(s)
  end
end

def play(map, name, *picks)
  e = find(map, name)
  raise "no #{name} on #{map}" if !e
  return Play.new(map, e, picks).run
end
def words(r); return r.said.join(" "); end
C = lambda { |k| Prismfall::Choices.get(k) }

begin
  puts "== Chapter 2: the moths"
  answers = { "Go to the moths." => :them, "Follow the cart." => :proof, "Tell Tamsin." => :tamsin }
  %i[ledger ambush].each do |before|
    seen = answers.map do |say, v|
      fresh({ :tessa_ch2 => before }, 151 => 4)
      r = play(130, "RB Tessa (Loomhouse)", say)
      check("#{before}: \"#{say}\" is #{v}, once, and she goes", C[:ch2_moths] == v && $game_self_switches[[130, iv(find(130, "RB Tessa (Loomhouse)"), :@id), "A"]] == true &&
            Play.new(130, find(130, "RB Tessa (Loomhouse)"), []).sprite.empty?, C[:ch2_moths].inspect)
      words(r)
    end
    check("#{before}: three different nights", seen.uniq.length == 3)
  end
  fresh({ :tessa_ch2 => :ledger }, 151 => 5)
  r = play(130, "RB Tessa (Loomhouse)")
  check("a save that is already past it isn't stopped", r.said.empty? && C[:ch2_moths].nil?)

  puts "== Chapters 6 and 8: Lumen's cells"
  { "Open the Bone-Char Filter Towers" => :third_road, "Back Maren's dock strike" => :strike, "Back Zenith's relief convoy" => :convoy }.each do |say, v|
    fresh({}, 102 => 6, 155 => 2)
    pfm_set(:sq_mirefen_filters_done)
    r = play(220, "RB Corvin (Infirmary)", say)
    check("Mirefen, #{v}: #{v == :convoy ? 'the barges go up full' : 'the barges go home empty'}", C[:ch6_mirefen_strike] == v && words(r).include?("barges went home empty") == (v != :convoy), C[:ch6_mirefen_strike].inspect)
    fresh({ :ch6_mirefen_strike => v, :ch4_lumen_split => :hold_square }, 102 => 8, 157 => 2)
    r = play(635, "RB Reid (Bridge)", "Turn Reid in — stop the handoff")
    check("  and Reid throws it at you on the bridge", words(r).include?(v == :convoy ? "it did one street" : "It came back empty") && words(r).include?("lost six to nothing"), words(r)[0, 300])
  end

  puts "== Chapter 9: Verdance"
  opts = { "Hold the Rootdeep Vault against Hollis" => :vault, "Hold the Market Gates against Roman" => :gates, "It's your town, Juno. You call it." => :juno }
  opts.each do |say, v|
    fresh({}, 102 => 9, 158 => 1)
    r = play(280, "RB Juno (Siege)", say)
    check("#{v}: one fight, and the Gym opens", C[:ch9_siege] == v && $played.length == 1 && $game_variables[158] == 2, [C[:ch9_siege], $played, $game_variables[158]].inspect)
    check("  the Meadow Plate is #{v == :gates ? 'lost' : 'still there'}", T.plate_lost?(:MEADOW) == (v == :gates))
    check("  Perrin's oven #{v == :vault ? 'was under the arch' : 'is fine'}", words(r).include?("Perrin's oven") == (v == :vault))
  end

  puts "== Chapter 10: Kyogre"
  { "Open the sea wall." => :sea, "Put it back to sleep." => :sleep, "Leave it be." => :stay }.each do |say, v|
    { :cover => nil, :turn_in => "Ride the sled-run to save Frostwick", :let_cross => "Stay in the Vault to stop Solis" }.each do |bridge, split|
      fresh({ :ch8_reids_bridge => bridge }, 102 => 10, 159 => 2)
      r = play(308, "RB Kyogre trigger 1", *[split, say].compact)
      check("#{v} after #{bridge}: recorded, the shelf still goes, and the war starts", C[:ch10_kyogre] == v && C[:ch10_mila_split] && words(r).scan("southern shelf").length == 1 &&
            words(r).include?("Isenmar just struck first") && $game_variables[102] == 11 && $game_variables[159] == 3, [C[:ch10_kyogre], $game_variables[102], words(r).scan("southern shelf").length].inspect)
    end
  end
  check("Kyogre is there to be looked at, and gone next chapter", (fresh({}, 102 => 10, 159 => 2); Play.new(308, find(308, "RB Kyogre (IceVault)"), []).sprite == "Followers/KYOGRE") &&
        (fresh({}, 102 => 11, 159 => 3); Play.new(308, find(308, "RB Kyogre (IceVault)"), []).sprite.empty?))

  puts "== Chapter 11: Mila's broadcast"
  { "Say all of it." => :all, "Leave Reid out of it." => :spare, "It's your broadcast, Mila." => :mila }.each do |say, v|
    fresh({}, 102 => 11, 160 => 1)
    r = play(320, "RB Odessa (Evac)", say)
    check("#{v}: recorded, and up she goes", C[:ch11_broadcast] == v && $game_variables[160] == 1 && $game_variables[119] == 8, [C[:ch11_broadcast], $game_variables[160], $game_variables[119]].inspect)
    r = play(746, "RB Vex (Spire)")
    t = words(r)
    check("  she says Reid's name on the air only if she's going to", t.include?("His name's Reid") == (v != :spare) && t.include?("not reading you that one") == (v == :spare) && t.include?("a seat at my gran's") == (v == :mila), t[-300, 300])
    check("  nobody narrates it, and Vex hears it with his siphon frozen", !t.include?("surge live") && t.index("froze my siphon") < t.index("I'm Mila") && t.index("I'm Mila") < t.index("hijacking"))
    check("  somebody rings in, and it's back to the terrace", t.include?("First call in was") && $game_variables[160] == 2 && !pf_interlude?)
  end
  fresh({}, 102 => 11, 160 => 1)
  pf_interlude_start(8)
  t = words(play(746, "RB Vex (Spire)"))
  check("a save from before it was asked hears the pages and nothing about Reid", t.include?("That's all the pages") && !t.include?("Reid"))

  puts "== Chapter 12: the throne"
  vex = Prismfall::Tipping::OFFERS.keys.to_h { |k| [k, :took] }
  [["RB Throne climax 1", {}], ["RB Harlan (Throne)", {}], ["RB Orin (Throne)", vex], ["RB Throne climax 3", vex]].each do |ev_name, before|
    tipped = !before.empty?
    { "Harlan." => :harlan, (tipped ? "The Plate, for Ilsa." : "The Plate.") => :plate, "Zygarde." => :zygarde }.each do |say, v|
      fresh(before, 102 => 12, 161 => 1)
      r = play(349, ev_name, say)
      check("#{ev_name}#{tipped ? ' (over the line)' : ''}: #{v}", C[:ch12_throne] == v && C[:ch12_ruin_ponr] == :canon && $game_variables[102] == 13 && $over.nil? && !words(r).include?("WARNING"),
            [C[:ch12_throne], C[:ch12_ruin_ponr], $game_variables[102]].inspect)
      check("  Orin #{v == :plate ? 'leaves without the Mind Plate' : 'has the Mind Plate, and Harlan says so'}", T.plate_lost?(:MIND) == (v != :plate) && words(r).include?("Orin's got the Mind Plate now") == (v != :plate))
      check("  Harlan is alive to say where to go", words(r).include?("Take Antumbra Gate B south"))
    end
    fresh(before, 102 => 12, 161 => 1)
    r = play(349, ev_name, tipped ? "Kneel to Orin." : "Lower your Poké Balls and kneel to Orin's Mandate")
    check("  kneeling still ends it, and Vex only speaks over the line", $over == ":GO_RB_ORIN_COMPACT" && words(r).include?("Somebody is clapping") == tipped, $over.inspect)
    check("  the Plate for yourself is only there over the line", r.asked[0][0].include?("The Plate, for me.") == tipped, r.asked.inspect)
  end
  fresh(vex, 102 => 12, 161 => 1)
  play(349, "RB Orin (Throne)", "The Plate, for me.")
  check("taking it is still Ruin, and nobody asks who you reached for", C[:ch12_ruin_ponr] == :ruin && C[:ch12_throne].nil? && !T.ignition? && !T.held_down?)

  puts "== Chapter 16: who comes"
  sides = [[:ch1_tide_stone, [:turned_in, :deal]], [:ch6_mirefen_strike, [:strike, :convoy, :third_road]], [:ch8_reids_bridge, [:turn_in, :cover, :let_cross]],
           [:ch9_siege, [:vault, :gates, :juno]], [:ch12_throne, [:harlan, :plate, :zygarde]]]
  over = come = calm = wrong = 0
  sides[0][1].product(*sides[1..].map { |s| s[1] }).each do |vs|
    h = sides.map(&:first).zip(vs).to_h
    (h[:ch8_reids_bridge] == :cover ? [:reid_returns] : [:save_frostwick, :stop_solis]).each do |f|
      fresh(h.merge(:ch10_mila_split => f, :ch12_ruin_ponr => :canon), 102 => 16, 165 => 3)
      r = play(433, "RB Brann (Underveil Gym)")
      friends = [[:strike, :third_road].include?(h[:ch6_mirefen_strike]), h[:ch9_siege] != :vault, f != :stop_solis]
      lost = 4 + (h[:ch12_throne] == :plate ? 0 : 1) + (h[:ch1_tide_stone] == :turned_in ? 1 : 0) + (h[:ch8_reids_bridge] == :let_cross ? 1 : 0) + (h[:ch9_siege] == :gates ? 1 : 0) +
             (f == :save_frostwick ? 1 : 0) + (h[:ch6_mirefen_strike] == :third_road ? 0 : 1)
      t = words(r)
      heard = [t.include?("got a chain through it"), t.include?("sat down on the rail line"), t.include?("put the stoves out")]
      if friends.none? && lost >= 7
        over += 1
        wrong += 1 if $over != ":GO_RB_CRUCIBLE_EARLY" || !t.include?("Nobody's coming") || heard.any?
      else
        friends.any? ? come += 1 : calm += 1
        wrong += 1 if $over || heard != friends || $game_variables[102] != 17 || $game_variables[165] != 4 || t.include?("It's gone out") != friends.any?
      end
    end
  end
  puts "      #{over} game overs, #{come} times somebody comes, #{calm} quiet nights"
  check("every combination ends the way the rule says, with exactly the people you stood with", wrong == 0 && over > 0 && calm > 0, "#{wrong} wrong")
  fresh({ :ch1_tide_stone => :deal, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :strike, :ch8_reids_bridge => :turn_in, :ch9_siege => :gates, :ch10_standoff => :astrid,
          :ch10_mila_split => :save_frostwick, :ch12_throne => :harlan, :ch12_ruin_ponr => :canon })
  check("kind to everyone and honest: eight Plates lost, and no Game Over", T.plates_lost.length == 8 && !T.ignition? && T.turned_out.length == 3, T.plates_lost.inspect)

  fresh({ :ch12_ruin_ponr => :ruin }, 102 => 16, 165 => 3)
  r = play(433, "RB Brann (Underveil Gym)")
  check("on Ruin Brann hands over the ring without his blessing, and the story goes on", words(r).include?("before I heard") && !words(r).include?("stood at your back") &&
        $game_variables[102] == 17 && $game_variables[165] == 4, words(r)[0, 200])

  puts "== what became of them"
  look = lambda do |choices, vars, map, first, *names|          # run the page that looks once, then say who is standing there
    fresh(choices, vars)
    play(map, first)
    names.map { |n| !Play.new(map, find(map, n), []).sprite.empty? }
  end
  check("stayed for Solis: Mila's gran is not at the waystation, and somebody minds the pups", look.call({ :ch10_mila_split => :stop_solis }, { 102 => 11 }, 569, "RB Sled-Pack Girl", "Mila's Grandmother", "RB Sled-Pack Girl") == [false, true])
  check("  saved it: she's by her stove", look.call({ :ch10_mila_split => :save_frostwick }, { 102 => 11 }, 569, "RB Sled-Pack Girl", "Mila's Grandmother", "RB Sled-Pack Girl") == [true, false])
  web = Prismfall::FestivalWeb                    # who comes is the web's (Core 082, run_festival_web.rb): here, what the throne left him with
  web.define_singleton_method(:fight) { |who, n| $played << [who, n]; true }
  heard = []
  Object.send(:define_method, :pbMessage) { |t, *_a| heard << t.to_s; 0 }
  { :harlan => true, :plate => true, :zygarde => false }.each do |v, lost|
    [[:HARLAN, lost], [:REID, false]].each do |last, pieces|
      fresh({ :ch12_throne => v, :ch12_ruin_ponr => :canon }, 102 => 19, 168 => 4)
      Prismfall.state.narrative[:festival_web] = web.make.merge(:foes => [:DORIAN, :TAMSIN, :ROOK, last], :why => {})
      heard.clear
      r = play(491, "RB Festival ring 1")
      check("  #{v}, #{last} in the final: #{pieces ? 'the missing pieces of Zygarde come back' : (last == :HARLAN ? 'Zygarde was never in pieces' : 'no Zygarde, and nobody looks for it')}",
            heard.join(" ").include?("the rest of him") == pieces && heard.join(" ").include?("that is ZYGARDE") == (last == :HARLAN) && $played == [[last, 4]] &&
            words(r).include?("Velmora has a new Champion") && $game_variables[102] == 20, heard.join(" ")[0, 200])
    end
  end
  Object.send(:define_method, :pbMessage) { |*_a| 0 }
  { { :ch8_reids_bridge => :cover } => "to my face!", { :ch8_reids_bridge => :turn_in, :ch1_tide_stone => :turned_in, :ch6_mirefen_strike => :convoy } => "signed Saltmere over" }.each do |h, line|
    fresh(h, 102 => 10, 159 => 0)
    r = play(712, "RB Astrid (Standoff)", "Step between both lines for Anja's League arbitration")
    check("  Tessa leaves for what you did: #{line}", words(r).include?(line) && words(r).include?("The rubbings"), words(r)[0, 200])
  end

  puts "== they bring it up"
  # decision => [[map, event, variables], ...] beyond the scene that asked it
  told = {
    :ch2_moths          => [[680, "RB Mandate Call", { 102 => 9, 158 => 0 }], [440, "RB Tamsin (Gloaming)", { 102 => 17 }]],
    :ch4_lumen_split    => [[635, "RB Reid (Bridge)", { 102 => 8, 157 => 2 }, "Turn Reid in — stop the handoff"], [400, "RB Rook (Cogsworth)", { 102 => 15 }]],
    :ch6_mirefen_strike => [[635, "RB Reid (Bridge)", { 102 => 8, 157 => 2 }, "Turn Reid in — stop the handoff"], [400, "RB Rook (Cogsworth)", { 102 => 15 }]],
    :ch9_siege          => [[712, "RB Astrid (Standoff)", { 102 => 10, 159 => 0 }, "Step between both lines for Anja's League arbitration"], [280, "RB Perrin", { 102 => 10 }]],
    :ch10_standoff      => [[363, "RB Anja (Cragholm)", { 102 => 13 }], [893, "RB Hollis (Eighteen Gates)", { 102 => 19, 168 => 0 }]],
    :ch10_kyogre        => [[730, "RB Rimeholt Skipper", { 102 => 11 }], [363, "RB Anja (Cragholm)", { 102 => 13 }]],
    :ch11_broadcast     => [[400, "RB Rook (Cogsworth)", { 102 => 15 }], [440, "RB Great Tree roots 1", { 102 => 17, 166 => 0 }]],
    :ch12_throne        => [[363, "RB Bastian (Lifts)", { 102 => 13, 162 => 0 }], [893, "RB Ilsa (Coronation Road)", { 102 => 19 }]]
  }
  all = []
  told.each do |key, places|
    values = Prismfall::Narrative::CHOICES[key][:values]
    places.each do |map, name, vars, pick|
      lines = values.map do |v|
        fresh(key == :ch11_broadcast ? { key => v, :ch8_reids_bridge => :cover } : { key => v }, vars)
        play(map, name) if ["RB Perrin", "RB Rimeholt Skipper", "RB Anja (Cragholm)", "RB Rook (Cogsworth)", "RB Tamsin (Gloaming)", "RB Ilsa (Coronation Road)"].include?(name)   # a witness's first page only looks
        r = play(map, name, *[pick].compact)
        all << words(r)
        words(r)
      end
      same = [[:strike, :third_road]].include?(values - [:convoy]) ? 2 : values.length
      check("#{key}: #{name} on #{map} says something different for each answer", lines.none?(&:empty?) && lines.uniq.length == same, lines.map { |l| l[0, 60] }.inspect)
    end
  end
  fresh({ :ch10_mila_split => :stop_solis }, 102 => 13)
  gran = lambda { play(363, "RB Mila's Grandmother (Cragholm)") }
  gran.call
  check("Frostwick: Mila's grandmother is at Cragholm if you stayed for Solis", words(gran.call).include?("liked to be asked"))
  fresh({ :ch10_mila_split => :save_frostwick }, 102 => 13)
  gran.call
  check("  and at home if you didn't", Play.new(363, find(363, "RB Mila's Grandmother (Cragholm)"), []).sprite.empty?)
  people = { 280 => ["RB Perrin", 10], 730 => ["RB Rimeholt Skipper", 11], 363 => ["RB Anja (Cragholm)", 13], 400 => ["RB Rook (Cogsworth)", 15],
             440 => ["RB Tamsin (Gloaming)", 17], 893 => ["RB Ilsa (Coronation Road)", 19] }
  people.each do |map, (name, chap)|
    fresh({}, 102 => chap)
    play(map, name)
    a = words(play(map, name))
    b = words(play(map, name))
    check("#{name}: an old save, with nothing asked, still gets an answer, and a second one", !a.empty? && !b.empty? && a != b, [a[0, 80], b[0, 80]].inspect)
    all << a << b
    fresh({ :ch12_ruin_ponr => :ruin }, 102 => chap)
    play(map, name)
    check("  and isn't there on Ruin", Play.new(map, find(map, name), []).sprite.empty?)
  end

  puts "== who you become"
  keys = B::WEIGHTS.keys
  check("every value of every decision leans somewhere, and they are real ones", keys.all? { |k| B::WEIGHTS[k].keys.sort == Prismfall::Narrative::CHOICES[k][:values].sort },
        keys.reject { |k| B::WEIGHTS[k].keys.sort == Prismfall::Narrative::CHOICES[k][:values].sort }.inspect)
  fresh
  check("nothing asked, nobody yet", B.lead.nil? && B.score.values.sum == 0)
  # every history, on a stand-in ledger (a save file a time would take minutes)
  held = {}
  Prismfall::Choices.singleton_class.send(:alias_method, :__wyb_get, :get)
  Prismfall::Choices.singleton_class.send(:define_method, :get) { |k| held[k] }
  n = Hash.new(0)
  settled = true
  free = keys - [:ch10_mila_split]
  B::WEIGHTS[free[0]].keys.product(*free[1..].map { |k| B::WEIGHTS[k].keys }).each do |vs|
    held = free.zip(vs).to_h
    (held[:ch8_reids_bridge] == :cover ? [:reid_returns] : [:save_frostwick, :stop_solis]).each do |f|
      held[:ch10_mila_split] = f
      l = B.lead
      settled = false if !l
      n[l] += 1
    end
  end
  Prismfall::Choices.singleton_class.send(:alias_method, :get, :__wyb_get)
  total = n.values.sum
  puts "      " + n.map { |k, v| "#{k} #{(100.0 * v / total).round}%" }.join(", ") + " of #{total} histories"
  check("each of the three is at least a quarter of all histories, and none is over 40%", settled && B::ALL.all? { |b| (0.25..0.40).cover?(n[b].to_f / total) }, n.inspect)

  puts "== the rules of the house"
  mine = [[130, "RB Tessa (Loomhouse)"], [130, "RB Moth (Loomhouse)"], [308, "RB Kyogre (IceVault)"], [308, "RB Anja (IceVault)"], [349, "RB Mila (Throne)"], [349, "RB Zygarde small (Throne)"],
          [433, "RB Maren (Underveil Gym)"], [363, "RB Mila's Grandmother (Cragholm)"]] + people.map { |m, (nm, _c)| [m, nm] }
  Prismfall::Reboot.act1 = false
  check("none of them is in the old story", mine.all? { |m, nm| find(m, nm) && Prismfall::Reboot.left_out?(m, nm) }, mine.reject { |m, nm| find(m, nm) && Prismfall::Reboot.left_out?(m, nm) }.inspect)
  said = all.join(" ") + mine.map { |m, nm| iv(find(m, nm), :@pages).flat_map { |p| list_of(p).select { |c, _i, _p| [101, 401].include?(c) }.map { |_c, _i, p2| p2[0] } }.join(" ") }.join(" ")
  check("nobody says a word about what's on your team, and nobody warns you", !said.match?(/starter|your (partner|team|pok[eé]mon)/i) && !said.include?("WARNING"), said[/.{30}(starter|your (partner|team|pok[eé]mon)).{30}/i])
rescue => e
  check("the test ran to the end", false, "#{e.class}: #{e.message} #{e.backtrace.first(3).join(' | ')}")
end

puts "\n#{$fails.empty? ? "ALL PASSED (#{$checks} checks)" : "#{$fails.length} of #{$checks} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
