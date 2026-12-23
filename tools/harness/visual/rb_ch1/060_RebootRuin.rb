#===============================================================================
# The Ruin route in the real engine (Claude, 2026-12-22; story/61-70, mapgen/layouts/story_reboot_ch12..20.py): the walk
# seizes the Mind Plate at the Veiled Throne and plays Chapters 13-20 as the whole of Velmora's enemy. Loaded by
# 010_RebootCh1Walk.rb when RB_RUIN=1; replaces the legs of 050 whose road differs.
#   RB_RUIN=1 RB_ACTS45=1 ACT1_FROM=rb23 RB_PICK="^The Plate, for me" ACT1_FAST=300 RUN_TIMEOUT=7200 \
#     bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
# Its saves are kept apart (prismfall_chain/ruin_saves); ACT1_FROM=rb25..rb31 goes on from one of them. RESULT "ruin ChN"
# counts the fights since the choice.
#===============================================================================
module Act1
  class << self; attr_accessor :ruin_battle0; end
  # this route's own saves, so the main walk's stay as they are (rb23, before the choice, is copied over)
  RUIN_SAVES = "#{CHAIN_DIR}/ruin_saves"
  Dir.mkdir(RUIN_SAVES) if !Dir.exist?(RUIN_SAVES)
  File.binwrite("#{RUIN_SAVES}/rb23.rxdata", File.binread("#{SAVES}/rb23.rxdata"))
  remove_const(:SAVES)
  SAVES = RUIN_SAVES
end

