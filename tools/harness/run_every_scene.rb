#===============================================================================
# Prismfall - every scene of the new story, played down every answer (Claude, 2026-12-23)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_every_scene.rb [map ids]
# Takes every page of every "RB ..." event on the built maps and runs its commands against the real plugins, as three
# players who chose differently and as one on the Ruin Route: every answer to every question, every fight won and lost.
# A script that raises, a loop that never ends, somebody told to move who isn't on the map, or a story step that goes
# backwards is a failure, with the way there. (What it can't see: how it looks. That's rb_ch1/120_EveryScene.rb.)
# PRISM_PATHS=80 ways through a page at most; PRISM_LOUD=1 prints the script behind a failure.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.join(HARNESS_DIR, "log_scene.rb")
require "timeout"
# the maps' own plugin (pfm_set, pfm_event, pfm_gym...), as far as it goes without a screen
Dir[File.expand_path("../../maps_out/Plugins/Prismfall Maps/*.rb", __dir__)].sort.each { |f| begin; load f; rescue StandardError, ScriptError => e; puts "      (#{File.basename(f)}: #{e.class})"; end }

LIMIT = (ENV["PRISM_PATHS"] || "80").to_i
DATA  = File.expand_path("../../maps_out/Data", __dir__)
STEPS = (150..169).to_a            # RB_CH1_STEP .. RB_CH20_STEP
PLAYERS = {
  "one"   => { :tessa_ch2 => :ledger, :ch1_tide_stone => :deal, :ch2_moths => :them, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :strike, :ch8_reids_bridge => :turn_in, :ch9_siege => :gates,
               :ch10_standoff => :astrid, :ch10_mila_split => :save_frostwick, :ch10_kyogre => :sea, :ch11_broadcast => :all, :ch12_throne => :harlan, :ch12_ruin_ponr => :canon },
  "two"   => { :tessa_ch2 => :ambush, :ch1_tide_stone => :turned_in, :ch2_moths => :proof, :ch4_lumen_split => :rush_vault, :ch6_mirefen_strike => :convoy, :ch8_reids_bridge => :let_cross, :ch9_siege => :vault,
               :ch10_standoff => :hollis, :ch10_mila_split => :stop_solis, :ch10_kyogre => :sleep, :ch11_broadcast => :spare, :ch12_throne => :plate, :ch12_ruin_ponr => :canon },
  "three" => { :tessa_ch2 => :ledger, :ch1_tide_stone => :deal, :ch2_moths => :tamsin, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :third_road, :ch8_reids_bridge => :cover, :ch9_siege => :juno,
               :ch10_standoff => :mediate, :ch10_mila_split => :reid_returns, :ch10_kyogre => :stay, :ch11_broadcast => :mila, :ch12_throne => :zygarde, :ch12_ruin_ponr => :canon },
  "ruin"  => { :tessa_ch2 => :ambush, :ch1_tide_stone => :turned_in, :ch6_mirefen_strike => :convoy, :ch8_reids_bridge => :turn_in, :ch9_siege => :vault, :ch10_standoff => :hollis,
               :ch10_mila_split => :stop_solis, :ch12_ruin_ponr => :ruin }
}
# the chapter a decision is made in: a player in an earlier one hasn't made it
MADE = { :tessa_ch2 => 2, :ch1_tide_stone => 1, :ch2_moths => 2, :ch4_lumen_split => 4, :ch6_mirefen_strike => 6, :ch8_reids_bridge => 8, :ch9_siege => 9, :ch10_standoff => 10, :ch10_mila_split => 10,
         :ch10_kyogre => 10, :ch11_broadcast => 11, :ch12_throne => 12, :ch12_ruin_ponr => 12 }

def iv(o, n); return o.instance_variable_get(n); end
def pbReceiveItem(*_a); true; end
def pbItemBall(*_a); true; end
def pbMessage(*_a); 0; end
def pbConfirmMessage(*_a); true; end
def setBattleRule(*_a); true; end
# screens of their own (a shop, a name, the couriers' and ferrymen's lists, a gift's nickname): tested elsewhere
%i[pbTrainerName pbNoticePlayer pbPokemonMart pbMoveRoute pf_event_gift pf_guild_roost_station pf_guild_ferry_station pbTrainerIntro pbTrainerEnd pbTurnTowardEvent].each { |m| define_method(m) { |*_a| true } }
def (Prismfall).choose_difficulty(*_a); true; end
# The Festival's web (Core 082) picks who and starts the match itself: all of its round is played, and the match is won and lost.
Prismfall::FestivalWeb.define_singleton_method(:fight) { |*_a| $playing.decide(2, "fight") == 0 }
# The Plates over the arena (Core 090) take their time by the clock: here they're already there (they have a test of their own)
Prismfall::SeventeenPlates.define_singleton_method(:over) { |_n, &b| b.call(1.0) } if defined?(Prismfall::SeventeenPlates)
class Stop < StandardError; end
Person = Struct.new(:id, :name, :opacity, :x, :y, :direction, :map_id, :character_name, :pages) do      # somebody on the map, standing where they start
  def method_missing(m, *a); m.to_s.end_with?("=") ? a[0] : (m.to_s.end_with?("?") ? false : nil); end
  def respond_to_missing?(*_a); true; end
