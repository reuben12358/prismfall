#===============================================================================
# Prismfall Cutscenes - 025 Sakuga Combat Engine v2 & Live-Map Choreography
#-------------------------------------------------------------------------------
# Extends Prismfall::AdvancedAnimations::Engine (017_AdvancedAnimations.rb) with
# true Gen-5 B2W2 / Rejuvenation V14 anime "sakuga" combat choreography:
#   - BattlerActor: Live animated Gen-5 B2W2 Pokémon battle sprites
#     (Graphics/EBDX/Battlers/Front/<dex>.png) grounded with dynamic contact
#     shadows & full 12-Principles combat physics:
#       * windup_crouch!  (squash/stretch + recoil pull + charge glow anticipation)
#       * lunge_strike!   (parabolic leap + body tilt + colored afterimages)
#       * knockback_slide! (recoil tilt + dust skid + hit-stop impact)
#       * fire_projectile! (windup -> recoil -> frame-by-frame traveling VFX -> hit)
#       * clash_exchange!  (synchronized mid-arena parry lock + 3 spark bursts)
#   - anime_cutin!: 100% opaque horizontal widescreen cinematic cut-in bar using
#     crisp high-res Graphics/EBDX/VS/<NAME>.png busts (ZERO transparent floating
#     portraits over floor tiles!)
#   - True 2-frame high-contrast anime impact frames (impact_frame!)
#   - Sleek outer-border-only pixel radial speedlines (speedlines!)
#   - Instant Amenotejikara / Illusion Substitution Swap (substitution_swap!)
#   - Sculpted top-lit RPG Maker stone impact craters (stamp_ground_scar)
#   - Hollow-core rising energy wisp auras (attach_aura)
#   - 100% pure non-vocal SFX only (no spoken voice/text clips).
#
# Flagship Sequences:
#   1) play_ch17_nyx_vs_meridian_sakuga (Map 433 — Underveil Hall of Whispers)
#      Nyx Calloway (animated Weavile + Zoroark Illusion Swap) vs. Meridian
#      Breacher Captain (Collar-Overclocked Golurk), paced 1 tempo slower for
#      crystal-clear weight, anticipation, and readability.
#   2) play_k5_overdrive_anim_1 & play_k5_overdrive_anim_2 (Map 485 / Map 482)
#      Kestrel Act 5 Live-Map Unbound Awakening featuring 6 Mega-Resonance Poké
#      Ball orbs projecting animated Battle-Sprite echoes of his 6 Mega aces
#      in a hex formation, violent gauntlet overload -> Shatter CG -> Unbound
#      awakening with crisp EBDX/VS/KESTREL_OVERDRIVE.png anime cut-in!
#===============================================================================

