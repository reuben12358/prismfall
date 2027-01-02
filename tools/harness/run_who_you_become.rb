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
$hear = nil                                      # what a script says out loud goes where the event's own words go
def pbMessage(t = "", *_a); $hear << t.to_s if $hear; 0; end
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
    ($cards ||= []) << s[/pfm_card\(:(\w+)/, 1].to_sym if s.include?("pfm_card(:")
    return true if s =~ /pf_roads_not_taken|pf_credits_roll|StageTableau|pfm_card|pbScroll|pfm_face|move_route|pbMoveRoute|heal_party|Trials\.complete|game_screen|start_ruin_route|pfm_flash|pfm_shake|fog_|autoplay|pbTurnTowardEvent|game_map\.data/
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
    $hear = @said
    return @interp.instance_eval(s)
  ensure
    $hear = nil
  end
end

def play(map, name, *picks)
  e = find(map, name)
  raise "no #{name} on #{map}" if !e
  return Play.new(map, e, picks).run
end
def words(r); return r.said.join(" "); end
REFUSE = "Refuse Orin's seat. Let Velmora answer for itself."                     # Chapter 20: no, as it stands on the button
C = lambda { |k| Prismfall::Choices.get(k) }

begin
  puts "== Chapter 2: the moths"
  answers = { "Go to the moths." => :them, "Follow the cart." => :proof, "Wake Tamsin, and go up there with her." => :tamsin }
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
  opts = { "Hold the Rootdeep Vault against Hollis" => :vault, "Hold the Market Gates against Roman" => :gates, "It's your town, Juno. Send me where you need me." => :juno }
  opts.each do |say, v|
    fresh({}, 102 => 9, 158 => 1)
    r = play(280, "RB Juno (Siege)", say)
    check("#{v}: one fight, and the Gym opens", C[:ch9_siege] == v && $played.length == 1 && $game_variables[158] == 2, [C[:ch9_siege], $played, $game_variables[158]].inspect)
    check("  the Meadow Plate is #{v == :gates ? 'lost' : 'still there'}", T.plate_lost?(:MEADOW) == (v == :gates))
    check("  Perrin's oven #{v == :vault ? 'was under the arch' : 'is fine'}", words(r).include?("Perrin's oven") == (v == :vault))
  end

  puts "== Chapter 10: Kyogre"
  { "Open the sea wall." => :sea, "Put it back to sleep." => :sleep, "Put out the lamps. Everybody off the ice." => :stay }.each do |say, v|
    { :cover => "Ride the sled-run to save Frostwick", :turn_in => "Ride the sled-run to save Frostwick", :let_cross => "Stay in the Vault to stop Solis" }.each do |bridge, split|
      fresh({ :ch8_reids_bridge => bridge }, 102 => 10, 159 => 2)
      r = play(308, "RB Kyogre trigger 1", *[split, say].compact)
      check("#{v} after #{bridge}: recorded, the shelf still goes, and the war starts", C[:ch10_kyogre] == v && C[:ch10_mila_split] && words(r).scan("southern shelf").length == 1 &&
            words(r).include?("Isenmar just struck first") && $game_variables[102] == 11 && $game_variables[159] == 3, [C[:ch10_kyogre], $game_variables[102], words(r).scan("southern shelf").length].inspect)
    end
  end
  # You covered for him: he comes back, and you're asked what everybody's asked (2026-12-27; he used to save both, and nobody asked you)
  { "Ride the sled-run to save Frostwick" => [:save_frostwick, true, true], "Stay in the Vault to stop Solis" => [:stop_solis, false, false] }.each do |split, (v, lost, town)|
    [:cover, :turn_in].each do |bridge|
      fresh({ :ch8_reids_bridge => bridge }, 102 => 10, 159 => 2)
      pfm_set(:rb_ch10_reid_back, nil)                                                     # map flags outlive a fresh save here
      r = play(308, "RB Kyogre trigger 1", split, "Put out the lamps. Everybody off the ice.")
      t = words(r)
      back = (bridge == :cover)
      check("#{bridge}, #{v}: Reid #{back ? 'rides in, and you still have to pick' : "isn't there"}", C[:ch10_mila_split] == v && t.include?("Reid?! How did you get past") == back && t.include?("One hour, not all night!") == back &&
            (pfm?(:rb_ch10_reid_back) ? true : false) == back && $game_variables[102] == 11, [C[:ch10_mila_split], pfm?(:rb_ch10_reid_back), $game_variables[102]].inspect)
      check("  the Icicle Plate is #{lost ? 'gone, and Solis says so' : 'still there'}; Frostwick #{town ? 'would turn out for you' : 'took the storm'}",
            T.plate_lost?(:ICICLE) == lost && t.include?("The Plate is already crated") == lost && T.turned_out?(:frostwick) == town && t.include?("The waystation didn't") == !town, [T.plate_lost?(:ICICLE), T.turned_out].inspect)
    end
  end
  fresh({ :ch8_reids_bridge => :cover }, 102 => 10, 159 => 2)
  play(308, "RB Kyogre trigger 1", "Cut Dr. Solis's drill cables right on the ice lip")
  check("  and the lip still goes out from under you, Reid or no Reid", $over == ":GO_RB_ICE_FALL" && C[:ch10_mila_split].nil?, $over.inspect)
  fresh({ :ch8_reids_bridge => :cover, :ch10_mila_split => :reid_returns })
  check("  a save from before keeps what it had: the town and the Plate", !T.plate_lost?(:ICICLE) && T.turned_out?(:frostwick) && B.score[:people] == 3, [T.plates_lost, B.score].inspect)
  [[{ :ch8_reids_bridge => :cover, :ch10_mila_split => :stop_solis }, 11, true], [{ :ch8_reids_bridge => :cover, :ch10_mila_split => :reid_returns }, 11, true],
   [{ :ch8_reids_bridge => :cover }, 10, false], [{ :ch8_reids_bridge => :turn_in, :ch10_mila_split => :save_frostwick }, 11, false]].each do |held, chapter, there|
    fresh(held, 102 => chapter)
    check("  he #{there ? 'picks up' : "doesn't pick up"}: #{held.values.join(', ')}", Prismfall::PrismNav.on_the_line?({ :id => :reid }) == there) if defined?(Prismfall::PrismNav)
  end
  check("Kyogre is there to be looked at, and gone next chapter", (fresh({}, 102 => 10, 159 => 2); Play.new(308, find(308, "RB Kyogre (IceVault)"), []).sprite == "Followers/KYOGRE") &&
        (fresh({}, 102 => 11, 159 => 3); Play.new(308, find(308, "RB Kyogre (IceVault)"), []).sprite.empty?))

  puts "== Chapter 11: Mila's broadcast"
  { "Say all of it." => :all, "Leave Reid out of it." => :spare, "Your broadcast, your call. I'll hold the deck." => :mila }.each do |say, v|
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
    check("  kneeling still ends it, and Vex only speaks over the line", $over == ":GO_RB_ORIN_COMPACT" && words(r).include?("I only came to see which one of them you'd pick") == tipped, $over.inspect)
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
    [:save_frostwick, :stop_solis].each do |f|
      fresh(h.merge(:ch10_mila_split => f, :ch12_ruin_ponr => :canon), 102 => 16, 165 => 3)
      r = play(433, "RB Brann (Underveil Gym)")
      friends = [[:strike, :third_road].include?(h[:ch6_mirefen_strike]), h[:ch9_siege] != :vault, f != :stop_solis]
      lost = 4 + (h[:ch12_throne] == :plate ? 0 : 1) + (h[:ch1_tide_stone] == :turned_in ? 1 : 0) + (h[:ch8_reids_bridge] == :let_cross ? 1 : 0) + (h[:ch9_siege] == :gates ? 1 : 0) +
             (f == :stop_solis ? 0 : 1) + (h[:ch6_mirefen_strike] == :third_road ? 0 : 1)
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
  Object.send(:define_method, :pbMessage) { |t = "", *_a| $hear << t.to_s if $hear; 0 }
  { { :ch8_reids_bridge => :cover } => "to my face!", { :ch8_reids_bridge => :turn_in, :ch1_tide_stone => :turned_in, :ch6_mirefen_strike => :convoy } => "sold out Saltmere and Mirefen" }.each do |h, line|
    fresh(h, 102 => 10, 159 => 0)
    r = play(712, "RB Astrid (Standoff)", "Walk in between the lines and call for Anja")
    check("  Tessa leaves for what you did: #{line}", words(r).include?(line) && words(r).include?("The rubbings"), words(r)[0, 200])
  end

  puts "== they bring it up"
  # decision => [[map, event, variables], ...] beyond the scene that asked it
  told = {
    :ch2_moths          => [[680, "RB Mandate Call", { 102 => 9, 158 => 0 }], [440, "RB Tamsin (Gloaming)", { 102 => 17 }]],
    :ch4_lumen_split    => [[635, "RB Reid (Bridge)", { 102 => 8, 157 => 2 }, "Turn Reid in — stop the handoff"], [400, "RB Rook (Cogsworth)", { 102 => 15 }]],
    :ch6_mirefen_strike => [[635, "RB Reid (Bridge)", { 102 => 8, 157 => 2 }, "Turn Reid in — stop the handoff"], [400, "RB Rook (Cogsworth)", { 102 => 15 }]],
    :ch9_siege          => [[712, "RB Astrid (Standoff)", { 102 => 10, 159 => 0 }, "Walk in between the lines and call for Anja"], [280, "RB Perrin", { 102 => 10 }]],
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
  # A tie goes to who you were when you walked in, not to what you did there (2026-12-27; v8's rebalance)
  fresh({ :ch2_moths => :them, :ch9_siege => :vault, :ch11_broadcast => :all, :ch12_throne => :harlan })
  check("level at the throne: you're who you already were", B.score[:people] == 4 && B.score[:sums] == 4 && B.lead == :sums, [B.score, B.lead].inspect)
  fresh({ :ch2_moths => :them, :ch9_siege => :vault })
  check("level before it: the latest thing you did", B.lead == :sums, B.lead.inspect)
  fresh({ :ch1_tide_stone => :deal, :ch2_moths => :tamsin, :ch4_lumen_split => :hold_square })
  a = [B.leaning, B.leaning(2)]
  fresh({ :ch1_tide_stone => :turned_in, :ch2_moths => :them, :ch4_lumen_split => :rush_vault })
  b = B.leaning
  fresh
  check("a friend can say which way you're leaning by Chapter 4, and says nothing if you aren't", a == [:land, nil] && b.nil? && B.leaning.nil?, [a, b].inspect)
  check("the throne weighs what any other answer can, and no more", B::WEIGHTS[:ch12_throne].values.map { |b| b.values.sum }.uniq == [2] && B::WEIGHTS.values.flat_map { |v| v.values.map { |b| b.values.sum } }.max == 2)
  # every history, on a stand-in ledger (a save file a time would take minutes)
  held = {}
  Prismfall::Choices.singleton_class.send(:alias_method, :__wyb_get, :get)
  Prismfall::Choices.singleton_class.send(:define_method, :get) { |k| held[k] }
  n = Hash.new(0)
  settled = true
  # The rule as it was before the fire was written (2026-12-27 to 31), word for word. A save that has never been asked :ch18_fire has to
  # come out of today's the same.
  ask11 = keys - [:ch18_fire]
  was = lambda do
    s = B.score(ask11)
    top = s.values.max
    next nil if top == 0
    level = B::ALL.select { |b| s[b] == top }
    next level[0] if level.length == 1
    before = ask11 - [:ch12_throne]
    then_ = B.score(before)
    level = level.select { |b| then_[b] == level.map { |x| then_[x] }.max }
    next level[0] if level.length == 1
    got = nil
    before.reverse_each do |key|
      said = (B::WEIGHTS[key][Prismfall::Choices.get(key)] || {}).select { |b, _n| level.include?(b) }
      got ||= said.max_by { |_b, w| w }[0] if said.length == 1
    end
    next got || level[0]
  end
  fire = { :same => 0, :owned => 0, :close => 0, :close_n => 0, :far => 0, :far_n => 0, :said => 0 }
  after = Hash.new(0)
  told = Hash.new(0)
  free = ask11 - [:ch10_mila_split]
  B::WEIGHTS[free[0]].keys.product(*free[1..].map { |k| B::WEIGHTS[k].keys }).each do |vs|
    held = free.zip(vs).to_h
    [:save_frostwick, :stop_solis].each do |f|
      held[:ch10_mila_split] = f
      l = B.lead
      settled = false if !l
      n[l] += 1
      fire[:same] += 1 if l == was.call && l == B.before_fire && !B.turned?
      lines = B.campfire_deeds(3)
      fire[:said] += 1 if lines.uniq.length == 3
      lines.each { |t| told[t] += 1 }
      sc = B.score
      gap = sc[l] - (B::ALL - [l]).map { |b| sc[b] }.max
      second = (B::ALL - [l]).max_by { |b| sc[b] }
      B::ALL.each do |b|
        held[:ch18_fire] = b
        now = B.lead
        after[now] += 1
        fire[:owned] += 1 if b == l && now == l && !B.turned?
        if b == second
          fire[gap < 2 ? :close_n : :far_n] += 1
          fire[gap < 2 ? :close : :far] += 1 if now == b && B.turned?
        end
        fire[:strange] = true if ![l, b].include?(now)
      end
      held.delete(:ch18_fire)
    end
  end
  # saves that stopped part of the way, and the ones from before 2026-12-27 that hold :reid_returns
  partway = true
  rng = Random.new(18)
  4000.times do
    upto = 1 + rng.rand(ask11.length)
    held = ask11.first(upto).to_h { |k| [k, B::WEIGHTS[k].keys.sample(:random => rng)] }
    held.delete(ask11[rng.rand(upto)]) if rng.rand(3) == 0
    partway = false if B.lead != was.call
  end
  Prismfall::Choices.singleton_class.send(:alias_method, :get, :__wyb_get)
  total = n.values.sum
  puts "      " + n.map { |k, v| "#{k} #{(100.0 * v / total).round}%" }.join(", ") + " of #{total} histories"
  check("each of the three is at least a quarter of all histories before the fire, and none is over 40%", settled && B::ALL.all? { |b| (0.25..0.40).cover?(n[b].to_f / total) }, n.inspect)

  puts "== the fire (Chapter 18)"
  check("a save that was never asked is who it always was, on every history", fire[:same] == total, [fire[:same], total].inspect)
  check("  and on saves that stopped part of the way, and the old ones", partway)
  check("owning it changes nothing, ever", fire[:owned] == total, fire.inspect)
  check("pushing back turns everybody who was close to it (#{(100.0 * fire[:close_n] / total).round(1)}%), and nobody who wasn't", fire[:close] == fire[:close_n] && fire[:far] == 0, fire.inspect)
  check("  and it never makes you something you didn't say", !fire[:strange])
  puts "      after it: " + after.map { |k, v| "#{k} #{(100.0 * v / (3 * total)).round(1)}%" }.join(", ")
  check("each of the three is still at least a quarter, and none is over 40%", B::ALL.all? { |b| (0.25..0.40).cover?(after[b].to_f / (3 * total)) }, after.inspect)
  check("there are three things to say about everybody", fire[:said] == total, fire[:said].inspect)
  deeds = B::DEED_LINES.keys
  want = keys - [:ch18_fire]
  check("every answer has its line, and there's no line for an answer nobody can give", deeds.sort_by(&:to_s) == want.flat_map { |k| B::WEIGHTS[k].keys.map { |v| [k, v] } }.sort_by(&:to_s))
  check("  and every one of them gets said (but the one on saves from before 2026-12-27)", (B::DEED_LINES.values - told.keys) == [B::DEED_LINES[[:ch10_mila_split, :reid_returns]]], (B::DEED_LINES.values - told.keys).inspect)
  spoken = B::DEED_LINES.values + B::IN_IT.values.flat_map(&:values)
  check("no line over 95, no long dashes, one box each", spoken.all? { |t| t.length <= 95 && !t.include?("\u2014") && !t.include?("\n") }, spoken.select { |t| t.length > 95 }.inspect)
  check("Mila doesn't call herself Mila, and Roman doesn't call himself Roman", B::IN_IT.all? { |who, h| B::DEED_LINES.merge(h).values.none? { |t| t.include?(who.to_s.capitalize) } })

  puts "== Chapter 20: the ending you earned"
  EE = Prismfall::EarnedEnding
  Prismfall::Eighteen.define_singleton_method(:battle) { true }
  Prismfall::StageTableau.define_singleton_method(:show) { |*_a| true }
  Prismfall::StageTableau.define_singleton_method(:hide) { |*_a| true }
  $cards = []
  $plates = []
  [Object, Interpreter].each do |c|
    c.send(:define_method, :pf_plates) { |what, *_a| $plates << what; true }
    c.send(:define_method, :pfm_event) { |*_a| nil }
  end
  Object.const_set(:PrismfallStaging, Struct.new(:black).new(false)) if !defined?(PrismfallStaging)      # the Cutscenes' curtain
  carer  = { :ch1_tide_stone => :turned_in, :ch2_moths => :them, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :third_road, :ch8_reids_bridge => :turn_in, :ch9_siege => :gates,
             :ch10_standoff => :mediate, :ch10_mila_split => :save_frostwick, :ch10_kyogre => :sea, :ch11_broadcast => :spare, :ch12_throne => :harlan }
  count  = { :ch1_tide_stone => :turned_in, :ch2_moths => :proof, :ch4_lumen_split => :rush_vault, :ch6_mirefen_strike => :convoy, :ch8_reids_bridge => :turn_in, :ch9_siege => :vault,
             :ch10_standoff => :hollis, :ch10_mila_split => :save_frostwick, :ch10_kyogre => :sleep, :ch11_broadcast => :all, :ch12_throne => :plate }
  wilds  = { :ch1_tide_stone => :deal, :ch2_moths => :tamsin, :ch4_lumen_split => :rush_vault, :ch6_mirefen_strike => :strike, :ch8_reids_bridge => :turn_in, :ch9_siege => :juno,
             :ch10_standoff => :astrid, :ch10_mila_split => :stop_solis, :ch10_kyogre => :stay, :ch11_broadcast => :mila, :ch12_throne => :zygarde }
  finale = lambda do |held|
    fresh(held.merge(:ch12_ruin_ponr => :canon, :ch20_seat => :refuse), 102 => 20, 169 => 0)
    pfm_set(:rb_ch20_tag_done); pfm_set(:rb_ch20_orin_done)
    $cards.clear; $plates.clear
    play(491, "RB Crucible finale (Altar Stage)")
  end
  [[carer, :seven_hearths, "RB_ENDING_SEVEN_HEARTHS"], [count, :quiet_vigil, "RB_ENDING_QUIET_VIGIL"], [wilds, :open_sky, "RB_ENDING_OPEN_SKY"]].each do |held, kind, card|
    r = finale.call(held)
    check("#{B.lead}: #{kind}, and nobody asks", $cards == [:"PF_#{card}"] && r.asked.empty? && pfm?(:"rb_ending_#{kind}") && pfm_get(:rb_epilogue) == kind && $game_variables[169] == 1,
          [$cards, r.asked, pfm_get(:rb_epilogue), $game_variables[169]].inspect)
    check("  the Ledger knows it", Prismfall::Reboot.ending_for_card($cards[0]) == :"END_#{card.sub('ENDING_', '')}", $cards.inspect)
  end
  finale.call(wilds.merge(:ch10_mila_split => :save_frostwick))
  few = $plates.dup.last(3)
  many = T.outer_autonomy
  finale.call(wilds.merge(:ch1_tide_stone => :turned_in, :ch10_standoff => :mediate))
  check("the Open Sky: the Plates part seven ways if you stood with the outer towns, and go straight up if you didn't",
        many >= 3 && few.include?(:seven) && T.outer_autonomy < 3 && $plates.include?(:up) && !$plates.include?(:seven), [many, few, T.outer_autonomy, $plates].inspect)
  fresh(count.merge(:ch10_mila_split => :stop_solis, :ch12_throne => :plate, :ch12_ruin_ponr => :canon))
  check("nobody turned out and you got past it: the empty ring", EE.empty_ring? && !T.ignition? && !EE.door_open?, T.turned_out.inspect)
  fresh(carer.merge(:ch12_ruin_ponr => :canon))
  shut = EE.door_open?
  pfm_set(:sq_bone_carters_banner_done)
  check("all three towns, an honest bridge and the White Banner: the Eighteenth Door", !shut && EE.door_open? && !EE.empty_ring?, [shut, EE.door_open?].inspect)
  fresh(carer.merge(:ch12_ruin_ponr => :ruin)); pfm_set(:sq_bone_carters_banner_done)
  check("on Ruin neither means anything", !EE.door_open? && !EE.empty_ring?)
  fresh
  check("a save that was never asked anything still ends", EE.kind == :open_sky)
  latched = lambda { |held| fresh(held.merge(:ch12_ruin_ponr => :canon)); EE.empty_ring? }
  check("  one town is enough to open the case", !latched.call(count) && latched.call(count.merge(:ch10_mila_split => :stop_solis)))
  # the Eighteenth Door itself: asked only when it's open; alone, it's the two of them one after the other, and nobody beside you
  dais = lambda do |held, banner, *picks|
    fresh(held.merge(:ch12_ruin_ponr => :canon), 102 => 20, 169 => 0)
    %i[rb_ch20_tag_done rb_ch20_orin_done].each { |f| pfm_set(f, false) }                 # map flags outlive fresh
    pfm_set(:sq_bone_carters_banner_done, banner)
    $played.clear
    play(491, "RB Crucible finale (Altar Stage)", *picks, REFUSE)
  end
  fights = lambda { $played.grep(/SOLIS|ILANA/).map { |s| s.scan(/:(DOCTOR_SOLIS|FIXER_ILANA), "[^"]+", (\d+)/).map { |w, v| [w[/SOLIS|ILANA/], v.to_i] } } }
  r = dais.call(carer, false)
  check("the door shut: nobody asks, and it's the tag battle", r.asked.length == 1 && C[:ch20_door] == :together && fights.call == [[["SOLIS", 2], ["ILANA", 4]]], [r.asked, fights.call].inspect)
  r = dais.call(carer, true, "Stay on my flank. We break both of them here.")
  check("the door open, and you keep them with you: the same tag battle", r.asked.length == 2 && C[:ch20_door] == :together && fights.call == [[["SOLIS", 2], ["ILANA", 4]]], [r.asked, fights.call].inspect)
  r = dais.call(carer, true, "Three towns are waiting out there. Lead them out. I'll hold here.")
  check("the door open, and you send them up: Dr. Solis, then Ilana, four each, nobody beside you", C[:ch20_door] == :alone && fights.call == [[["SOLIS", 3]], [["ILANA", 5]]] && $played.grep(/partner_battle/).empty? &&
        pfm?(:rb_ch20_tag_done) && !words(r).include?("We hold this dais together"), [r.asked, fights.call].inspect)
  check("  asked again after a loss: the answer can change", (pf_choose(:ch20_door, :together); C[:ch20_door] == :together))
  check("  and their eight are the four and four the scene promises", [[:DOCTOR_SOLIS, "Dr. Solis", 3], [:FIXER_ILANA, "Ilana", 5]].all? { |tt, nm, v| [0, 100, 200].all? { |d| GameData::Trainer.exists?(tt, nm, v + d) && GameData::Trainer.get(tt, nm, v + d).pokemon.length == 4 } } &&
        GameData::Trainer.get(:FIXER_ILANA, "Ilana", 5).pokemon.map { |k| k[:species] }.sort == %i[GARCHOMP GARDEVOIR MILOTIC TOGEKISS])
  # the porch at Ferrow's Landing: he opens the case, unless nobody ever came for you
  porch = lambda do |held|
    fresh(held.merge(:ch12_ruin_ponr => :canon), 102 => 20, 169 => 1)
    pfm_set(:rb_epilogue, EE.kind)
    play(100, "RB Epilogue")
  end
  a = words(porch.call(carer)); b = words(porch.call(count.merge(:ch10_mila_split => :stop_solis)))
  c = words(porch.call(count)); d = words(porch.call(wilds))
  check("the pier says what the ending was, in four conversations with nothing in common", a.include?("dug us out by noon") && b.include?("No flags, no parade") && c.include?("You took Harlan's ledger") && d.include?("three Lapras") &&
        [a, b, c, d].combination(2).all? { |x, y| (x.scan(/: ([^:]{30,})/).flatten & y.scan(/: ([^:]{30,})/).flatten).empty? }, [a[0, 80], b[0, 80], c[0, 80], d[0, 80]].inspect)
  check("  and nobody is owed a rematch any more", [a, b, c, d].none? { |x| x =~ /owe you a rematch|Get in line/ })
  # before the Eighteen, somebody counts the Plates: whoever is beside you, or Harlan if you sent them up to the doors. Once
  counts = lambda do |held, door, again = false|
    fresh(held.merge(:ch12_ruin_ponr => :canon, :ch20_seat => :refuse, :ch20_door => door), 102 => 20, 169 => 0)
    pfm_set(:rb_ch20_tag_done); pfm_set(:rb_ch20_orin_done); pfm_set(:rb_ch20_seventeen, again)
    words(play(491, "RB Crucible finale (Altar Stage)"))[/(\w+): Seventeen Plates\. The eighteenth type never needed one: Normal is Arceus's own\./, 1]
  end
  beside = { "Reid" => carer.merge(:ch8_reids_bridge => :cover), "Roman" => carer.merge(:ch15_roman_deal => :clean), "Tessa" => carer, "Mila" => carer.merge(:ch6_mirefen_strike => :convoy) }
  got = beside.to_h { |who, held| [who, counts.call(held, :together)] }
  check("the seventeen are counted by whoever is beside you", got.all? { |k, v| k == v }, got.inspect)
  check("  by Harlan when you've sent them up, and only the first time", counts.call(carer, :alone) == "Harlan" && counts.call(carer, :together, true).nil?)
  pfm_set(:rb_ch20_seventeen, nil)
  does = lambda { |held| words(finale.call(held.merge(:ch20_door => :together))) }
  acts = { "stepping back from it" => wilds, "One empty Ball, on the eighteenth pylon" => carer, "wind the gauges down slowly" => count }
  check("in each ending you do something about it, and Orin sees it", acts.all? { |say, held| (t = does.call(held)).include?(say) && (acts.keys - [say]).none? { |o| t.include?(o) } })
  bare = count.merge(:ch10_mila_split => :stop_solis)
  check("  with nobody behind you, Harlan says so", does.call(bare).include?("No town marched up these stairs with you") && !does.call(count).include?("No town marched"))

  puts "== who you see early, and don't know yet (story_zzz_sightings.py)"
  seen = { 1 => [149, "RB Sea cave pool 1", "Woman at the Pool", :rb_anom_1, { 102 => 1, 150 => 7 }], 2 => [160, "RB Ebbmouth water 1", "Veiled Woman", :rb_anom_2, { 102 => 3 }],
           3 => [180, "RB Lumen fountain 1", "Woman in Earmuffs", :rb_anom_3, { 102 => 4, 153 => 0 }], 4 => [220, "RB East boardwalk 1", "Ilana", :rb_ilana_ch6_seen, { 102 => 7, 155 => 4 }] }
  seen.each do |n, (map, strip, who, flag, vars)|
    fresh({}, vars)
    pfm_set(flag, nil)
    t = words(play(map, strip)); again = words(play(map, strip))
    check("#{n}: #{who} on #{map}, once", t.include?("#{who}: ") && pfm?(flag) && again.empty?, [t[0, 120], pfm?(flag), again[0, 60]].inspect)
    check("  and nobody has told you a name", n == 4 || t !~ /Ilana|Ysolde|Ilsa|Orin|Crucible/) if n < 4
  end
  pfm_set(:rb_anom_2, true)
  fresh({}, 102 => 14); one = words(play(384, "RB Ysolde (Hospice)", "Seal the paper here. Panic kills faster.")); pfm_set(:rb_anom_2, nil)
  fresh({}, 102 => 14); two = words(play(384, "RB Ysolde (Hospice)", "Seal the paper here. Panic kills faster."))
  check("Ysolde has the kettle on if she met you, and doesn't mention it if she didn't", one.include?("The kettle is on") && !two.include?("The kettle is on"), one[0, 200])
  %i[hold_square rush_vault].each do |v|
    fresh({ :ch4_lumen_split => v }, 102 => 4, 153 => 3); pfm_set(:rb_ch4_vault, nil)
    check("Ilana waits for the technicians (#{v})", words(play(952, "RB Plate Vault")).include?("Hands off the main shunt"))
  end

  %i[land people sums].zip([wilds, carer, count]).each do |b, held|
    pier = lambda do |door|
      fresh(held.merge(:ch12_ruin_ponr => :canon, :ch20_door => door), 102 => 20, 169 => 1)
      pfm_set(:rb_epilogue, EE.kind)
      words(play(100, "RB Epilogue"))
    end
    check("the pier, #{b}: Tessa has something to say about you going up there alone, and nothing if you didn't",
          pier.call(:alone).include?("Don't turn into a statue on me") && !pier.call(:together).include?("Don't turn into a statue on me"))
  end

  puts "== PF-77: the scenes of 2026-12-28 (REVIEW 91)"
  tell = lambda { |held, vars, map, name, *picks| fresh(held, vars); play(map, name, *picks) }
  # who you're becoming, after Chapters 4 and 8: four sets of words, each only for its own
  %i[rb_ch4_vault rb_ch4_square rb_ch4_night_over rb_ch4_reid_bench].each { |f| pfm_set(f, true) }
  early = { "Doesn't matter who slips out" => { :ch1_tide_stone => :turned_in, :ch2_moths => :them, :ch4_lumen_split => :hold_square }, "Proof first, clean cut" => { :ch1_tide_stone => :turned_in, :ch2_moths => :proof, :ch4_lumen_split => :rush_vault },
            "told the locals to hold their own turf" => { :ch1_tide_stone => :deal, :ch2_moths => :tamsin, :ch4_lumen_split => :rush_vault }, "Half reckless sprint, half cold ledger" => {} }
  got = early.to_h do |say, held|
    fresh(held, 102 => 4, 153 => 3)
    %i[rb_ch4_vault rb_ch4_square rb_ch4_night_over rb_ch4_reid_bench].each { |f| pfm_set(f, true) }
    t = words(play(180, "RB Morning after"))
    [say, [B.leaning, early.keys.select { |k| t.include?(k) }, t.scan(/Mila: (Glad you held|Glad you're in one piece|Roman would clap|Gutsy, kicking|Honestly, )/).length]]
  end
  check("the morning after Chapter 4: Tessa says one thing and Mila doesn't quite agree", got.all? { |say, (_l, said, mila)| said == [say] && mila == 1 }, got.inspect)
  late = { "you still go to whoever's right in front of you" => carer, "You keep cutting the deal that wins" => count, "daring every town to stand on its own spine" => wilds, "can't agree if you're a hero or a mercenary" => {} }
  got = late.to_h { |say, held| t = words(tell.call(held.reject { |k, _v| k.to_s[/\d+/].to_i > 8 }, { 102 => 9, 158 => 0 }, 680, "RB Mandate Call")); [say, late.keys.select { |k| t.include?(k) }] }
  check("after Chapter 8, in the Rootdeep: they're in the game this time", got.all? { |say, said| said == [say] }, got.inspect)
  # Lake Sallow and Prism Falls: once, in their own chapter, and not before or after
  { 641 => ["RB Lake Sallow shore 1", :rb_ilana_ch7_sallow, "drags home every limping stray", { 102 => 7 }, [{ 102 => 6 }, { 102 => 8 }]],
    681 => ["RB Prism Falls stairs 3", :rb_anom_prism, "run UPWARD for two seconds", { 102 => 9, 158 => 1 }, [{ 102 => 9, 158 => 0 }, { 102 => 9, 158 => 2 }]] }.each do |map, (strip, flag, say, now, never)|
    off = never.map { |v| pfm_set(flag, nil); words(tell.call({}, v, map, strip)) }
    pfm_set(flag, nil)
    t = words(tell.call({}, now, map, strip)); again = words(play(map, strip))
    check("#{map}: once, and only then", t.include?(say) && pfm?(flag) && again.empty? && off.all?(&:empty?), [t[0, 120], again[0, 80], off].inspect)
  end
  # five small ones that nobody has to laugh at
  pfm_set(:rb_ch12_boot, nil)
  one = words(tell.call({}, { 102 => 12, 161 => 0 }, 340, "RB Gym door step 2")); two = words(play(340, "RB Gym door step 1")); past = (pfm_set(:rb_ch12_boot, nil); words(tell.call({}, { 102 => 12, 161 => 1 }, 340, "RB Gym door step 2")))
  check("Ilsa and the boot: once, before the gym", one.include?("Your left boot squeaks") && two.empty? && past.empty?, [one[0, 90], two, past].inspect)
  one = words(tell.call({}, { 102 => 15, 164 => 1, 119 => 9 }, 405, "RB Magnus (Vault)")); two = words(play(405, "RB Magnus (Vault)"))        # you're Roman
  check("Magnus and the rail, and the calipers after it", one.include?("Four millimeters!") && one.include?("Send the invoice to Orin") && two.include?("Touch my calipers") && !two.include?("millimeters"), [one[0, 80], two[0, 80]].inspect)
  OWN = "That's who I've been. I'm not changing now."
  BACK_TO = { :people => "No. Tomorrow I put the people in front of me first.", :sums => "No. Tomorrow somebody has to make the hard call.", :land => "No. Tomorrow nobody gets to own Velmora's answer." }.freeze
  night = lambda do |held, banner, *picks|
    fresh(held.merge(:ch12_ruin_ponr => :canon), 102 => 18, 167 => 3)
    %i[rb_ch18_kael_done rb_ch18_fire_defied].each { |f| pfm_set(f, nil) }; pfm_set(:sq_bone_carters_banner_done, banner)
    picks.unshift("Hold the evacuation line with Tessa and Sigrun") if !Prismfall::Tallies.astrid_respect?(banner)
    play(920, "RB Glass Dunes front 1", *picks, "Stay on the Rimed Sands for now")
  end
  camp = lambda { |held, banner| words(night.call(held, banner, OWN)) }
  peace = camp.call(carer, true); war = camp.call(count, nil)
  check("Brann's oven is in camp if the war stopped, and he isn't if it didn't", peace.include?("glaring at me like I owe it coal") && peace.include?("the oven from the canteen") && !war.include?("Brann lent us") && [peace, war].all? { |t| t.include?("Official verdict") }, [peace[-200..], war[-200..]].inspect)

  puts "== PF-79: by the fire (REVIEW 93 and 94), on 400 histories"
  bad = Hash.new { |h, k| h[k] = [] }
  met = Hash.new(0)
  dice = Random.new(1818)
  asked = B::WEIGHTS.keys - [:ch18_fire]
  names = lambda { |t| t.scan(/(?:\\pf\[\w+,\w+\])?(Roman|Reid|Tessa|Mila|Sigrun): /).flatten }
  400.times do |i|
    held = asked.to_h { |k| [k, (Prismfall::Narrative::CHOICES[k][:values] - [:reid_returns]).sample(:random => dice)] }
    held[:ch15_roman_deal] = (held[:ch8_reids_bridge] == :turn_in && i % 5 < 3) ? :clean : :backs_orin      # he only turns Orin down if you gave Reid up and then beat him
    fresh(held)
    me, sc = B.lead, B.score
    said = (i % 3 == 0) ? me : (B::ALL - [me])[i % 3 - 1]
    r = night.call(held, i.even?, said == me ? OWN : BACK_TO[said])
    t = words(r)
    fire = t[/Official verdict.*?(?=Morning, )/m].to_s
    roman, reid, tessa = held[:ch15_roman_deal] == :clean, held[:ch8_reids_bridge] != :turn_in, !T.tessa_splits?
    talk = names.call(fire)
    after = names.call(fire.split(/on the scales|Set extra bowls/)[0].to_s)
    met[[roman ? :roman : (reid ? :mila : :alone), me, said == me ? :own : (B.turned? ? :turned : :not_turned)]] += 1
    bad[:recorded] << held if C[:ch18_fire] != said || pfm?(:rb_ch18_fire_defied) != (said != me)
    bad[:who_you_are] << held if B.lead != (((sc[me] - sc[said]) < 2) ? said : me)
    bad[:nobody_absent_speaks] << [held, talk] if talk.include?("Roman") != roman || talk.include?("Reid") != reid || talk.include?("Tessa") != tessa || fire.include?("Roman awake") != roman
    bad[:three_deeds] << fire if B.campfire_deeds(3, roman ? :ROMAN : :MILA).length != 3 || B.campfire_deeds(3, roman ? :ROMAN : :MILA).any? { |x| !fire.include?("#{roman ? "Roman" : "Mila"}: #{x}") }
    plates = [held[:ch9_siege] == :gates, held[:ch10_mila_split] == :save_frostwick, held[:ch12_throne] == :harlan].count(true)
    said_n = { 0 => "some night it'll cost us", 1 => "and once it cost us", 2 => "and twice it cost us", 3 => "three times it cost us" }.select { |_n, x| fire.include?(x) }.keys
    bad[:plates] << [plates, said_n] if said_n != ((reid && me == :people) ? [plates] : [])
    bad[:roof] << held if fire.include?("whose roof dropped") && held[:ch10_mila_split] != :stop_solis
    bad[:believed] << [B.turned?, fire] if said != me && (fire =~ /closer than it sounds|You do mean it/ ? true : false) != B.turned?
    reader, stays = roman ? %w[Roman Mila] : ["Mila", reid ? "Reid" : nil]
    gone = fire =~ /taking my bedroll off this ridge|walking the sled line till dawn/ ? true : false
    bad[:walks_out] << fire if gone != (said != me) || (gone && fire[/(taking my bedroll|walking the sled line).*?(?=Set extra bowls|Still set extra bowls)/m].to_s.include?("#{reader}: "))
    bad[:both_answer] << fire if said != me && stays && !fire[/(taking my bedroll|walking the sled line).*/m].to_s.include?("#{stays}: ")
    did = { :land => "ribbon", :sums => "watch clipboard", :people => "vanguard seat" }.select { |_b, x| fire.include?(x) }.keys
    bad[:act] << [said, did] if did != (said == me ? [] : [said])
    bad[:bowls] << fire if fire.include?("Reid: Still set extra bowls") != (said != me && reid) || fire.include?("Mila: Set extra bowls") == (said != me && !roman)
    seat = t[/Morning, .*/m].to_s.include?("Your seat went out with the sleds")
    bad[:seat] << t if seat != (said != me && said == :people)
    bad[:morning] << t if !t.include?("Morning, ") || t[/Morning, .*/m].include?("Still standing by") != (said != me) || (t[/Morning, .*/m] =~ /Tessa: /).nil? == tessa
    bad[:chapter] << held if $game_variables[102] != 19 || $game_variables[167] != 4
  end
  { :recorded => "what you said is written down, and whether you pushed back", :who_you_are => "it makes you somebody else only if you were within a point of it", :nobody_absent_speaks => "nobody speaks who isn't there: not Roman from Orin's chair, and nobody mentions his brackets",
    :three_deeds => "three deeds, in the words of whoever is telling it", :plates => "Reid can count the Plates that went for somebody", :roof => "the roof only comes up if it came down",
    :believed => "the friend believes you when it's true, and not when it isn't", :walks_out => "push back and whoever told you walks out, and says nothing more that night",
    :both_answer => "  and the one who stays answers them", :act => "you do one thing about it, and it's the one for what you said", :bowls => "Reid sets the bowls out if Mila has gone",
    :seat => "Sigrun flies you last if you gave the seat away, and only then", :morning => "the morning remembers it, with Tessa or with Mila",
    :chapter => "and then it's Chapter 19" }.each { |k, say| check("  #{say}", bad[k].empty?, bad[k].first.inspect.to_s[0, 2600]) }
  # the switch (Core 085, FIRE_TURNS): off, and nothing said at the fire is weighed, on any history; the scene is the same
  B.send(:remove_const, :FIRE_TURNS); B.const_set(:FIRE_TURNS, false)
  off = { :lead => 0, :n => 0, :turned => 0 }
  Prismfall::Choices.singleton_class.send(:alias_method, :__fire_get, :get)
  Prismfall::Choices.singleton_class.send(:define_method, :get) { |k| held[k] }
  600.times do
    held = asked.to_h { |k| [k, (Prismfall::Narrative::CHOICES[k][:values] - [:reid_returns]).sample(:random => dice)] }
    was_me = B.lead
    B::ALL.each { |b| held[:ch18_fire] = b; off[:n] += 1; off[:lead] += 1 if B.lead == was_me && B.score == B.score(asked); off[:turned] += 1 if B.turned? }
  end
  Prismfall::Choices.singleton_class.send(:alias_method, :get, :__fire_get)
  held = {}
  check("  the switch: off, and nothing you say there is weighed", off[:lead] == off[:n] && off[:turned] == 0, off.inspect)
  romans = carer.merge(:ch15_roman_deal => :clean)
  fresh(romans); r = night.call(romans, true, BACK_TO[:sums]); t = words(r)
  check("    and the scene is the same: you're asked, somebody walks out, you do something about it, and you are who you were",
        C[:ch18_fire] == :sums && pfm?(:rb_ch18_fire_defied) && t.include?("taking my bedroll off this ridge") && t.include?("watch clipboard") && t.include?("Eighteen badges don't flip") && B.lead == :people && !B.turned?, t[-600..].to_s)
  B.send(:remove_const, :FIRE_TURNS); B.const_set(:FIRE_TURNS, true)
  ways = [:roman, :mila, :alone].product(B::ALL, [:own, :turned, :not_turned])
  check("  and every way through it came up: Roman's fire, Reid's, and the one with neither", ways.all? { |w| met[w] > 0 }, ways.reject { |w| met[w] > 0 }.inspect)
  fresh(carer.merge(:ch12_ruin_ponr => :canon), 102 => 19, 167 => 4)
  on = MAPS[920].values.map { |e| iv(e, :@name) }.grep(/\ARB /).reject { |n| n =~ /Flight|Glass \(|Kingambit/ }
  check("a save that was in Chapter 19 before this was written is never asked", on.all? { |n| Play.new(920, find(920, n), []).run.said.empty? } && C[:ch18_fire].nil?)
  brief = lambda { |*v| fresh({ :ch12_ruin_ponr => :canon }, 102 => 18, 167 => 1); pfm_set(:rb_ch18_wyrmscar_brief, *v); words(play(865, "RB Causeway 3")) }
  one = brief.call(nil); two = words(play(865, "RB Causeway 1"))
  check("the causeway: a runner has news of the front, once", one.include?("Medical sleds are pinned") && one.include?("cannot shout down") && two.empty?, [one[0, 80], two[0, 80]].inspect)
  hro = peace.scan(/Dominar Hrothgar: ([^\\]+)/).flatten
  check("Hrothgar says it himself when the war stops, and isn't heard when it doesn't", hro.length == 3 && hro[1].include?("I lower this banner") && !war.include?("Hrothgar:"), hro.inspect)
  pfm_set(:rb_ch18_fire_defied, nil)
  pfm_set(:sq_bone_carters_banner_done, nil)
  bench = lambda { |held| pfm_set(:rb_ch19_eve, nil); fresh(held.merge(:ch12_ruin_ponr => :canon), 102 => 19, 168 => 1); [words(play(495, "RB Harlan (Processional Plaza)")), words(play(495, "RB Harlan (Processional Plaza)"))] }
  a, b = bench.call(carer), bench.call(count.merge(:ch10_mila_split => :stop_solis))
  check("Harlan and the cowbells, the second time you ask; not if you left Frostwick to the storm", a[0].include?("Opening Day tomorrow") && !a[0].include?("cowbells") && a[1].include?("Fourteen cowbells") && b.none? { |t| t.include?("cowbells") } && b[1].include?("Opening Day tomorrow"), [a, b].map { |x| x.map { |t| t[0, 60] } }.inspect)
  # before each of the Eighteen's teams: who says it, and when nobody does (Cutscenes 028; PF-77 and PF-78)
  V = Prismfall::EighteenVoices
  $boxes = []
  Object.send(:define_method, :pbMessage) { |t = "", *_a| $boxes << t; 0 }
  Prismfall::RebootStagingHooks.singleton_class.send(:define_method, :pf_plates) { |*_a| nil }
  voices = lambda do |held, door, ruin = :canon|
    fresh(held.merge(:ch12_ruin_ponr => ruin, :ch20_door => door), 102 => 20, 169 => 0)
    V::FLAGS.each { |f| pfm_set(f, nil) }; $boxes.clear
    3.times { |i| 2.times { EventHandlers.trigger(:prismfall_eighteen_team, i) } }       # each of them twice: you lost to it, and stood up
    $boxes.dup
  end
  who = lambda { |b| b.map { |t| t[/\A\\pf\[(\w+),/, 1] } }
  dawn = lambda { |held, door| voices.call(held, door).last }
  check("the Tide is Harlan's and the Eclipse is Orin's, once each, whoever you are", [wilds, count, carer].all? { |h| (b = voices.call(h, :together)).length == 3 && who.call(b).first(2) == %w[HARLAN ORIN] && b[0].include?("Show it the land!") && b[1].include?("what we do in the dark") })
  check("the Dawn: Harlan if you kept it wild, Orin if you kept the count", who.call([dawn.call(wilds, :together), dawn.call(count, :together)]) == %w[HARLAN ORIN] && dawn.call(wilds, :together).include?("smells like open rain") && dawn.call(count, :together).include?("full weight of Dawn"))
  got = beside.select { |_w, held| (fresh(held.merge(:ch12_ruin_ponr => :canon)); B.lead == :people) }.to_h { |w, held| [w.upcase, who.call([dawn.call(held, :together)])] }
  check("  whoever is beside you, if you went to the nearest hand", got.length >= 3 && got.all? { |w, said| said == [w] }, got.inspect)
  check("  Harlan, if you sent them up", who.call([dawn.call(carer, :alone)]) == ["HARLAN"])
  kind = carer.merge(:ch6_mirefen_strike => :convoy, :ch9_siege => :vault, :ch10_mila_split => :stop_solis)                    # kind everywhere but the three places it counted
  check("  and nothing about the towns if none of them came", (fresh(kind.merge(:ch12_ruin_ponr => :canon)); B.lead == :people && EE.empty_ring?) && dawn.call(kind, :together).include?("the blank facet at the end") && !dawn.call(kind, :together).include?("every town"), [B.score, T.turned_out].inspect)
  check("  on Ruin nobody says a word", voices.call(carer, :together, :ruin).empty?)

  puts "== PF-78: Orin's forty years in four steps, each of them new (REVIEW 94)"
  pfm_set(:rb_ch6_manifest_seen, nil)
  one = words(tell.call({}, { 102 => 6, 155 => 1 }, 220, "RB Mirefen standoff 1"))
  check("1, Mirefen: something's wrong with a date, and nobody is named", one.include?("Just 'O.'.") && one.include?("forty years ago") && one !~ /O\.V\.|Orin Vey|Orin didn't/ && one.index("forty years ago") < one.index("three Bone-Char Filter Towers") && $game_variables[155] == 2 && pfm?(:rb_ch6_manifest_seen), one[-300..])
  throne = lambda { |seen| pfm_set(:rb_ch6_manifest_seen, seen); words(tell.call({ :ch2_moths => :them }, { 102 => 12, 161 => 1 }, 349, "RB Throne climax 2", "Harlan.")) }
  saw, missed = throne.call(true), throne.call(nil)
  check("2, the throne: Harlan puts it to him by the slip you saw", saw.include?("Mirefen's salvage slip matched my ledger") && !saw.include?("sealed harbour ledger"), saw[0, 400])
  check("  or by his own ledger if you never saw it, and nobody mentions a slip", missed.include?("sealed harbour ledger from forty years ago") && !missed.include?("Mirefen"), missed[0, 400])
  check("  he neither owns it nor denies it, and then it's the Plate", [saw, missed].all? { |t| t.include?("Harbour gossip") && t.include?("fed its cells into the seam") && t.index("Harbour gossip") < t.index("I came for the Mind Plate") && !t.include?("I chose living wards") })
  tree = lambda { |held| pfm_set(:rb_ch17_proof_seen, nil); words(tell.call({ :ch8_reids_bridge => :turn_in, :ch12_ruin_ponr => :canon }.merge(held), { 102 => 17, 166 => 0 }, 440, "RB Celestine (Great Tree)")) }
  GATE = %i[warn_gravenmoor broadcast_mila seal_quiet].freeze
  new_, old = GATE.map { |v| tree.call(:ch14_gate_order => v) }, tree.call({})
  check("3, Gloaming: the proof, with his seal on it", (new_ + [old]).all? { |t| t.include?("Orin Vey's own seal") && t.include?("forty years ago") })
  check("  and the Gates' order: you found it, whatever you did with it; an old save hears it here first", new_.all? { |t| t.include?("the standing order you found in Gravenmoor is real") } && old.include?("Crownhaven wrote a standing order to blast the Gates") && !old.include?("you found in Gravenmoor"), old[0, 200])
  fresh(carer.merge(:ch12_ruin_ponr => :canon), 102 => 20, 169 => 0); pfm_set(:rb_ch20_tag_done); pfm_set(:rb_ch20_orin_done, nil)
  one = words(play(491, "RB Crucible finale (Altar Stage)", REFUSE))
  check("4, the Altar: he owns it in his own words, and doesn't go through the paperwork again", one.include?("Forty winters ago") && one.include?("because of my hand") && !one.include?("Tide Stone") && one.index("Forty winters ago") < one.index("Take the seat beside me"), one[0, 300])

  puts "== PF-78: the Gates' standing order is yours to do something about (REVIEW 94)"
  %i[rb_ch14_arrival_done rb_ch14_mara_done rb_ch14_bellsteps_done rb_ch14_depths_debrief rb_tessa_split].each { |f| pfm_set(f, nil) }
  ask = { :warn_gravenmoor => "Warn Mrs. Mara and the square tonight.", :broadcast_mila => "Wire it to Mila by Gale Post. Make them deny it.", :seal_quiet => "Seal the paper here. Panic kills faster." }
  says = { :warn_gravenmoor => "I'm telling Mrs. Mara right now", :broadcast_mila => "I'll wire Mila's relay", :seal_quiet => "I'll lock the sheet in my desk" }
  after = {}
  ask.each do |v, box|
    [nil, true].each do |split|
      fresh({ :ch12_ruin_ponr => :canon }, 102 => 14, 163 => 0); pfm_set(:rb_tessa_split, split)
      r = play(384, "RB Ysolde (Hospice)", box); t = words(r)
      check("#{v}#{split ? ', with Tessa on her own road' : ''}: it's written down, and only that one is done", C[:ch14_gate_order] == v && says.select { |_k, x| t.include?(x) }.keys == [v] && r.asked.length == 1 && $game_variables[163] == 1, [C[:ch14_gate_order], says.select { |_k, x| t.include?(x) }.keys].inspect)
      check("  and Back doesn't answer it for you", r.asked[0][1] == 0, r.asked.inspect) if v == :warn_gravenmoor && !split
    end
    pfm_set(:rb_tessa_split, nil); pfm_set(:rb_ch14_mara_done, true); pfm_set(:rb_ch14_depths_debrief, nil)
    $game_variables[163] = 1
    mara, sexton = words(play(380, "RB Aunt Mara (Forecourt)")), words(play(380, "RB Gate Sexton (Arrival)"))
    $game_variables[163] = 3; $game_variables[102] = 15
    after[v] = [mara, sexton, words(play(806, "RB Depths stair foot 3"))]
  end
  check("warn them, and the town is packing: Mrs. Mara, the sexton, and the crypt", after[:warn_gravenmoor][0].include?("My crates are packed") && after[:warn_gravenmoor][1].include?("dry lantern oil") && after[:warn_gravenmoor][2].include?("packed warm cots into the crypt"), after[:warn_gravenmoor].inspect)
  check("  and if you didn't, nobody there knows", %i[broadcast_mila seal_quiet].all? { |v| !after[v][0].include?("order") && after[v][1].include?("Keep your voice down near the cots") })
  check("below, each of the three is answered for, in its own words", after[:broadcast_mila][2].include?("onto Mila's wire") && after[:seal_quiet][2].include?("The square stayed calm") && after.values.map { |x| x[2] }.uniq.length == 3)
  fresh({ :ch12_ruin_ponr => :canon }, 102 => 15, 163 => 3); pfm_set(:rb_ch14_depths_debrief, nil)
  old = words(play(806, "RB Depths stair foot 3"))
  check("a save that was never asked isn't told that it was", old.include?("freezing") && old !~ /Gate order|stayed calm|crypt/, old)
  pfm_set(:rb_ch14_mara_done, nil)

  puts "== PF-78: the lonely pier, and supper"
  left = count.merge(:ch10_mila_split => :stop_solis)                                           # the sums every time, and no town that owes you anything
  fresh(left.merge(:ch12_ruin_ponr => :canon)); say = [EE.kind, EE.empty_ring?]
  one = words(porch.call(left))
  check("nobody came, and you wound it down: they know that", say == [:quiet_vigil, true] && one.include?("wound the Crucible down by hand") && one.include?("Send the quarterly sheets") && !one.include?("You broke the Crucible"), [say, one[0, 200]].inspect)
  other = porch.call(kind)
  check("  and in the other two endings it's the old one", EE.kind == :seven_hearths && words(other).include?("You broke the Crucible on raw math") && !words(other).include?("quarterly sheets"), [EE.kind, words(other)[0, 120]].inspect)
  check("Mila sets out bowls for yours, war or no war", [peace, war].all? { |t| t.include?("Set extra bowls by your pack") })

  puts "== PF-78: Chapter 14 (REVIEW 92, and trimmed in 94)"
  ch14 = lambda { |held, step, map, name| fresh(held.merge(:ch12_ruin_ponr => :canon), 102 => (step > 2 ? 15 : 14), 163 => step); play(map, name) }
  %i[rb_ch14_arrival_done rb_ch14_mara_done rb_ch14_bellsteps_done rb_ch14_depths_debrief rb_tessa_split].each { |f| pfm_set(f, nil) }
  { "RB Gravenmoor gate 2" => [0, 380, "swallowed your trail", 7], "RB Hospice forecourt 5" => [0, 380, "Says the mainland needs fixing so our roofs hold", 8], "RB Cathedral steps 1" => [2, 380, "Giratina folded Antumbra behind that flame", 7], "RB Depths stair foot 3" => [3, 806, "The glass rim stopped ringing a minute ago", 4] }.each do |strip, (step, map, say, least)|
    one = ch14.call({}, step, map, strip); two = ch14.call({}, step, map, strip)
    check("#{strip}: once", words(one).include?(say) && one.said.length >= least && two.said.empty?, [one.said.length, two.said.length, words(one)[0, 100]].inspect)
  end
  pfm_set(:rb_ch14_bellsteps_done, nil)
  one = words(ch14.call({}, 2, 380, "RB Lantern-Priest (Steps)")); two = words(ch14.call({}, 2, 380, "RB Lantern-Priest (Steps)"))
  check("the priest tells you if you walk up to him instead, and then only the last of it", one.include?("Giratina folded Antumbra") && two.include?("footsteps, not titles") && !two.include?("folded Antumbra"), [one[0, 80], two[0, 80]].inspect)
  sides = [nil, true].map { |split| pfm_set(:rb_tessa_split, split); pfm_set(:rb_ch14_bellsteps_done, nil); [(fresh({ :ch12_ruin_ponr => :canon }, 102 => 14, 163 => 0); words(play(384, "RB Ysolde (Hospice)", ask[:seal_quiet]))), words(ch14.call({}, 2, 380, "RB Cathedral steps 1"))] }
  check("Tessa, still with you", sides[0][0].include?("Glad you made it through the fog") && sides[0][0].include?("buy you a fresh tin") && !sides[0][0].include?("Stay out of my way") && sides[0][1].include?("coat unsinged"), sides[0][0][0, 200])
  check("Tessa, on her own road", sides[1][0].include?("hunt the same ghosts") && sides[1][0].include?("Stay out of my way") && !sides[1][0].include?("fresh tin") && sides[1][1].include?("We're not a squad"), sides[1][0][0, 200])
  check("both ways the Shuppet gets the biscuits, there's a shard in the dish, and Corvin reads you the order", sides.all? { |a, _b| a.include?("My ginger biscuits!") && a.include?("fed cells into the seam") && a.include?("standing order") && a.include?("blast the Gates shut") })
  pfm_set(:rb_ilana_ch7_sallow, true); fresh({}, 102 => 14, 163 => 0); stray = Play.new(380, find(380, "RB Maschiff (Forecourt)"), []).page
  cond = iv(stray, :@list).map { |c| iv(c, :@parameters)[0].to_s }.grep(/Condition/).first.to_s
  check("the stray from Lake Sallow is on Mrs. Mara's side of town, if you met it", iv(iv(stray, :@graphic), :@character_name) == "Followers/MASCHIFF" && cond.include?("map_flag(:rb_ilana_ch7_sallow)") && cond.include?("!= :ruin"), cond)
  pfm_set(:rb_tessa_split, nil); %i[rb_ch14_arrival_done rb_ch14_mara_done rb_ch14_bellsteps_done rb_ch14_depths_debrief].each { |f| pfm_set(f, nil) }
  quiet = [["RB Gravenmoor gate 1", 0, 380], ["RB Hospice forecourt 1", 0, 380], ["RB Cathedral steps 1", 2, 380], ["RB Depths stair foot 1", 3, 806]].map { |n, st, m| fresh({ :ch12_ruin_ponr => :ruin }, 102 => (st > 2 ? 15 : 14), 163 => st); words(play(m, n)) }
  check("on Ruin none of them come to meet you", quiet.all?(&:empty?), quiet.map { |t| t[0, 60] }.inspect)
  fresh({ :ch12_ruin_ponr => :ruin }, 102 => 14, 163 => 0); one = words(play(380, "RB Hospice door (barred)"))
  check("and through the barred door you hear about the seam and the Gates all the same", one.include?("fed cells into the seam") && one.include?("standing order is to blast the Gates shut") && $game_variables[163] == 1, one[0, 200])

  puts "== PF-79: a second friend in Chapters 3, 7, 12, 13 and 15 (REVIEW 93)"
  who_said = lambda { |r| r.said.map { |t| t[/\A(?:\\pf\[[^\]]*\])?([A-Z][\w. -]+): /, 1] }.compact.uniq }
  { "RB Ebbmouth pier end 2" => [160, { 102 => 3, 152 => 3 }, [{ 102 => 3, 152 => 2 }, { 102 => 4, 152 => 4 }], :rb_ch3_reid_quay, "you're the girl who cleared Rimewood's drift", %w[Reid Mila]],
    "RB Forge stair 3" => [240, { 102 => 7, 156 => 1 }, [{ 102 => 7, 156 => 0 }, { 102 => 8, 156 => 2 }], :rb_ch7_mila_run, "stomping out the west gate toward the Ashmarch", %w[Mila]],
    "RB Gym steps 2" => [340, { 102 => 12, 161 => 1 }, [{ 102 => 12, 161 => 0 }, { 102 => 13, 161 => 2 }], :rb_ch12_roman_lucent, "Mila already bolted up the steps behind Harlan", %w[Roman]],
    "RB Gallery way down 4" => [363, { 102 => 13, 162 => 1 }, [{ 102 => 13, 162 => 0 }, { 102 => 14, 162 => 3 }], :rb_ch13_tessa, "Half those crates were stamped Gravenmoor", %w[Tessa]],
    "RB Strade Works forecourt 2" => [400, { 102 => 15, 164 => 0 }, [{ 102 => 14, 163 => 3 }, { 102 => 15, 164 => 1 }], :rb_ch15_mila_coal, "eats the overflow", %w[Mila Roman]] }.each do |strip, (map, now, never, flag, say, cast)|
    off = never.map { |v| pfm_set(flag, nil); tell.call({ :ch12_ruin_ponr => :canon }, v, map, strip).said }
    pfm_set(flag, nil)
    one = tell.call({ :ch12_ruin_ponr => :canon }, now, map, strip); two = play(map, strip)
    check("#{map}: #{cast.join(' and ')}, once, and only then", words(one).include?(say) && who_said.call(one).sort == cast.sort && two.said.empty? && off.all?(&:empty?), [who_said.call(one), two.said.length, off.map(&:length)].inspect)
    pfm_set(flag, nil)
    next if map < 363
    check("  and not on Ruin", tell.call({ :ch12_ruin_ponr => :ruin }, now, map, strip).said.empty?)
  end
  pfm_set(:rb_ch7_mila_run, true); fresh({}, 102 => 7, 156 => 1)
  check("Mila's by the oil cart after that", words(play(240, "RB Mila (oil cart)")).include?("He walks too fast when he's hurt"))
  two = [["RB Roman (Lucent)", 340, { 102 => 12, 161 => 1 }, :rb_ch12_roman_lucent, "ugly bill"], ["RB Tessa (Lifts)", 363, { 102 => 13, 162 => 2 }, :rb_ch13_tessa, "Lantern Hospice"]].map { |n, m, v, f, say| pfm_set(f, nil); words(tell.call({}, v, m, n)).include?(say) }
  check("Roman and Tessa say it to somebody who comes at them the other way, too", two.all?, two.inspect)
  cold = [{ :ch8_reids_bridge => :cover }, { :ch8_reids_bridge => :turn_in }].map { |h| pfm_set(:rb_ch13_tessa, nil); words(tell.call(h, { 102 => 13, 162 => 1 }, 363, "RB Gallery way down 1")) }
  check("Tessa in the lifts knows whether she's still with you", cold[0].include?("not you") && !cold[0].include?("in one piece") && cold[1].include?("in one piece") && !cold[1].include?("not you"), cold.map { |t| t[0, 90] }.inspect)

  puts "== PF-79: the Festival's eve (REVIEW 93)"
  EVE = %i[rb_ch19_landing rb_ch19_steps rb_ch19_huddle rb_ch19_eve rb_ch19_opening_bell rb_ch19_final_breath rb_ch18_fire_defied].freeze
  eve = lambda do |held, step, map, name, foes = nil|
    EVE.each { |f| pfm_set(f, nil) }
    fresh({ :ch12_ruin_ponr => :canon }.merge(held), 102 => 19, 168 => step)
    Prismfall.state.narrative[:festival_web] = web.make.merge(:foes => foes, :why => {}) if foes
    play(map, name)
  end
  roads = { "Reid's with you" => [{ :ch8_reids_bridge => :let_cross, :ch15_roman_deal => :backs_orin }, "Reid", "Roman"],
            "you turned Reid in, and Roman told Orin no" => [{ :ch8_reids_bridge => :turn_in, :ch15_roman_deal => :clean }, "Roman", "Reid"],
            "you turned Reid in, and Roman took the chair" => [{ :ch8_reids_bridge => :turn_in, :ch15_roman_deal => :backs_orin }, nil, nil] }
  roads.each do |what, (held, there, away)|
    [[893, "RB Coronation landing 3", 0], [495, "RB Plaza stair 3", 1], [495, "RB Plaza from the Close 1", 1]].each do |map, strip, step|
      r = eve.call(held, step, map, strip); cast = who_said.call(r); again = play(map, strip)
      check("#{strip}: #{what}", cast.include?("Mila") && (there ? cast.include?(there) && !cast.include?(away) : (cast & %w[Reid Roman]).empty?) && (map == 893 || (cast & %w[Juno Tessa]).length == 2) && again.said.empty? && r.said.length >= 8,
            [cast, r.said.length, again.said.length].inspect)
      page = %w[Reid Roman].map { |n| e = "RB #{n} (#{map == 893 ? 'Landing' : 'Plaza steps'})"; Prismfall::Conditions.evaluate(iv(iv(find(map, e), :@pages)[1], :@list).map { |c| iv(c, :@parameters)[0].to_s }.find { |t| t.start_with?("Condition: ") }.sub("Condition: ", "").sub(/ && !map_flag\(:\w+\)/, "")) }
      check("  and that's who is standing there", page == %w[Reid Roman].map { |n| n == there }, page.inspect)
    end
  end
  bell = /cowbell|rye|flour-sack|every bell|Frostwick is already|B-flat|roof! Leave/
  storm = [:save_frostwick, :stop_solis].map do |v|
    held = { :ch10_mila_split => v, :ch8_reids_bridge => :let_cross }
    [eve.call(held, 0, 893, "RB Coronation landing 1"), eve.call(held, 1, 893, "RB Juno (Coronation steps)"), eve.call(held, 1, 495, "RB Plaza stair 1"), eve.call(held, 4, 491, "RB Festival ring 1", %i[DORIAN TAMSIN ROOK NYX])].map { |r| words(r) =~ bell ? true : false }
  end
  check("nobody jokes about Gran's bells and bread if you left Frostwick to the storm", storm == [[true] * 4, [false] * 4], storm.inspect)
  split = [{ :ch8_reids_bridge => :cover }, { :ch8_reids_bridge => :let_cross }].map { |h| [words(eve.call(h, 1, 893, "RB Tessa (Coronation steps)")), words(eve.call(h, 1, 495, "RB Plaza stair 4"))] }
  check("Tessa on the eve knows whose side she's on", split[0][0].include?("Don't grin at me") && split[0][1].include?("We aren't on the same team") && split[1][0].include?("Show-off") && split[1][1].include?("Win the bracket cleanly"), split.map { |a| a.map { |t| t[0, 60] } }.inspect)
  one = words(eve.call({}, 1, 491, "RB Festival ring 2", %i[DORIAN TAMSIN ROOK NYX])); two = words(play(491, "RB Festival ring 2"))
  check("the opening bell rings once", one.include?("decennial Festival") && !two.include?("decennial Festival"), [one[0, 80], two[0, 80]].inspect)
  cheer = %i[JUNO MILA TESSA REID NYX].to_h { |last| [last, [:let_cross, :cover].map { |b| who_said.call(eve.call({ :ch8_reids_bridge => b }, 4, 491, "RB Festival ring 2", [:DORIAN, :TAMSIN, :ROOK, last])).first(9) }] }
  before = %i[JUNO MILA TESSA REID NYX].to_h { |last| r = eve.call({ :ch8_reids_bridge => :let_cross }, 4, 491, "RB Festival ring 2", [:DORIAN, :TAMSIN, :ROOK, last]); [last, r.said.take_while { |t| !t.include?("Magnificent") }.map { |t| t[/\\pf\[(\w+),/, 1] }.compact.uniq] }
  check("nobody cheers from the ropes for somebody they're about to fight", before.all? { |last, said| !said.include?(last.to_s) && !said.empty? } && before[:JUNO].include?("LARCH") && before[:NYX] == %w[JUNO MILA TESSA], before.inspect)
  check("  and Tessa doesn't if she left you", !cheer[:NYX][1].include?("Tessa") && cheer[:NYX][0].include?("Tessa"), cheer[:NYX].inspect)
  fire = [nil, true].map { |v| EVE.each { |f| pfm_set(f, nil) }; pfm_set(:rb_ch18_fire_defied, v); fresh({ :ch12_ruin_ponr => :canon }, 102 => 19, 168 => 1); words(play(495, "RB Harlan (Processional Plaza)")).include?("argued with your own trail") }
  check("Harlan has heard about the fire, if you argued", fire == [false, true], fire.inspect)
  # what you did at the fire (Chapter 18), the morning and the night after. The fire's own layer records it; here it's put on the save by hand
  after = lambda { |act, pushed, story, map, name, step| EVE.each { |f| pfm_set(f, nil) }; fresh({ :ch12_ruin_ponr => story, :ch18_fire => act }, 102 => 19, 168 => step); pfm_set(:rb_ch18_fire_defied, pushed); play(map, name) }
  costs = { "ribbon" => /No League ribbon/, "seat" => /vanguard seat/, "clipboard" => /watch clipboard/ }
  heard = lambda { |act, pushed, story| t = words(after.call(act, pushed, story, 893, "RB Coronation landing 2", 0)) + words(after.call(act, pushed, story, 495, "RB Plaza stair 2", 1)); costs.select { |_k, re| t =~ re }.keys }
  got = %i[land sums people].map { |act| [true, nil].map { |pushed| heard.call(act, pushed, :canon) } + [heard.call(act, true, :ruin)] }
  check("pushing back at the fire costs you one thing each way: the ribbon, the clipboard or the seat; and nothing if you didn't, or on Ruin", got == [[%w[ribbon], [], []], [%w[clipboard], [], []], [%w[seat], [], []]], got.inspect)
  rounds = ["RB Plaza stair 4", "RB Plaza from the Close 1"].map { |n| r = after.call(:sums, true, :canon, 495, n, 1); [r.said.length, who_said.call(r), play(495, n).said.length, pfm?(:rb_ch19_huddle)] }
  check("with Harlan's clipboard under your arm, they say two things and go without you", rounds == [[2, %w[Juno Mila], 0, true]] * 2, rounds.inspect)
  play_him = [true, false].map { |yes| web.define_singleton_method(:playing?) { |*_a| yes }; EVE.each { |f| pfm_set(f, nil) }; fresh({ :ch12_ruin_ponr => :canon }, 102 => 19, 168 => 1); words(play(495, "RB Harlan (Processional Plaza)")).include?("my knees are glad") }
  web.define_singleton_method(:playing?) { |who = :HARLAN| draw[:seeds].include?(who) }
  check("and his knees are only glad if he isn't playing", play_him == [false, true], play_him.inspect)
  dark = [["RB Coronation landing 1", 893, 0], ["RB Plaza stair 1", 495, 1]].map { |n, m, st| words(eve.call({ :ch12_ruin_ponr => :ruin }, st, m, n)) }
  gate = [["RB Basilica steps (Ruin) 5", 495], ["RB Plaza from the Close 1", 495]].map { |n, m| r = eve.call({ :ch12_ruin_ponr => :ruin }, 1, m, n); words(r).include?("I wished you luck in Lumen") && $game_variables[102] == 20 }
  check("on Ruin nobody's waiting but Harlan, and there's no way round him", dark.all?(&:empty?) && gate.all?, [dark.map { |t| t[0, 60] }, gate].inspect)
  EVE.each { |f| pfm_set(f, nil) }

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
