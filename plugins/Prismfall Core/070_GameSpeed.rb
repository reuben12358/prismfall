#===============================================================================
# Prismfall - speed-up (Claude, 2026-12-22; design/QOL_RESEARCH.md)
#
# The most asked-for fan-game convenience: press W (the R button) to run the game at x2 (or x3, x4: Options, "Speed-up")
# and press it again for normal speed. Off in Options means the key does nothing.
#
# Essentials v21 times everything (walking, text, animations, battle) by System.uptime rather than by counting frames,
# so raising the frame rate does nothing. This gives the game a clock of its own that runs faster while speed-up is on.
# It never goes backwards and it matches the real clock whenever speed-up is off.
# What keeps real time:
#   play time on the save and Trainer Card       (a sped-up hour is still an hour played)
#   a timed choice (Core 029)                   (the seconds you have to answer are real seconds)
#   a locked scene (Core 045 SpeedUp.lock!)      (choreographed animations and story CGs play at 1x)
#   music and sound                             (they are not timed by this clock)
# Scenes that count frames (EBDX's battle animations) speed up with the frame rate, which goes up by the same factor
# while speed-up is on; Core 045 already brings it back to normal for a locked scene.
#===============================================================================
module Prismfall
  module GameSpeed
    SPEEDS = [1, 2, 3, 4].freeze   # Options index: 0 is Off
    DEFAULT = 1                    # x2
    MAX_FRAME_RATE = 240
    @fast = false
    @hold = 0
    @last = nil
    @clock = nil

    class << self
      attr_reader :fast

      def setting
        return DEFAULT if !$PokemonSystem || !$PokemonSystem.respond_to?(:pf_speed_up)
        return $PokemonSystem.pf_speed_up.to_i.clamp(0, SPEEDS.length - 1)
      end

      def factor
        return 1 if !@fast || @hold > 0
        return 1 if defined?(Prismfall::SpeedUp) && Prismfall::SpeedUp.locked?
        return SPEEDS[setting]
      end

      def toggle!
        @fast = setting > 0 && !@fast
        frames!
        return @fast
      end

      def off!
        @fast = false
        frames!
      end

      # EBDX and older scenes count frames instead of seconds; they speed up with the frame rate.
      def frames!
        return if !defined?(Graphics) || !Graphics.respond_to?(:frame_rate=)
        if @fast
          @base_rate ||= Graphics.frame_rate.to_i
          Graphics.frame_rate = [@base_rate * SPEEDS[setting], MAX_FRAME_RATE].min
        elsif @base_rate
          Graphics.frame_rate = @base_rate
          @base_rate = nil
        end
      rescue StandardError
        nil
      end

      # Real time in, the game's time out. Called on every System.uptime read.
      def advance(real)
        @last ||= real
        @clock ||= real
        @clock += (real - @last) * factor if real > @last
        @last = real
        return @clock
      end

      # Runs the block at 1x (a timed choice).
      def real_time
        @hold += 1
        return yield
      ensure
        @hold -= 1
      end

      def key_pressed?
        return false if !Input.trigger?(Input::AUX2)
        return false if Input.respond_to?(:text_input) && Input.text_input
        return true
      end
    end
  end
end

module System
  class << self
    alias pf_real_uptime uptime unless method_defined?(:pf_real_uptime)
    def uptime
      return Prismfall::GameSpeed.advance(pf_real_uptime)
    end
  end
end

module Input
  class << self
    alias pf_gs_update update unless method_defined?(:pf_gs_update)
    def update
      pf_gs_update
      Prismfall::GameSpeed.toggle! if Prismfall::GameSpeed.key_pressed?
    end
  end
end

# Play time counts real seconds: the start mark is taken on the real clock and so is every later reading.
class Game_Temp
  alias pf_gs_set_play_mark last_uptime_refreshed_play_time= unless method_defined?(:pf_gs_set_play_mark)
  def last_uptime_refreshed_play_time=(value)
    pf_gs_set_play_mark(value.nil? ? nil : System.pf_real_uptime)
  end
end

class GameStats
  def play_time
    if $game_temp&.last_uptime_refreshed_play_time
      now = System.pf_real_uptime
      @play_time += now - $game_temp.last_uptime_refreshed_play_time
      $game_temp.pf_gs_set_play_mark(now)
    end
    return @play_time
  end
end

# A timed choice gives real seconds.
module Prismfall
  module TimedPrompt
    class << self
      alias pf_gs_ask ask unless method_defined?(:pf_gs_ask)
      def ask(*args, **kw)
        return Prismfall::GameSpeed.real_time { pf_gs_ask(*args, **kw) }
      end
    end
  end
end if defined?(Prismfall::TimedPrompt)

class PokemonSystem
  attr_writer :pf_speed_up
  def pf_speed_up
    return @pf_speed_up.nil? ? Prismfall::GameSpeed::DEFAULT : @pf_speed_up
  end
end

MenuHandlers.add(:options_menu, :pf_speed_up, {
  "name"        => _INTL("Speed-up (W)"),
  "order"       => 86,
  "type"        => EnumOption,
  "parameters"  => [_INTL("Off"), _INTL("x2"), _INTL("x3"), _INTL("x4")],
  "description" => _INTL("How fast the game runs while speed-up is on. Press W to turn it on and off."),
  "get_proc"    => proc { next $PokemonSystem.pf_speed_up },
  "set_proc"    => proc { |value, _scene|
    $PokemonSystem.pf_speed_up = value
    Prismfall::GameSpeed.off! if value == 0
    Prismfall::GameSpeed.frames! if value > 0
  }
})