module Prismfall
  module AdvancedAnimations
    class MapActor
      def set_tile(tx, ty)
        @tx = tx.to_f
        @ty = ty.to_f
        sync_screen_pos
      end
    end

    #===========================================================================
    # BattlerActor — Live Animated Gen-5 B2W2 Pokémon Combat Actor
    # Renders multi-frame Graphics/EBDX/Battlers/Front/<dex>.png sheets on the
    # live overworld tilemap with grounded contact shadow + 12-Principles
    # sakuga physics (squash/stretch, body tilt, parabolic leaps, recoil, glow).
    #===========================================================================
    class BattlerActor
      attr_reader :id, :tx, :ty, :sprite, :dex
      attr_accessor :visible, :opacity, :off_x, :off_y, :mirror, :scale,
                    :anim_fps, :blend_type, :shadow_visible

      def initialize(engine, id, dex:, tx:, ty:, scale: 0.72, mirror: false,
                     z_bias: 0, anim_fps: 24.0, foot_pad: nil, opacity: 255,
                     blend: :normal, shadow: true, tone: nil, color: nil)
        @engine         = engine
        @id             = id
        @dex            = dex.to_s
        @tx             = tx.to_f
        @ty             = ty.to_f
        @scale          = scale.to_f
        @mirror         = !!mirror
        @z_bias         = z_bias
        @anim_fps       = anim_fps.to_f
        @off_x          = 0.0
        @off_y          = 0.0
        @jump_y         = 0.0
        @visible        = true
        @opacity        = opacity.to_f
        @shadow_visible = shadow
        @sq_x           = 1.0
        @sq_y           = 1.0
        @angle          = 0.0
        @frame_acc      = 0.0
        @frame_idx      = 0

        @move_task      = nil
        @hop_task       = nil
        @tremble_task   = nil
        @crouch_task    = nil
        @squash_task    = nil
        @tilt_task      = nil
        @color_flash    = nil
        @base_color     = color ? color.clone : nil

        path = "Graphics/EBDX/Battlers/Front/#{@dex}.png"
        @bmp = engine.cached_bitmap(path)
        @ch  = @bmp.height
        @cw  = @ch
        @n_frames = [@bmp.width / [@cw, 1].max, 1].max

        # Grounded contact shadow ellipse locked directly beneath the Pokémon's feet
        @shadow_sp = Sprite.new(engine.actor_vp)
        @shadow_sp.bitmap = engine.sakuga_shadow_bitmap
        @shadow_sp.ox = @shadow_sp.bitmap.width / 2
        @shadow_sp.oy = @shadow_sp.bitmap.height / 2
        @shadow_sp.z  = 9 # strictly above floor craters (z=8), below every actor

        @sprite = Sprite.new(engine.actor_vp)
        @sprite.bitmap = @bmp
        @sprite.ox = @cw / 2
        fpad = foot_pad.nil? ? default_foot_pad(@dex) : foot_pad.to_i
        @sprite.oy = @ch - fpad
        @sprite.blend_type = { :add => 1, :sub => 2, :normal => 0 }[blend] || 0
        @sprite.tone = tone.clone if tone
        @sprite.color = @base_color.clone if @base_color
        @sprite.src_rect.set(0, 0, @cw, @ch)
        sync_screen_pos
      end

      def default_foot_pad(dex_str)
        case dex_str
        when "461"   then 1   # Weavile
        when "571"   then 5   # Zoroark
        when "623"   then 2   # Golurk
        when "539"   then 2   # Sawk
        when "448"   then 0   # Lucario
        when "068"   then 0   # Machamp
        when "057"   then 4   # Primeape
        when "437"   then 16  # Bronzong (hovering bronze bell)
        when "475"   then 1   # Gallade
        when "609"   then 12  # Chandelure (hovering chandelier)
        when "229"   then 3   # Houndoom
        when "282_1" then 6   # Mega Gardevoir
        when "282"   then 3   # Gardevoir
        when "445"   then 1   # Garchomp
        when "149"   then 1   # Dragonite
        when "359_1" then 2   # Mega Absol
        when "212_1" then 1   # Mega Scizor
        when "373_1" then 22  # Mega Salamence (airborne hover)
        when "065_1" then 1   # Mega Alakazam
        when "303_1" then 1   # Mega Mawile
        when "475_1" then 13  # Mega Gallade
        else 3
        end
      end

      def set_tile(tx, ty)
        @tx = tx.to_f
        @ty = ty.to_f
        sync_screen_pos
      end

      def set_dir(dir)
        case dir
        when :right then @mirror = true
        when :left  then @mirror = false
        end
      end

      def face_toward(target_tx)
        dx = target_tx.to_f - @tx
        return if dx.abs < 0.08
        @mirror = (dx > 0.0)
      end

      def moving?; !@move_task.nil?; end
      def clip_done?; true; end

      def move_to(tx2, ty2, duration:, walk: false, dir: nil, ease: :out_cubic, arc_h: 0.0)
        if dir
          set_dir(dir)
        else
          face_toward(tx2)
        end
        @move_task = {
          :x0 => @tx, :y0 => @ty, :x1 => tx2.to_f, :y1 => ty2.to_f,
          :t => 0.0, :dur => [duration.to_f, 0.001].max, :ease => ease, :arc_h => arc_h.to_f
        }
      end

      def hop(height: 16, duration: 0.30)
        @hop_task = { :h => height.to_f, :t => 0.0, :dur => [duration.to_f, 0.001].max }
      end

      def tremble(duration: 0.50, amp: 3.0, freq: 48.0)
        @tremble_task = { :t => 0.0, :dur => [duration.to_f, 0.01].max, :amp => amp.to_f, :freq => freq.to_f }
      end

      def crouch_to(target_off_y, duration: 0.28)
        @crouch_task = { :y0 => @off_y.to_f, :y1 => target_off_y.to_f, :t => 0.0, :dur => [duration.to_f, 0.01].max }
      end

      def squash_to(sx, sy, duration: 0.16, ease: :out_cubic)
        if duration <= 0.001
          @sq_x = sx.to_f
          @sq_y = sy.to_f
          @squash_task = nil
        else
          @squash_task = {
            :x0 => @sq_x, :y0 => @sq_y, :x1 => sx.to_f, :y1 => sy.to_f,
            :t => 0.0, :dur => duration.to_f, :ease => ease
          }
        end
      end

      def tilt_to(deg, duration: 0.14, ease: :out_cubic)
        if duration <= 0.001
          @angle = deg.to_f
          @tilt_task = nil
        else
          @tilt_task = {
            :a0 => @angle, :a1 => deg.to_f,
            :t => 0.0, :dur => duration.to_f, :ease => ease
          }
        end
      end

      def flash_color(r, g, b, a = 190, duration: 0.20)
        a = [a, 70].min if @engine.photosensitive?
        @color_flash = { :col => [r, g, b, a], :t => 0.0, :dur => [duration.to_f, 0.01].max }
        @sprite.color.set(r, g, b, a)
      end

      def screen_pos
        sx, sy = @engine.tile_to_screen(@tx, @ty)
        hop_y = 0.0
        if @hop_task
          u = @hop_task[:t] / @hop_task[:dur]
          hop_y = -Math.sin(u * Math::PI) * @hop_task[:h]
        end
        arc_y = 0.0
        if @move_task && @move_task[:arc_h] > 0.0
          u = @move_task[:t] / @move_task[:dur]
          arc_y = -Math.sin(u * Math::PI) * @move_task[:arc_h]
        end
        @jump_y = hop_y + arc_y
        tremble_x = 0.0
        if @tremble_task
          raw = Math.sin(@tremble_task[:t] * @tremble_task[:freq]) * @tremble_task[:amp]
          tremble_x = (raw / 2.0).round * 2.0
        end
        return sx + @off_x + tremble_x, sy + @off_y + @jump_y
      end

      def body_center_tile
        # Approximate torso tile position for projectile launch & impact targeting
        return @tx, @ty - (0.45 * @scale)
      end

      def update(dt)
        if dt > 0.0
          # Real Gen-5 B2W2 multi-frame animation playback!
          @frame_acc += dt * @anim_fps
          if @frame_acc >= 1.0
            steps = @frame_acc.to_i
            @frame_acc -= steps
            @frame_idx = (@frame_idx + steps) % @n_frames
            @sprite.src_rect.set(@frame_idx * @cw, 0, @cw, @ch)
          end
        end

        if @move_task
          @move_task[:t] += dt
          u = [@move_task[:t] / @move_task[:dur], 1.0].min
          k = Ease.apply(@move_task[:ease], u)
          @tx = @move_task[:x0] + (@move_task[:x1] - @move_task[:x0]) * k
          @ty = @move_task[:y0] + (@move_task[:y1] - @move_task[:y0]) * k
          if u >= 1.0
            @tx = @move_task[:x1]
            @ty = @move_task[:y1]
            @move_task = nil
          end
        end

        if @hop_task
          @hop_task[:t] += dt
          @hop_task = nil if @hop_task[:t] >= @hop_task[:dur]
        end

        if @tremble_task
          @tremble_task[:t] += dt
          @tremble_task = nil if @tremble_task[:t] >= @tremble_task[:dur]
        end

        if @crouch_task
          @crouch_task[:t] += dt
          u = [@crouch_task[:t] / @crouch_task[:dur], 1.0].min
          @off_y = @crouch_task[:y0] + (@crouch_task[:y1] - @crouch_task[:y0]) * Ease.apply(:out, u)
          @crouch_task = nil if u >= 1.0
        end

        if @squash_task
          @squash_task[:t] += dt
          u = [@squash_task[:t] / @squash_task[:dur], 1.0].min
          k = Ease.apply(@squash_task[:ease], u)
          @sq_x = @squash_task[:x0] + (@squash_task[:x1] - @squash_task[:x0]) * k
          @sq_y = @squash_task[:y0] + (@squash_task[:y1] - @squash_task[:y0]) * k
          @squash_task = nil if u >= 1.0
        end

        if @tilt_task
          @tilt_task[:t] += dt
          u = [@tilt_task[:t] / @tilt_task[:dur], 1.0].min
          k = Ease.apply(@tilt_task[:ease], u)
          @angle = @tilt_task[:a0] + (@tilt_task[:a1] - @tilt_task[:a0]) * k
          @tilt_task = nil if u >= 1.0
        end

        if @color_flash
          @color_flash[:t] += dt
          if @color_flash[:t] >= @color_flash[:dur]
            if @base_color
              @sprite.color = @base_color.clone
            else
              @sprite.color.set(0, 0, 0, 0)
            end
            @color_flash = nil
          else
            u = 1.0 - (@color_flash[:t] / @color_flash[:dur])
            c = @color_flash[:col]
            @sprite.color.set(c[0], c[1], c[2], (c[3] * u).round)
          end
        end

        sync_screen_pos
      end

      def sync_screen_pos
        sx, sy = screen_pos
        @sprite.x       = sx.round
        @sprite.y       = sy.round
        @sprite.z       = sy.round + @z_bias + 4
        @sprite.visible = @visible
        @sprite.opacity = @opacity.round
        @sprite.mirror  = @mirror
        @sprite.zoom_x  = @scale * @sq_x
        @sprite.zoom_y  = @scale * @sq_y
        @sprite.angle   = @angle

        # Ground shadow locked strictly to map tile floor; shrinks smoothly when airborne!
        if @shadow_sp && !@shadow_sp.disposed?
          gx, gy = @engine.tile_to_screen(@tx, @ty)
          air_h = [-(@jump_y + (@off_y < 0 ? @off_y : 0.0)), 0.0].max
          sh_factor = [1.0 - (air_h / 180.0), 0.35].max
          base_w_sc = (@cw / 64.0) * @scale
          @shadow_sp.x = gx.round
          @shadow_sp.y = (gy - 2).round
          @shadow_sp.zoom_x = base_w_sc * sh_factor
          @shadow_sp.zoom_y = base_w_sc * 0.85 * sh_factor
          @shadow_sp.opacity = (@opacity * 0.58 * sh_factor).round
          @shadow_sp.visible = @visible && @shadow_visible
        end
      end

      def dispose
        @shadow_sp.dispose if @shadow_sp && !@shadow_sp.disposed?
        @sprite.dispose if @sprite && !@sprite.disposed?
      end
    end

    # Persistent fading afterimage ghost copy of a MapActor OR BattlerActor!
    class AfterimageGhost
      def initialize(engine, actor, tint:, life: 0.32, start_opacity: 185)
        @engine   = engine
        @life     = [life.to_f, 0.04].max
        @age      = 0.0
        @start_op = start_opacity.to_f
        @tx       = actor.tx.to_f
        @ty       = actor.ty.to_f
        sx_now, sy_now = actor.screen_pos
        gx, gy = engine.tile_to_screen(@tx, @ty)
        @rel_x = sx_now - gx
        @rel_y = sy_now - gy

        src = actor.sprite
        @sp = Sprite.new(engine.actor_vp)
        @sp.bitmap = src.bitmap
        @sp.src_rect.set(src.src_rect.x, src.src_rect.y, src.src_rect.width, src.src_rect.height)
        @sp.ox = src.ox
        @sp.oy = src.oy
        @sp.zoom_x = src.zoom_x
        @sp.zoom_y = src.zoom_y
        @sp.angle  = src.angle
        @sp.mirror = src.mirror
        @sp.blend_type = 1 # additive glow
        @sp.color = tint.clone if tint
        @sp.opacity = start_opacity.round
        @sp.z = [src.z - 2, 12].max
        sync_pos
      end

      def sync_pos
        gx, gy = @engine.tile_to_screen(@tx, @ty)
        @sp.x = (gx + @rel_x).round
        @sp.y = (gy + @rel_y).round
      end

      def update(dt)
        @age += dt
        return true if @age >= @life
        u = @age / @life
        @sp.opacity = (@start_op * ((1.0 - u) ** 1.35)).round
        sync_pos
        false
      end

      def dispose
        @sp.dispose if @sp && !@sp.disposed?
      end
    end

    # Persistent sculpted stone battle crater stamped flat onto the map floor
    class GroundScar
      def initialize(engine, tx, ty, variant: 0, scale: 1.0, opacity: 240)
        @engine = engine
        @tx = tx.to_f
        @ty = ty.to_f
        bmp = engine.cached_bitmap("Graphics/Animations/pf_vfx_sakuga_crater")
        cw = bmp.width / 2
        ch = bmp.height
        @sp = Sprite.new(engine.actor_vp)
        @sp.bitmap = bmp
        @sp.src_rect.set((variant % 2) * cw, 0, cw, ch)
        @sp.ox = cw / 2
        @sp.oy = ch / 2
        @sp.zoom_x = scale.to_f
        @sp.zoom_y = scale.to_f
        @sp.opacity = opacity
        @sp.z = 8 # strictly above tilemap, below shadows (z=9) and actors
        sync_pos
      end

      def sync_pos
        sx, sy = @engine.tile_to_screen(@tx, @ty)
        @sp.x = sx.round
        @sp.y = (sy - 6).round
      end

      def dispose
        @sp.dispose if @sp && !@sp.disposed?
      end
    end

    # Hollow-core rising energy wisp aura locked around an actor's feet
    class AttachedAura
      attr_reader :actor_id

      def initialize(engine, actor_id, row: 0, scale: 1.0, opacity: 180, blend: :normal)
        @engine   = engine
        @actor_id = actor_id
        @row      = row % 2
        @frame    = 0
        @acc      = 0.0
        @sp = Sprite.new(engine.actor_vp)
        bmp = engine.cached_bitmap("Graphics/Animations/pf_vfx_sakuga_aura")
        @cw = bmp.width / 4
        @ch = bmp.height / 2
        @sp.bitmap = bmp
        @sp.ox = @cw / 2
        @sp.oy = @ch - 14
        @sp.zoom_x = scale.to_f
        @sp.zoom_y = scale.to_f
        @sp.blend_type = (blend == :add) ? 1 : 0
        @sp.opacity = engine.photosensitive? ? [opacity, 115].min : opacity
        sync
      end

      def sync
        a = @engine.actor(@actor_id)
        if !a || !a.visible
          @sp.visible = false
          return
        end
        @sp.visible = true
        sx, sy = a.screen_pos
        @sp.x = sx.round
        @sp.y = (sy + 2).round
        @sp.z = [a.sprite.z - 1, 10].max
        @sp.src_rect.set(@frame * @cw, @row * @ch, @cw, @ch)
      end

      def update(dt)
        @acc += dt
        if @acc >= 0.065
          @acc -= 0.065
          @frame = (@frame + 1) % 4
        end
        sync
      end

      def dispose
        @sp.dispose if @sp && !@sp.disposed?
      end
    end

    # Sakuga v2 Combat Engine Extensions mixed cleanly into Engine
    module SakugaExtensions
      def sakuga_init_if_needed
        return if @sakuga_ready
        @sakuga_ready  = true
        @sakuga_ghosts = []
        @sakuga_scars  = []
        @sakuga_auras  = {}
        @sakuga_spd_on = false
        @sakuga_spd_acc = 0.0
        @sakuga_spd_fi = 0
        @sakuga_shadow_bmp = nil
        @sakuga_spd_sp = Sprite.new(@ui_vp)
        @sakuga_spd_sp.z = 9040 # right under cinema letterbox bars
        @sakuga_spd_sp.visible = false
        @sakuga_spd_sp.blend_type = 1
        @sakuga_impact_sp = Sprite.new(@ui_vp)
        @sakuga_impact_sp.z = 9250
        @sakuga_impact_sp.visible = false
      end

      def sakuga_shadow_bitmap
        sakuga_init_if_needed
        return @sakuga_shadow_bmp if @sakuga_shadow_bmp && !@sakuga_shadow_bmp.disposed?
        # Crisp 2x pixel elliptical dark contact shadow (48x18)
        bmp = Bitmap.new(48, 18)
        cx, cy = 23.5, 8.5
        rx, ry = 21.0, 7.2
        18.times do |y|
          48.times do |x|
            d = Math.hypot((x - cx) / rx, (y - cy) / ry)
            if d <= 0.72
              bmp.fill_rect(x, y, 1, 1, Color.new(8, 8, 16, 210))
            elsif d <= 1.0
              bmp.fill_rect(x, y, 1, 1, Color.new(12, 12, 22, 125))
            end
          end
        end
        @sakuga_shadow_bmp = bmp
      end

      def step_frame(freeze_world = false)
        sakuga_init_if_needed
        sakuga_pre_step
        super(freeze_world)
        sakuga_post_step
      end

      # Sync world-layer sakuga sprites BEFORE render_zoom_snapshot so zoomed frames have ZERO 1-frame lag!
      def sakuga_pre_step
        @sakuga_scars.each(&:sync_pos) if @sakuga_scars
        @sakuga_auras.each_value(&:sync) if @sakuga_auras
        @sakuga_ghosts.each(&:sync_pos) if @sakuga_ghosts
      end

      def sakuga_post_step
        dt = @fixed_dt || 0.033
        if @sakuga_ghosts && !@sakuga_ghosts.empty?
          @sakuga_ghosts.reject! do |g|
            done = g.update(dt)
            g.dispose if done
            done
          end
        end
        @sakuga_scars.each(&:sync_pos) if @sakuga_scars
        @sakuga_auras.each_value { |au| au.update(dt) } if @sakuga_auras
        if @sakuga_spd_on && @sakuga_spd_sp && !@sakuga_spd_sp.disposed?
          @sakuga_spd_acc += dt
          if @sakuga_spd_acc >= 0.06
            @sakuga_spd_acc -= 0.06
            @sakuga_spd_fi = (@sakuga_spd_fi + 1) % 4
            cw = @sakuga_spd_sp.bitmap.width / 2
            ch = @sakuga_spd_sp.bitmap.height / 2
            @sakuga_spd_sp.src_rect.set((@sakuga_spd_fi % 2) * cw, (@sakuga_spd_fi / 2) * ch, cw, ch)
          end
        end
      end

      def dispose
        if @capture_dir && @cues && !@cues.empty?
          begin
            File.open(File.join(@capture_dir, "cues.tsv"), "w") do |f|
              @cues.each do |c|
                f.puts([c["t"], c["kind"], c["name"] || c["species"] || "", c["volume"] || "", c["pitch"] || "", c["sec"] || ""].join("\t"))
              end
            end
          rescue StandardError
            nil
          end
        end
        if @sakuga_ready
          @sakuga_ghosts.each(&:dispose)
          @sakuga_ghosts.clear
          @sakuga_scars.each(&:dispose)
          @sakuga_scars.clear
          @sakuga_auras.each_value(&:dispose)
          @sakuga_auras.clear
          @sakuga_spd_sp.dispose if @sakuga_spd_sp && !@sakuga_spd_sp.disposed?
          if @sakuga_impact_sp && !@sakuga_impact_sp.disposed?
            @sakuga_impact_sp.bitmap.dispose if @sakuga_impact_sp.bitmap && !@sakuga_impact_sp.bitmap.disposed?
            @sakuga_impact_sp.dispose
          end
          @sakuga_shadow_bmp.dispose if @sakuga_shadow_bmp && !@sakuga_shadow_bmp.disposed?
        end
        super
      end

      #-------------------------------------------------------------------------
      # 1) Toggle sleek outer-border-only anime pixel speedlines
      #-------------------------------------------------------------------------
      def speedlines!(active, opacity: 155, color: nil)
        sakuga_init_if_needed
        @sakuga_spd_on = !!active
        if !@sakuga_spd_on
          @sakuga_spd_sp.visible = false
          return
        end
        bmp = cached_bitmap("Graphics/Animations/pf_vfx_sakuga_speedlines")
        @sakuga_spd_sp.bitmap = bmp
        cw = bmp.width / 2
        ch = bmp.height / 2
        @sakuga_spd_sp.src_rect.set(0, 0, cw, ch)
        @sakuga_spd_sp.x = 0
        @sakuga_spd_sp.y = 0
        @sakuga_spd_sp.opacity = photosensitive? ? [opacity, 95].min : opacity
        @sakuga_spd_sp.color = color ? color.clone : Color.new(0, 0, 0, 0)
        @sakuga_spd_sp.visible = true
      end

      #-------------------------------------------------------------------------
      # 2) Spawn a live animated Gen-5 B2W2 BattlerActor Pokémon!
      #-------------------------------------------------------------------------
      def spawn_battler(id, dex:, tx:, ty:, scale: 0.72, mirror: false, z_bias: 0,
                        anim_fps: 24.0, foot_pad: nil, opacity: 255, blend: :normal,
                        shadow: true, tone: nil, color: nil, aura_row: nil)
        sakuga_init_if_needed
        remove_actor(id)
        b = BattlerActor.new(self, id, dex: dex, tx: tx, ty: ty, scale: scale,
                             mirror: mirror, z_bias: z_bias, anim_fps: anim_fps,
                             foot_pad: foot_pad, opacity: opacity, blend: blend,
                             shadow: shadow, tone: tone, color: color)
        @actors[id] = b
        attach_aura(id, row: aura_row, scale: scale * 1.15) if !aura_row.nil?
        b
      end

      # Backwards-compatible follower spawner
      def spawn_pokemon(id, species:, tx:, ty:, dir: :down, scale: 1.0, z_bias: 0, aura_row: nil)
        sakuga_init_if_needed
        sheet = "Followers/#{species.to_s.upcase}"
        a = spawn_actor(id, sheet: sheet, tx: tx, ty: ty, dir: dir,
                        grid: [4, 4], is_charset: true, scale: scale, z_bias: z_bias)
        attach_aura(id, row: aura_row, scale: scale * 0.95) if !aura_row.nil?
        a
      end

      def attach_aura(actor_id, row: 0, scale: 1.0, opacity: 170)
        sakuga_init_if_needed
        detach_aura(actor_id)
        @sakuga_auras[actor_id] = AttachedAura.new(self, actor_id, row: row, scale: scale, opacity: opacity)
      end

      def detach_aura(actor_id)
        return if !@sakuga_auras
        au = @sakuga_auras.delete(actor_id)
        au.dispose if au
      end

      #-------------------------------------------------------------------------
      # 3) Sculpted stone impact crater stamped flat on map floor
      #-------------------------------------------------------------------------
      def stamp_ground_scar(tx, ty, variant: 0, scale: 1.0, opacity: 240)
        sakuga_init_if_needed
        @sakuga_scars << GroundScar.new(self, tx, ty, variant: variant, scale: scale, opacity: opacity)
      end

      #-------------------------------------------------------------------------
      # 4) 12-Principles Sakuga Combat Primitives
      #-------------------------------------------------------------------------

      # Readable 10-14 frame anticipation windup: squash, coil back, body lean, charge glow!
      def windup_crouch!(actor_id, pull_dx: 0.0, pull_dy: 0.0, duration: 0.38,
                         sx: 1.18, sy: 0.80, tilt_deg: 0.0, glow: nil,
                         se: nil, pitch: 100, face_tx: nil)
        sakuga_init_if_needed
        a = actor(actor_id)
        return if !a
        a.face_toward(face_tx) if face_tx && a.respond_to?(:face_toward)
        play_se(se, volume: 86, pitch: pitch) if se
        prev_fps = a.respond_to?(:anim_fps) ? a.anim_fps : nil
        a.anim_fps = prev_fps * 1.55 if prev_fps
        a.squash_to(sx, sy, duration: duration * 0.60, ease: :out_cubic) if a.respond_to?(:squash_to)
        a.tilt_to(tilt_deg, duration: duration * 0.60, ease: :out_cubic) if a.respond_to?(:tilt_to)
        a.move_to(a.tx + pull_dx, a.ty + pull_dy, duration: duration * 0.65, ease: :out_cubic) if pull_dx != 0.0 || pull_dy != 0.0
        if glow
          a.flash_color(glow[0], glow[1], glow[2], glow[3] || 185, duration: duration)
        end
        wait(duration)
        a.anim_fps = prev_fps if prev_fps
      end

      # Dynamic stretched lunge/leap strike with body tilt, afterimages, and landing settle!
      def lunge_strike!(actor_id, tx, ty, duration: 0.28, ghosts: 6,
                        tint: Color.new(115, 225, 255, 215), arc_h: 22.0,
                        tilt_deg: 16.0, se: nil, pitch: 100, ghost_life: 0.34,
                        ease: :out_cubic, settle: true)
        sakuga_init_if_needed
        a = actor(actor_id)
        return if !a
        dx = tx.to_f - a.tx
        signed_tilt = dx >= 0 ? -tilt_deg.abs : tilt_deg.abs
        play_se(se, volume: 90, pitch: pitch) if se
        a.squash_to(0.86, 1.18, duration: 0.06, ease: :out) if a.respond_to?(:squash_to)
        a.tilt_to(signed_tilt, duration: 0.08, ease: :out) if a.respond_to?(:tilt_to)
        a.move_to(tx, ty, duration: duration, walk: false, arc_h: arc_h, ease: ease)

        n_steps = [(duration / (@fixed_dt || 0.033)).round, 2].max
        interval = [n_steps / [ghosts, 1].max, 1].max
        n_steps.times do |i|
          if (i % interval) == 0
            @sakuga_ghosts << AfterimageGhost.new(self, a, tint: tint, life: ghost_life)
          end
          step_frame
        end
        if settle
          a.squash_to(1.14, 0.88, duration: 0.07, ease: :out) if a.respond_to?(:squash_to)
          a.tilt_to(0.0, duration: 0.14, ease: :out_cubic) if a.respond_to?(:tilt_to)
          wait(0.07)
          a.squash_to(1.0, 1.0, duration: 0.12, ease: :out_cubic) if a.respond_to?(:squash_to)
        end
      end

      # Target recoil flinch & directional knockback skid with ground dust!
      def knockback_slide!(actor_id, tx, ty, duration: 0.40, arc_h: 14.0,
                           tilt_deg: 20.0, tint: Color.new(255, 110, 95, 195),
                           dust: true)
        sakuga_init_if_needed
        a = actor(actor_id)
        return if !a
        dx = tx.to_f - a.tx
        recoil_tilt = dx >= 0 ? -tilt_deg.abs : tilt_deg.abs
        a.flash_color(255, 240, 235, 215, duration: 0.22)
        a.squash_to(1.16, 0.84, duration: 0.08) if a.respond_to?(:squash_to)
        a.tilt_to(recoil_tilt, duration: 0.10) if a.respond_to?(:tilt_to)
        a.move_to(tx, ty, duration: duration, walk: false, arc_h: arc_h, ease: :out_cubic)

        n_steps = [(duration / (@fixed_dt || 0.033)).round, 3].max
        n_steps.times do |i|
          if i % 3 == 0
            @sakuga_ghosts << AfterimageGhost.new(self, a, tint: tint, life: 0.28, start_opacity: 155)
          end
          if dust && (i == 2 || i == n_steps - 2)
            spawn_vfx("kb_dust_#{i}", sheet: "pf_vfx_smoke_and_motes", tx: a.tx, ty: a.ty + 0.1,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :normal, scale: 0.95, opacity: 210)
          end
          step_frame
        end
        a.squash_to(1.0, 1.0, duration: 0.16, ease: :out_cubic) if a.respond_to?(:squash_to)
        a.tilt_to(0.0, duration: 0.18, ease: :out_cubic) if a.respond_to?(:tilt_to)
      end

      # Traveling projectile: attacker coils -> thrusts -> VFX visibly flies across arena -> explodes!
      def fire_projectile!(from_id, to_tx:, to_ty:, sheet:, grid:, frames:,
                           travel_dur: 0.32, scale: 0.52, blend: :add,
                           arc_h: 10.0, spin: 0.0, launch_se: nil, launch_pitch: 100,
                           hit_se: nil, hit_pitch: 100, hit_sheet: nil, hit_grid: [5, 2],
                           hit_frames: 0..4, hit_scale: 0.55, hit_target_id: nil,
                           shake_power: 6.0, hitstop: 0.10, wait_arrival: true, mirror: false)
        sakuga_init_if_needed
        a = actor(from_id)
        sx, sy = if a && a.respond_to?(:body_center_tile)
                   a.body_center_tile
                 elsif a
                   [a.tx, a.ty - 0.35]
                 else
                   [to_tx, to_ty]
                 end
        if a
          a.face_toward(to_tx) if a.respond_to?(:face_toward)
          # Crisp forward thrust recoil!
          a.squash_to(0.88, 1.14, duration: 0.07) if a.respond_to?(:squash_to)
          tilt_dir = (to_tx >= sx) ? -12.0 : 12.0
          a.tilt_to(tilt_dir, duration: 0.07) if a.respond_to?(:tilt_to)
        end
        play_se(launch_se, volume: 88, pitch: launch_pitch) if launch_se
        spawn_vfx("proj_#{@time.round(3)}", sheet: sheet, tx: sx, ty: sy,
                  grid: grid, frames: frames, ticks: 2, loops: 4, blend: blend,
                  scale: scale, move_to: [to_tx, to_ty, travel_dur], arc_h: arc_h,
                  spin: spin, opacity: 245, mirror: mirror)
        if a
          wait(0.08)
          a.squash_to(1.0, 1.0, duration: 0.14) if a.respond_to?(:squash_to)
          a.tilt_to(0.0, duration: 0.14) if a.respond_to?(:tilt_to)
        end
        return if !wait_arrival
        rem = [travel_dur - (a ? 0.08 : 0.0), 0.02].max
        wait(rem)
        # Impact explosion at target!
        play_se(hit_se, volume: 92, pitch: hit_pitch) if hit_se
        if hit_sheet
          spawn_vfx("proj_hit_#{@time.round(3)}", sheet: hit_sheet, tx: to_tx, ty: to_ty,
                    grid: hit_grid, frames: hit_frames, ticks: 2, blend: :add, scale: hit_scale)
        end
        if hit_target_id && (tgt = actor(hit_target_id))
          tgt.flash_color(255, 255, 255, 210, duration: 0.18)
          tgt.tremble(duration: 0.24, amp: 4.0)
        end
        shake(power: shake_power, duration: 0.22) if shake_power > 0
        trigger_hitstop(hitstop) if hitstop > 0
      end

      # High-velocity dash leaving glowing silhouette afterimages
      def dash_afterimage(actor_id, tx, ty, duration: 0.28, ghosts: 6,
                          tint: Color.new(115, 220, 255, 215), arc_h: 0.0,
                          dir: nil, ease: :out_cubic, se: nil, pitch: 100, ghost_life: 0.32)
        sakuga_init_if_needed
        a = actor(actor_id)
        return if !a
        play_se(se, volume: 90, pitch: pitch) if se
        a.move_to(tx, ty, duration: duration, walk: false, dir: dir, arc_h: arc_h, ease: ease)
        n_steps = [(duration / (@fixed_dt || 0.033)).round, 2].max
        interval = [n_steps / [ghosts, 1].max, 1].max
        n_steps.times do |i|
          if (i % interval) == 0
            @sakuga_ghosts << AfterimageGhost.new(self, a, tint: tint, life: ghost_life)
          end
          step_frame
        end
      end

      #-------------------------------------------------------------------------
      # 5) Amenotejikara / Illusion Substitution Swap!
      #-------------------------------------------------------------------------
      def substitution_swap!(id_a, id_b,
                             tint_a: Color.new(120, 225, 255, 235),
                             tint_b: Color.new(210, 75, 240, 235),
                             se: "PF_SFX_InstantTransmission")
        sakuga_init_if_needed
        a = actor(id_a)
        b = actor(id_b)
        return if !a || !b
        ax, ay = a.tx, a.ty
        bx, by = b.tx, b.ty
        @sakuga_ghosts << AfterimageGhost.new(self, a, tint: tint_a, life: 0.42, start_opacity: 230)
        @sakuga_ghosts << AfterimageGhost.new(self, b, tint: tint_b, life: 0.42, start_opacity: 230)
        play_se(se, volume: 96) if se
        flash(color: [195, 165, 255], power: photosensitive? ? 70 : 145, duration: 0.18)
        spawn_vfx("swap_a", sheet: "022-Darkness01", tx: ax, ty: ay - 0.3,
                  grid: [5, 3], frames: 0..4, ticks: 2, blend: :add, scale: 0.58, opacity: 235)
        spawn_vfx("swap_b", sheet: "022-Darkness01", tx: bx, ty: by - 0.3,
                  grid: [5, 3], frames: 0..4, ticks: 2, blend: :add, scale: 0.58, opacity: 235)
        a.set_tile(bx, by)
        b.set_tile(ax, ay)
        a.flash_color(tint_a.red, tint_a.green, tint_a.blue, tint_a.alpha, duration: 0.26)
        b.flash_color(tint_b.red, tint_b.green, tint_b.blue, tint_b.alpha, duration: 0.26)
        wait(0.10)
      end

      #-------------------------------------------------------------------------
      # 6) True 2-frame Anime Impact Frame (crisp B&W/Crimson ink freeze!)
      #-------------------------------------------------------------------------
      def impact_frame!(style: :bw_crimson, frames: 2, silence: 0.16,
                        se: nil, se2: nil, shake_power: 11.0, shake_dur: 0.36)
        sakuga_init_if_needed
        wait(silence) if silence > 0.0

        play_se(se, volume: 98) if se
        play_se(se2, volume: 94) if se2

        @ui_vp.visible = false
        snap = Graphics.snap_to_bitmap
        @ui_vp.visible = true

        old = @sakuga_impact_sp.bitmap
        @sakuga_impact_sp.bitmap = snap
        old.dispose if old && !old.disposed?
        @sakuga_impact_sp.x = 0
        @sakuga_impact_sp.y = 0
        @sakuga_impact_sp.visible = true
        @sakuga_impact_sp.opacity = photosensitive? ? 130 : 255

        n_fr = photosensitive? ? 1 : [frames.to_i, 1].max
        n_fr.times do |fi|
          if style == :bw_crimson && fi == 0
            @sakuga_impact_sp.tone = Tone.new(175, -35, -55, 255)
            @sakuga_impact_sp.color = Color.new(255, 248, 240, photosensitive? ? 55 : 115)
          elsif fi.odd?
            @sakuga_impact_sp.tone = Tone.new(-155, -165, -155, 255)
            @sakuga_impact_sp.color = Color.new(230, 38, 68, photosensitive? ? 40 : 80)
          else
            @sakuga_impact_sp.tone = Tone.new(140, 140, 140, 255)
            @sakuga_impact_sp.color = Color.new(255, 255, 255, photosensitive? ? 45 : 90)
          end
          Graphics.update
          if @capture_dir
            Graphics.screenshot(format("%s/f%05d.png", @capture_dir, @frames_captured))
            @frames_captured += 1
          end
        end

        @sakuga_impact_sp.visible = false
        @sakuga_impact_sp.tone = Tone.new(0, 0, 0, 0)
        @sakuga_impact_sp.color = Color.new(0, 0, 0, 0)

        shake(power: shake_power, duration: shake_dur) if shake_power > 0
      end

      #-------------------------------------------------------------------------
      # 7) Snappy Anime Camera Punch-Zoom (slam in -> hold -> smooth recoil)
      #-------------------------------------------------------------------------
      def punch_zoom!(scale: 1.34, focus:, in_sec: 0.12, hold_sec: 0.22, out_sec: 0.30, return_to: 1.0)
        zoom_map(scale, duration: in_sec, focus: focus, ease: :out_cubic)
        wait(in_sec + hold_sec)
        zoom_map(return_to, duration: out_sec, focus: focus, ease: :in_out)
        wait(out_sec)
      end

      #-------------------------------------------------------------------------
      # 8) Clean 100% OPAQUE Widescreen Anime VS Cut-In Bar!
      # Uses crisp high-res Graphics/EBDX/VS/<NAME>.png (256x136) inside a
      # solid dark cinematic band with glowing accent rails & thin streaks.
      # ZERO transparent floor bleed!
      #-------------------------------------------------------------------------
      def anime_cutin!(vs_name, bg_color: Color.new(14, 10, 28, 255),
                       bg_mid: Color.new(30, 16, 54, 255),
                       accent: Color.new(196, 98, 255, 255),
                       duration: 0.96, se: "PF_SFX_EyeLockFlash",
                       from_left: false, crop_y: 0)
        sakuga_init_if_needed
        play_se(se, volume: 96) if se
        w  = Graphics.width
        bh = 112
        by = (Graphics.height - bh) / 2

        # Helper: blend accent onto base RGB at factor f while keeping alpha strictly 255!
        # (In RGSS/mkxp-z, Bitmap#fill_rect replaces pixel alpha instead of alpha-compositing!)
        blend_opaque = lambda do |c1, c2, f|
          Color.new(
            (c1.red   * (1.0 - f) + c2.red   * f).round.clamp(0, 255),
            (c1.green * (1.0 - f) + c2.green * f).round.clamp(0, 255),
            (c1.blue  * (1.0 - f) + c2.blue  * f).round.clamp(0, 255),
            255
          )
        end

        # Background bar bitmap: 100% OPAQUE deep dark slate with layered energy sheen & thin speed-streaks
        bg_bmp = Bitmap.new(w, bh)
        c_outer = Color.new(bg_color.red, bg_color.green, bg_color.blue, 255)
        c_mid   = Color.new(bg_mid.red, bg_mid.green, bg_mid.blue, 255)
        c_core  = blend_opaque.call(c_mid, accent, 0.14)
        bg_bmp.fill_rect(0, 0, w, bh, c_outer)
        bg_bmp.fill_rect(0, 12, w, bh - 24, c_mid)
        bg_bmp.fill_rect(0, 28, w, bh - 56, c_core)

        # Glowing center spotlight strictly OPAQUE (pre-blended RGB, alpha=255!) behind the VS bust
        bg_bmp.fill_rect(w / 2 - 170, 10, 340, bh - 20, blend_opaque.call(c_mid, accent, 0.22))
        bg_bmp.fill_rect(w / 2 - 110, 16, 220, bh - 32, blend_opaque.call(c_core, accent, 0.32))

        # Sleek 1-2px horizontal anime speed-streaks inside the dark band ONLY (100% opaque!)
        [
          [11, 2, 0, 240, 0.42], [19, 1, 140, 360, 0.65], [27, 2, 20, 460, 0.30],
          [38, 1, 0, w, 0.58], [52, 2, 60, 420, 0.36], [67, 1, 0, 340, 0.68],
          [79, 2, 120, 380, 0.40], [91, 1, 0, w, 0.55], [99, 2, 40, 310, 0.38]
        ].each do |yy, hh, xx, ww, fac|
          bg_bmp.fill_rect(xx, yy, ww, hh, blend_opaque.call(c_mid, accent, fac))
        end

        # Crisp opaque black outer framing + razor white & accent top/bottom rails!
        bg_bmp.fill_rect(0, 0, w, 2, Color.new(0, 0, 0, 255))
        bg_bmp.fill_rect(0, 2, w, 2, Color.new(255, 255, 255, 255))
        bg_bmp.fill_rect(0, 4, w, 3, Color.new(accent.red, accent.green, accent.blue, 255))
        bg_bmp.fill_rect(0, bh - 7, w, 3, Color.new(accent.red, accent.green, accent.blue, 255))
        bg_bmp.fill_rect(0, bh - 4, w, 2, Color.new(255, 255, 255, 255))
        bg_bmp.fill_rect(0, bh - 2, w, 2, Color.new(0, 0, 0, 255))

        # Load crisp high-res Graphics/EBDX/VS/<NAME>.png bust (256x136)
        vs_path = "Graphics/EBDX/VS/#{vs_name}.png"
        bust_sp = nil
        if File.exist?(vs_path)
          vbmp = cached_bitmap(vs_path)
          inner_h = bh - 14 # 98px clean inner window strictly inside the glowing rails
          bust_sp = Sprite.new(@ui_vp)
          bust_sp.bitmap = vbmp
          bust_sp.src_rect.set(0, crop_y, vbmp.width, [inner_h, vbmp.height - crop_y].min)
          bust_sp.y = by + 7
          bust_sp.z = 9186
        end

        bg_sp = Sprite.new(@ui_vp)
        bg_sp.bitmap = bg_bmp
        bg_sp.y = by
        bg_sp.z = 9182

        in_t   = 0.12
        out_t  = 0.12
        hold_t = [duration - in_t - out_t, 0.35].max
        dt     = @fixed_dt || 0.033
        dir_s  = from_left ? -1.0 : 1.0
        bust_center_x = (w - (bust_sp ? bust_sp.bitmap.width : 256)) / 2

        # Stage 1: Crisp whip-in
        t = 0.0
        while t < in_t
          u = Ease.apply(:out_cubic, [t / in_t, 1.0].min)
          bg_sp.x = (dir_s * w * (1.0 - u)).round
          bust_sp.x = (bust_center_x + dir_s * (w * 0.72) * (1.0 - u) + dir_s * 10.0).round if bust_sp
          step_frame
          t += dt
        end
        bg_sp.x = 0

        # Stage 2: Smooth readable cinematic hold (bust glides subtly 20px across the bar!)
        t = 0.0
        while t < hold_t
          u = [t / hold_t, 1.0].min
          bust_sp.x = (bust_center_x + dir_s * (10.0 - 20.0 * u)).round if bust_sp
          step_frame
          t += dt
        end

        # Stage 3: Crisp whip-out
        t = 0.0
        while t < out_t
          u = Ease.apply(:in_cubic, [t / out_t, 1.0].min)
          bg_sp.x = (-dir_s * w * u).round
          bust_sp.x = (bust_center_x - dir_s * 10.0 - dir_s * (w * 0.85) * u).round if bust_sp
          step_frame
          t += dt
        end

        bust_sp.dispose if bust_sp && !bust_sp.disposed?
        bg_sp.dispose
        bg_bmp.dispose
      end

      # Backwards-compatible alias forwarding cleanly to anime_cutin!
      def eye_cutin!(name, bg_color: Color.new(14, 10, 28, 255),
                     accent: Color.new(196, 98, 255, 255), duration: 0.90,
                     se: "PF_SFX_EyeLockFlash", **_opts)
        vs_key = case name.to_s.upcase
                 when /NYX/     then "NYX"
                 when /KESTREL/ then "KESTREL_OVERDRIVE"
                 else name.to_s.upcase
                 end
        anime_cutin!(vs_key, bg_color: bg_color, accent: accent, duration: duration, se: se)
      end

      #-------------------------------------------------------------------------
      # 9) Full-Cell Razor Crescent Slash VFX at exact tile
      #-------------------------------------------------------------------------
      def spawn_slash(id, tx, ty, red: false, scale: 1.0, mirror: false)
        row_frames = red ? [4, 5, 6, 7] : [0, 1, 2, 3]
        spawn_vfx(id, sheet: "pf_vfx_sakuga_slash", tx: tx, ty: ty,
                  grid: [4, 2], frames: row_frames, ticks: [1, 2, 2, 2],
                  blend: :add, scale: scale, mirror: mirror, opacity: 245, offset: [0, -18])
      end
    end

    Engine.prepend(SakugaExtensions)

    #===========================================================================
    # FLAGSHIP SAKUGA NPC FIGHT #1 (v2 — 1 Tempo Slower, Live Gen-5 Battlers!):
    # "UNDERVEIL NOCTURNE — NYX'S SHADOW INTERCEPT" (Canon Ch17, Map 433)
    #
    # Nyx Calloway (live animated Gen-5 Weavile + Zoroark Illusion Swap)
    # vs. Meridian Directorate Breacher Captain (Collar-Overclocked Golurk).
    #===========================================================================
    module_function

    def play_ch17_nyx_vs_meridian_sakuga(capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      hidden_events = []
      begin
        eng.transfer_map(433, 11, 14, hide_player: true)
        if $game_map && $game_map.events
          $game_map.events.each_value do |ev|
            next if ev.name.to_s.empty?
            if ev.name =~ /Nyx|Zoroark|Grimmsnarl/i
              hidden_events << [ev, ev.transparent]
              ev.transparent = true
            end
          end
        end

        #-----------------------------------------------------------------------
        # ACT I — ATMOSPHERIC ESTABLISHING & DEPLOYMENT (~6.5s)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.letterbox(true, height: 32, duration: 0.55)
        eng.set_tone(-30, -26, 20, 14, duration: 0.55)
        eng.set_camera_tile(11.0, 10.5)

        nyx = eng.spawn_actor(:nyx, sheet: "NYX", tx: 11.0, ty: 6.4, dir: :down)
        cap = eng.spawn_actor(:cap, sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 11.0, ty: 19.0, dir: :up)
        eng.play_bgm("Theme - Meridian", volume: 80)
        eng.wait(0.65)

        # Smooth camera glide south to frame the Obsidian Court & Meridian Breacher Captain
        cap.move_to(11.0, 17.8, duration: 0.85, walk: true, dir: :up)
        eng.pan_camera_to(11.0, 14.6, duration: 0.90, ease: :in_out)
        eng.wait(0.95)

        # Meridian Captain throws the Overclocked Dusk Ball onto the court
        eng.play_se("Battle throw", volume: 88)
        cap.hop(height: 8, duration: 0.26)
        eng.wait(0.32)

        # COLLAR-OVERCLOCKED GOLURK (animated Gen-5 623.png) DROPS HEAVY ONTO THE FLOOR!
        golurk = eng.spawn_battler(:golurk, dex: "623", tx: 11.0, ty: 15.8,
                                   scale: 0.96, mirror: false, anim_fps: 22.0)
        golurk.off_y = -220.0
        eng.play_cry(:GOLURK, volume: 90)
        10.times do |i|
          u = Ease.apply(:in_cubic, (i + 1) / 10.0)
          golurk.off_y = -220.0 * (1.0 - u)
          eng.step_frame
        end
        golurk.off_y = 0.0
        # Heavy squash impact on landing!
        golurk.squash_to(1.24, 0.74, duration: 0.08, ease: :out)
        eng.stamp_ground_scar(11.0, 15.8, variant: 0, scale: 1.05)
        eng.play_se("PF_SFX_FireForce_Boom", volume: 96)
        eng.spawn_vfx("g_land_earth", sheet: "Earth1", tx: 11.0, ty: 15.7,
                      grid: [5, 2], frames: [2, 3, 4, 5, 6], ticks: 2, blend: :normal, scale: 0.62)
        eng.spawn_vfx("g_land_ring", sheet: "030-Explosion01", tx: 11.0, ty: 15.6,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.65)
        eng.shake(power: 9.5, duration: 0.44)
        eng.wait(0.14)
        golurk.squash_to(1.0, 1.0, duration: 0.22, ease: :out_cubic)
        eng.wait(0.42)

        # Overclock collar ignites clean hollow-core crimson aura wisps + prism lightning!
        eng.play_se("PF_SFX_AuraBurst", volume: 90)
        eng.attach_aura(:golurk, row: 1, scale: 1.18, opacity: 175)
        eng.spawn_vfx("g_collar_lit", sheet: "pf_vfx_prism_lightning", tx: 11.0, ty: 15.1,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 0.95)
        golurk.flash_color(255, 60, 80, 200, duration: 0.34)
        eng.wait(0.58)

        # Camera glides north to Nyx -> crisp snap -> Weavile & Zoroark materialize in stances!
        eng.pan_camera_to(11.0, 10.6, duration: 0.55, ease: :out_cubic)
        eng.wait(0.50)
        eng.play_se("PF_SFX_SwordUnsheathe", volume: 90)
        nyx.set_pose("pose_NYX", 1)
        eng.wait(0.35)

        eng.pan_camera_to(11.0, 13.8, duration: 0.55, ease: :in_out)
        eng.play_se("PF_SFX_InstantTransmission", volume: 88, pitch: 108)
        eng.spawn_vfx("w_pop", sheet: "Light1", tx: 8.8, ty: 12.6,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.46)
        eng.spawn_vfx("z_pop", sheet: "022-Darkness01", tx: 13.6, ty: 12.2,
                      grid: [5, 3], frames: [0, 1, 2, 3, 4], ticks: 2, blend: :add, scale: 0.52)
        weavile = eng.spawn_battler(:weavile, dex: "461", tx: 8.8, ty: 12.6,
                                    scale: 0.72, mirror: true, anim_fps: 26.0, aura_row: 0)
        zoroark = eng.spawn_battler(:zoroark, dex: "571", tx: 13.6, ty: 12.2,
                                    scale: 0.78, mirror: false, anim_fps: 24.0)
        weavile.hop(height: 18, duration: 0.34)
        zoroark.hop(height: 14, duration: 0.34)
        eng.play_cry(:WEAVILE, volume: 86)
        eng.wait(0.75) # Breathable beat so viewer sees all 3 live animated Gen-5 Pokémon!

        #-----------------------------------------------------------------------
        # ACT II — WEAVILE ICE-SHARD BARRAGE & MID-ARENA CLASH (~6.4s, 1 Tempo Slower!)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.play_bgm("Battle - Kestrel Unbound", volume: 84)
        eng.speedlines!(true, opacity: 145)
        eng.set_tone(-38, -32, 26, 18, duration: 0.30)

        # 1) ANTICIPATION: Weavile visibly coils back with ice charge (12 frames = 0.40s)!
        eng.windup_crouch!(:weavile, pull_dx: -0.35, pull_dy: -0.15, duration: 0.40,
                           sx: 1.20, sy: 0.78, tilt_deg: 14.0,
                           glow: [140, 235, 255, 200], face_tx: 11.0,
                           se: "PF_SFX_PrecogFlash", pitch: 112)

        # 2) TRAVELING ICE SHARD BARRAGE (real Ice1.png crystal spikes visibly flying across the court!)
        3.times do |si|
          eng.fire_projectile!(:weavile, to_tx: 10.6 + si * 0.35, to_ty: 15.1 + si * 0.12,
                               sheet: "Ice1", grid: [5, 2], frames: [5, 6, 7, 8],
                               travel_dur: 0.42, scale: 0.46, blend: :normal, arc_h: 14.0,
                               launch_se: "PF_SFX_SwordParry", launch_pitch: 118 + si * 9,
                               hit_se: "Glass Shatter Burst", hit_pitch: 108 + si * 6,
                               hit_sheet: "pf_vfx_ice_fissure", hit_grid: [4, 2],
                               hit_frames: [0, 1, 2, 3], hit_scale: 0.62,
                               hit_target_id: (si == 2 ? :golurk : nil),
                               shake_power: (si == 2 ? 6.0 : 3.0), hitstop: 0.0,
                               wait_arrival: (si == 2))
          eng.wait(0.24) if si < 2
        end

        # 3) GOLURK REACTS: heavy brace & arm-sweep shockwave shattering the frost!
        eng.windup_crouch!(:golurk, pull_dx: 0.0, pull_dy: 0.25, duration: 0.38,
                           sx: 1.18, sy: 0.82, tilt_deg: -10.0,
                           glow: [255, 110, 95, 185], face_tx: 8.8)
        golurk.squash_to(0.90, 1.14, duration: 0.08)
        eng.play_se("PF_SFX_FireForce_Punch", volume: 92, pitch: 94)
        eng.spawn_vfx("g_shatter", sheet: "030-Explosion01", tx: 10.8, ty: 15.2,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.72)
        eng.spawn_vfx("g_ice_spray", sheet: "pf_vfx_glass_shards", tx: 10.6, ty: 14.9,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.1)
        eng.shake(power: 7.0, duration: 0.28)
        eng.wait(0.16)
        golurk.squash_to(1.0, 1.0, duration: 0.16)
        golurk.tilt_to(0.0, duration: 0.16)
        eng.wait(0.28)

        # 4) WEAVILE CURVED HEX-BLINK BLITZ -> MID-ARENA PARRY CLASH!
        eng.lunge_strike!(:weavile, 7.6, 14.2, duration: 0.30, ghosts: 5,
                          tint: Color.new(105, 225, 255, 220), arc_h: 28.0, tilt_deg: 18.0,
                          se: "PF_SFX_FlashStep_Sonido", pitch: 106, settle: false)
        eng.wait(0.12)
        eng.lunge_strike!(:weavile, 13.8, 14.0, duration: 0.32, ghosts: 5,
                          tint: Color.new(165, 125, 255, 220), arc_h: 32.0, tilt_deg: 18.0,
                          se: "PF_SFX_FlashStep_Sonido", pitch: 116, settle: true)
        eng.wait(0.20)

        # Synchronized launch into center-court CLASH!
        weavile.face_toward(11.0)
        golurk.face_toward(13.8)
        eng.windup_crouch!(:weavile, pull_dx: 0.25, duration: 0.32, sx: 1.18, sy: 0.80,
                           tilt_deg: -14.0, glow: [130, 235, 255, 195])
        golurk.move_to(11.4, 14.9, duration: 0.28, arc_h: 12.0, ease: :out_cubic)
        eng.lunge_strike!(:weavile, 12.1, 14.7, duration: 0.28, ghosts: 5,
                          tint: Color.new(125, 240, 255, 235), arc_h: 22.0, tilt_deg: 20.0,
                          settle: false)

        # 3 escalating mid-arena parry spark bursts + readable hit-stop!
        3.times do |ci|
          eng.spawn_slash("clash_ic_#{ci}", 11.7, 14.6, red: false, scale: 0.95 + ci * 0.14, mirror: ci.odd?)
          eng.spawn_vfx("clash_sp_#{ci}", sheet: "electric1", tx: 11.7, ty: 14.5,
                        grid: [5, 3], frames: [0, 1, 2, 3], ticks: 1, blend: :add, scale: 0.55 + ci * 0.08)
          eng.play_se("PF_SFX_SwordParry", volume: 96, pitch: 100 + ci * 12)
          eng.shake(power: 6.5 + ci * 1.5, duration: 0.14)
          eng.trigger_hitstop(0.08) if ci == 2
          eng.wait(0.18)
        end
        eng.punch_zoom!(scale: 1.26, focus: [11.2, 14.6], in_sec: 0.12, hold_sec: 0.24, out_sec: 0.26)

        # Both blast apart cleanly onto opposite sides of the hall!
        golurk.move_to(11.0, 15.6, duration: 0.36, arc_h: 10.0, ease: :out_cubic)
        eng.knockback_slide!(:weavile, 8.0, 13.4, duration: 0.38, arc_h: 26.0, tilt_deg: 18.0,
                             tint: Color.new(115, 225, 255, 210), dust: true)
        weavile.face_toward(11.0)
        golurk.face_toward(8.0)
        eng.wait(0.32)

        #-----------------------------------------------------------------------
        # ACT III — GOLURK COUNTER-SLAM & ZOROARK AMENOTEJIKARA SWAP (~7.2s)
        #-----------------------------------------------------------------------
        # Heavy 15-frame (0.50s) Dynamic Punch anticipation hold!
        eng.play_se("PF_SFX_TitanLightning", volume: 94)
        eng.spawn_vfx("g_charge_fire", sheet: "015-Fire01", tx: 11.0, ty: 15.1,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 3, blend: :add, scale: 0.65)
        eng.spawn_vfx("g_charge_lit", sheet: "pf_vfx_prism_lightning", tx: 11.0, ty: 15.1,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.15)
        golurk.tremble(duration: 0.48, amp: 3.5)
        eng.windup_crouch!(:golurk, pull_dx: 0.35, pull_dy: 0.30, duration: 0.50,
                           sx: 1.22, sy: 0.78, tilt_deg: -16.0,
                           glow: [255, 75, 85, 220], face_tx: 8.0)

        # Golurk launches in a massive leaping haymaker straight toward Weavile!
        eng.lunge_strike!(:golurk, 8.6, 13.6, duration: 0.42, ghosts: 6,
                          tint: Color.new(255, 72, 90, 225), arc_h: 64.0, tilt_deg: 22.0,
                          ease: :in_cubic, se: "PF_SFX_FireForce_Punch", pitch: 86, settle: false)

        # TIME-SLOW BEAT -> ZOROARK AMENOTEJIKARA SUBSTITUTION SWAP!
        # Keep zoom focus safely near map center [10.6, 13.8] so zero black margin appears!
        eng.speedlines!(false)
        eng.bgm_fade(0.20)
        eng.play_se("PF_SFX_TimeStop", volume: 96)
        eng.set_tone(-58, -52, -20, 185, duration: 0.30)
        eng.zoom_map(1.24, duration: 0.30, focus: [10.6, 13.8], ease: :out_cubic)
        eng.wait(0.45)

        # Zoroark flashes violet on the east flank -> instant substitution swap!
        eng.attach_aura(:zoroark, row: 1, scale: 1.05, opacity: 175)
        eng.play_cry(:ZOROARK, volume: 88)
        eng.play_se("PF_SFX_TimeSkip", volume: 94)
        zoroark.flash_color(210, 75, 245, 225, duration: 0.30)
        eng.wait(0.26)

        # Spawn translucent violet Illusion Decoy at Weavile's spot, swap Weavile safely behind Golurk!
        decoy = eng.spawn_battler(:decoy, dex: "461", tx: 8.0, ty: 13.4,
                                  scale: 0.72, mirror: true, anim_fps: 12.0,
                                  opacity: 175, blend: :add, shadow: false,
                                  color: Color.new(185, 85, 255, 190))
        eng.substitution_swap!(:weavile, :zoroark,
                               tint_a: Color.new(115, 235, 255, 235),
                               tint_b: Color.new(215, 72, 245, 235),
                               se: "PF_SFX_InstantTransmission")
        # Zoroark leaps smoothly from the swap point to west-south flank while decoy stays under fist!
        eng.lunge_strike!(:zoroark, 6.8, 15.6, duration: 0.30, ghosts: 5,
                          tint: Color.new(215, 65, 145, 220), arc_h: 24.0, tilt_deg: 16.0)
        zoroark.face_toward(8.6)
        weavile.face_toward(8.6)

        # TIME RESUMES -> GOLURK OBLITERATES THE ILLUSION DECOY & SHATTERS THE STONE FLOOR!
        eng.play_se("PF_SFX_TimeResume", volume: 96)
        eng.set_tone(-32, -26, 22, 14, duration: 0.22)
        eng.zoom_map(1.0, duration: 0.24, focus: [10.6, 13.8], ease: :out)
        eng.wait(0.16)

        # Decoy shatters into purple illusion smoke as Golurk's fist slams the floor!
        eng.remove_actor(:decoy)
        golurk.squash_to(1.26, 0.74, duration: 0.08)
        golurk.tilt_to(0.0, duration: 0.14)
        eng.stamp_ground_scar(8.3, 13.5, variant: 1, scale: 1.22)
        eng.play_se("PF_SFX_SpaceScrape", volume: 96)
        eng.spawn_vfx("decoy_pop", sheet: "022-Darkness01", tx: 8.1, ty: 13.2,
                      grid: [5, 3], frames: [0, 1, 2, 3, 4, 5, 6, 7], ticks: 2, blend: :add, scale: 0.70)
        eng.spawn_vfx("crater_earth", sheet: "Earth1", tx: 8.4, ty: 13.5,
                      grid: [5, 2], frames: [2, 3, 4, 5, 6], ticks: 2, blend: :normal, scale: 0.78)
        eng.spawn_vfx("crater_boom", sheet: "030-Explosion01", tx: 8.4, ty: 13.4,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.85)
        eng.shake(power: 11.5, duration: 0.42)
        eng.trigger_hitstop(0.16)
        eng.wait(0.26)
        golurk.squash_to(1.0, 1.0, duration: 0.22)
        eng.wait(0.42) # Golurk visibly staggered off-balance over the smoking crater!

        #-----------------------------------------------------------------------
        # ACT IV — NYX ANIME VS CUT-IN & COORDINATED PINCER FINISHER (~6.6s)
        #-----------------------------------------------------------------------
        # Clean 100% OPAQUE Widescreen Anime VS Cut-In using crisp EBDX/VS/NYX.png!
        eng.anime_cutin!("NYX",
                         bg_color: Color.new(14, 8, 28, 255),
                         bg_mid: Color.new(34, 16, 62, 255),
                         accent: Color.new(198, 102, 255, 255),
                         duration: 1.02, se: "PF_SFX_EyeLockFlash", crop_y: 4)

        eng.play_bgm("Battle - Kestrel Unbound", volume: 88)
        eng.speedlines!(true, opacity: 160)

        # Synchronized dual windup (Weavile from east-north, Zoroark from west-south!)
        weavile.face_toward(8.6)
        zoroark.face_toward(8.6)
        eng.spawn_vfx("w_fin_ice", sheet: "Ice1", tx: weavile.tx, ty: weavile.ty - 0.3,
                      grid: [5, 2], frames: [0, 1, 2, 3, 4], ticks: 2, blend: :add, scale: 0.48)
        eng.spawn_vfx("z_fin_dark", sheet: "022-Darkness01", tx: zoroark.tx, ty: zoroark.ty - 0.3,
                      grid: [5, 3], frames: [0, 1, 2, 3, 4], ticks: 2, blend: :add, scale: 0.56)
        eng.play_se("PF_SFX_CeroBeam", volume: 90)
        weavile.squash_to(1.20, 0.78, duration: 0.32)
        zoroark.squash_to(1.20, 0.78, duration: 0.32)
        weavile.flash_color(130, 235, 255, 215, duration: 0.40)
        zoroark.flash_color(235, 70, 150, 215, duration: 0.40)
        eng.wait(0.46)

        # 1) Zoroark fires traveling Night Daze sphere pinning Golurk!
        eng.fire_projectile!(:zoroark, to_tx: 8.6, to_ty: 13.4,
                             sheet: "022-Darkness01", grid: [5, 3], frames: [0, 1, 2, 3, 4],
                             travel_dur: 0.34, scale: 0.62, blend: :normal, arc_h: 8.0,
                             launch_se: "PF_SFX_FireForce_Punch", launch_pitch: 112,
                             hit_se: "PF_SFX_FireForce_Boom", hit_pitch: 108,
                             hit_sheet: "015-Fire01", hit_grid: [5, 2],
                             hit_frames: [0, 1, 2, 3], hit_scale: 0.65,
                             hit_target_id: :golurk, shake_power: 7.5, hitstop: 0.08)
        eng.wait(0.20)

        # 2) TWIN PINCER CROSS-SLASH! Weavile & Zoroark launch simultaneously in converging arcs!
        weavile.squash_to(0.84, 1.20, duration: 0.06)
        zoroark.squash_to(0.84, 1.20, duration: 0.06)
        weavile.tilt_to(20.0, duration: 0.08)
        zoroark.tilt_to(-20.0, duration: 0.08)
        weavile.move_to(7.4, 13.8, duration: 0.38, arc_h: 48.0, ease: :in_cubic)
        zoroark.move_to(10.4, 12.8, duration: 0.38, arc_h: 40.0, ease: :in_cubic)
        eng.play_se("PF_SFX_FlashStep_Sonido", volume: 92, pitch: 120)

        11.times do |fi|
          if fi.even?
            eng.instance_variable_get(:@sakuga_ghosts) << AfterimageGhost.new(eng, weavile, tint: Color.new(120, 240, 255, 235), life: 0.38)
            eng.instance_variable_get(:@sakuga_ghosts) << AfterimageGhost.new(eng, zoroark, tint: Color.new(235, 65, 130, 235), life: 0.38)
          end
          eng.step_frame
        end

        # 3) SAKUGA CLIMAX: Dual Full-Cell Crescent Slashes + 2-Frame B&W-Crimson Impact Frame!
        eng.bgm_fade(0.16)
        eng.spawn_slash("fin_x_ice", 8.6, 13.4, red: false, scale: 1.45, mirror: false)
        eng.spawn_slash("fin_x_red", 8.6, 13.4, red: true, scale: 1.45, mirror: true)
        eng.spawn_vfx("fin_divine", sheet: "Divine_Smash", tx: 8.6, ty: 13.3,
                      grid: [5, 3], frames: [0, 1, 2, 3, 4], ticks: 2, blend: :add, scale: 0.72)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.16,
                          se: "PF_SFX_BlackFlash", se2: "PF_SFX_FireForce_Shockwave",
                          shake_power: 13.5, shake_dur: 0.48)

        # Golurk blasted skidding backward across the obsidian hall!
        weavile.squash_to(1.0, 1.0, duration: 0.16)
        weavile.tilt_to(0.0, duration: 0.16)
        zoroark.squash_to(1.0, 1.0, duration: 0.16)
        zoroark.tilt_to(0.0, duration: 0.16)
        eng.spawn_vfx("fin_exp", sheet: "030-Explosion01", tx: 8.6, ty: 13.4,
                      grid: [5, 2], frames: [0, 1, 2, 3, 5, 6], ticks: 2, blend: :add, scale: 0.95)
        eng.spawn_vfx("fin_shards", sheet: "pf_vfx_glass_shards", tx: 8.6, ty: 13.3,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.35)
        eng.detach_aura(:golurk)
        eng.knockback_slide!(:golurk, 11.0, 16.5, duration: 0.50, arc_h: 22.0, tilt_deg: 24.0,
                             tint: Color.new(255, 105, 85, 200), dust: true)
        eng.stamp_ground_scar(11.0, 16.5, variant: 0, scale: 1.08)
        eng.spawn_vfx("g_ko_earth", sheet: "Earth1", tx: 11.0, ty: 16.4,
                      grid: [5, 2], frames: [3, 4, 5, 6], ticks: 3, blend: :normal, scale: 0.65)
        eng.speedlines!(false)

        # Overclock collar snaps off cleanly with metallic click -> Golurk visibly drops defeated!
        eng.play_se("PF_SFX_DetonateClick", volume: 94, pitch: 115)
        golurk.flash_color(255, 255, 255, 210, duration: 0.28)
        golurk.squash_to(1.16, 0.78, duration: 0.30)
        golurk.crouch_to(8, duration: 0.32)
        eng.wait(0.65)

        #-----------------------------------------------------------------------
        # ACT V — COOL BREATH & PAYOFF (~3.8s)
        #-----------------------------------------------------------------------
        eng.set_tone(-22, -18, 16, 10, duration: 0.70)
        eng.detach_aura(:weavile)
        eng.detach_aura(:zoroark)
        weavile.move_to(9.2, 12.4, duration: 0.40, arc_h: 30.0, ease: :out_cubic)
        zoroark.move_to(12.8, 12.4, duration: 0.40, arc_h: 30.0, ease: :out_cubic)
        eng.pan_camera_to(11.0, 10.4, duration: 0.75, ease: :in_out)
        eng.wait(0.48)
        weavile.mirror = true
        zoroark.mirror = false
        eng.wait(0.35)

        # Meridian Captain recoils in shock, recalls defeated Golurk, and retreats
        cap.show_emote(:shock, duration: 0.60)
        eng.play_se("Battle recall", volume: 88)
        eng.spawn_vfx("g_recall", sheet: "Light1", tx: 11.0, ty: 16.2,
                      grid: [5, 3], frames: [5, 6, 7, 8], ticks: 2, blend: :add, scale: 0.55)
        golurk.visible = false
        cap.move_to(11.0, 19.8, duration: 0.75, walk: true, dir: :down)
        eng.wait(0.75)
        cap.visible = false

        eng.say(:NYX, :smug, "Tell Voss his freight-shaft toys cost more than they're worth.")
        eng.say(:NYX, :neutral, "Down here, shadows bite first.")
        eng.wait(0.45)
        eng.letterbox(false, duration: 0.45)
        eng.wait(0.30)
      ensure
        hidden_events.each { |ev, was| ev.transparent = was rescue nil }
        eng.dispose
      end
      true
    end

    #---------------------------------------------------------------------------
    # Helper: locate real Kestrel map event on current map (Map 485 / Map 482)
    #---------------------------------------------------------------------------
    def pf_find_kestrel_stage
      ev = nil
      if $game_map && $game_map.events
        ev = $game_map.events.values.find do |e|
          (e.name.to_s =~ /kestrel/i) || (e.character_name.to_s =~ /KESTREL/i)
        end
      end
      if ev
        return [ev, ev.x.to_f, ev.y.to_f]
      elsif $game_player
        return [nil, $game_player.x.to_f, [$game_player.y.to_f - 2.0, 2.0].max]
      end
      return [nil, 18.0, 42.0]
    end

    #---------------------------------------------------------------------------
    # KESTREL ACT 5 v11 LIVE-MAP OVERDRIVE ANIM #1: "THE RESONANCE OVERLOAD"
    # Runs live on Sunken Reflection Vault (Map 485 / Map 482) on Kestrel's exact
    # tile! Features Gen-5 B2W2-authentic act_k5_kestrel_unbound.png, 6 Mega-
    # Resonance Poké Ball orbs projecting animated Battle-Sprite echoes of his
    # 6 Mega Aces (Absol, Scizor, Salamence, Alakazam, Mawile, Gallade) in a hex
    # formation, violent energy convergence into his iron gauntlet, and seamless
    # warm-white curtain handoff directly into kestrel_gauntlet_shatter!
    #---------------------------------------------------------------------------
    def play_k5_overdrive_anim_1(route: :normal, from_snap: nil, capture_dir: nil, capture_fps: 30)
      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
        Prismfall::KestrelMemoryGauntlet.lower_curtain!
      end
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      ev, kx, ky = pf_find_kestrel_stage
      was_trans = ev ? ev.transparent : nil
      begin
        ev.transparent = true if ev
        eng.bgm_cut
        eng.letterbox(true, height: 30, duration: 0.42)

        # Spawn Kestrel at his EXACT live map tile in Frame 0 (pixel-identical to KESTREL.png!)
        k = eng.spawn_actor(:kestrel, sheet: "act_k5_kestrel_unbound", tx: kx, ty: ky,
                            dir: :down, grid: [4, 2], is_charset: false)
        k.set_cell(0)
        eng.pan_camera_to(kx, ky - 0.45, duration: 0.65, ease: :in_out)
        eng.zoom_map(1.20, duration: 0.72, focus: :kestrel, ease: :in_out)
        eng.set_tone(-34, -40, -10, 44, duration: 0.72)
        eng.wait(0.62)

        # Beat 1: Stoic arms-crossed focus -> heartbeat pulse -> gauntlet resonance spark!
        k.set_cell(1)
        eng.play_se("Heartbeat Sub-Pulse", volume: 92, pitch: 95)
        eng.wait(0.60)
        k.set_cell(2)
        eng.play_se("PF_SFX_PrecogFlash", volume: 86, pitch: 102)
        eng.spawn_vfx("k1_lit_arm", sheet: "pf_vfx_prism_lightning", tx: kx - 0.15, ty: ky - 0.25,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 0.85)
        eng.shake(power: 3.0, duration: 0.24)
        eng.wait(0.56)

        # Beat 2: Raises gauntleted right hand (Cell 3) -> clean hollow-core violet aura ignites!
        k.set_cell(3)
        eng.play_se("PF_SFX_AuraBurst", volume: 94)
        eng.attach_aura(:kestrel, row: 0, scale: 0.86, opacity: 185)
        eng.spawn_vfx("k1_flare", sheet: "Light1", tx: kx - 0.25, ty: ky - 0.55,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.55)
        eng.shake(power: 4.0, duration: 0.28)
        eng.wait(0.45)

        # Beat 3: Six Mega-Resonance Poké Ball orbs erupt into a hex formation around the reflection vault,
        # projecting translucent glowing animated Battle-Sprite ECHOES of Kestrel's 6 Mega Aces!
        mega_specs = [
          ["359_1", 0.60, true],   # Mega Absol     (top-left)
          ["212_1", 0.52, true],   # Mega Scizor    (mid-left)
          ["373_1", 0.48, true],   # Mega Salamence (bottom-left)
          ["065_1", 0.52, false],  # Mega Alakazam  (bottom-right)
          ["303_1", 0.54, false],  # Mega Mawile    (mid-right)
          ["475_1", 0.54, false],  # Mega Gallade   (top-right)
        ]
        # Clean balanced 6-point hex formation around (kx, ky) visible inside the 1.20x frame!
        hex_offsets = [
          [-2.15, -1.25], [-2.70, 0.10], [-1.95, 1.25],
          [ 1.95,  1.25], [ 2.70, 0.10], [ 2.15, -1.25],
        ]

        orbs = []
        echoes = []
        6.times do |oi|
          dx, dy = hex_offsets[oi]
          ox = kx + dx
          oy = ky + dy
          # Launch orb outward from Kestrel's belt to hex vertex with radiant starburst!
          orb = eng.spawn_vfx("k5_orb_#{oi}", sheet: "pf_vfx_k5_orbs", tx: kx, ty: ky - 0.25,
                              grid: [4, 1], frames: [0, 1, 2, 3], ticks: 3, loops: 99,
                              blend: :add, scale: 0.64, opacity: 245,
                              move_to: [ox, oy - 0.50, 0.20])
          orbs << [orb, ox, oy]
          eng.play_se("Ring Glass Harmonic", volume: 84, pitch: 98 + oi * 8)
          eng.spawn_vfx("k5_flare_#{oi}", sheet: "Light1", tx: ox, ty: oy - 0.35,
                        grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.52)

          # Materialize bright translucent animated Battle-Sprite echo of the Mega Ace!
          dex, sc, mir = mega_specs[oi]
          ec = eng.spawn_battler(:"k5_echo_#{oi}", dex: dex, tx: ox, ty: oy + 0.18,
                                 scale: sc, mirror: mir, anim_fps: 24.0,
                                 opacity: 215, blend: :add, shadow: false,
                                 color: Color.new(192, 152, 255, 110))
          echoes << ec
          eng.wait(0.36)
        end

        # Hold the 6-Mega hex formation for 0.90s so every Mega silhouette is clearly visible!
        eng.wait(0.90)

        # Beat 4: VIOLENT CONVERGENCE! Clear each orb's finished move_to lock so all 6 orbs AND
        # all 6 Mega echoes visibly swirl and rocket straight into Kestrel's iron gauntlet!
        orbs.each { |o_arr| o_arr[0].instance_variable_set(:@move_to, nil) }
        k.set_cell(4)
        k.tremble(duration: 2.0, amp: 2.5, freq: 48.0)
        eng.speedlines!(true, opacity: 165)
        eng.zoom_map(1.44, duration: 1.45, focus: :kestrel, ease: :in_cubic)
        eng.shake(power: 5.5, duration: 1.45)
        eng.play_se("PF_SFX_TitanLightning", volume: 92)
        eng.spawn_vfx("k1_vortex", sheet: "pf_vfx_origin_pulse", tx: kx, ty: ky - 0.20,
                      grid: [4, 2], frames: [0, 1, 2, 3], ticks: 2, loops: 5, blend: :add, scale: 1.15)
        eng.spawn_vfx("k1_dark_pull", sheet: "022-Darkness01", tx: kx, ty: ky - 0.25,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9, 10, 11], ticks: 2, loops: 3, blend: :add, scale: 0.72)

        # Spiral orbs & echoes inward smoothly over 44 frames (1.47s)
        44.times do |fi|
          u = (fi + 1) / 44.0
          k_e = Ease.apply(:in_cubic, u)
          swirl = u * Math::PI * 1.45
          6.times do |oi|
            dx0, dy0 = hex_offsets[oi]
            r_sc = 1.0 - k_e
            ca, sa = Math.cos(swirl), Math.sin(swirl)
            rx = (dx0 * ca - dy0 * sa) * r_sc
            ry = (dx0 * sa + dy0 * ca) * r_sc * 0.78
            orbs[oi][0].set_tile(kx + rx, ky - 0.30 + ry)
            echoes[oi].set_tile(kx + rx, ky + 0.10 + ry)
            echoes[oi].opacity = [(215 * (1.0 - u * 0.94)).round, 0].max
          end
          if fi == 14 || fi == 28 || fi == 38
            eng.spawn_vfx("k1_surge_#{fi}", sheet: "015-Fire01", tx: kx, ty: ky - 0.30,
                          grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.72)
            eng.spawn_vfx("k1_bolt_#{fi}", sheet: "pf_vfx_prism_lightning", tx: kx, ty: ky - 0.35,
                          grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.08)
          end
          eng.step_frame
        end
        6.times do |oi|
          orbs[oi][0].stop!
          eng.remove_actor(:"k5_echo_#{oi}")
        end

        # Climax: TimeStop + warm-gold blinding flash ramp straight into Shatter CG!
        eng.speedlines!(false)
        eng.play_se("PF_SFX_TimeStop", volume: 96)
        eng.flash_ramp(color: [255, 242, 212], steps: [48, 110, 175, 230, 255], step_dur: 0.05, hold_dur: 0.30, fade_dur: 0.02)
        eng.wait(0.35)

        # Preserve EXACT curtain z-order handoff into kestrel_gauntlet_shatter(from_white: true)!
        if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:set_curtain_color!)
          Prismfall::KestrelMemoryGauntlet.set_curtain_color!(Color.new(255, 242, 212, 255))
        end
        2.times { Graphics.update }
      ensure
        ev.transparent = was_trans if ev && !was_trans.nil?
        eng.dispose
      end
      true
    end

    #---------------------------------------------------------------------------
    # KESTREL ACT 5 v11 LIVE-MAP OVERDRIVE ANIM #2: "UNBOUND AWAKENING"
    # Opens seamlessly from the warm-white Shatter CG handoff onto the cratered
    # reflection vault with drifting slow-motion glass shards, crimson-gold
    # unbound aura ignition, crisp opaque EBDX/VS/KESTREL_OVERDRIVE.png anime
    # cut-in bar, and final Black Flash impact snap -> capture_live_curtain!
    #---------------------------------------------------------------------------
    def play_k5_overdrive_anim_2(route: :normal, capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      ev, kx, ky = pf_find_kestrel_stage
      was_trans = ev ? ev.transparent : nil
      begin
        ev.transparent = true if ev
        eng.letterbox(true, height: 30, duration: 0.01)

        # Pick up DIRECTLY on the cratered reflection pool tile with Kestrel in Shatter pose (Cell 5)!
        eng.stamp_ground_scar(kx, ky, variant: 1, scale: 1.15)
        k = eng.spawn_actor(:kestrel, sheet: "act_k5_kestrel_unbound", tx: kx, ty: ky,
                            dir: :down, grid: [4, 2], is_charset: false)
        k.set_cell(5)
        eng.attach_aura(:kestrel, row: 1, scale: 0.92, opacity: 195)
        eng.set_camera_tile(kx, ky - 0.35)
        eng.zoom_map(1.40, duration: 0.01, focus: :kestrel)
        eng.set_tone(24, -14, -22, 12, duration: 0.01)

        # Dissolve warm-white flash & lower Shatter CG curtain cleanly underneath!
        eng.flash(color: [255, 242, 212], power: 255, duration: 0.45)
        eng.step_frame
        if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
          Prismfall::KestrelMemoryGauntlet.lower_curtain!
        end

        # Beat 1: Slow-motion glass shards drifting outward + shatter shockwave ripples!
        eng.play_se("PF_SFX_FireForce_Boom", volume: 96)
        eng.play_se("Glass Shatter Burst", volume: 90, pitch: 94)
        eng.shake(power: 10.5, duration: 0.48)
        eng.spawn_vfx("k2_ring_exp", sheet: "030-Explosion01", tx: kx, ty: ky - 0.25,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 3, blend: :add, scale: 0.90)
        eng.spawn_vfx("k2_fire_ring", sheet: "015-Fire01", tx: kx, ty: ky - 0.20,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 3, blend: :add, scale: 0.85)
        # 6 slow-motion glass shard clusters drifting radially outward!
        [[-1.8, -1.1], [1.8, -1.0], [-2.1, 0.3], [2.1, 0.3], [-1.3, 1.0], [1.3, 1.0]].each_with_index do |(dx, dy), si|
          eng.spawn_vfx("k2_sh_#{si}", sheet: "pf_vfx_glass_shards", tx: kx, ty: ky - 0.35,
                        grid: [4, 2], frames: [0, 1, 2, 3], ticks: 4, loops: 3, blend: :add,
                        scale: 0.94, move_to: [kx + dx, ky - 0.35 + dy, 1.45], arc_h: 20.0, opacity: 230)
        end
        eng.wait(1.15)

        # Beat 2: Gauntlet gone — Kestrel steadies bare glowing gold hand (Cell 6) -> rises to Unbound Stance (Cell 7)!
        k.set_cell(6)
        eng.zoom_map(1.22, duration: 0.82, focus: :kestrel, ease: :out_cubic)
        eng.set_tone(32, -16, -24, 10, duration: 0.65)
        eng.play_se("PF_SFX_AuraBurst", volume: 96)
        eng.spawn_vfx("k2_gold_burst", sheet: "Light1", tx: kx, ty: ky - 0.30,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.78)
        k.flash_color(255, 224, 130, 210, duration: 0.34)
        eng.wait(0.80)

        k.set_cell(7)
        eng.play_se("PF_SFX_SwordUnsheathe", volume: 96)
        eng.spawn_vfx("k2_stance_fire", sheet: "015-Fire01", tx: kx, ty: ky - 0.25,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.80)
        eng.spawn_vfx("k2_stance_elec", sheet: "electric1", tx: kx, ty: ky - 0.30,
                      grid: [5, 3], frames: [0, 1, 2, 3, 4], ticks: 2, blend: :add, scale: 0.65)
        eng.shake(power: 6.0, duration: 0.32)
        eng.wait(0.70)

        # Beat 3: Crisp 100% OPAQUE Crimson-Gold Anime VS Cut-In using EBDX/VS/KESTREL_OVERDRIVE.png!
        eng.anime_cutin!("KESTREL_OVERDRIVE",
                         bg_color: Color.new(26, 8, 16, 255),
                         bg_mid: Color.new(64, 16, 28, 255),
                         accent: Color.new(255, 198, 76, 255),
                         duration: 1.15, se: "PF_SFX_EyeLockFlash", from_left: true, crop_y: 4)

        # Beat 4: Final 2-frame Black Flash impact snap + heroic Unbound hold -> capture_live_curtain!
        eng.speedlines!(true, opacity: 175)
        eng.spawn_vfx("k2_fin_div", sheet: "Divine_Smash", tx: kx, ty: ky - 0.30,
                      grid: [5, 3], frames: [10, 11, 12, 13, 14], ticks: 2, blend: :add, scale: 0.75)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.16,
                          se: "PF_SFX_BlackFlash", se2: "PF_SFX_FireForce_Shockwave",
                          shake_power: 12.0, shake_dur: 0.42)
        eng.wait(0.55)
        eng.speedlines!(false)
        eng.wait(0.65)

        # Capture the LIVE Unbound Blade stance onto curtain for seamless VS Cut-In & 6v6 Singles fight!
        if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:capture_live_curtain!)
          Prismfall::KestrelMemoryGauntlet.capture_live_curtain!
        end
        2.times { Graphics.update }
      ensure
        ev.transparent = was_trans if ev && !was_trans.nil?
        eng.dispose
      end
      true
    end

    #===========================================================================
    # SAKUGA NPC FIGHT #2 (EARLY-GAME ACT I — Map 111 Accord Proving Ring):
    # "FIVE-STANCE PROVING — KAITO REN'S DOJO DEMONSTRATION"
    #
    # Kaito Ren (Veteran Sawk 539.png + Lucario 448.png) vs. Defiant Blackbelt
    # Challenger (Machamp 068.png) on Map 111's grand crimson proving carpet.
    # Paced 1 tempo slower (~21-22s), 100% pure non-vocal SFX!
    #===========================================================================
    def play_ch01_kaito_dojo_sakuga(capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      hidden_events = []
      begin
        eng.transfer_map(111, 10, 11, hide_player: true)
        if $game_map && $game_map.events
          $game_map.events.each_value do |ev|
            next if ev.name.to_s.empty?
            if ev.name =~ /Warden Kaito|Kaito Sawk|Stance of the Belt|Dojo Guide/i
              hidden_events << [ev, ev.transparent]
              ev.transparent = true
            end
          end
        end

        #-----------------------------------------------------------------------
        # ACT I — DOJO RING SETUP (~5.4s)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.letterbox(true, height: 30, duration: 0.55)
        eng.set_tone(12, 4, -10, 0, duration: 0.55)
        eng.set_camera_tile(10.0, 9.6)

        kaito = eng.spawn_actor(:kaito, sheet: "KAITO", tx: 6.0, ty: 12.6, dir: :right)
        chall = eng.spawn_actor(:chall, sheet: "trainer_BLACKBELT", tx: 14.2, ty: 12.6, dir: :left)
        eng.play_bgm("Town - Elowen", volume: 78)
        eng.pan_camera_to(10.0, 11.4, duration: 0.90, ease: :in_out)
        eng.wait(0.95)

        chall.move_to(13.6, 12.6, duration: 0.50, walk: true, dir: :left)
        eng.wait(0.50)
        eng.play_se("Battle throw", volume: 88)
        chall.hop(height: 8, duration: 0.28)
        eng.wait(0.32)

        machamp = eng.spawn_battler(:machamp, dex: "068", tx: 11.8, ty: 12.6,
                                    scale: 0.92, mirror: false, anim_fps: 22.0)
        machamp.off_y = -180.0
        eng.play_cry(:MACHAMP, volume: 90)
        10.times do |i|
          u = Ease.apply(:in_cubic, (i + 1) / 10.0)
          machamp.off_y = -180.0 * (1.0 - u)
          eng.step_frame
        end
        machamp.off_y = 0.0
        machamp.squash_to(1.22, 0.76, duration: 0.09)
        eng.play_se("PF_SFX_FireForce_Boom", volume: 92)
        eng.spawn_vfx("m_land_dust", sheet: "pf_vfx_smoke_and_motes", tx: 11.8, ty: 12.6,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :normal, scale: 1.15)
        eng.shake(power: 7.5, duration: 0.36)
        eng.wait(0.18)
        machamp.squash_to(1.0, 1.0, duration: 0.22)
        eng.wait(0.45)

        kaito.set_pose("pose_KAITO", 1)
        eng.play_se("PF_SFX_SwordUnsheathe", volume: 86, pitch: 96)
        eng.spawn_vfx("s_pop", sheet: "Light1", tx: 8.6, ty: 11.9,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.45)
        eng.spawn_vfx("l_pop", sheet: "Light1", tx: 7.5, ty: 13.5,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.45)
        sawk    = eng.spawn_battler(:sawk, dex: "539", tx: 8.6, ty: 11.9,
                                    scale: 0.80, mirror: true, anim_fps: 24.0)
        lucario = eng.spawn_battler(:lucario, dex: "448", tx: 7.5, ty: 13.5,
                                    scale: 0.82, mirror: true, anim_fps: 24.0)
        sawk.hop(height: 16, duration: 0.34)
        lucario.hop(height: 18, duration: 0.34)
        eng.play_cry(:SAWK, volume: 86)
        eng.wait(0.85)

        #-----------------------------------------------------------------------
        # ACT II — MACHAMP CROSS CHOP SLAM & SAWK STURDY GOLDEN PARRY (~6.2s)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.play_bgm("B2W2 212 PWT Final Round!", volume: 84)
        eng.speedlines!(true, opacity: 140)

        eng.windup_crouch!(:machamp, pull_dx: 0.35, duration: 0.52, sx: 1.22, sy: 0.78,
                           tilt_deg: -16.0, glow: [255, 130, 75, 200], face_tx: 8.6,
                           se: "PF_SFX_FireForce_Punch", pitch: 88)
        eng.lunge_strike!(:machamp, 9.4, 12.1, duration: 0.40, ghosts: 5,
                          tint: Color.new(255, 145, 72, 220), arc_h: 54.0, tilt_deg: 20.0,
                          ease: :in_cubic, settle: false)

        # Sawk's Sturdy golden aura absorbs the slam dead-cold!
        sawk.squash_to(1.22, 0.80, duration: 0.08)
        eng.play_se("PF_SFX_ArmorHarden", volume: 96)
        eng.play_se("PF_SFX_FireForce_Boom", volume: 90, pitch: 108)
        eng.attach_aura(:sawk, row: 1, scale: 0.96, opacity: 185)
        eng.spawn_vfx("s_sturdy", sheet: "030-Explosion01", tx: 9.0, ty: 12.0,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.72)
        eng.spawn_vfx("s_spark", sheet: "electric1", tx: 9.1, ty: 11.9,
                      grid: [5, 3], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.56)
        sawk.flash_color(255, 228, 120, 220, duration: 0.34)
        eng.shake(power: 9.0, duration: 0.34)
        eng.trigger_hitstop(0.16)
        eng.wait(0.42)
        sawk.squash_to(1.0, 1.0, duration: 0.18)

        # Sawk karate-palm counter-thrust blasts Machamp back!
        sawk.squash_to(0.86, 1.18, duration: 0.08)
        sawk.tilt_to(-16.0, duration: 0.08)
        eng.play_se("PF_SFX_SwordParry", volume: 96, pitch: 104)
        eng.spawn_vfx("s_parry", sheet: "Aerial Ace", tx: 9.6, ty: 12.0,
                      grid: [4, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.64)
        eng.knockback_slide!(:machamp, 12.2, 12.6, duration: 0.48, arc_h: 18.0, tilt_deg: 22.0,
                             tint: Color.new(255, 165, 95, 200), dust: true)
        sawk.squash_to(1.0, 1.0, duration: 0.16)
        sawk.tilt_to(0.0, duration: 0.16)
        eng.wait(0.48)

        # Machamp seismic ground stomp wave -> Lucario agilely leaps over it!
        eng.windup_crouch!(:machamp, pull_dy: 0.15, duration: 0.38, sx: 1.20, sy: 0.78,
                           glow: [255, 110, 70, 185], face_tx: 7.5)
        eng.play_se("PF_SFX_FireForce_Boom", volume: 92, pitch: 90)
        eng.spawn_vfx("m_stomp", sheet: "Earth1", tx: 11.4, ty: 12.7,
                      grid: [5, 2], frames: [2, 3, 4, 5, 6], ticks: 2, blend: :normal, scale: 0.68)
        eng.shake(power: 7.5, duration: 0.28)
        eng.lunge_strike!(:lucario, 8.2, 13.4, duration: 0.34, ghosts: 4,
                          tint: Color.new(115, 225, 255, 220), arc_h: 36.0, tilt_deg: 16.0,
                          se: "PF_SFX_FlashStep_Sonido", pitch: 112)
        eng.wait(0.26)

        #-----------------------------------------------------------------------
        # ACT III — LUCARIO TRAVELING AURA SPHERE & MID-RING CLASH (~5.6s)
        #-----------------------------------------------------------------------
        eng.attach_aura(:lucario, row: 0, scale: 0.94, opacity: 185)
        eng.play_cry(:LUCARIO, volume: 88)
        eng.spawn_vfx("l_charge", sheet: "pf_vfx_origin_pulse", tx: lucario.tx + 0.35, ty: lucario.ty - 0.35,
                      grid: [4, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.62)
        eng.windup_crouch!(:lucario, pull_dx: -0.30, duration: 0.48, sx: 1.20, sy: 0.80,
                           tilt_deg: 14.0, glow: [110, 225, 255, 215], face_tx: 12.2,
                           se: "PF_SFX_CeroBeam", pitch: 112)

        eng.fire_projectile!(:lucario, to_tx: 11.4, to_ty: 12.6,
                             sheet: "pf_vfx_origin_pulse", grid: [4, 2], frames: [0, 1, 2, 3],
                             travel_dur: 0.46, scale: 0.66, blend: :add, arc_h: 6.0,
                             launch_se: "PF_SFX_AuraBurst", launch_pitch: 114,
                             hit_se: "PF_SFX_FireForce_Punch", hit_pitch: 96,
                             hit_sheet: "pf_vfx_beam_clash_core", hit_grid: [4, 2],
                             hit_frames: 0..7, hit_scale: 0.90,
                             hit_target_id: :machamp, shake_power: 8.5, hitstop: 0.14)

        machamp.tremble(duration: 0.50, amp: 4.0)
        eng.spawn_vfx("clash_m_el", sheet: "electric1", tx: 11.6, ty: 12.5,
                      grid: [5, 3], frames: [9, 10, 11, 12, 13], ticks: 2, blend: :add, scale: 0.70)
        eng.punch_zoom!(scale: 1.24, focus: [10.4, 12.4], in_sec: 0.14, hold_sec: 0.30, out_sec: 0.28)
        eng.wait(0.32)

        #-----------------------------------------------------------------------
        # ACT IV — OPAQUE EBDX/VS/KAITO ANIME CUT-IN & TWIN MARTIAL FINISHER (~5.8s)
        #-----------------------------------------------------------------------
        eng.speedlines!(false)
        eng.anime_cutin!("KAITO",
                         bg_color: Color.new(12, 18, 36, 255),
                         bg_mid: Color.new(26, 40, 76, 255),
                         accent: Color.new(255, 196, 72, 255),
                         duration: 1.08, se: "PF_SFX_EyeLockFlash", from_left: true, crop_y: 4)

        eng.speedlines!(true, opacity: 160)
        sawk.squash_to(0.84, 1.20, duration: 0.07)
        lucario.squash_to(0.84, 1.20, duration: 0.07)
        sawk.tilt_to(-20.0, duration: 0.08)
        lucario.tilt_to(-18.0, duration: 0.08)
        sawk.move_to(12.2, 11.8, duration: 0.40, arc_h: 46.0, ease: :in_cubic)
        lucario.move_to(11.6, 13.0, duration: 0.40, arc_h: 18.0, ease: :in_cubic)
        eng.play_se("PF_SFX_FlashStep_Sonido", volume: 92, pitch: 114)

        12.times do |fi|
          if fi.even?
            eng.instance_variable_get(:@sakuga_ghosts) << AfterimageGhost.new(eng, sawk, tint: Color.new(255, 208, 92, 230), life: 0.38)
            eng.instance_variable_get(:@sakuga_ghosts) << AfterimageGhost.new(eng, lucario, tint: Color.new(115, 230, 255, 230), life: 0.38)
          end
          eng.step_frame
        end

        eng.bgm_fade(0.16)
        eng.spawn_slash("k_fin_1", 11.9, 12.4, red: false, scale: 1.38, mirror: false)
        eng.spawn_slash("k_fin_2", 11.9, 12.4, red: true, scale: 1.38, mirror: true)
        eng.spawn_vfx("k_fin_div", sheet: "Divine_Smash", tx: 11.9, ty: 12.3,
                      grid: [5, 3], frames: [0, 1, 2, 3, 4], ticks: 2, blend: :add, scale: 0.68)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.16,
                          se: "PF_SFX_BlackFlash", se2: "PF_SFX_FireForce_Shockwave",
                          shake_power: 12.5, shake_dur: 0.46)

        sawk.squash_to(1.0, 1.0, duration: 0.16)
        sawk.tilt_to(0.0, duration: 0.16)
        lucario.squash_to(1.0, 1.0, duration: 0.16)
        lucario.tilt_to(0.0, duration: 0.16)
        eng.spawn_vfx("k_fin_exp", sheet: "030-Explosion01", tx: 11.9, ty: 12.4,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.85)
        eng.knockback_slide!(:machamp, 13.0, 12.6, duration: 0.48, arc_h: 18.0, tilt_deg: 22.0,
                             tint: Color.new(255, 155, 95, 200), dust: true)
        eng.speedlines!(false)
        machamp.squash_to(1.16, 0.80, duration: 0.30)
        machamp.crouch_to(6, duration: 0.30)
        eng.wait(0.65)

        #-----------------------------------------------------------------------
        # ACT V — RESPECTFUL DOJO BOW & CLOSING WISDOM (~4.0s)
        #-----------------------------------------------------------------------
        eng.detach_aura(:sawk)
        eng.detach_aura(:lucario)
        # Clean non-overlapping victorious flanking stances!
        sawk.move_to(8.8, 11.9, duration: 0.40, arc_h: 24.0, ease: :out_cubic)
        lucario.move_to(7.5, 13.5, duration: 0.40, arc_h: 24.0, ease: :out_cubic)
        eng.wait(0.46)
        sawk.mirror = true
        lucario.mirror = true

        chall.show_emote(:sweat, duration: 0.60)
        eng.play_se("Battle recall", volume: 88)
        eng.spawn_vfx("m_rec", sheet: "Light1", tx: 13.0, ty: 12.4,
                      grid: [5, 3], frames: [5, 6, 7, 8], ticks: 2, blend: :add, scale: 0.50)
        machamp.visible = false
        eng.wait(0.42)
        kaito.restore_charset("KAITO", dir: :right)
        kaito.crouch_to(4, duration: 0.24)
        chall.crouch_to(4, duration: 0.24)
        eng.wait(0.40)
        kaito.crouch_to(0, duration: 0.24)
        chall.crouch_to(0, duration: 0.24)
        eng.wait(0.30)

        eng.say(:KAITO, :neutral, "Power without stance shatters on the first counter. That is the Accord way.")
        eng.wait(0.40)
        eng.letterbox(false, duration: 0.45)
        eng.wait(0.28)
      ensure
        hidden_events.each { |ev, was| ev.transparent = was rescue nil }
        eng.dispose
      end
      true
    end

    #===========================================================================
    # SAKUGA NPC FIGHT #3 (ACT I CLIMAX — Map 195 Lumen City Spire District):
    # "SPIRE BULWARK — CHAMPION VALEN'S INTERCEPT"
    #
    # Champion Valen (Bronzong 437.png + Gallade 475.png) vs. Hollow Splitter
    # Operatives (Chandelure 609.png + Houndoom 229.png) on the Golden Compass
    # Medallion Plaza (22, 28) of Map 195. Paced 1 tempo slower (~21-22s), 0 vocal SFX!
    #===========================================================================
    def play_ch05_valen_spire_sakuga(capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      hidden_events = []
      begin
        eng.transfer_map(195, 22, 28, hide_player: true)
        if $game_map && $game_map.events
          $game_map.events.each_value do |ev|
            next if ev.name.to_s.empty?
            if ev.name =~ /Spire Architect|Directorate Inspector|Gala Correspondent/i
              hidden_events << [ev, ev.transparent]
              ev.transparent = true
            end
          end
        end

        #-----------------------------------------------------------------------
        # ACT I — SPIRE APPROACH PAN & HOLLOW AMBUSH (~5.5s)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.letterbox(true, height: 30, duration: 0.55)
        eng.set_tone(-22, -26, 14, 10, duration: 0.55)
        # Establishing glide down from the Lumen Spire staircase to the Golden Compass Plaza!
        eng.set_camera_tile(22.0, 23.5)

        valen  = eng.spawn_actor(:valen, sheet: "VALEN", tx: 17.4, ty: 28.0, dir: :right)
        hadmin = eng.spawn_actor(:hadmin, sheet: "trainer_HOLLOW_ADMIN", tx: 27.0, ty: 28.0, dir: :left)
        hgr1   = eng.spawn_actor(:hgr1, sheet: "trainer_HOLLOW_GRUNT_M", tx: 27.8, ty: 26.5, dir: :left)
        hgr2   = eng.spawn_actor(:hgr2, sheet: "trainer_HOLLOW_GRUNT_F", tx: 27.8, ty: 29.5, dir: :left)
        eng.play_bgm("Mood - Mystery", volume: 80)
        eng.pan_camera_to(22.0, 27.8, duration: 1.15, ease: :in_out)
        eng.wait(1.20)

        hadmin.move_to(26.2, 28.0, duration: 0.52, walk: true, dir: :left)
        eng.wait(0.52)
        eng.play_se("Battle throw", volume: 88)
        hadmin.hop(height: 8, duration: 0.28)
        eng.wait(0.30)

        eng.spawn_vfx("ch_pop", sheet: "022-Darkness01", tx: 24.5, ty: 26.9,
                      grid: [5, 3], frames: [0, 1, 2, 3, 4], ticks: 2, blend: :add, scale: 0.56)
        eng.spawn_vfx("hd_pop", sheet: "015-Fire01", tx: 24.5, ty: 29.2,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.56)
        chandelure = eng.spawn_battler(:chandelure, dex: "609", tx: 24.5, ty: 26.9,
                                       scale: 0.78, mirror: false, anim_fps: 24.0, aura_row: 1)
        houndoom   = eng.spawn_battler(:houndoom, dex: "229", tx: 24.5, ty: 29.2,
                                       scale: 0.80, mirror: false, anim_fps: 24.0)
        eng.play_cry(:CHANDELURE, volume: 86)
        eng.wait(0.55)
        eng.play_cry(:HOUNDOOM, volume: 84)
        eng.wait(0.60)

        #-----------------------------------------------------------------------
        # ACT II — HOLLOW DARK-FLAME BARRAGE VS. BRONZONG PSYCHIC BULWARK (~7.0s)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.play_bgm("Battle - Voss", volume: 84)
        eng.speedlines!(true, opacity: 145)

        chandelure.squash_to(1.18, 0.82, duration: 0.34)
        houndoom.squash_to(1.18, 0.82, duration: 0.34)
        chandelure.flash_color(210, 85, 255, 210, duration: 0.44)
        houndoom.flash_color(255, 115, 65, 210, duration: 0.44)
        eng.play_se("PF_SFX_WillpowerWave", volume: 88, pitch: 94)
        eng.wait(0.48)
        chandelure.squash_to(1.0, 1.0, duration: 0.16)
        houndoom.squash_to(1.0, 1.0, duration: 0.16)

        # Volley #1: Staggered Shadow Ball & Fireball flying visibly across the Golden Compass!
        eng.fire_projectile!(:chandelure, to_tx: 20.8, to_ty: 27.6,
                             sheet: "022-Darkness01", grid: [5, 3], frames: [0, 1, 2, 3, 4],
                             travel_dur: 0.48, scale: 0.58, blend: :normal, arc_h: 10.0,
                             launch_se: "PF_SFX_FireForce_Punch", launch_pitch: 110,
                             wait_arrival: false)
        eng.wait(0.18)
        eng.fire_projectile!(:houndoom, to_tx: 20.8, to_ty: 28.6,
                             sheet: "015-Fire01", grid: [5, 2], frames: [5, 6, 7],
                             travel_dur: 0.48, scale: 0.56, blend: :add, arc_h: 8.0,
                             launch_se: "PF_SFX_FireForce_Punch", launch_pitch: 96,
                             wait_arrival: false)
        eng.wait(0.20)

        # Bronzong drops in front of Valen -> Psychic Barrier deflects Volley #1!
        valen.set_pose("pose_VALEN", 1)
        bronzong = eng.spawn_battler(:bronzong, dex: "437", tx: 20.6, ty: 28.4,
                                     scale: 0.88, mirror: true, anim_fps: 22.0)
        bronzong.off_y = -190.0
        eng.play_cry(:BRONZONG, volume: 90)
        9.times do |i|
          u = Ease.apply(:in_cubic, (i + 1) / 9.0)
          bronzong.off_y = -190.0 * (1.0 - u)
          eng.step_frame
        end
        bronzong.off_y = 0.0
        bronzong.squash_to(1.22, 0.78, duration: 0.09)

        eng.play_se("Ring Glass Harmonic", volume: 96, pitch: 86)
        eng.play_se("PF_SFX_FireForce_Boom", volume: 94)
        eng.attach_aura(:bronzong, row: 0, scale: 1.12, opacity: 185)
        eng.spawn_vfx("bz_shield", sheet: "pf_vfx_origin_pulse", tx: 21.0, ty: 28.2,
                      grid: [4, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 1.25)
        eng.spawn_vfx("bz_deflect1", sheet: "Light1", tx: 21.2, ty: 27.6,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.68)
        eng.spawn_vfx("bz_deflect2", sheet: "030-Explosion01", tx: 21.2, ty: 28.6,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.70)
        eng.spawn_vfx("bz_shards", sheet: "pf_vfx_glass_shards", tx: 21.5, ty: 28.2,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.15)
        eng.shake(power: 9.0, duration: 0.36)
        eng.trigger_hitstop(0.14)
        eng.wait(0.32)
        bronzong.squash_to(1.0, 1.0, duration: 0.20)
        eng.wait(0.30)

        # Volley #2: Chandelure fires a second Shadow Ball -> Bronzong reflects a Psychic counter-wave back!
        eng.fire_projectile!(:chandelure, to_tx: 21.2, to_ty: 28.2,
                             sheet: "022-Darkness01", grid: [5, 3], frames: [0, 1, 2, 3, 4],
                             travel_dur: 0.40, scale: 0.58, blend: :normal, arc_h: 8.0,
                             launch_se: "PF_SFX_FireForce_Punch", launch_pitch: 118,
                             hit_se: "PF_SFX_ArmorHarden", hit_pitch: 108,
                             hit_sheet: "Light1", hit_grid: [5, 3], hit_frames: [5, 6, 7, 8],
                             hit_scale: 0.65, shake_power: 5.5, hitstop: 0.08)
        eng.wait(0.18)
        eng.fire_projectile!(:bronzong, to_tx: 24.4, to_ty: 28.0,
                             sheet: "pf_vfx_origin_pulse", grid: [4, 2], frames: [0, 1, 2, 3],
                             travel_dur: 0.40, scale: 0.68, blend: :add, arc_h: 4.0,
                             launch_se: "Ring Glass Harmonic", launch_pitch: 112,
                             hit_se: "PF_SFX_FireForce_Boom", hit_pitch: 106,
                             hit_sheet: "030-Explosion01", hit_grid: [5, 2], hit_frames: [0, 1, 2, 3],
                             hit_scale: 0.72, hit_target_id: :chandelure, shake_power: 7.0, hitstop: 0.10)
        eng.wait(0.32)

        #-----------------------------------------------------------------------
        # ACT III — OPAQUE EBDX/VS/VALEN ANIME CUT-IN & GALLADE HEX-BLINK BLITZ (~7.0s)
        #-----------------------------------------------------------------------
        eng.speedlines!(false)
        eng.anime_cutin!("VALEN",
                         bg_color: Color.new(12, 20, 42, 255),
                         bg_mid: Color.new(24, 46, 86, 255),
                         accent: Color.new(255, 212, 92, 255),
                         duration: 1.08, se: "PF_SFX_EyeLockFlash", from_left: true, crop_y: 4)

        eng.speedlines!(true, opacity: 165)
        eng.play_se("PF_SFX_SwordUnsheathe", volume: 96)
        eng.spawn_vfx("gal_pop", sheet: "Light1", tx: 19.3, ty: 26.5,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.54)
        gallade = eng.spawn_battler(:gallade, dex: "475", tx: 19.3, ty: 26.5,
                                    scale: 0.84, mirror: true, anim_fps: 26.0, aura_row: 0)
        eng.play_cry(:GALLADE, volume: 88)
        eng.windup_crouch!(:gallade, pull_dx: -0.25, duration: 0.44, sx: 1.20, sy: 0.78,
                           tilt_deg: 16.0, glow: [120, 255, 220, 215], face_tx: 24.5)

        eng.lunge_strike!(:gallade, 22.0, 25.5, duration: 0.32, ghosts: 5,
                          tint: Color.new(110, 245, 225, 230), arc_h: 34.0, tilt_deg: 20.0,
                          se: "PF_SFX_FlashStep_Sonido", pitch: 112, settle: false)
        eng.wait(0.12)
        eng.lunge_strike!(:gallade, 23.0, 29.8, duration: 0.32, ghosts: 5,
                          tint: Color.new(135, 210, 255, 230), arc_h: 30.0, tilt_deg: 20.0,
                          se: "PF_SFX_FlashStep_Sonido", pitch: 122, settle: false)
        eng.wait(0.12)

        # Sacred Sword Cross-Slash straight through Chandelure & Houndoom!
        eng.lunge_strike!(:gallade, 25.2, 27.2, duration: 0.34, ghosts: 6,
                          tint: Color.new(150, 255, 235, 240), arc_h: 28.0, tilt_deg: 22.0,
                          se: "PF_SFX_SwordParry", pitch: 118, settle: false)

        eng.bgm_fade(0.16)
        eng.spawn_slash("v_fin_1", 24.5, 27.0, red: false, scale: 1.42, mirror: false)
        eng.spawn_slash("v_fin_2", 24.5, 29.1, red: false, scale: 1.42, mirror: true)
        eng.spawn_vfx("v_fin_div", sheet: "Divine_Smash", tx: 24.5, ty: 28.0,
                      grid: [5, 3], frames: [0, 1, 2, 3, 4], ticks: 2, blend: :add, scale: 0.84)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.16,
                          se: "PF_SFX_BlackFlash", se2: "PF_SFX_FireForce_Shockwave",
                          shake_power: 13.0, shake_dur: 0.48)

        gallade.squash_to(1.0, 1.0, duration: 0.16)
        gallade.tilt_to(0.0, duration: 0.16)
        eng.detach_aura(:chandelure)
        eng.stamp_ground_scar(24.8, 28.4, variant: 0, scale: 1.12)
        eng.spawn_vfx("v_fin_exp", sheet: "030-Explosion01", tx: 24.5, ty: 28.0,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.90)
        chandelure.move_to(25.9, 26.6, duration: 0.46, arc_h: 18.0, ease: :out_cubic)
        eng.knockback_slide!(:houndoom, 25.9, 29.4, duration: 0.48, arc_h: 16.0, tilt_deg: 22.0,
                             tint: Color.new(255, 115, 85, 200), dust: true)
        eng.speedlines!(false)
        eng.wait(0.55)

        #-----------------------------------------------------------------------
        # ACT IV — HOLLOW RETREAT & CHAMPION STAND (~4.2s)
        #-----------------------------------------------------------------------
        eng.set_tone(-6, -6, 8, 4, duration: 0.65)
        eng.detach_aura(:bronzong)
        eng.detach_aura(:gallade)
        # Clean non-overlapping victorious formation beside Valen!
        gallade.move_to(19.3, 26.4, duration: 0.40, arc_h: 26.0, ease: :out_cubic)
        eng.wait(0.46)
        gallade.mirror = true

        hadmin.show_emote(:shock, duration: 0.60)
        eng.play_se("Battle recall", volume: 88)
        eng.spawn_vfx("h_rec1", sheet: "Light1", tx: 25.9, ty: 26.6,
                      grid: [5, 3], frames: [5, 6, 7, 8], ticks: 2, blend: :add, scale: 0.48)
        eng.spawn_vfx("h_rec2", sheet: "Light1", tx: 25.9, ty: 29.4,
                      grid: [5, 3], frames: [5, 6, 7, 8], ticks: 2, blend: :add, scale: 0.48)
        chandelure.visible = false
        houndoom.visible = false
        hadmin.move_to(30.0, 28.0, duration: 0.72, walk: true, dir: :right)
        hgr1.move_to(30.6, 26.5, duration: 0.72, walk: true, dir: :right)
        hgr2.move_to(30.6, 29.5, duration: 0.72, walk: true, dir: :right)
        eng.wait(0.72)
        hadmin.visible = false; hgr1.visible = false; hgr2.visible = false

        eng.say(:VALEN, :neutral, "The Spire stands on more than stone. Stand down.")
        eng.wait(0.42)
        eng.letterbox(false, duration: 0.45)
        eng.wait(0.28)
      ensure
        hidden_events.each { |ev, was| ev.transparent = was rescue nil }
        eng.dispose
      end
      true
    end

    #===========================================================================
    # SAKUGA NPC FIGHT #4 (ACT III CLASH — Map 343 Lucent Tribunal Ward):
    # "VERDICT VS. FANG — WARDEN ILSA VS. WARDEN SIGRUN"
    #
    # Warden Ilsa (Mega Gardevoir 282_1.png) vs. Warden Sigrun (Garchomp 445.png)
    # on Map 343's Golden Tribunal Medallion Plaza (21, 19) directly before the
    # Glass Court Rotunda stairs! Dual opaque EBDX/VS cut-ins + mid-arena beam
    # clash cracking the courtyard marble! Paced 1 tempo slower (~22-24s), 0 vocal SFX!
    #===========================================================================
    def play_ch13_ilsa_vs_sigrun_sakuga(capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      hidden_events = []
      begin
        eng.transfer_map(343, 21, 18, hide_player: true)
        if $game_map && $game_map.events
          $game_map.events.each_value do |ev|
            next if ev.name.to_s.empty?
            if ev.name =~ /Guard|Clerk|Observer|Lawyer|Reporter|Hawker|Chorister/i
              hidden_events << [ev, ev.transparent]
              ev.transparent = true
            end
          end
        end

        #-----------------------------------------------------------------------
        # ACT I — GLASS COURT STAIRS PAN & TRIBUNAL STANDOFF (~5.4s)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.letterbox(true, height: 30, duration: 0.55)
        eng.set_tone(-18, -18, 12, 16, duration: 0.55)
        # Glide smoothly down from the Glass Court Rotunda facade to the Golden Medallion!
        eng.set_camera_tile(21.0, 15.2)

        ilsa   = eng.spawn_actor(:ilsa, sheet: "ILSA", tx: 14.8, ty: 19.0, dir: :right)
        sigrun = eng.spawn_actor(:sigrun, sheet: "SIGRUN", tx: 27.2, ty: 19.0, dir: :left)
        eng.play_bgm("Mood - Mystery", volume: 82)
        eng.pan_camera_to(21.0, 18.2, duration: 1.05, ease: :in_out)
        eng.wait(1.10)

        # Wardens step to clean outer flanks with generous breathing room for Mega Gardevoir & Garchomp!
        ilsa.move_to(15.4, 19.0, duration: 0.50, walk: true, dir: :right)
        sigrun.move_to(26.6, 19.0, duration: 0.50, walk: true, dir: :left)
        eng.wait(0.55)

        ilsa.set_pose("pose_ILSA", 1)
        sigrun.set_pose("pose_SIGRUN", 1)
        eng.play_se("PF_SFX_AuraBurst", volume: 90)
        eng.spawn_vfx("il_pop", sheet: "Light1", tx: 18.0, ty: 19.0,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.58)
        eng.spawn_vfx("sg_pop", sheet: "015-Fire01", tx: 24.0, ty: 19.0,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.58)
        gardevoir = eng.spawn_battler(:gardevoir, dex: "282_1", tx: 18.0, ty: 19.0,
                                      scale: 0.78, mirror: true, anim_fps: 24.0, aura_row: 0)
        garchomp  = eng.spawn_battler(:garchomp, dex: "445", tx: 24.0, ty: 19.0,
                                      scale: 0.88, mirror: false, anim_fps: 24.0, aura_row: 1)
        eng.play_cry(:GARDEVOIR, volume: 86)
        eng.wait(0.52)
        eng.play_cry(:GARCHOMP, volume: 88)
        eng.wait(0.65)

        #-----------------------------------------------------------------------
        # ACT II — DUAL OPAQUE ANIME VS CUT-INS (ILSA VS. SIGRUN!!) (~3.0s)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.play_bgm("Battle - Arceus", volume: 84)
        eng.anime_cutin!("ILSA",
                         bg_color: Color.new(18, 12, 38, 255),
                         bg_mid: Color.new(44, 24, 82, 255),
                         accent: Color.new(208, 132, 255, 255),
                         duration: 0.98, se: "PF_SFX_EyeLockFlash", from_left: true, crop_y: 4)
        eng.wait(0.24)
        eng.anime_cutin!("SIGRUN",
                         bg_color: Color.new(32, 10, 14, 255),
                         bg_mid: Color.new(74, 20, 26, 255),
                         accent: Color.new(255, 118, 72, 255),
                         duration: 0.98, se: "PF_SFX_EyeLockFlash", from_left: false, crop_y: 4)

        #-----------------------------------------------------------------------
        # ACT III — PSYCHIC SPHERES, DRAGON CLAW LUNGE & TELEPORT PARRY (~7.2s)
        #-----------------------------------------------------------------------
        eng.speedlines!(true, opacity: 155)
        eng.windup_crouch!(:gardevoir, pull_dx: -0.25, duration: 0.46, sx: 1.16, sy: 0.84,
                           tilt_deg: 10.0, glow: [215, 155, 255, 215], face_tx: 24.0,
                           se: "PF_SFX_PrecogFlash", pitch: 110)
        2.times do |si|
          eng.fire_projectile!(:gardevoir, to_tx: 22.8, to_ty: 18.8 + si * 0.35,
                               sheet: "022-Darkness01", grid: [5, 3], frames: [0, 1, 2, 3, 4],
                               travel_dur: 0.44, scale: 0.58, blend: :add, arc_h: 10.0,
                               launch_se: "Ring Glass Harmonic", launch_pitch: 106 + si * 10,
                               hit_se: "PF_SFX_SwordParry", hit_pitch: 96,
                               hit_sheet: "Light1", hit_grid: [5, 3], hit_frames: [5, 6, 7, 8],
                               hit_scale: 0.56, shake_power: 4.5, hitstop: 0.0,
                               wait_arrival: (si == 1))
          eng.wait(0.26) if si == 0
        end

        # Garchomp slashes through the sphere and lunges straight at Mega Gardevoir!
        eng.spawn_slash("gc_slice", 22.8, 19.0, red: true, scale: 1.25, mirror: true)
        eng.lunge_strike!(:garchomp, 19.8, 19.0, duration: 0.36, ghosts: 5,
                          tint: Color.new(255, 92, 72, 225), arc_h: 22.0, tilt_deg: 20.0,
                          se: "PF_SFX_FireForce_Punch", pitch: 92, settle: false)

        # Mega Gardevoir evades with a crisp Psychic Teleport blink back-left -> Garchomp cracks the stone!
        eng.play_se("PF_SFX_InstantTransmission", volume: 90, pitch: 112)
        eng.spawn_vfx("gd_blink", sheet: "Light1", tx: 18.0, ty: 19.0,
                      grid: [5, 3], frames: [5, 6, 7, 8], ticks: 2, blend: :add, scale: 0.54)
        gardevoir.move_to(17.6, 18.2, duration: 0.24, arc_h: 18.0, ease: :out_cubic)
        eng.spawn_vfx("gc_miss_earth", sheet: "Earth1", tx: 19.6, ty: 19.1,
                      grid: [5, 2], frames: [2, 3, 4, 5, 6], ticks: 2, blend: :normal, scale: 0.65)
        eng.shake(power: 7.5, duration: 0.28)
        eng.wait(0.32)

        # Both reset onto opposite flanks of the Golden Medallion for the signature climax!
        garchomp.move_to(24.0, 19.0, duration: 0.36, arc_h: 24.0, ease: :out_cubic)
        gardevoir.move_to(18.0, 19.0, duration: 0.36, arc_h: 16.0, ease: :out_cubic)
        eng.wait(0.42)
        gardevoir.mirror = true
        garchomp.mirror = false

        # Garchomp coils deep (15f anticipation!) for a ferocious DRAGON RUSH!
        eng.spawn_vfx("gc_rush_fire", sheet: "015-Fire01", tx: garchomp.tx, ty: garchomp.ty - 0.3,
                      grid: [5, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add, scale: 0.68)
        eng.windup_crouch!(:garchomp, pull_dx: 0.45, duration: 0.50, sx: 1.22, sy: 0.76,
                           tilt_deg: -18.0, glow: [255, 85, 68, 225], face_tx: 18.0,
                           se: "PF_SFX_TitanLightning", pitch: 96)

        #-----------------------------------------------------------------------
        # ACT IV — MID-ARENA BEAM CLASH CLIMAX CRACKING THE TRIBUNAL MEDALLION (~6.8s)
        #-----------------------------------------------------------------------
        gardevoir.squash_to(0.86, 1.18, duration: 0.08)
        gardevoir.flash_color(215, 165, 255, 225, duration: 0.38)
        garchomp.squash_to(0.84, 1.22, duration: 0.08)
        garchomp.tilt_to(22.0, duration: 0.10)

        gardevoir.move_to(20.1, 19.0, duration: 0.40, arc_h: 22.0, ease: :in_cubic)
        garchomp.move_to(21.9, 19.0, duration: 0.40, arc_h: 58.0, ease: :in_cubic)
        eng.play_se("PF_SFX_CeroBeam", volume: 96)

        12.times do |fi|
          if fi.even?
            eng.instance_variable_get(:@sakuga_ghosts) << AfterimageGhost.new(eng, gardevoir, tint: Color.new(205, 135, 255, 235), life: 0.40)
            eng.instance_variable_get(:@sakuga_ghosts) << AfterimageGhost.new(eng, garchomp, tint: Color.new(255, 85, 65, 235), life: 0.40)
          end
          eng.step_frame
        end

        # DEAD-CENTER CLASH LOCK! Blazing beam clash core + lightning + zoom!
        eng.spawn_vfx("mid_clash_core", sheet: "pf_vfx_beam_clash_core", tx: 21.0, ty: 18.9,
                      grid: [4, 2], frames: 0..7, ticks: 2, loops: 4, blend: :add, scale: 1.32)
        eng.spawn_vfx("mid_clash_lit", sheet: "pf_vfx_prism_lightning", tx: 21.0, ty: 18.9,
                      grid: [4, 2], frames: 0..7, ticks: 2, loops: 3, blend: :add, scale: 1.18)
        eng.spawn_vfx("mid_clash_el", sheet: "electric1", tx: 21.0, ty: 18.8,
                      grid: [5, 3], frames: [0, 1, 2, 3, 4], ticks: 2, loops: 3, blend: :add, scale: 0.82)
        gardevoir.tremble(duration: 0.82, amp: 3.5)
        garchomp.tremble(duration: 0.82, amp: 3.5)
        eng.play_se("PF_SFX_SpaceScrape", volume: 94)
        eng.shake(power: 8.5, duration: 0.82)
        eng.zoom_map(1.26, duration: 0.36, focus: [21.0, 18.8], ease: :out_cubic)
        eng.wait(0.80)

        eng.bgm_fade(0.18)
        eng.spawn_slash("is_fin_v", 21.0, 18.9, red: false, scale: 1.48, mirror: false)
        eng.spawn_slash("is_fin_r", 21.0, 18.9, red: true, scale: 1.48, mirror: true)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.16,
                          se: "PF_SFX_BlackFlash", se2: "PF_SFX_FireForce_Shockwave",
                          shake_power: 14.0, shake_dur: 0.52)

        eng.zoom_map(1.0, duration: 0.30, focus: [21.0, 18.8], ease: :out)
        eng.stamp_ground_scar(21.0, 19.1, variant: 1, scale: 1.25)
        eng.spawn_vfx("is_boom_exp", sheet: "030-Explosion01", tx: 21.0, ty: 18.9,
                      grid: [5, 2], frames: [0, 1, 2, 3, 5, 6], ticks: 2, blend: :add, scale: 1.05)
        eng.spawn_vfx("is_boom_earth", sheet: "Earth1", tx: 21.0, ty: 19.1,
                      grid: [5, 2], frames: [2, 3, 4, 5, 6], ticks: 2, blend: :normal, scale: 0.82)
        eng.spawn_vfx("is_boom_sh", sheet: "pf_vfx_glass_shards", tx: 21.0, ty: 18.9,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.35)

        gardevoir.tilt_to(20.0, duration: 0.10)
        garchomp.tilt_to(-20.0, duration: 0.10)
        gardevoir.move_to(18.0, 19.0, duration: 0.52, arc_h: 20.0, ease: :out_cubic)
        garchomp.move_to(24.0, 19.0, duration: 0.52, arc_h: 20.0, ease: :out_cubic)
        15.times do |ki|
          if ki % 3 == 0
            eng.instance_variable_get(:@sakuga_ghosts) << AfterimageGhost.new(eng, gardevoir, tint: Color.new(205, 145, 255, 190), life: 0.32)
            eng.instance_variable_get(:@sakuga_ghosts) << AfterimageGhost.new(eng, garchomp, tint: Color.new(255, 105, 78, 190), life: 0.32)
          end
          if ki == 3 || ki == 11
            eng.spawn_vfx("gd_dust_#{ki}", sheet: "pf_vfx_smoke_and_motes", tx: gardevoir.tx, ty: gardevoir.ty + 0.1,
                          grid: [4, 2], frames: 0..7, ticks: 2, blend: :normal, scale: 0.95)
            eng.spawn_vfx("gc_dust_#{ki}", sheet: "pf_vfx_smoke_and_motes", tx: garchomp.tx, ty: garchomp.ty + 0.1,
                          grid: [4, 2], frames: 0..7, ticks: 2, blend: :normal, scale: 0.95)
          end
          eng.step_frame
        end
        gardevoir.squash_to(1.0, 1.0, duration: 0.18)
        gardevoir.tilt_to(0.0, duration: 0.18)
        garchomp.squash_to(1.0, 1.0, duration: 0.18)
        garchomp.tilt_to(0.0, duration: 0.18)
        eng.speedlines!(false)
        eng.wait(0.65)

        #-----------------------------------------------------------------------
        # ACT V — UNRESOLVED WARDEN STANDOFF (~4.4s)
        #-----------------------------------------------------------------------
        eng.set_tone(-10, -10, 8, 8, duration: 0.65)
        eng.detach_aura(:gardevoir)
        eng.detach_aura(:garchomp)
        gardevoir.mirror = true
        garchomp.mirror = false
        eng.wait(0.40)

        eng.say(:SIGRUN, :angry, "Keep your gilded verdicts, Ilsa. Truth isn't voted on.")
        eng.say(:ILSA, :neutral, "And impulse isn't justice, Sigrun.")
        eng.wait(0.42)
        eng.letterbox(false, duration: 0.45)
        eng.wait(0.28)
      ensure
        hidden_events.each { |ev, was| ev.transparent = was rescue nil }
        eng.dispose
      end
      true
    end
  end
end
