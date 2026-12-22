#===============================================================================
# The tipping point in the real engine (Claude, 2026-12-22; design/RUIN_OUTLINE.md, story_zzz_tipping_point.py): each of Vex's
# offers taken as a player would take it, the person it hurt met in the next chapter's town, the three friends, and the
# Veiled Throne under and over the line. Loaded by 010_RebootCh1Walk.rb when RB_TIP=1.
#   RB_TIP=1 RB_BLIND=1 ACT1_FROM=rb23 ACT1_UNTIL=rb23 ACT1_FAST=300 RUN=<engine copy> \
#     bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
#===============================================================================
class << DemoRun
  # what, chapter, step (variable, value), map, a cell beside them, the event
  TIPPING = [[:vex_lumen, 5, nil, 180, 24, 36, "RB Vex offer (Lumen)"],
             [:vex_mirefen, 6, [155, 3], 220, 38, 17, "RB Vex offer (Mirefen)"],
             [:nurse, 6, nil, 220, 35, 17, "RB Lowlight Nurse"],
             [:vex_cindervault, 7, [156, 1], 240, 25, 25, "RB Vex offer (Cindervault)"],
             [:orderly, 7, nil, 240, 20, 25, "RB Mirefen Orderly"],
             [:woman, 8, nil, 260, 14, 12, "RB Woman with a Blanket"],
             [:tessa, 8, [157, 1], 260, 19, 18, "RB Tessa (notices)"],
             [:vex_verdance, 9, [158, 2], 280, 51, 42, "RB Vex offer (Verdance)"],
             [:juno, 10, nil, 280, 48, 46, "RB Juno (notices)"],
             [:wendell, 10, nil, 300, 20, 24, "RB Wendell"],
             [:vex_skyreach, 11, [160, 2], 320, 17, 22, "RB Vex offer (Skyreach)"],
             [:roman, 12, nil, 320, 23, 22, "RB Roman (notices)"],
             [:girl, 12, nil, 340, 25, 33, "RB Courier's Girl"]].freeze

  # RB_TIP=2: only the Veiled Throne, with nothing taken from Vex (060_RebootRuin.rb plays it over the line)
  def tip_throne
    $game_variables[161] = 1
    $game_variables[102] = 12
    w_jump(349, 13, 23)
    w_scene("Tip: the Veiled Throne, under the line", at: [13, 18], anchor: [349, 13, 23], limit: 60000) { $game_variables[161] >= 2 }
    log("RESULT TIP throne: weight #{Prismfall::Tipping.weight}, #{Prismfall::Choices.get(:ch12_ruin_ponr).inspect}, ruin #{Prismfall.ruin_route?}, chapter #{$game_variables[102]}")
  end

  def w_rb23
    return tip_throne if ENV["RB_TIP"] == "2"
    tip = Prismfall::Tipping
    TIPPING.each do |id, chapter, st, map, x, y, name|
      # the save is Chapter 12's: put its badges back to where this chapter finds them, or its gym hook moves the story on
      $player.badges.each_index { |i| $player.badges[i] = i < chapter - 1 }
      pfm_set(:rb_ch7_gym_won, false)
      $game_variables[102] = chapter
      $game_variables[st[0]] = st[1] if st
      w_jump(map, x, y)
      w_settle
      ev = $game_map.events.values.find { |e| e.name == name }
      $game_map.need_refresh = true                             # set by hand above, not by an event
      w_run(120, 1) { ev && !ev.character_name.to_s.empty? }   # the page that asks whether they're here runs first
      if !ev || ev.character_name.to_s.empty?
        log("RESULT TIP #{id}: FAILED, #{ev ? "#{name} isn't showing" : "no #{name}"} on map #{map} in Chapter #{chapter}")
        next
      end
      Act1.snap("tip_#{id}")
      offer = tip::OFFERS[id]
      w_scene("Tip #{id}", use: name, anchor: [map, x, y], limit: 60000) {
        offer ? tip.asked?(id) : (%w[B C].any? { |s| $game_self_switches[[map, ev.id, s]] }) }
      w_settle
      Act1.snap("tip_#{id}_after")
      log("RESULT TIP #{id}: #{offer ? tip.took?(id) : 'spoke'}, weight #{tip.weight}, still showing: #{!ev.character_name.to_s.empty?}")
    end
  end
end
