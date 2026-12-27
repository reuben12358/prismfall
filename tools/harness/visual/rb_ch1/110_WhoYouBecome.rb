#===============================================================================
# The decisions of Acts I to III in the real engine (Claude, 2026-12-23; design/WHO_YOU_BECOME.md, Core 085,
# story_zzz_who_you_become.py): the moths, Verdance's third answer, Kyogre, the throne, who comes in Chapter 16, and the
# people who bring it up, one still per line. Loaded by 010_RebootCh1Walk.rb when RB_WYB is set: RB_WYB=1|2|3 is which
# answer to give everywhere (the first, second or third).
#   RB_WYB=1 RB_BLIND=1 ACT1_FROM=rb23 ACT1_UNTIL=rb23 ACT1_FAST=300 RUN=<engine copy> \
#     bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
#===============================================================================
class << DemoRun
  WYB = ENV["RB_WYB"].to_i.clamp(1, 3) - 1
  WYB_SAID = { :tessa_ch2 => [:ledger, :ambush, :ledger][WYB], :ch1_tide_stone => :deal, :ch2_moths => [:them, :proof, :tamsin][WYB], :ch4_lumen_split => [:hold_square, :rush_vault, :hold_square][WYB],
               :ch6_mirefen_strike => [:strike, :convoy, :third_road][WYB], :ch8_reids_bridge => [:turn_in, :let_cross, :cover][WYB], :ch9_siege => [:gates, :vault, :juno][WYB],
               :ch10_standoff => [:astrid, :hollis, :mediate][WYB], :ch10_mila_split => [:save_frostwick, :stop_solis, :reid_returns][WYB], :ch10_kyogre => [:sea, :sleep, :stay][WYB],
               :ch12_throne => [:harlan, :plate, :zygarde][WYB], :ch12_ruin_ponr => :canon }.freeze
  # name, chapter, step (variable, value), map, where to stand, how it starts (nil: by itself; [x, y]: walk there; "name": talk), the answers it asks for
  WYB_SCENES = [
    [:moths,   2, [151, 4], 130, 9, 13, nil, [:ch2_moths], ["Go to the moths.", "Follow the cart.", "Wake Tamsin, and go up there with her."]],
    [:call,    9, [158, 0], 680, 3, 3, nil, [], []],
    [:siege,   9, [158, 1], 280, 46, 53, [46, 50], [:ch9_siege], ["Hold the Market Gates", "Hold the Rootdeep Vault", "It's your town, Juno"]],
    [:perrin, 10, nil, 280, 52, 45, "RB Perrin", [], []],
    [:kyogre, 10, [159, 2], 308, 16, 24, [16, 22], [:ch10_kyogre, :ch10_mila_split], ["Ride the sled-run", "Open the sea wall.", "Put it back to sleep.", "Put out the lamps. Everybody off the ice."]],
    [:skipper, 11, nil, 730, 30, 28, "RB Rimeholt Skipper", [], []],
    [:throne, 12, [161, 1], 349, 13, 21, [13, 18], [:ch12_throne, :ch12_ruin_ponr], ["Harlan.", "The Plate.", "Zygarde."]],
    [:anja,   13, [162, 1], 363, 28, 10, "RB Anja (Cragholm)", [], []],
    [:gran,   13, [162, 1], 363, 20, 10, "RB Mila's Grandmother (Cragholm)", [], []],
    [:rook,   15, nil, 400, 60, 37, "RB Rook (Cogsworth)", [], []],
    [:brann,  16, [165, 3], 433, 11, 12, nil, [], []],
    [:tamsin, 17, [166, 1], 440, 28, 20, "RB Tamsin (Gloaming)", [], []],
    [:ilsa,   19, nil, 893, 54, 23, "RB Ilsa (Coronation Road)", [], []]
  ].freeze

  def w_rb23
    only = ENV["RB_WYB_ONLY"].to_s.split(",").map(&:to_sym)
    Act1.every_line = true
    WYB_SCENES.each do |id, chapter, st, map, x, y, start, asks, picks|
      next if !only.empty? && !only.include?(id)
      $player.badges.each_index { |i| $player.badges[i] = i < chapter - 1 }
      WYB_SAID.each { |k, v| Prismfall::Narrative.store[:choices][k] = v }
      asks.each { |k| Prismfall::Narrative.store[:choices].delete(k) }
      $game_self_switches.instance_variable_get(:@data).delete_if { |k, _v| k[0] == map }
      $game_variables[102] = chapter
      (150..170).each { |v| $game_variables[v] = [0, $game_variables[v].to_i].max }
      $game_variables[st[0]] = st[1] if st
      want = picks[id == :kyogre ? WYB + 1 : WYB]
      ENV["RB_PICK"] = [want, (picks[0] if id == :kyogre)].compact.map { |s| Regexp.escape(s) }.join("|")
      n = Act1.lines.to_i                         # before the jump: some scenes start by themselves
      w_jump(map, x, y)
      $game_map.need_refresh = true
      w_run(60, 1) { false }
      Act1.snap("#{WYB + 1}_#{id}_before")
      case start
      when String
        ev = $game_map.events.values.find { |e| e.name == start }
        if !ev || ev.character_name.to_s.empty?
          log("RESULT WYB #{id}: nobody there (#{start})")
          next
        end
        w_scene("WYB #{id}", use: start, anchor: [map, x, y], limit: 90000) { $game_self_switches[[map, ev.id, "B"]] }
      when Array then w_scene("WYB #{id}", at: start, anchor: [map, x, y], limit: 90000) { $game_variables[st[0]] > st[1] }
      else w_run(30000, 1) { Act1.lines.to_i > n && !$game_system.map_interpreter.running? && !$game_temp.message_window_showing }
      end
      w_settle
      Act1.snap("#{WYB + 1}_#{id}_after")
      log("RESULT WYB #{id}: #{Act1.lines.to_i - n} lines, said #{asks.to_h { |k| [k, Prismfall::Choices.get(k)] }.inspect}, chapter #{$game_variables[102]}, map #{$game_map.map_id}")
    end
  end
end

module Act1
  class << self; attr_accessor :every_line, :lines; end
end

# one still per line of dialogue, once it's drawn, and one per box of choices
alias wyb_pbMessageDisplay pbMessageDisplay unless defined?(wyb_pbMessageDisplay)
def pbMessageDisplay(msgwindow, message, *args, &block)
  Act1.lines = Act1.lines.to_i + 1
  Act1.snap_next_say = true if Act1.every_line
  return wyb_pbMessageDisplay(msgwindow, message, *args, &block)
end