class << DemoRun
  def w_ruin_tally(label)
    log("RESULT ruin #{label}: battles so far #{Act1.battles.length - Act1.ruin_battle0.to_i}; #{w_state45}")
  end

  # the saves are from before the tipping point (Core 079): four of Vex's offers taken puts this one over the line
  alias ruin_w_rb23 w_rb23
  def w_rb23
    Prismfall::Tipping::OFFERS.keys.first(4).each { |k| pf_choose(k, :took) if !Prismfall::Tipping.asked?(k) }
    log("RESULT TIPPING POINT: weight #{Prismfall::Tipping.weight}, over the line: #{Prismfall::Tipping.tipped?}")
    ruin_w_rb23
  end

  alias ruin_w_rb24 w_rb24
  def w_rb24
    ok = Prismfall::Tallies.ruin?
    log("RESULT RUIN ROUTE: #{ok ? 'on' : 'NOT ON'} (choice #{Prismfall::Choices.get(:ch12_ruin_ponr).inspect})")
    raise "the Ruin choice wasn't taken" if !ok
    ruin_w_rb24
    w_ruin_tally("Ch13")
  end

  # the Hospice is barred: Ysolde says so at its door, and the chapter goes on from there
  def w_rb25
    w_save("rb25")
    w_path(380, anchor: [380, 65, 40])
    # one step into the door: it puts you back outside, and a walker told to stand there would walk in for ever
    w_jump(380, 65, 38)
    w_settle
    Act1.queue = nil
    $game_player.turn_up
    $game_player.move_up
    w_wait("Ruin Ch14 the barred Hospice (V163 1), and you're put back outside") { $game_variables[163] >= 1 && $game_player.y == 38 }
    w_gym(14, 394, "RB Ysolde", at: [12, 10]) { $game_variables[163] >= 2 }
    $game_variables[163] = 2 if $game_variables[163] < 2
    w_path(804, anchor: [804, 24, 40])
    w_levers(804, "West Vigil Brazier", "East Vigil Brazier")
    w_path(805, anchor: [805, 19, 22])
    w_scene("Ch14 the Barrow-Door down (map 806)", at: [19, 19], anchor: [805, 19, 21],
            force: proc { w_jump(806, 27, 46) }) { $game_map.map_id == 806 }
    w_scene("Ruin Ch14 the mirror trial: Giratina, then Juno (V163 3, CH 15)", at: [26, 24], anchor: [806, 26, 27], limit: 120000,
            force: proc { $game_variables[163] = 3; $game_variables[102] = 15 }) { $game_variables[163] >= 3 && $game_variables[102] >= 15 }
    w_ruin_tally("Ch14")
  end

  def w_rb26
    w_save("rb26")
    w_path(400, anchor: [400, 65, 40])
    w_scene("Ruin Ch15 Hollis and Roman at the Strade gate (V164 2, to the Foundry)", at: [65, 36], anchor: [400, 65, 39], limit: 90000,
            force: proc { $game_variables[164] = 2 }) { $game_variables[164] >= 2 }
    w_settle
    w_note("BLOCKED", "Ruin Ch15: the gate did not carry the player into the Foundry (403)") if $game_map.map_id != 403
    w_jump(403, 22, 31) if $game_map.map_id != 403
    w_scene("Ruin Ch15 the Foundry floor: the Iron Plate, Zekrom (V164 3)", at: [22, 29], anchor: [403, 22, 31], limit: 90000,
            force: proc { $game_variables[164] = 3 }) { $game_variables[164] >= 3 }
    w_path(400, anchor: [400, 40, 30])
    w_gym(15, 413, "RB Magnus", at: [11, 9]) { $game_variables[164] >= 4 && $game_variables[102] >= 16 }
    if $game_variables[164] < 4 then $game_variables[164] = 4; $game_variables[102] = 16 if $game_variables[102] < 16 end
    w_ruin_tally("Ch15")
  end

  alias ruin_w_rb27 w_rb27
  def w_rb27
    ruin_w_rb27
    w_ruin_tally("Ch16")
  end

  alias ruin_w_rb28 w_rb28
  def w_rb28
    ruin_w_rb28
    w_path(440, anchor: [440, 61, 19])
    w_scene("Ruin Ch17 Ilana on the Cloister steps", at: [61, 16], anchor: [440, 61, 19], limit: 90000,
            force: proc { pfm_set(:rb_ruin_ilana_done) }) { pfm?(:rb_ruin_ilana_done) }
    w_ruin_tally("Ch17")
  end

  def w_rb29
    w_save("rb29")
    w_path(460, anchor: [460, 30, 30])
    w_gym(18, 474, "RB Sigrun", at: [12, 10]) { $game_variables[167] >= 1 }
    $game_variables[167] = 1 if $game_variables[167] < 1
    w_path(865, anchor: [865, 17, 18])
    w_scene("Ruin Ch18 the White-Flame altar: Reshiram (V167 4, CH 19)", at: [17, 14], anchor: [865, 17, 17], limit: 90000,
            force: proc { $game_variables[167] = 4; $game_variables[102] = 19 }) { $game_variables[167] >= 4 && $game_variables[102] >= 19 }
    w_ruin_tally("Ch18")
  end

  def w_rb30
    w_save("rb30")
    w_via(864, 460, 868, 892, 880, 890, 884, 885, 886, 893, anchor: [893, 52, 48])
    r_rooms_here                                             # the Crown of Lanterns (R7) stands before the Gates
    w_scene("Ruin Ch19 Hollis, Astrid and Juno at the Eighteen Gates (V168 1)", at: [51, 16], anchor: [893, 51, 19], limit: 120000,
            force: proc { $game_variables[168] = 1; $game_map.need_refresh = true }) { $game_variables[168] >= 1 }
    w_path(480, anchor: [480, 45, 72])
    w_via(499, 495, anchor: [495, 25, 20])
    w_scene("Ruin Ch19 Harlan and Zygarde on the Basilica steps (V168 5, CH 20)", at: [25, 17], anchor: [495, 25, 20], limit: 120000,
            force: proc { $game_variables[168] = 5; $game_variables[102] = 20; $game_map.need_refresh = true }) { $game_variables[168] >= 5 && $game_variables[102] >= 20 }
    w_ruin_tally("Ch19")
  end

  def w_rb31
    w_save("rb31")
    if $game_map.map_id != 491
      w_via(490, 491, anchor: [491, 12, 18])
      w_jump(491, 12, 18) if $game_map.map_id != 491
    end
    w_arrive("Ruin Ch20 the Altar Stage: the last stand, the Eighteen (V169 1)", nil, anchor: [491, 12, 18], limit: 240000,
             force: proc { $game_variables[169] = 1; $game_map.need_refresh = true }) { $game_variables[169] >= 1 }
    log("RESULT ruin ending: ruin_ending_clear=#{pfm?(:ruin_ending_clear)}")
    w_ruin_tally("Ch20")
    log("RESULT RUIN ROUTE WALKED: battles since the choice: #{Act1.battles.drop(Act1.ruin_battle0.to_i).inspect[0, 3000]}")
    w_done45
  end
end
