#===============================================================================
# The Festival's web in the real engine (Claude, 2026-12-23; design/FESTIVAL_WEB.md, Core 082-084): who walks onto the ring, what they
# say, Harlan and the last pieces of Zygarde, and the crown. One still per line, and a few while they walk. Battles are won by the
# walker. Loaded by 010_RebootCh1Walk.rb when RB_WEB is set: RB_WEB=1 (looks after everybody), 2 (does the sums), 3 (leaves it to them).
#   RB_WEB=2 RB_NOSAVE=1 RB_BLIND=1 ACT1_FROM=rb23 ACT1_UNTIL=rb23 ACT1_FAST=300 RUN=<engine copy> \
#     bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
# The histories are the first, second and fourth of tools/audit/festival_web.rb.
#===============================================================================
class << DemoRun
  WEB_KEYS = %i[ch1_tide_stone ch2_moths ch4_lumen_split ch6_mirefen_strike ch8_reids_bridge ch9_siege ch10_standoff ch10_mila_split ch10_kyogre ch11_broadcast ch12_throne ch15_roman_deal].freeze
  WEB_SAID = [%i[deal them hold_square third_road cover gates mediate reid_returns sea spare harlan backs_orin],
              %i[turned_in proof rush_vault convoy turn_in vault hollis stop_solis sleep all plate clean],
              %i[deal tamsin hold_square strike let_cross juno astrid save_frostwick stay mila zygarde backs_orin]].freeze

  def w_rb23
    n = ENV["RB_WEB"].to_i.clamp(1, 3) - 1
    Act1.every_line = true
    c = Prismfall::Narrative.store[:choices]
    WEB_KEYS.zip(WEB_SAID[n]).each { |k, v| c[k] = v }
    c[:ch12_ruin_ponr] = :canon
    c[:ch18_front] = :hold_line if n == 1
    Prismfall::Tipping::OFFERS.each_key { |k| c[k] = :left }
    Prismfall.state.narrative.delete(:festival_web)
    $player.badges.each_index { |i| $player.badges[i] = true }
    $game_variables[102] = 19
    $game_variables[168] = 1
    d = Prismfall::FestivalWeb.draw
    log("RESULT WEB #{n + 1}: #{d[:foes].inspect} #{d[:why].map { |w, y| "#{w}:#{y[:deed]}" }.join(' ')}")
    w_jump(495, 25, 17)
    w_scene("WEB the bench", use: "RB Harlan (Processional Plaza)", anchor: [495, 25, 17], limit: 60000) { Act1.lines.to_i > 5 }
    w_settle
    4.times do |i|
      w_jump(491, 12, 17)
      done = proc { $game_variables[168] > i + 1 }
      label = "WEB round #{i + 1}, #{d[:foes][i]}"
      w_try(label, done) do
        w_drive(label, 120000) { { [12, 17] => [:touch, 8] } }       # the ring is a strip across the carpet: step up onto it
        w_settle
        w_wait(label, 120000, &done)
      end
      w_settle
      Act1.snap("after_round_#{i + 1}")
      log("RESULT WEB round #{i + 1}: V168 #{$game_variables[168]}, standing at #{$game_player.x},#{$game_player.y}, chapter #{$game_variables[102]}")
      break if i == 3
    end
  end
end

module Act1
  class << self; attr_accessor :every_line, :lines; end
end

# one still per line of dialogue, once it's drawn; one every few frames while somebody walks on or off
alias web_pbMessageDisplay pbMessageDisplay unless defined?(web_pbMessageDisplay)
def pbMessageDisplay(msgwindow, message, *args, &block)
  Act1.lines = Act1.lines.to_i + 1
  Act1.snap_next_say = true if Act1.every_line
  return web_pbMessageDisplay(msgwindow, message, *args, &block)
end

module Prismfall::FestivalWeb::Floor
  class << self
    alias web_go go unless method_defined?(:web_go)
    def go(routes)
      Act1.snap("walk_start")
      ret = web_go(routes)
      Act1.snap("walk_end")
      return ret
    end
  end
end
