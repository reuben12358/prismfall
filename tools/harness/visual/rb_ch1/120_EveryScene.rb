#===============================================================================
# Every scene of the new story in the real engine, one after another, without walking between them (Claude, 2026-12-23):
# a still before it starts, one per line, one every MOTION frames while people are moving, and one when it's over.
# Loaded by 010_RebootCh1Walk.rb when RB_SCENES is set: RB_SCENES=canon|ruin; RB_SCENES_ONLY=13,14 (chapters) or
# lifts,dark (names); RB_MOTION=26 frames between stills (0: none); RB_GAP=24 stills at most between two lines; RB_KNOWN=1..3 which of three histories the player has.
#   RB_SCENES=canon RB_SCENES_ONLY=13,14 RB_BLIND=1 ACT1_FROM=rb23 ACT1_UNTIL=rb23 ACT1_FAST=300 RUN=<engine copy> \
#     bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
#===============================================================================
module Act1
  MOTION = (ENV["RB_MOTION"] || "26").to_i
  class << self
    attr_accessor :filming, :lines, :gap
    def motion
      return if !@filming || MOTION <= 0
      @mtick = @mtick.to_i + 1
      out = $game_map && $game_map.events.values.any? { |e| e.name.start_with?("RB Patrol") && !e.character_name.empty? }      # (a patrol has no event running it)
      @gap = 0 if out && !@out
      @out = out
      busy = (out || $game_system&.map_interpreter&.running?) && !$game_temp.message_window_showing && !$game_temp.in_battle && !$game_temp.player_transferring
      return if !busy || @mtick - @mlast.to_i < MOTION || @gap.to_i >= (ENV["RB_GAP"] || "24").to_i
      return if $game_screen.tone.red <= -240
      @mlast = @mtick
      @gap = @gap.to_i + 1
      snap("go")
    end
  end
end

module Graphics
  class << self
    alias es_update update unless method_defined?(:es_update)
    def update(*args)
      r = es_update(*args)
      Act1.motion
      return r
    end
  end
end

alias es_pbMessageDisplay pbMessageDisplay unless defined?(es_pbMessageDisplay)
def pbMessageDisplay(msgwindow, message, *args, &block)
  Act1.lines = Act1.lines.to_i + 1
  Act1.gap = 0
  Act1.snap_next_say = true if Act1.filming
  return es_pbMessageDisplay(msgwindow, message, *args, &block)
end

