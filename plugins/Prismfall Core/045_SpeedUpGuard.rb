#===============================================================================
# Prismfall Core - 045 Speed-Up Guard for Advanced Animations
#-------------------------------------------------------------------------------
# Whenever an Advanced Animation (017_AdvancedAnimations.rb), Sakuga fight
# (025_SakugaCombatEngine.rb), or Story CG (022_RebootAnimations_And_StoryCG.rb)
# plays, automatically turn off active speed-up / fast-forward so the player
# experiences the choreography at intended 1x timing:
#   1. Web playtest (mkxp-z_libretro / Nostalgist): emits stdout sentinel
#      "[PF_ANIM_LOCK:1]" / "[PF_ANIM_LOCK:0]" which immediately toggles
#      RetroArch Fast-Forward OFF if active and blocks Space/L fast-forward
#      until the animation finishes.
#   2. Desktop mkxp-z / Essentials: clamps boosted Graphics.frame_rate back to
#      normal (40 or $EliteBattleTargetFramerate) and disables common Essentials
#      speed-up globals ($speed_up / $GameSpeed) for the duration of the scene,
#      restoring them cleanly in ensure.
#===============================================================================
module Prismfall
  module SpeedUp
    @lock_depth = 0
    @saved_frame_rate = nil
    @saved_game_speed = nil
    @saved_speed_up = nil

    def self.locked?
      return @lock_depth > 0
    end

    def self.emit_host_signal(locked)
      begin
        $stdout.puts(locked ? "[PF_ANIM_LOCK:1]" : "[PF_ANIM_LOCK:0]")
        $stdout.flush
      rescue StandardError
        nil
      end
    end

    def self.lock!
      @lock_depth += 1
      return if @lock_depth > 1

      # 1. Notify WebAssembly / Nostalgist host to turn off RetroArch Fast-Forward
      emit_host_signal(true)

      # 2. Clamp any desktop/Essentials boosted framerate or speed-up toggle
      if defined?(Graphics) && Graphics.respond_to?(:frame_rate) && Graphics.respond_to?(:frame_rate=)
        cur_fps = Graphics.frame_rate.to_i
        target_fps = (defined?($EliteBattleTargetFramerate) && $EliteBattleTargetFramerate.to_i > 0) ?
                     $EliteBattleTargetFramerate.to_i : 40
        if cur_fps > [target_fps, 60].max
          @saved_frame_rate = cur_fps
          Graphics.frame_rate = target_fps rescue nil
        end
      end

      if defined?($GameSpeed) && $GameSpeed.is_a?(Numeric) && $GameSpeed > 0
        @saved_game_speed = $GameSpeed
        $GameSpeed = 0
      end
      if defined?($speed_up) && $speed_up
        @saved_speed_up = $speed_up
        $speed_up = false
      end
    end

    def self.unlock!
      return if @lock_depth <= 0
      @lock_depth -= 1
      return if @lock_depth > 0

      if @saved_frame_rate && defined?(Graphics) && Graphics.respond_to?(:frame_rate=)
        Graphics.frame_rate = @saved_frame_rate rescue nil
        @saved_frame_rate = nil
      end
      if !@saved_game_speed.nil?
        $GameSpeed = @saved_game_speed
        @saved_game_speed = nil
      end
      if !@saved_speed_up.nil?
        $speed_up = @saved_speed_up
        @saved_speed_up = nil
      end

      emit_host_signal(false)
    end

    def self.with_normal_speed
      lock!
      begin
        return yield
      ensure
        unlock!
      end
    end
  end
end

# Hook into Prismfall::AdvancedAnimations::Engine lifecycle (covers ALL
# 017_AdvancedAnimations.rb + 025_SakugaCombatEngine.rb choreography!)
EventHandlers.add(:on_game_map_setup, :prismfall_speedup_guard_install, proc {
  Prismfall::SpeedUp.install_hooks!
}) if defined?(EventHandlers)

module Prismfall
  module SpeedUp
    @hooks_installed = false

    module EngineSpeedUpHook
      def initialize(*args, **kwargs, &block)
        @__pf_speedup_locked = true
        Prismfall::SpeedUp.lock!
        begin
          super
        rescue StandardError
          if @__pf_speedup_locked
            @__pf_speedup_locked = false
            Prismfall::SpeedUp.unlock!
          end
          raise
        end
      end

      def dispose
        begin
          super
        ensure
          if @__pf_speedup_locked
            @__pf_speedup_locked = false
            Prismfall::SpeedUp.unlock!
          end
        end
      end
    end

    def self.install_hooks!
      return if @hooks_installed
      @hooks_installed = true

      if defined?(Prismfall::AdvancedAnimations::Engine)
        eng = Prismfall::AdvancedAnimations::Engine
        eng.prepend(EngineSpeedUpHook) if !eng.ancestors.include?(EngineSpeedUpHook)
      end

      if defined?(Prismfall::StoryCG)
        scg = Prismfall::StoryCG
        [:play, :play_raw, :play_sequence, :play_for_chapter].each do |meth|
          orig = :"__pf_speedup_orig_#{meth}"
          next if !scg.respond_to?(meth) || scg.respond_to?(orig)
          scg.singleton_class.class_eval do
            alias_method orig, meth
            define_method(meth) do |*args, **kwargs, &block|
              Prismfall::SpeedUp.with_normal_speed { send(orig, *args, **kwargs, &block) }
            end
          end
        end
      end
    end
  end
end

# Also install immediately at script-load end if Cutscenes already loaded
Prismfall::SpeedUp.install_hooks! if defined?(Prismfall::AdvancedAnimations::Engine)