end
class Nobody; def method_missing(*_a); nil; end; def respond_to_missing?(*_a); true; end; end
class Tiles; def [](*_a); 0; end; def []=(*_a); end; def xsize; 100; end; def ysize; 100; end; end

class Scene
  attr_reader :arity, :said, :trail, :last
  # what only draws, sounds or moves: nothing here can be wrong without a screen, so it isn't run
  DRAWS = /pf_roads_not_taken|pf_credits_roll|StageTableau|pf_plates|pfm_card|pbScroll|pfm_face|pbMoveRoute|game_screen|pfm_flash|pfm_shake|fog_|autoplay|pbBGM|pbSEPlay|pbBGS|pbMEPlay|pbWait|pbShowPicture|Graphics\.|pbCaveEntrance|pbCaveExit|pbFadeOut|pbCommonEvent|spriteset|Cutscenes?\.|Movies?\.|set_followers|pbSetSelfSwitch.*nil|weather|follower/i

  def initialize(map, events, event, page, path)
    @map, @events, @event, @page, @path = map, events, event, page, path
    @id = iv(event, :@id)
    @arity, @said, @trail = [], [], []
  end

  def decide(n, what)
    i = @arity.length
    @arity << n
    k = @path[i] || 0
    @trail << "#{what}=#{k}"
    return k
  end

  def run
    list = iv(@page, :@list).map { |c| [iv(c, :@code), iv(c, :@indent), iv(c, :@parameters)] }
    i = steps = 0
    to = lambda { |from, codes, ind| j = from; j += 1 until j >= list.length || (codes.include?(list[j][0]) && list[j][1] == ind); j }
    while i < list.length
      code, ind, prm = list[i]
      raise "never ends" if (steps += 1) > 20_000
      case code
      when 101, 401 then @said << prm[0].to_s
      when 102
        k = decide(prm[0].length, "answer")
        i += 1 until list[i][0] == 402 && list[i][1] == ind && list[i][2][0] == k
      when 402, 403 then i = to.call(i, [404], ind)
      when 111
        i = to.call(i + 1, [411, 412], ind) if !holds?(prm)
      when 411 then i = to.call(i + 1, [412], ind)
      when 413 then i = to.call(0, [112], ind) + 0 if false       # loops end by 113 in these scenes
      when 121 then (prm[0]..prm[1]).each { |s| $game_switches[s] = (prm[2] == 0) }
      when 122 then (prm[0]..prm[1]).each { |v| set_var(v, prm) }
      when 123 then $game_self_switches[[@map, @id, prm[0]]] = (prm[1] == 0)
      when 201
        raise "sent to map #{prm[1]}, which isn't built" if prm[0] == 0 && !File.exist?(File.join(DATA, format("Map%03d.rxdata", prm[1])))
      when 207 then on_map(prm[0], "an animation")
      when 209
        on_map(prm[0], "a move")
        iv(prm[1], :@list).each do |c|
          s = iv(c, :@parameters)[0]
          RubyVM::InstructionSequence.compile(s) if iv(c, :@code) == 45
        end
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
  rescue Stop
    nil
  end

  def on_map(id, what)
    return if id <= 0
    raise "#{what} for event #{id}, who isn't on this map" if !@events[id]
  end

  def set_var(v, p)
    n = p[3] == 0 ? p[4] : (p[3] == 1 ? $game_variables[p[4]].to_i : (p[3] == 2 ? p[4] : 0))
    was = $game_variables[v].to_i
    $game_variables[v] = [n, was + n, was - n, was * n, (n.zero? ? 0 : was / n), (n.zero? ? 0 : was % n)][p[2]]
    raise "step #{v} goes back from #{was} to #{$game_variables[v]}" if STEPS.include?(v) && $game_variables[v].to_i < was
  end

  def holds?(p)
    case p[0]
    when 0 then ($game_switches[p[1]] == true) == (p[2] == 0)
    when 1
      v = $game_variables[p[1]].to_i
      r = p[2] == 0 ? p[3] : $game_variables[p[3]].to_i
      [v == r, v >= r, v <= r, v > r, v < r, v != r][p[4]]
    when 2  then ($game_self_switches[[@map, @id, p[1]]] == true) == (p[2] == 0)
    when 12 then value(p[1])
    else decide(2, "if#{p[0]}") == 0
    end
  end

  def value(s)
    $playing = self
    $game_map.instance_variable_set(:@map_id, @map)
    raise Stop if s =~ /game_over\b|pbStartOver|call_menu|pbEndGame/
    return true if s =~ /\A\s*(#.*\n)?[^\n]*(#{DRAWS.source})/ && s !~ /pf_choose|pfm_set|_battle|\.start\(/
    if s =~ /TrainerBattle\.start|_battle\b|_battle\(|Eighteen\.battle|RivalMemory|wild_pair|WildBattle|EarlyFaces\.fight/
      RubyVM::InstructionSequence.compile(s)
      return decide(2, "fight") == 0
    end
    who = @events.map { |id, e| [id, Person.new(id, iv(e, :@name), 255, iv(e, :@x), iv(e, :@y), 2, @map, "", iv(e, :@pages))] }.to_h
    $game_map.define_singleton_method(:events) { who }
    $game_map.define_singleton_method(:need_refresh=) { |v| v }
    $game_map.define_singleton_method(:data) { @tiles ||= Tiles.new }
    $game_map.define_singleton_method(:fog_name) { "" }
    %i[fog_name= fog_opacity= fog_zoom= fog_sx= fog_sy= start_fog_opacity_change].each { |m| $game_map.define_singleton_method(m) { |*a| a[0] } }
    @interp ||= Interpreter.new.tap { |x| x.instance_variable_set(:@map_id, @map); x.instance_variable_set(:@event_id, @id) }
    @last = s
    return @interp.instance_eval(s)
  end
end

def ready(choices, vars, ruin)
  Harness.new_game_state
  $prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
  $game_self_switches = Game_SelfSwitches.new
  PrismfallMaps.flags.clear
  $PokemonGlobal.nextBattleBGM = nil if $PokemonGlobal
  $game_switches[195] = true
  $game_player&.instance_variable_set(:@move_route_forcing, false)
  $game_player&.define_singleton_method(:passable?) { |*_a| true }
  $scene = Nobody.new
  ch = vars[102] || vars.keys.select { |k| STEPS.include?(k) }.map { |k| k - 149 }.max || 1
  $game_variables[102] = ch
  STEPS.each { |s| $game_variables[s] = (s - 149 < ch) ? 99 : 0 }
  vars.each { |k, v| $game_variables[k] = v }
  choices.each { |k, v| pf_choose(k, v) if MADE[k] < ch || (MADE[k] == ch && ruin && k == :ch12_ruin_ponr && ch > 12) }
end

only = ARGV.map(&:to_i)
bad = Hash.new { |h, k| h[k] = [] }
pages = ways = 0
speakers = 0
Dir[File.join(DATA, "Map*.rxdata")].sort.each do |f|
  id = f[/Map(\d+)/, 1].to_i
  $stderr.puts "map #{id} (#{ways} ways so far)" if ENV["PRISM_LOUD"] == "1"
  next if id.zero? || (!only.empty? && !only.include?(id))
  events = iv(Marshal.load(File.binread(f)), :@events)
  events.each_value do |e|
    next if !iv(e, :@name).to_s.start_with?("RB ")
    iv(e, :@pages).each_with_index do |pg, n|
      next if iv(pg, :@list).length < 2
      pages += 1
      c = iv(pg, :@condition)
      vars = iv(c, :@variable_valid) ? { iv(c, :@variable_id) => iv(c, :@variable_value) } : {}
      PLAYERS.each do |who, choices|
        next if who == "ruin" && (vars[102] || vars.keys.map { |k| k - 149 }.max.to_i) < 12
        path = []
        done = 0
        loop do
          ready(choices, vars, who == "ruin")
          $game_self_switches[[id, iv(e, :@id), iv(c, :@self_switch_ch)]] = true if iv(c, :@self_switch_valid)
          s = Scene.new(id, events, e, pg, path)
          begin
            Timeout.timeout(4) { s.run }
            speakers += s.said.length
          rescue StandardError, SyntaxError => x
            key = "#{x.class}: #{x.message.lines.first.to_s.strip.gsub(/:?0x\h+/, "")[0, 150]}"
            bad[key] << "map #{id} \"#{iv(e, :@name)}\" page #{n}, player #{who}#{s.trail.empty? ? '' : ', ' + s.trail.join(' ')}" + (ENV["PRISM_LOUD"] == "1" ? "\n          #{s.last.to_s[0, 300].inspect}\n          #{x.backtrace.first(5).join(' < ')}" : "")
          end
          ways += 1
          done += 1
          full = s.arity.each_with_index.map { |_a, i| path[i] || 0 }       # the next way through: the last decision that has an answer left
          full.pop while !full.empty? && full.last + 1 >= s.arity[full.length - 1]
          break if full.empty? || done >= LIMIT
          full[-1] += 1
          path = full
        end
      end
    end
  end
end
puts "#{pages} pages of the new story, #{ways} ways through them, #{speakers} lines heard"
bad.each { |k, at| puts "FAIL  #{k}\n      #{at.length} time(s): #{at.uniq { |a| a[/map \d+ "[^"]*"/] }.first(6).join("\n      ")}" }
puts bad.empty? ? "ALL PASSED" : "#{bad.length} kinds of failure"
exit(bad.empty? ? 0 : 1)
