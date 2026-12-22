#===============================================================================
# The six early fights in the real engine (Claude, 2026-12-22; design/EARLY_FACES.md, story_zzz_early_faces.py): set down
# beside each scene in its chapter, talks to the person as a player would, fights, and looks at who is left standing.
# Loaded by 010_RebootCh1Walk.rb when RB_EARLY=1.
#   RB_EARLY=1 ACT1_FROM=rb23 ACT1_UNTIL=rb23 ACT1_FAST=300 RUN=<engine copy> \
#     bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
#===============================================================================
class << DemoRun
  EARLY = [[:sigrun, 3, 561, 50, 56, "RB Early Sigrun"], [:anja, 5, 200, 28, 33, "RB Early Anja"],
           [:nyx, 6, 220, 31, 35, "RB Early Lamplighter"], [:stonework, 8, 260, 22, 13, "RB Early Bastian"],
           [:celestine, 10, 304, 20, 22, "RB Early Celestine"], [:harlan, 11, 324, 22, 18, "RB Early Harlan"]].freeze

  def w_rb23
    EARLY.each do |id, chapter, map, x, y, name|
      $game_variables[102] = chapter
      w_jump(map, x, y)
      ev = $game_map.events.values.find { |e| e.name == name }
      if !ev || ev.character_name.to_s.empty?
        log("RESULT EARLY #{id}: FAILED, #{ev ? "#{name} isn't showing" : "no #{name}"} on map #{map} in Chapter #{chapter}")
        next
      end
      Act1.snap("early_#{id}")
      w_scene("Early #{id}", use: name, anchor: [map, x, y], limit: 60000) { Prismfall::EarlyFaces.fought?(id) }
      w_settle
      left = $game_map.events.values.select { |e| e.name.start_with?("RB Early") && !e.character_name.to_s.empty? }.map(&:name)
      log("RESULT EARLY #{id}: #{Prismfall::EarlyFaces.result(id).inspect}, still standing: #{left.inspect}")
      Act1.snap("early_#{id}_after")
    end
  end
end