class << DemoRun
  # name, chapter, step of that chapter, map, event (nil: it starts by itself; [x, y]: stand there first), and
  #   pick: the answers to give, pov: which interlude it belongs to, set: story keys
  SCENES_CANON = [
    [:opening,   1, 0, 109, nil, { :stand => [16, 14], :self => [109, "RB Opening", "A"] }],
    [:larch,     1, 2, 103, "RB Professor Larch"],
    [:pier,      1, 3, 100, "RB Pier steps 1"],
    [:juno0,     1, 4, 521, "RB Juno"],
    [:wingull,   1, 4, 520, "RB Road check 1"],
    [:orin1,     1, 5, 146, nil, { :stand => [44, 1] }],
    [:standoff,  1, 6, 146, "RB Standoff W 1"],
    [:tidestone, 1, 7, 149, "RB Tide Stone"],
    [:seacave,   1, 7, 149, "RB Sea cave pool 3"],                                       # the six of story_zzz_sightings.py
    [:ebbwater,  3, 3, 160, "RB Veiled woman (Ebbmouth)"],
    [:fountain,  4, 0, 180, "RB Woman in earmuffs (Lumen)"],
    [:boardwalk, 7, 0, 220, "RB East boardwalk 2"],
    [:sallow,    7, 0, 641, "RB Lake Sallow shore 2"],
    [:fallsup,   9, 1, 681, "RB Prism Falls stairs 2"],
    [:tessa1,    1, 9, 541, "RB Tessa (check)"],
    [:gossamer,  2, 0, 524, "RB Tamsin"],
    [:briargate, 2, 1, 120, "RB Briarwick gate 1"],
    [:shrine,    2, 3, 529, nil, { :stand => [19, 28], :pov => 6 }],
    [:loomtessa, 2, 4, 130, nil, { :stand => [9, 13] }],
    [:loomtamsin, 2, 4, 130, nil, { :stand => [9, 13], :pick => "Wake Tamsin" }],
    [:hail,      3, 0, 569, nil, { :stand => [10, 13] }],
    [:dawn,      3, 1, 578, nil, { :stand => [4, 86] }],
    [:marisol,   3, 2, 160, "RB Marisol (pier)"],
    [:quay,      3, 3, 160, "RB Ebbmouth pier end 4"],                                        # a second friend in five chapters (PF-79): quay, oilcart, bill, manifest, coal
    [:gala,      4, 0, 186, "RB Harlan"],
    [:blackout,  4, 2, 180, nil, { :stand => [40, 34] }],                                # and on through the night to the morning
    [:rushvault, 4, 2, 180, nil, { :stand => [40, 34], :pick => "Rush|vault" }],
    [:morning,   4, 3, 180, nil, { :stand => [25, 46], :flags => [:rb_ch4_vault, :rb_ch4_square, :rb_ch4_night_over, :rb_ch4_reid_bench] }],
    [:romanwall, 5, 0, 613, "RB Roman"],
    [:mural,     5, 1, 207, "RB Dr. Solis"],
    [:frieze,    5, 3, 625, "RB Dr. Solis (Vault)"],
    [:lea,       6, 0, 634, "RB Juno (Lea)"],
    [:mirefen,   6, 1, 220, "RB Corvin (Infirmary)"],
    [:filters,   6, 2, 220, "RB Corvin (Infirmary)"],
    [:forge,     7, 0, 240, "RB Brann (Forge)"],
    [:oilcart,   7, 1, 240, "RB Forge stair 3", { :badges => 6 }],                          # with seven you've been to the gym, and the map cuts to Reid
    [:ashmarch,  7, 1, 660, "RB Reid ambush 2", { :pov => 7, :self => [660, "RB Reid POV Start", "A"] }],
    [:kaito,     8, 0, 260, "RB Kaito (Ironreach)"],
    [:bridge,    8, 2, 635, "RB Reid (Bridge)"],
    [:letcross,  8, 2, 635, "RB Reid (Bridge)", { :pick => "Put out the signal lantern" }],
    [:mandate,   9, 0, 680, nil, { :stand => [3, 3] }],
    [:siege,     9, 1, 280, "RB Juno (Siege)"],
    [:border,   10, 0, 712, "RB Astrid (Standoff)"],
    [:icevault, 10, 2, 308, "RB Solis (IceVault)"],
    [:lampsout, 10, 2, 308, "RB Solis (IceVault)", { :pick => "Put out the lamps" }],
    [:brew,     10, 2, 300, "RB Mila (Rimeholt brazier)"],
    [:airship,  11, 0, 733, nil, { :stand => [11, 11] }],
    [:evac,     11, 1, 320, "RB Odessa (Evac)"],
    [:relay,    11, 1, 746, "RB Vex (Spire)", { :pov => 8 }],
    [:boot,     12, 0, 340, "RB Gym door step 2"],
    [:bill,     12, 1, 340, "RB Gym steps 3", { :stand => [35, 19] }],
    [:throne,   12, 1, 349, "RB Throne climax 2", { :pick => "Harlan\\." }],
    [:throne2,  12, 1, 349, "RB Throne climax 2", { :pick => "The Plate\\." }],
    [:throne3,  12, 1, 349, "RB Throne climax 1", { :pick => "Zygarde\\." }],
    [:lifts,    13, 0, 363, "RB Bastian (Lifts)"],
    [:manifest, 13, 1, 363, "RB Gallery way down 4"],
    [:manifest2, 13, 1, 363, "RB Gallery way down 2", { :set => { :ch8_reids_bridge => :cover } }],
    [:dark,     13, 2, 785, "RB Darkglass vault 2"],
    [:darkreid, 13, 2, 785, "RB Darkglass vault 2", { :set => { :ch8_reids_bridge => :let_cross } }],
    [:banner,   13, 0, 930, "RB Bone-Carters White Banner"],
    [:gate14,   14, 0, 380, "RB Gravenmoor gate 2"],
    [:mara,     14, 0, 380, "RB Hospice forecourt 2", { :flags => [:rb_ilana_ch6_seen, :rb_ilana_ch7_sallow] }],       # with the stray from Lake Sallow
    [:hospice,  14, 0, 384, nil, { :stand => [12, 14] }],                                                                 # the Gate order: warn them, wire it, seal it
    [:hospwire, 14, 0, 384, nil, { :stand => [12, 14], :pick => "Wire it to Mila" }],
    [:hospseal, 14, 0, 384, nil, { :stand => [12, 14], :pick => "Seal the paper" }],
    [:biscuits, 14, 1, 384, "RB Ysolde (Hospice)", { :badges => 13 }],                    # before the gym: with the badge she has gone
    [:bells14,  14, 2, 380, "RB Cathedral steps 2"],
    [:mirror,   14, 2, 806, "RB Mirror trial 2"],
    [:landing,  14, 3, 806, "RB Depths stair foot 4"],
    [:coal,     15, 0, 400, "RB Strade Works forecourt 4"],
    [:strade,   15, 0, 400, "RB Strade Works gate 2"],
    [:rail,     15, 1, 405, "RB Magnus (Vault)", { :pov => 9 }],
    [:vaultpov, 15, 1, 405, "RB Drafting table 1", { :pov => 9 }],
    [:foundry,  15, 2, 403, "RB Foundry floor 1"],
    [:foundry2, 15, 2, 403, "RB Foundry floor 1", { :set => { :ch15_roman_deal => :backs_orin } }],
    [:lanterns, 16, 0, 420, "RB Lantern-tier arch 2"],
    [:cathedral, 16, 1, 429, "RB Vex (Altar)"],
    [:brann,    16, 3, 433, nil, { :stand => [11, 12] }],
    [:tree,     17, 0, 440, "RB Celestine (Great Tree)"],
    [:alone14,  14, 0, 384, nil, { :stand => [12, 14], :flags => [:rb_tessa_split] }],     # Tessa on her own road
    [:treereid, 17, 0, 440, "RB Celestine (Great Tree)", { :set => { :ch8_reids_bridge => :cover } }],
    [:runner,   18, 1, 865, "RB Causeway 3"],
    [:altar,    18, 1, 865, "RB White-Flame altar 3", { :flags => [:rb_ch18_wyrmscar_brief] }],
    [:sands,    18, 2, 920, nil, { :stand => [20, 21], :pov => 10 }],
    [:front,    18, 3, 920, nil, { :stand => [12, 15] }],                                  # it starts when you're back on the sands
    # the fire: Roman tells you, and Mila does; you push back, and you don't
    [:fireroman, 18, 3, 920, nil, { :stand => [12, 15], :pick => "No\\. Tomorrow I put", :set => { :ch2_moths => :proof, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :convoy, :ch8_reids_bridge => :turn_in, :ch9_siege => :vault,
                                     :ch10_standoff => :hollis, :ch10_mila_split => :stop_solis, :ch10_kyogre => :sleep, :ch11_broadcast => :all, :ch12_throne => :plate, :ch15_roman_deal => :clean } }],
    # you gave Reid up and then lost to Roman: neither of them is here. With Tessa; and with nobody but Mila
    [:firetessa, 18, 3, 920, nil, { :stand => [12, 15], :pick => "No\\. Tomorrow nobody gets", :set => { :ch1_tide_stone => :deal, :ch2_moths => :them, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :third_road, :ch8_reids_bridge => :turn_in,
                                     :ch9_siege => :gates, :ch10_standoff => :mediate, :ch10_mila_split => :save_frostwick, :ch15_roman_deal => :backs_orin } }],
    [:firealone, 18, 3, 920, nil, { :stand => [12, 15], :pick => "No\\. Tomorrow I put", :set => { :ch1_tide_stone => :turned_in, :ch2_moths => :proof, :ch6_mirefen_strike => :convoy, :ch8_reids_bridge => :turn_in,
                                     :ch9_siege => :vault, :ch10_standoff => :hollis, :ch10_mila_split => :stop_solis, :ch15_roman_deal => :backs_orin } }],
    [:firemila, 18, 3, 920, nil, { :stand => [12, 15], :pick => "No\\. Tomorrow somebody", :flags => [:sq_bone_carters_banner_done], :set => { :ch2_moths => :proof, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :convoy, :ch8_reids_bridge => :cover, :ch9_siege => :gates,
                                     :ch10_standoff => :mediate, :ch10_mila_split => :save_frostwick, :ch10_kyogre => :sleep, :ch11_broadcast => :all, :ch12_throne => :harlan } }],
    [:fireland, 18, 3, 920, nil, { :stand => [12, 15], :set => { :ch2_moths => :tamsin, :ch6_mirefen_strike => :strike, :ch8_reids_bridge => :let_cross, :ch9_siege => :juno, :ch10_standoff => :mediate, :ch10_kyogre => :stay, :ch11_broadcast => :mila, :ch12_throne => :zygarde } }],
    [:camp,     18, 3, 920, nil, { :stand => [12, 15], :flags => [:sq_bone_carters_banner_done], :set => { :ch10_standoff => :mediate } }],      # the war stops, and Brann's oven is in camp
    [:landing19, 19, 0, 893, nil, { :stand => [52, 50], :pace => 2 }],                      # the eve: Reid's there, or Roman is, or neither
    [:landing19r, 19, 0, 893, nil, { :stand => [52, 50], :pace => 2, :set => { :ch8_reids_bridge => :let_cross } }],
    [:gates,    19, 0, 893, "RB Eighteen Gates approach 3"],
    [:steps,    19, 1, 893, "RB Prof. Larch (Coronation steps)"],
    [:huddle,   19, 1, 495, "RB Plaza stair 3"],
    [:huddler,  19, 1, 495, "RB Plaza from the Close 1", { :set => { :ch8_reids_bridge => :let_cross } }],
    [:huddles,  19, 1, 495, "RB Plaza stair 2", { :flags => [:rb_ch18_fire_defied], :set => { :ch18_fire => :sums } }],      # you took Harlan's clipboard at the fire: two lines, and they're gone
    [:bench,    19, 1, 495, "RB Harlan (Processional Plaza)"],
    [:bells,    19, 1, 495, "RB Harlan (Processional Plaza)", { :flags => [:rb_ch19_eve] }],
    [:round1,   19, 1, 491, "RB Festival ring 1"],
    [:round2,   19, 2, 491, "RB Festival ring 1"],
    [:round3,   19, 3, 491, "RB Festival ring 1"],
    [:round4,   19, 4, 491, "RB Festival ring 1"],
    [:crucible, 20, 0, 491, nil, { :stand => [12, 18] }],
    # the Eighteenth Door: all three towns came, so you can send your partner up to clear the stands
    [:door,     20, 0, 491, nil, { :stand => [12, 18], :pick => "Three towns are waiting", :flags => [:sq_bone_carters_banner_done], :set => { :ch6_mirefen_strike => :third_road, :ch8_reids_bridge => :turn_in, :ch9_siege => :gates, :ch10_standoff => :mediate, :ch10_mila_split => :save_frostwick, :ch15_roman_deal => :clean } }],
    # nobody picks an ending any more (Core 099): who you became does
    [:opensky,  20, 0, 491, nil, { :stand => [12, 18], :flags => [:rb_ch20_tag_done, :rb_ch20_orin_done], :set => { :ch20_seat => :refuse, :ch2_moths => :tamsin, :ch9_siege => :juno, :ch10_kyogre => :stay, :ch11_broadcast => :mila, :ch12_throne => :zygarde } }],
    [:vigil,    20, 0, 491, nil, { :stand => [12, 18], :flags => [:rb_ch20_tag_done, :rb_ch20_orin_done], :set => { :ch20_seat => :refuse, :ch2_moths => :proof, :ch9_siege => :vault, :ch10_kyogre => :sleep, :ch11_broadcast => :all, :ch12_throne => :plate } }],
    [:hearths,  20, 0, 491, nil, { :stand => [12, 18], :flags => [:rb_ch20_tag_done, :rb_ch20_orin_done], :set => { :ch20_seat => :refuse, :ch2_moths => :them, :ch9_siege => :gates, :ch10_kyogre => :sea, :ch11_broadcast => :spare, :ch12_throne => :harlan } }]
  ].freeze
  SCENES_RUIN = [
    [:patrol,   13, 0, 773, nil, { :stand => [18, 91], :pace => 200 }],
    [:patrol18, 18, 1, 872, nil, { :stand => [44, 33], :pace => 200 }],
    [:again,    18, 1, 520, nil, { :stand => [26, 69], :pace => 60, :flags => [:rb_ruin_ilana_done] }],            # the first road of all, once the Pixie Plate's gone
    [:rthrone,   12, 1, 349, "RB Throne climax 2", { :pick => "^The Plate, for me|The Plate\\.", :set => { :ch12_ruin_ponr => nil } }],
    [:rlifts,    13, 0, 363, "RB Bastian (Lifts)"],
    [:rdark,     13, 2, 785, "RB Darkglass vault 2"],
    [:rhospice,  14, 0, 380, "RB Hospice door (barred)"],
    [:rmirror,   14, 2, 806, "RB Mirror trial 2"],
    [:rstrade,   15, 0, 400, "RB Strade Works gate 2"],
    [:rfoundry,  15, 2, 403, "RB Foundry floor 1"],
    [:rlanterns, 16, 0, 420, "RB Lantern-tier arch 2"],
    [:rbrann,    16, 3, 433, nil, { :stand => [11, 12] }],
    [:rtree,     17, 0, 440, "RB Celestine (Great Tree)"],
    [:rcloister, 17, 2, 440, "RB Cloister steps (Ruin) 1"],
    [:raltar,    18, 1, 865, "RB White-Flame altar 3"],
    [:rgates,    19, 0, 893, "RB Eighteen Gates approach 3"],
    [:rsteps,    19, 1, 495, "RB Basilica steps (Ruin) 1"],
    [:rcrucible, 20, 0, 491, nil, { :stand => [12, 18] }]
  ].freeze
  # what this player has done so far, three ways (as 110_WhoYouBecome.rb)
  KNOWN = {
    1 => { :tessa_ch2 => :ledger, :ch1_tide_stone => :deal, :ch2_moths => :them, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :strike, :ch8_reids_bridge => :turn_in, :ch9_siege => :gates,
           :ch10_standoff => :astrid, :ch10_mila_split => :save_frostwick, :ch10_kyogre => :sea, :ch12_throne => :harlan, :ch12_ruin_ponr => :canon },
    2 => { :tessa_ch2 => :ambush, :ch1_tide_stone => :turned_in, :ch2_moths => :proof, :ch4_lumen_split => :rush_vault, :ch6_mirefen_strike => :convoy, :ch8_reids_bridge => :let_cross, :ch9_siege => :vault,
           :ch10_standoff => :hollis, :ch10_mila_split => :stop_solis, :ch10_kyogre => :sleep, :ch12_throne => :plate, :ch12_ruin_ponr => :canon },
    3 => { :tessa_ch2 => :ledger, :ch1_tide_stone => :deal, :ch2_moths => :tamsin, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :third_road, :ch8_reids_bridge => :cover, :ch9_siege => :juno,
           :ch10_standoff => :mediate, :ch10_mila_split => :reid_returns, :ch10_kyogre => :stay, :ch12_throne => :zygarde, :ch12_ruin_ponr => :canon }
  }.freeze
  # the answers a scene is about to ask for: not known yet when it starts
  ASKS = { 1 => { 7 => [:ch1_tide_stone] }, 2 => { 3 => [:tessa_ch2], 4 => [:ch2_moths] }, 4 => { 2 => [:ch4_lumen_split] }, 6 => { 1 => [:ch6_mirefen_strike], 2 => [:ch6_mirefen_strike] },
           8 => { 2 => [:ch8_reids_bridge] }, 9 => { 1 => [:ch9_siege] }, 10 => { 0 => [:ch10_standoff], 2 => [:ch10_mila_split, :ch10_kyogre] }, 12 => { 1 => [:ch12_throne, :ch12_ruin_ponr] } }.freeze

  # one scene that can't be started is a line in the log, not the end of the run
  def w_fail(msg); raise "FAIL #{msg}"; end

  def es_choice(k, v)
    store = Prismfall::Narrative.store[:choices]
    v.nil? ? store.delete(k) : store[k] = v
  end

  # a free tile to walk in from: beside the event for somebody to talk to, a few tiles short of a touch strip
  def es_beside(ev, far)
    solid = $game_map.events.values.reject(&:through).map { |e| [e.x, e.y] }
    open = proc { |x, y| $game_map.valid?(x, y) && !solid.include?([x, y]) && [2, 4, 6, 8].any? { |d| $game_player.passable?(x, y, d) } }
    [[0, 1], [1, 0], [-1, 0], [0, -1]].each do |dx, dy|
      far.downto(1) { |r| return [ev.x + dx * r, ev.y + dy * r] if (1..r).all? { |i| open.call(ev.x + dx * i, ev.y + dy * i) } }
    end
    return nil
  end

  # step towards a touch strip until something happens, and no further (a door that puts you back outside would be
  # walked into for ever by w_to)
  def es_walk_into(ev)
    6.times do
      dx, dy = ev.x - $game_player.x, ev.y - $game_player.y
      break if dx.zero? && dy.zero?
      d = dy.abs >= dx.abs ? (dy > 0 ? 2 : 8) : (dx > 0 ? 6 : 4)
      $game_player.move_generic(d)
      w_run(60, 2) { $game_system.map_interpreter.running? || !$game_player.moving? }
      w_run(8, 4) { $game_system.map_interpreter.running? }
      return if $game_system.map_interpreter.running? || $game_temp.message_window_showing
    end
  end

  def w_rb23
    ruin = ENV["RB_SCENES"] == "ruin"
    only = ENV["RB_SCENES_ONLY"].to_s.split(",")
    known = KNOWN[ENV["RB_KNOWN"].to_i] || KNOWN[1]
    Prismfall::Tipping::OFFERS.keys.first(4).each { |k| pf_choose(k, :took) if !Prismfall::Tipping.asked?(k) } if ruin
    base = Marshal.dump($player.party)
    (ruin ? SCENES_RUIN : SCENES_CANON).each do |id, ch, st, map, who, o|
      next if !only.empty? && !only.include?(ch.to_s) && !only.include?(id.to_s)
      o ||= {}
      Act1.filming = false
      pf_interlude_end if pf_interlude?
      $player.party.replace(Marshal.load(base))
      won = o[:badges] || ((ch == 17 && st == 2) ? 17 : ch - ((st.zero? || ch > 18) ? 1 : 0))
      $player.badges.each_index { |i| $player.badges[i] = i < [won, 18].min }
      $game_switches[195] = true
      known.each { |k, v| es_choice(k, v) }
      es_choice(:ch12_ruin_ponr, ruin ? :ruin : :canon)
      es_choice(:ch15_roman_deal, :clean) if ch > 15 || (ch == 15 && st > 0)
      ((ASKS[ch] || {})[st] || []).each { |k| es_choice(k, nil) }
      (o[:set] || {}).each { |k, v| es_choice(k, v) }
      $game_self_switches.instance_variable_get(:@data).delete_if { |k, _v| k[0] == map }
      PrismfallMaps.flags.delete_if { |k, _v| k.to_s[/\Arb_ch(\d+)_/, 1].to_i >= ch }     # what the save remembers of this chapter and the ones after
      $game_variables[102] = ch
      (1..20).each { |c| $game_variables[149 + c] = (c < ch) ? 99 : ((c == ch) ? st : 0) }
      (o[:flags] || []).each { |k| pfm_set(k) }
      ENV["RB_PICK"] = o[:pick].to_s
      pf_interlude_start(o[:pov]) if o[:pov]
      w_jump(394, 12, 12) if $game_map.map_id == map       # the same map twice running: it has to be loaded afresh
      if o[:self]
        id_of = load_data(format("Data/Map%03d.rxdata", o[:self][0])).events.values.find { |e| e.name == o[:self][1] }&.id
        $game_self_switches[[o[:self][0], id_of, o[:self][2]]] = true
      end
      begin
        n = Act1.lines.to_i
        Act1.gap = 0
        if who.nil?
          Act1.filming = true
          w_jump(map, *o[:stand])
          d = 6
          o[:pace].to_i.times do                          # up and down the road until somebody says something
            break if Act1.lines.to_i > n
            d = 10 - d if !$game_player.passable?($game_player.x, $game_player.y, d)
            (d == 6) ? $game_player.move_right : $game_player.move_left
            w_run(40, 2) { !$game_player.moving? }
          end
        else
          w_jump(map, *(o[:stand] || [2, 2]))
          $game_map.need_refresh = true
          w_run(40, 5) { false }
          ev = $game_map.events.values.find { |e| e.name == who } or raise "no event #{who}"
          spot = es_beside(ev, ev.trigger == 0 ? 1 : 3) or raise "no tile to come in from beside #{who} (#{ev.x},#{ev.y})"
          w_jump(map, *spot)
          w_run(30, 5) { false }
          Act1.snap("#{id}_before")
          Act1.filming = true
          if Act1.lines.to_i == n && !w_busy?
            ev.trigger == 0 ? w_do(who, :use, 60000) : es_walk_into(ev)
          end
        end
        quiet = 0
        w_run(60000, 1) { quiet = w_story_busy? ? 0 : quiet + 1; quiet > 50 }
        Act1.filming = false
        Act1.snap("#{id}_after")
        said = Act1.lines.to_i - n
        log("RESULT SCENE #{id}: #{said} lines; chapter #{$game_variables[102]}, step #{$game_variables[149 + ch]}, map #{$game_map.map_id} #{$game_player.x},#{$game_player.y}#{said.zero? ? ' NOTHING HAPPENED' : ''}")
      rescue Act1::GameOverStop, StandardError => e
        Act1.filming = false
        log("RESULT SCENE #{id}: BROKE #{e.class}: #{e.message[0, 200]} #{e.backtrace&.first}")
        Act1.game_over = nil if Act1.respond_to?(:game_over=)
      end
    end
    Act1.filming = false
  end
end
