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
                     side: :front, z_bias: 0, anim_fps: 24.0, foot_pad: nil, opacity: 255,
                     blend: :normal, shadow: true, tone: nil, color: nil)
        @engine         = engine
        @id             = id
        @dex            = dex.to_s
        @side           = side
        @tx             = tx.to_f
        @ty             = ty.to_f
        @scale          = scale.to_f
        @mirror         = !!mirror
        @base_mirror    = !!mirror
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
        @pose_active    = false

        @move_task      = nil
        @hop_task       = nil
        @tremble_task   = nil
        @crouch_task    = nil
        @squash_task    = nil
        @tilt_task      = nil
        @color_flash    = nil
        @base_color     = color ? color.clone : nil

        path = resolve_battler_path(@dex, @side)
        @base_bmp = engine.cached_bitmap(path)
        @bmp = @base_bmp
        @ch  = @bmp.height
        @cw  = [@bmp.width, @ch].min
        @base_cw = @cw
        @base_ch = @ch
        @n_frames = [@bmp.width / [@cw, 1].max, 1].max
        @base_n_frames = @n_frames

        # Grounded contact shadow ellipse locked directly beneath the Pokémon's feet
        @shadow_sp = Sprite.new(engine.actor_vp)
        @shadow_sp.bitmap = engine.sakuga_shadow_bitmap
        @shadow_sp.ox = @shadow_sp.bitmap.width / 2
        @shadow_sp.oy = @shadow_sp.bitmap.height / 2
        @shadow_sp.z  = 9 # strictly above floor craters (z=8), below every actor

        @sprite = Sprite.new(engine.actor_vp)
        @sprite.bitmap = @bmp
        @sprite.ox = @cw / 2
        @base_fpad = foot_pad.nil? ? default_foot_pad(@dex) : foot_pad.to_i
        @sprite.oy = @ch - @base_fpad
        @sprite.blend_type = { :add => 1, :sub => 2, :normal => 0 }[blend] || 0
        @sprite.tone = tone.clone if tone
        @sprite.color = @base_color.clone if @base_color
        @sprite.src_rect.set(0, 0, @cw, @ch)
        sync_screen_pos
      end

      DEX_TO_SPECIES = {
        "057"   => "PRIMEAPE",
        "068"   => "MACHAMP",
        "229"   => "HOUNDOOM",
        "282_1" => "GARDEVOIR_1",
        "437"   => "BRONZONG",
        "445"   => "GARCHOMP",
        "448"   => "LUCARIO",
        "461"   => "WEAVILE",
        "475"   => "GALLADE",
        "539"   => "SAWK",
        "571"   => "ZOROARK",
        "609"   => "CHANDELURE",
        "623"   => "GOLURK",
        "681_1" => "AEGISLASH_1"
      }.freeze

      def bitmap_available?(path)
        return true if File.exist?(path)
        return !pbResolveBitmap(path).nil? if defined?(pbResolveBitmap)
        return false
      rescue StandardError
        return File.exist?(path)
      end

      def resolve_battler_path(dex, side)
        folder = (side == :back) ? "Back" : "Front"
        sp = DEX_TO_SPECIES[dex.to_s]
        candidates = [
          "Graphics/EBDX/Battlers/#{folder}/#{dex}.png",
          (sp ? "Graphics/Pokemon/#{folder}/#{sp}.png" : nil),
          "Graphics/EBDX/Battlers/Front/#{dex}.png",
          (sp ? "Graphics/Pokemon/Front/#{sp}.png" : nil)
        ].compact
        candidates.each { |p| return p if bitmap_available?(p) }
        return candidates.last
      end

      # Swap onto a bespoke 4-frame anime move pose sheet (e.g. pf_pose_lucario_aurasphere)
      def set_pose_sheet!(sheet_name, frame_idx: 0, n_frames: 4, foot_pad: 10, mirror: false)
        path = "Graphics/Animations/#{sheet_name}.png"
        return if !bitmap_available?(path)
        pbmp = @engine.cached_bitmap(path)
        @pose_active = true
        @bmp = pbmp
        @ch  = pbmp.height
        @cw  = [pbmp.width / [n_frames, 1].max, 1].max
        @n_frames = n_frames
        @frame_idx = frame_idx.clamp(0, n_frames - 1)
        @mirror = !!mirror
        @sprite.bitmap = @bmp
        @sprite.ox = @cw / 2
        @sprite.oy = @ch - foot_pad
        @sprite.src_rect.set(@frame_idx * @cw, 0, @cw, @ch)
        sync_screen_pos
      end

      def set_pose_frame!(frame_idx)
        return if !@pose_active
        @frame_idx = frame_idx.clamp(0, @n_frames - 1)
        @sprite.src_rect.set(@frame_idx * @cw, 0, @cw, @ch)
      end

      def clear_pose_sheet!
        return if !@pose_active
        @pose_active = false
        @bmp = @base_bmp
        @cw  = @base_cw
        @ch  = @base_ch
        @n_frames = @base_n_frames
        @frame_idx = 0
        @frame_acc = 0.0
        @mirror = @base_mirror
        @sprite.bitmap = @bmp
        @sprite.ox = @cw / 2
        @sprite.oy = @ch - @base_fpad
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
        return if @pose_active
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
        if dt > 0.0 && !@pose_active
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
      def spawn_battler(id, dex:, tx:, ty:, scale: 0.72, mirror: false, side: :front,
                        z_bias: 0, anim_fps: 24.0, foot_pad: nil, opacity: 255, blend: :normal,
                        shadow: true, tone: nil, color: nil, aura_row: nil)
        sakuga_init_if_needed
        remove_actor(id)
        b = BattlerActor.new(self, id, dex: dex, tx: tx, ty: ty, scale: scale,
                             mirror: mirror, side: side, z_bias: z_bias, anim_fps: anim_fps,
                             foot_pad: foot_pad, opacity: opacity, blend: blend,
                             shadow: shadow, tone: tone, color: color)
        @actors[id] = b
        attach_aura(id, row: aura_row, scale: scale * 1.15) if !aura_row.nil?
        b
      end

      # Play authentic Pokémon cry (via Cries/<SPECIES> SE) so scenes sound genuinely Pokémon!
      def play_mon_cry(species, volume: 82, pitch: 100)
        sp = species.to_s.upcase
        if File.exist?("Audio/SE/Cries/#{sp}.ogg") || File.exist?("Audio/SE/Cries/#{sp}.wav")
          play_se("Cries/#{sp}", volume: volume, pitch: pitch)
        elsif defined?(Pokemon) && Pokemon.respond_to?(:play_cry)
          Pokemon.play_cry(species.to_sym, 0, volume, pitch) rescue nil
        end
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
                        tint: Color.new(115, 225, 255, 215), ghost_tint: nil, arc_h: 22.0,
                        tilt_deg: 16.0, se: nil, pitch: 100, ghost_life: 0.34,
                        ease: :out_cubic, settle: true)
        tint = ghost_tint if !ghost_tint.nil?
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
                           travel_dur: 0.32, duration: nil, ticks: 2, scale: 0.52, blend: :add,
                           arc_h: 10.0, spin: 0.0, launch_se: nil, launch_pitch: 100,
                           hit_se: nil, hit_pitch: 100, hit_sheet: nil, hit_grid: [5, 2],
                           hit_frames: 0..4, hit_scale: 0.55, hit_target_id: nil,
                           shake_power: 6.0, hitstop: 0.10, wait_arrival: true, mirror: false)
        travel_dur = duration if !duration.nil?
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
                  grid: grid, frames: frames, ticks: ticks, loops: 4, blend: blend,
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
                       duration: 1.15, se: "Ace Eye-Flash Zing",
                       from_left: false, crop_y: 0, caption: nil)
        sakuga_init_if_needed
        play_se(se, volume: 82) if se
        w  = Graphics.width
        bh = 112
        by = (Graphics.height - bh) / 2 - (caption ? 10 : 0)

        blend_opaque = lambda do |c1, c2, f|
          Color.new(
            (c1.red   * (1.0 - f) + c2.red   * f).round.clamp(0, 255),
            (c1.green * (1.0 - f) + c2.green * f).round.clamp(0, 255),
            (c1.blue  * (1.0 - f) + c2.blue  * f).round.clamp(0, 255),
            255
          )
        end

        bg_bmp = Bitmap.new(w, bh)
        cap_bmp = nil
        cap_sp  = nil
        bust_sp = nil
        bg_sp   = nil
        begin
          c_outer = Color.new(bg_color.red, bg_color.green, bg_color.blue, 255)
          c_mid   = Color.new(bg_mid.red, bg_mid.green, bg_mid.blue, 255)
          c_core  = blend_opaque.call(c_mid, accent, 0.14)
          bg_bmp.fill_rect(0, 0, w, bh, c_outer)
          bg_bmp.fill_rect(0, 12, w, bh - 24, c_mid)
          bg_bmp.fill_rect(0, 28, w, bh - 56, c_core)

          bg_bmp.fill_rect(w / 2 - 170, 10, 340, bh - 20, blend_opaque.call(c_mid, accent, 0.22))
          bg_bmp.fill_rect(w / 2 - 110, 16, 220, bh - 32, blend_opaque.call(c_core, accent, 0.32))

          [
            [11, 2, 0, 240, 0.42], [19, 1, 140, 360, 0.65], [27, 2, 20, 460, 0.30],
            [38, 1, 0, w, 0.58], [52, 2, 60, 420, 0.36], [67, 1, 0, 340, 0.68],
            [79, 2, 120, 380, 0.40], [91, 1, 0, w, 0.55], [99, 2, 40, 310, 0.38]
          ].each do |yy, hh, xx, ww, fac|
            bg_bmp.fill_rect(xx, yy, ww, hh, blend_opaque.call(c_mid, accent, fac))
          end

          bg_bmp.fill_rect(0, 0, w, 2, Color.new(0, 0, 0, 255))
          bg_bmp.fill_rect(0, 2, w, 2, Color.new(255, 255, 255, 255))
          bg_bmp.fill_rect(0, 4, w, 3, Color.new(accent.red, accent.green, accent.blue, 255))
          bg_bmp.fill_rect(0, bh - 7, w, 3, Color.new(accent.red, accent.green, accent.blue, 255))
          bg_bmp.fill_rect(0, bh - 4, w, 2, Color.new(255, 255, 255, 255))
          bg_bmp.fill_rect(0, bh - 2, w, 2, Color.new(0, 0, 0, 255))

          vs_path = "Graphics/EBDX/VS/#{vs_name}.png"
          if File.exist?(vs_path)
            vbmp = cached_bitmap(vs_path)
            inner_h = bh - 14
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

          # Crisp tactical command bar directly below the VS cut-in (motivates the cut-in!)
          if caption && !caption.to_s.empty?
            cap_h = 28
            cap_bmp = Bitmap.new(w, cap_h)
            cap_bmp.fill_rect(0, 0, w, cap_h, Color.new(8, 10, 18, 255))
            cap_bmp.fill_rect(0, cap_h - 2, w, 2, Color.new(accent.red, accent.green, accent.blue, 255))
            pbSetSystemFont(cap_bmp) if defined?(pbSetSystemFont)
            cap_bmp.font.size = 18
            cap_bmp.font.bold = true
            cap_bmp.font.color = Color.new(12, 12, 18, 255)
            cap_bmp.draw_text(2, 3, w, cap_h - 4, caption.to_s, 1)
            cap_bmp.font.color = Color.new(252, 250, 244, 255)
            cap_bmp.draw_text(0, 2, w, cap_h - 4, caption.to_s, 1)
            cap_sp = Sprite.new(@ui_vp)
            cap_sp.bitmap = cap_bmp
            cap_sp.y = by + bh
            cap_sp.z = 9188
          end

          in_t   = 0.12
          out_t  = 0.12
          hold_t = [duration - in_t - out_t, 0.45].max
          dt     = @fixed_dt || 0.033
          dir_s  = from_left ? -1.0 : 1.0
          bust_center_x = (w - (bust_sp ? bust_sp.bitmap.width : 256)) / 2

          t = 0.0
          while t < in_t
            u = Ease.apply(:out_cubic, [t / in_t, 1.0].min)
            bg_sp.x  = (dir_s * w * (1.0 - u)).round
            cap_sp.x = (-dir_s * w * (1.0 - u)).round if cap_sp
            bust_sp.x = (bust_center_x + dir_s * (w * 0.72) * (1.0 - u) + dir_s * 10.0).round if bust_sp
            step_frame
            t += dt
          end
          bg_sp.x  = 0
          cap_sp.x = 0 if cap_sp

          t = 0.0
          while t < hold_t
            u = [t / hold_t, 1.0].min
            bust_sp.x = (bust_center_x + dir_s * (10.0 - 20.0 * u)).round if bust_sp
            step_frame
            t += dt
          end

          t = 0.0
          while t < out_t
            u = Ease.apply(:in_cubic, [t / out_t, 1.0].min)
            bg_sp.x  = (-dir_s * w * u).round
            cap_sp.x = (dir_s * w * u).round if cap_sp
            bust_sp.x = (bust_center_x - dir_s * 10.0 - dir_s * (w * 0.85) * u).round if bust_sp
            step_frame
            t += dt
          end
        ensure
          cap_sp.dispose if cap_sp && !cap_sp.disposed?
          cap_bmp.dispose if cap_bmp && !cap_bmp.disposed?
          bust_sp.dispose if bust_sp && !bust_sp.disposed?
          bg_sp.dispose if bg_sp && !bg_sp.disposed?
          bg_bmp.dispose if bg_bmp && !bg_bmp.disposed?
        end
      end

      # Backwards-compatible alias forwarding cleanly to anime_cutin!
      def eye_cutin!(name, bg_color: Color.new(14, 10, 28, 255),
                     accent: Color.new(196, 98, 255, 255), duration: 1.05,
                     se: "Ace Eye-Flash Zing", caption: nil, **_opts)
        vs_key = case name.to_s.upcase
                 when /NYX/     then "NYX"
                 when /KESTREL/ then "KESTREL_OVERDRIVE"
                 else name.to_s.upcase
                 end
        anime_cutin!(vs_key, bg_color: bg_color, accent: accent, duration: duration, se: se, caption: caption)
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
    # FLAGSHIP SAKUGA NPC FIGHT #1 (v3 — Anime Move Poses, Back-Facing Golurk!):
    # "UNDERVEIL NOCTURNE — NYX'S SHADOW INTERCEPT" (Canon Ch17, Map 433)
    #
    # - Nyx (redrawn Gen-5 B2W2 shadow-broker OW) + Weavile & Zoroark (Front, facing South)
    # - Meridian Directorate (redrawn OW) + Golurk (Back sprite, facing NORTH toward Nyx!)
    # - Authentic anime Pokémon moves: Shadow Punch fist, Ice Shard, Golurk canon
    #   rocket-jet hover & Flash Cannon, Zoroark Illusion smoke + Night Daze,
    #   Weavile Night Slash — ZERO Super Saiyan, ZERO SFX spam!
    #===========================================================================
    module_function

    def play_ch17_nyx_vs_meridian_sakuga(capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      hidden_events = []
      begin
        eng.transfer_map(433, 11, 14, hide_player: true)
        if $game_map && $game_map.events
          $game_map.events.each_value do |ev|
            hidden_events << [ev, ev.transparent]
            ev.transparent = true
          end
        end

        eng.play_bgm("Battle - Warden", volume: 82)   # [Claude 2026-12-13] was "Battle - Gym Leader", which no file is named
        eng.letterbox(true, height: 28, duration: 0.45)
        eng.set_tone(-14, -18, 12, 18, duration: 0.45)

        nyx = eng.spawn_actor(:nyx, sheet: "NYX", tx: 11.0, ty: 6.4, dir: :down)
        cap = eng.spawn_actor(:cap, sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 11.0, ty: 19.0, dir: :up)

        # Beat 1: Nyx steps smoothly down the crimson dais (new sleek Gen-5 sprite!)
        eng.set_camera_tile(11.0, 9.2)
        nyx.move_to(11.0, 9.2, duration: 0.90, walk: true, dir: :down)
        eng.wait(0.95)
        eng.say(:NYX, :smug, "You brought a siege automaton down my back stairs?")

        # Beat 2: Pan south to Meridian Breacher -> releases Golurk FACING NORTH (side: :back!)
        eng.pan_camera_to(11.0, 16.0, duration: 0.65, ease: :in_out)
        eng.wait(0.68)
        eng.play_se("Battle throw", volume: 80)
        eng.spawn_vfx("g_ball", sheet: "Light1", tx: 11.0, ty: 15.8,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.58)
        eng.wait(0.22)
        # Golurk spawns with side: :back so it faces UP/NORTH directly at Nyx — NEVER at its own trainer!
        golurk = eng.spawn_battler(:golurk, dex: "623", tx: 11.0, ty: 15.8,
                                   scale: 0.88, side: :back, anim_fps: 22.0)
        eng.play_mon_cry(:GOLURK, volume: 80)
        eng.shake(power: 3.5, duration: 0.25)
        eng.wait(0.75)

        # Beat 3: Pull back to full battle court -> Nyx deploys Weavile & Zoroark facing SOUTH!
        eng.pan_camera_to(11.0, 13.4, duration: 0.58, ease: :in_out)
        eng.wait(0.55)
        eng.play_se("Battle throw", volume: 80)
        weavile = eng.spawn_battler(:weavile, dex: "461", tx: 8.6, ty: 12.1,
                                    scale: 0.72, side: :front, anim_fps: 24.0)
        zoroark = eng.spawn_battler(:zoroark, dex: "571", tx: 13.4, ty: 12.1,
                                    scale: 0.76, side: :front, anim_fps: 24.0)
        eng.spawn_vfx("nyx_in_l", sheet: "pf_vfx_pokemon_moves", tx: 8.6, ty: 11.9,
                      grid: [4, 5], frames: [16, 17], ticks: 3, scale: 0.85)
        eng.spawn_vfx("nyx_in_r", sheet: "pf_vfx_pokemon_moves", tx: 13.4, ty: 11.9,
                      grid: [4, 5], frames: [16, 17], ticks: 3, scale: 0.85)
        eng.play_mon_cry(:WEAVILE, volume: 78)
        eng.wait(0.85)

        # Beat 4: GOLURK SHADOW PUNCH! Raises violet ghostly gauntlet (F1) -> launches clenched spectral fist NORTH!
        golurk.set_pose_sheet!("pf_pose_golurk_back_attack", frame_idx: 0, foot_pad: 8)
        eng.wait(0.24)
        golurk.set_pose_frame!(1)
        eng.play_se("Anim/Darkness6", volume: 78, pitch: 96)
        eng.wait(0.45)
        eng.fire_projectile!(:golurk, to_tx: 8.8, to_ty: 11.8,
                             sheet: "pf_vfx_pokemon_moves", grid: [4, 5], frames: [0, 1, 2, 3],
                             duration: 0.44, scale: 0.95, ticks: 2, blend: :normal,
                             launch_se: "Anim/Blow5", launch_pitch: 92,
                             hit_se: "Battle damage normal", hit_pitch: 95)
        weavile.hop(height: 18, duration: 0.36)
        weavile.move_to(7.4, 12.6, duration: 0.36, ease: :out_cubic)
        eng.wait(0.26)
        eng.spawn_vfx("sp_hit", sheet: "pf_vfx_pokemon_moves", tx: 8.8, ty: 11.8,
                      grid: [4, 5], frames: [18, 19], ticks: 3, blend: :add, scale: 0.85)
        eng.stamp_ground_scar(8.8, 12.1, variant: 0, scale: 0.72)
        eng.shake(power: 4.5, duration: 0.24)
        golurk.clear_pose_sheet!
        eng.wait(0.45)

        # Beat 5: WEAVILE ICE SHARD COUNTER! Twin crystalline ice spears ping off Golurk's iron shoulder!
        weavile.squash_to(1.12, 0.88, duration: 0.14)
        eng.wait(0.14)
        weavile.squash_to(1.0, 1.0, duration: 0.14)
        2.times do |ii|
          eng.fire_projectile!(:weavile, to_tx: 10.6 + ii * 0.7, to_ty: 15.5,
                               sheet: "pf_vfx_pokemon_moves", grid: [4, 5], frames: [7],
                               duration: 0.28, scale: 0.82, blend: :add,
                               launch_se: (ii == 0 ? "Anim/Ice8" : nil), launch_pitch: 108,
                               hit_se: "Battle damage weak", hit_pitch: 105)
          eng.wait(0.16)
        end
        golurk.flash_color(170, 235, 255, 165, duration: 0.22)
        eng.wait(0.55)

        # Beat 6: CANON ANIME GOLURK ROCKET-JET THRUSTER HOVER -> FLASH CANNON! (Zero Super Saiyan!)
        golurk.set_pose_sheet!("pf_pose_golurk_back_attack", frame_idx: 2, foot_pad: 8)
        eng.play_se("Fly", volume: 82, pitch: 86)
        golurk.crouch_to(-22.0, duration: 0.42)
        eng.wait(0.62)
        golurk.crouch_to(0.0, duration: 0.22)
        eng.wait(0.24)
        golurk.set_pose_frame!(3)
        eng.play_se("Beam charge", volume: 80, pitch: 105)
        eng.wait(0.44)
        eng.fire_projectile!(:golurk, to_tx: 11.0, to_ty: 10.8,
                             sheet: "pf_vfx_pokemon_moves", grid: [4, 5], frames: [4],
                             duration: 0.34, scale: 1.15, blend: :add,
                             launch_se: "Beam fire", launch_pitch: 104,
                             hit_se: nil)
        weavile.move_to(7.8, 13.8, duration: 0.34, ease: :out_cubic)
        zoroark.move_to(14.0, 13.6, duration: 0.34, ease: :out_cubic)
        eng.shake(power: 5.0, duration: 0.28)
        eng.wait(0.48)
        golurk.clear_pose_sheet!
        eng.wait(0.35)

        # Beat 7: MOTIVATED NYX TACTICAL COMMAND CUT-IN!
        eng.anime_cutin!("NYX",
                         bg_color: Color.new(14, 8, 26, 255),
                         bg_mid: Color.new(44, 16, 62, 255),
                         accent: Color.new(212, 92, 255, 255),
                         duration: 1.25, se: "Ace Eye-Flash Zing", crop_y: 4,
                         caption: "NYX: \"Zoroark, Illusion. Weavile — Night Slash.\"")

        # Beat 8: ZOROARK ILLUSION SMOKE SWAP + NIGHT DAZE!
        eng.spawn_vfx("il_smoke_z", sheet: "pf_vfx_pokemon_moves", tx: 14.0, ty: 13.5,
                      grid: [4, 5], frames: [16, 17], ticks: 3, scale: 1.15)
        eng.spawn_vfx("il_smoke_f", sheet: "pf_vfx_pokemon_moves", tx: 11.0, ty: 14.3,
                      grid: [4, 5], frames: [16, 17], ticks: 3, scale: 1.15)
        eng.play_se("Anim/Darkness2", volume: 78, pitch: 108)
        zoroark.set_tile(11.0, 14.3)
        eng.wait(0.28)

        zoroark.set_pose_sheet!("pf_pose_zoroark_nightdaze", frame_idx: 1, foot_pad: 10)
        eng.play_mon_cry(:ZOROARK, volume: 78)
        eng.wait(0.42)
        zoroark.set_pose_frame!(2)
        eng.play_se("Anim/Darkness6", volume: 86, pitch: 88)
        golurk.flash_color(245, 72, 130, 195, duration: 0.30)
        eng.knockback_slide!(:golurk, 11.0, 16.5, duration: 0.36, arc_h: 8.0)
        eng.shake(power: 6.5, duration: 0.30)
        eng.wait(0.32)
        zoroark.set_pose_frame!(3)
        eng.wait(0.24)
        zoroark.clear_pose_sheet!
        zoroark.move_to(13.6, 13.0, duration: 0.32, ease: :out_cubic)

        # Beat 9: WEAVILE NIGHT SLASH FINISHER! (ONE earned anime climax impact!)
        weavile.set_pose_sheet!("pf_pose_weavile_nightslash", frame_idx: 1, foot_pad: 10)
        eng.wait(0.34)
        weavile.set_pose_frame!(2)
        eng.lunge_strike!(:weavile, 11.0, 15.6, duration: 0.24, ghosts: 5,
                          ghost_tint: Color.new(165, 58, 255, 195), se: "Cut", pitch: 106, settle: false)
        eng.spawn_vfx("ns_slash", sheet: "pf_vfx_pokemon_moves", tx: 11.0, ty: 15.7,
                      grid: [4, 5], frames: [8, 9], ticks: 2, blend: :add, scale: 1.35)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.14,
                          se: "PF_SFX_BlackFlash", se2: nil,
                          shake_power: 10.0, shake_dur: 0.38)
        eng.stamp_ground_scar(11.0, 16.5, variant: 1, scale: 0.92)
        golurk.flash_color(255, 120, 255, 220, duration: 0.36)
        golurk.tremble(duration: 0.55, amp: 3.5, freq: 44.0)
        eng.wait(0.34)
        weavile.set_pose_frame!(3)
        eng.wait(0.22)
        weavile.clear_pose_sheet!
        weavile.move_to(8.8, 12.6, duration: 0.42, ease: :out_cubic)
        eng.wait(0.65)

        # Beat 10: Breacher recalls defeated Golurk & retreats; Nyx delivers closing line
        eng.pan_camera_to(11.0, 14.2, duration: 0.48, ease: :out_cubic)
        cap.show_emote(:shock, duration: 0.55)
        eng.play_se("Battle recall", volume: 82)
        eng.spawn_vfx("g_recall", sheet: "Light1", tx: 11.0, ty: 16.5,
                      grid: [5, 3], frames: [5, 6, 7, 8], ticks: 2, blend: :add, scale: 0.55)
        golurk.visible = false
        cap.move_to(11.0, 19.8, duration: 0.72, walk: true, dir: :down)
        eng.wait(0.75)
        cap.visible = false

        eng.say(:NYX, :smug, "Tell Voss his freight-shaft toys cost more than they're worth.")
        eng.say(:NYX, :neutral, "Down here, shadows bite first.")
        eng.wait(0.40)
        eng.letterbox(false, duration: 0.42)
        eng.wait(0.28)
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
                         duration: 1.25, se: "Ace Eye-Flash Zing", from_left: true, crop_y: 4,
                         caption: 'KESTREL: "No more holding back — Aegislash, UNBOUND!"')

        # Beat 4: Final 2-frame Black Flash impact snap + heroic Unbound hold -> capture_live_curtain!
        eng.speedlines!(true, opacity: 175)
        eng.spawn_vfx("k2_fin_div", sheet: "Divine_Smash", tx: kx, ty: ky - 0.30,
                      grid: [5, 3], frames: [10, 11, 12, 13, 14], ticks: 2, blend: :add, scale: 0.75)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.16,
                          se: "PF_SFX_BlackFlash", se2: nil,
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
    # "ONE AGAINST TWO — KAITO REN'S AURA PROVING" (Sakuga v3!)
    #
    # FLIPPED PER REUBEN'S FEEDBACK: TWO rogue Blackbelt challengers (Machamp +
    # Primeape) ambush Kaito's SOLO Lucario 2v1! Kaito stays ice-calm, dodges
    # Machamp's Cross Chop + Primeape's lunge, commands Aura Sphere (motivated
    # cut-in!), and Lucario executes full anime cupped-hands Aura Sphere!
    #===========================================================================
    def play_ch01_kaito_dojo_sakuga(capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      hidden_events = []
      begin
        eng.transfer_map(111, 10, 13, hide_player: true)
        if $game_map && $game_map.events
          $game_map.events.each_value do |ev|
            hidden_events << [ev, ev.transparent]
            ev.transparent = true
          end
        end

        eng.play_bgm("Battle - Warden", volume: 82)   # [Claude 2026-12-13] was "Battle - Gym Leader", which no file is named
        eng.letterbox(true, height: 28, duration: 0.42)
        eng.set_tone(6, -2, -10, 6, duration: 0.42)

        # Kaito ALONE on the left vs. TWO hot-headed challengers ganging up on the right!
        kaito  = eng.spawn_actor(:kaito, sheet: "KAITO", tx: 5.8, ty: 12.6, dir: :right)
        chall1 = eng.spawn_actor(:chall1, sheet: "trainer_BLACKBELT", tx: 14.4, ty: 11.4, dir: :left)
        chall2 = eng.spawn_actor(:chall2, sheet: "trainer_BLACKBELT", tx: 14.4, ty: 13.8, dir: :left)
        eng.set_camera_tile(10.0, 12.6)
        eng.wait(0.45)

        # Beat 1: Both challengers throw out Machamp & Primeape 2-on-1!
        eng.play_se("Battle throw", volume: 80)
        eng.spawn_vfx("ch1_in", sheet: "Light1", tx: 12.2, ty: 11.6,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.56)
        eng.spawn_vfx("ch2_in", sheet: "Light1", tx: 12.2, ty: 13.8,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.56)
        eng.wait(0.22)
        machamp  = eng.spawn_battler(:machamp, dex: "068", tx: 12.2, ty: 11.6,
                                     scale: 0.80, mirror: false, anim_fps: 22.0)
        primeape = eng.spawn_battler(:primeape, dex: "057", tx: 12.2, ty: 13.8,
                                     scale: 0.72, mirror: false, anim_fps: 24.0)
        eng.play_mon_cry(:MACHAMP, volume: 78)
        eng.wait(0.55)

        # Kaito steps forward calmly and releases his SOLO Lucario (mirror: true -> faces RIGHT!)
        kaito.move_to(6.2, 12.6, duration: 0.35, walk: true, dir: :right)
        eng.wait(0.32)
        eng.play_se("Battle throw", volume: 80)
        eng.spawn_vfx("luc_in", sheet: "Light1", tx: 8.2, ty: 12.6,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.58)
        eng.wait(0.20)
        lucario = eng.spawn_battler(:lucario, dex: "448", tx: 8.2, ty: 12.6,
                                    scale: 0.82, mirror: true, anim_fps: 24.0)
        eng.play_mon_cry(:LUCARIO, volume: 80)
        eng.wait(0.70)

        # Beat 2: 2v1 AMBUSH! Machamp winds up Cross Chop (custom pose!) + Primeape darts in below!
        machamp.set_pose_sheet!("pf_pose_machamp_crosschop", frame_idx: 1, foot_pad: 8)
        eng.wait(0.38)
        machamp.set_pose_frame!(2)
        eng.lunge_strike!(:machamp, 9.5, 12.1, duration: 0.28, ghosts: 4,
                          ghost_tint: Color.new(255, 165, 65, 180), se: "Anim/Blow5", pitch: 94, settle: false)
        # Lucario sidesteps cleanly downward & dodges Machamp's Cross Chop!
        lucario.hop(height: 14, duration: 0.28)
        lucario.move_to(7.8, 13.6, duration: 0.28, ease: :out_cubic)
        eng.wait(0.28)
        eng.stamp_ground_scar(9.4, 12.3, variant: 0, scale: 0.72)
        eng.shake(power: 4.5, duration: 0.22)
        machamp.clear_pose_sheet!
        machamp.move_to(11.8, 11.7, duration: 0.34, ease: :out_cubic)

        # Primeape immediately rushes in from the right trying to catch Lucario off-balance!
        eng.lunge_strike!(:primeape, 9.2, 13.6, duration: 0.26, ghosts: 4,
                          ghost_tint: Color.new(240, 190, 130, 175), se: "Anim/Fury Swipes", pitch: 106, settle: false)
        # Lucario plants feet, absorbs/parries Primeape cleanly and kicks it back beside Machamp!
        lucario.squash_to(1.15, 0.88, duration: 0.12)
        eng.play_se("Battle damage normal", volume: 82, pitch: 108)
        eng.spawn_vfx("luc_parry", sheet: "pf_vfx_pokemon_moves", tx: 9.0, ty: 13.5,
                      grid: [4, 5], frames: [18, 19], ticks: 2, blend: :add, scale: 0.72)
        primeape.flash_color(255, 240, 195, 185, duration: 0.20)
        eng.knockback_slide!(:primeape, 11.9, 13.5, duration: 0.36, arc_h: 10.0)
        lucario.squash_to(1.0, 1.0, duration: 0.14)
        lucario.move_to(7.8, 12.6, duration: 0.32, ease: :out_cubic)
        eng.wait(0.45)

        # Beat 3: MOTIVATED KAITO COMMAND CUT-IN!
        eng.anime_cutin!("KAITO",
                         bg_color: Color.new(26, 12, 10, 255),
                         bg_mid: Color.new(66, 24, 18, 255),
                         accent: Color.new(255, 168, 72, 255),
                         duration: 1.25, se: "Ace Eye-Flash Zing", from_left: true, crop_y: 4,
                         caption: "KAITO: \"Hold your center, Lucario — Aura Sphere!\"")

        # Beat 4: FULL ANIME HAND-MOTION AURA SPHERE! (Cupped back -> full orb between palms -> double-palm thrust!)
        lucario.set_pose_sheet!("pf_pose_lucario_aurasphere", frame_idx: 0, foot_pad: 10)
        eng.wait(0.22)
        lucario.set_pose_frame!(1) # Hands cupped back at hip gathering aura spark!
        eng.play_se("Beam charge", volume: 78, pitch: 112)
        eng.wait(0.46)
        lucario.set_pose_frame!(2) # Hands cupped forward holding FULL swirling blue Aura Sphere!
        eng.play_mon_cry(:LUCARIO, volume: 78, pitch: 104)
        eng.wait(0.55)
        lucario.set_pose_frame!(3) # Double-palm thrust launch!
        eng.fire_projectile!(:lucario, to_tx: 11.8, to_ty: 12.6,
                             sheet: "pf_vfx_aurasphere", grid: [4, 1], frames: [0, 1, 2, 3],
                             duration: 0.36, scale: 1.05, ticks: 2, blend: :add,
                             launch_se: "Beam fire", launch_pitch: 110,
                             hit_se: nil)
        # ONE earned anime climax impact as Aura Sphere blasts BOTH challengers back!
        eng.spawn_vfx("aura_boom", sheet: "pf_vfx_pokemon_moves", tx: 11.8, ty: 12.6,
                      grid: [4, 5], frames: [18, 19], ticks: 3, blend: :add, scale: 1.35)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.14,
                          se: "PF_SFX_BlackFlash", se2: nil,
                          shake_power: 9.5, shake_dur: 0.36)
        eng.stamp_ground_scar(11.9, 12.6, variant: 1, scale: 0.95)
        machamp.flash_color(130, 230, 255, 220, duration: 0.34)
        primeape.flash_color(130, 230, 255, 220, duration: 0.34)
        eng.knockback_slide!(:machamp, 13.0, 11.4, duration: 0.42, arc_h: 12.0)
        eng.knockback_slide!(:primeape, 13.0, 13.8, duration: 0.42, arc_h: 12.0)
        eng.wait(0.32)
        lucario.clear_pose_sheet!
        eng.wait(0.55)

        # Beat 5: Both challengers recall their Pokémon & bow out; Kaito delivers calm closing line
        chall1.show_emote(:shock, duration: 0.50)
        chall2.show_emote(:shock, duration: 0.50)
        eng.play_se("Battle recall", volume: 80)
        machamp.visible = false
        primeape.visible = false
        eng.wait(0.45)
        eng.say(:KAITO, :neutral, "Two against one only doubles the noise. Bring discipline next time.")
        eng.wait(0.38)
        eng.letterbox(false, duration: 0.40)
        eng.wait(0.25)
      ensure
        hidden_events.each { |ev, was| ev.transparent = was rescue nil }
        eng.dispose
      end
      true
    end

    #===========================================================================
    # SAKUGA NPC FIGHT #3 (ACT I CLIMAX — Map 195 Lumen City Spire District):
    # "THE SOVEREIGN'S ANSWER — VALEN'S EFFORTLESS INTERCEPT" (Sakuga v3!)
    #
    # - Valen (VALEN.png) + Bronzong & Gallade (facing RIGHT)
    # - Redrawn Gen-5 Hollow Admin + Grunts (facing LEFT) + Chandelure & Houndoom
    # - Authentic anime Protect/Safeguard hexagonal barrier blocking Shadow Ball
    #   + Flamethrower, motivated Valen cut-in, Gallade Psycho Cut crescent sweep!
    #===========================================================================
    def play_ch05_valen_spire_sakuga(capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      hidden_events = []
      begin
        eng.transfer_map(195, 22, 28, hide_player: true)
        if $game_map && $game_map.events
          $game_map.events.each_value do |ev|
            hidden_events << [ev, ev.transparent]
            ev.transparent = true
          end
        end

        eng.play_bgm("Battle - Warden", volume: 82)   # [Claude 2026-12-13] was "Battle - Gym Leader", which no file is named
        eng.letterbox(true, height: 28, duration: 0.42)
        eng.set_tone(-10, -8, 12, 12, duration: 0.42)

        valen  = eng.spawn_actor(:valen, sheet: "VALEN", tx: 17.4, ty: 28.0, dir: :right)
        hadmin = eng.spawn_actor(:hadmin, sheet: "trainer_HOLLOW_ADMIN", tx: 27.0, ty: 28.0, dir: :left)
        hgr1   = eng.spawn_actor(:hgr1, sheet: "trainer_HOLLOW_GRUNT_M", tx: 27.8, ty: 26.5, dir: :left)
        hgr2   = eng.spawn_actor(:hgr2, sheet: "trainer_HOLLOW_GRUNT_F", tx: 27.8, ty: 29.5, dir: :left)
        eng.set_camera_tile(22.4, 28.0)
        eng.wait(0.55)

        # Beat 1: Hollow ambushers unleash Chandelure & Houndoom facing LEFT!
        eng.play_se("Battle throw", volume: 80)
        eng.spawn_vfx("h_in_1", sheet: "Light1", tx: 24.5, ty: 26.9,
                      grid: [5, 3], frames: [5, 6, 7, 8], ticks: 2, blend: :add, scale: 0.56)
        eng.spawn_vfx("h_in_2", sheet: "Light1", tx: 24.5, ty: 29.2,
                      grid: [5, 3], frames: [5, 6, 7, 8], ticks: 2, blend: :add, scale: 0.56)
        eng.wait(0.22)
        chandelure = eng.spawn_battler(:chandelure, dex: "609", tx: 24.5, ty: 26.9,
                                       scale: 0.72, mirror: false, anim_fps: 22.0)
        houndoom   = eng.spawn_battler(:houndoom, dex: "229", tx: 24.5, ty: 29.2,
                                       scale: 0.76, mirror: false, anim_fps: 22.0)
        eng.play_mon_cry(:HOUNDOOM, volume: 78)
        eng.wait(0.60)

        # Valen calmly sends out Bronzong (facing RIGHT) to guard the plaza!
        eng.play_se("Battle throw", volume: 80)
        bronzong = eng.spawn_battler(:bronzong, dex: "437", tx: 20.5, ty: 28.0,
                                     scale: 0.78, mirror: true, anim_fps: 20.0)
        eng.play_mon_cry(:BRONZONG, volume: 76)
        eng.wait(0.55)

        # Beat 2: Chandelure Shadow Ball + Houndoom Flamethrower -> Bronzong HEXAGONAL SAFEGUARD BARRIER!
        chandelure.squash_to(1.12, 0.90, duration: 0.16)
        houndoom.squash_to(1.12, 0.90, duration: 0.16)
        eng.wait(0.18)
        # Bronzong erects anime hexagonal Protect/Safeguard shield right in front of itself!
        eng.play_se("Anim/HealBell", volume: 82, pitch: 94)
        eng.spawn_vfx("bz_shield", sheet: "pf_vfx_pokemon_moves", tx: 21.4, ty: 28.0,
                      grid: [4, 5], frames: [12, 13, 13, 14, 15, 15], ticks: 4,
                      blend: :add, scale: 1.55, opacity: 235)
        eng.fire_projectile!(:chandelure, to_tx: 21.4, to_ty: 27.6,
                             sheet: "pf_vfx_pokemon_moves", grid: [4, 5], frames: [5],
                             duration: 0.36, scale: 0.95, blend: :normal,
                             launch_se: "Anim/Darkness6", launch_pitch: 108,
                             hit_se: "Anim/Flash2", hit_pitch: 112)
        eng.fire_projectile!(:houndoom, to_tx: 21.4, to_ty: 28.4,
                             sheet: "pf_vfx_pokemon_moves", grid: [4, 5], frames: [6],
                             duration: 0.36, scale: 0.95, blend: :add,
                             launch_se: "Anim/Fire3", launch_pitch: 102,
                             hit_se: nil)
        chandelure.squash_to(1.0, 1.0, duration: 0.16)
        houndoom.squash_to(1.0, 1.0, duration: 0.16)
        eng.shake(power: 3.5, duration: 0.24)
        eng.wait(0.65)

        # Beat 3: MOTIVATED VALEN COMMAND CUT-IN -> Gallade enters & sweeps Psycho Cut!
        eng.anime_cutin!("VALEN",
                         bg_color: Color.new(26, 20, 10, 255),
                         bg_mid: Color.new(64, 48, 18, 255),
                         accent: Color.new(255, 224, 118, 255),
                         duration: 1.25, se: "Ace Eye-Flash Zing", from_left: true, crop_y: 4,
                         caption: "VALEN: \"Enough. Gallade — Psycho Cut.\"")

        eng.play_se("Battle throw", volume: 80)
        gallade = eng.spawn_battler(:gallade, dex: "475", tx: 19.6, ty: 27.1,
                                    scale: 0.80, mirror: true, anim_fps: 24.0)
        eng.play_mon_cry(:GALLADE, volume: 78)
        eng.wait(0.45)

        # Gallade custom Psycho Cut pose (F1 blade draw -> F2 sweeping slash!) -> twin glowing crescent waves!
        gallade.set_pose_sheet!("pf_pose_gallade_psychocut", frame_idx: 1, foot_pad: 10)
        eng.wait(0.36)
        gallade.set_pose_frame!(2)
        eng.fire_projectile!(:gallade, to_tx: 24.5, to_ty: 26.9,
                             sheet: "pf_vfx_pokemon_moves", grid: [4, 5], frames: [10],
                             duration: 0.32, scale: 1.15, blend: :add,
                             launch_se: "Cut", launch_pitch: 112, hit_se: nil)
        eng.fire_projectile!(:gallade, to_tx: 24.5, to_ty: 29.2,
                             sheet: "pf_vfx_pokemon_moves", grid: [4, 5], frames: [11],
                             duration: 0.34, scale: 1.15, blend: :add,
                             launch_se: nil, hit_se: "Battle damage super", hit_pitch: 102)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.14,
                          se: "PF_SFX_BlackFlash", se2: nil,
                          shake_power: 9.0, shake_dur: 0.34)
        eng.spawn_vfx("pc_hit_1", sheet: "pf_vfx_pokemon_moves", tx: 24.5, ty: 26.9,
                      grid: [4, 5], frames: [18, 19], ticks: 2, blend: :add, scale: 1.0)
        eng.spawn_vfx("pc_hit_2", sheet: "pf_vfx_pokemon_moves", tx: 24.5, ty: 29.2,
                      grid: [4, 5], frames: [18, 19], ticks: 2, blend: :add, scale: 1.0)
        chandelure.flash_color(245, 195, 255, 220, duration: 0.32)
        houndoom.flash_color(245, 195, 255, 220, duration: 0.32)
        eng.knockback_slide!(:chandelure, 25.8, 26.7, duration: 0.40, arc_h: 10.0)
        eng.knockback_slide!(:houndoom, 25.8, 29.4, duration: 0.40, arc_h: 10.0)
        gallade.set_pose_frame!(3)
        eng.wait(0.28)
        gallade.clear_pose_sheet!
        eng.wait(0.55)

        # Beat 4: Hollow squad recalls and retreats cleanly
        hadmin.show_emote(:shock, duration: 0.50)
        eng.play_se("Battle recall", volume: 80)
        chandelure.visible = false
        houndoom.visible = false
        hadmin.move_to(29.5, 28.0, duration: 0.65, walk: true, dir: :right)
        hgr1.move_to(30.2, 26.5, duration: 0.65, walk: true, dir: :right)
        hgr2.move_to(30.2, 29.5, duration: 0.65, walk: true, dir: :right)
        eng.wait(0.70)
        hadmin.visible = false; hgr1.visible = false; hgr2.visible = false

        eng.say(:VALEN, :neutral, "Order holds because someone stands in front of the glass.")
        eng.wait(0.38)
        eng.letterbox(false, duration: 0.40)
        eng.wait(0.25)
      ensure
        hidden_events.each { |ev, was| ev.transparent = was rescue nil }
        eng.dispose
      end
      true
    end

    #===========================================================================
    # SAKUGA NPC FIGHT #4 (ACT III CLIMAX — Map 343 Lucent Tribunal Ward):
    # "GLASS & FANG — ILSA VS. SIGRUN" (Sakuga v3 — Anime Moonblast vs. Dragon Rush!)
    #
    # - Ilsa (ILSA) + Mega Gardevoir (facing RIGHT) charging a HUGE glowing pink
    #   Moonblast orb right in front of her (pf_pose_gardevoir_moonblast)
    # - Sigrun (SIGRUN) + Garchomp (facing LEFT) erupting in a roaring translucent
    #   cyan/cobalt anime Dragon Rush silhouette (pf_pose_garchomp_dragonrush)
    #   smashing straight through Moonblast at center court!
    #===========================================================================
    def play_ch13_ilsa_vs_sigrun_sakuga(capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      hidden_events = []
      begin
        eng.transfer_map(343, 21, 19, hide_player: true)
        if $game_map && $game_map.events
          $game_map.events.each_value do |ev|
            hidden_events << [ev, ev.transparent]
            ev.transparent = true
          end
        end

        eng.play_bgm("Battle - Warden", volume: 84)   # [Claude 2026-12-13] was "Battle - Gym Leader", which no file is named
        eng.letterbox(true, height: 28, duration: 0.42)
        eng.set_tone(-6, -10, 14, 8, duration: 0.42)

        ilsa   = eng.spawn_actor(:ilsa, sheet: "ILSA", tx: 14.8, ty: 19.0, dir: :right)
        sigrun = eng.spawn_actor(:sigrun, sheet: "SIGRUN", tx: 27.2, ty: 19.0, dir: :left)
        eng.set_camera_tile(21.0, 19.0)
        eng.wait(0.55)

        # Beat 1: Simultaneous ace deployment — Mega Gardevoir (faces RIGHT) vs. Garchomp (faces LEFT)!
        eng.play_se("Battle throw", volume: 80)
        eng.spawn_vfx("il_in", sheet: "Light1", tx: 17.6, ty: 19.0,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.60)
        eng.spawn_vfx("sg_in", sheet: "Light1", tx: 24.4, ty: 19.0,
                      grid: [5, 3], frames: [5, 6, 7, 8, 9], ticks: 2, blend: :add, scale: 0.60)
        eng.wait(0.22)
        gardevoir = eng.spawn_battler(:gardevoir, dex: "282_1", tx: 17.6, ty: 19.0,
                                      scale: 0.80, mirror: false, anim_fps: 24.0)
        garchomp  = eng.spawn_battler(:garchomp, dex: "445", tx: 24.4, ty: 19.0,
                                      scale: 0.84, mirror: false, anim_fps: 24.0)
        eng.play_mon_cry(:GARDEVOIR, volume: 78)
        eng.wait(0.55)
        eng.play_mon_cry(:GARCHOMP, volume: 78)
        eng.wait(0.55)

        # Beat 2: MOTIVATED ILSA COMMAND CUT-IN!
        eng.anime_cutin!("ILSA",
                         bg_color: Color.new(20, 10, 34, 255),
                         bg_mid: Color.new(54, 22, 82, 255),
                         accent: Color.new(255, 162, 240, 255),
                         duration: 1.25, se: "Ace Eye-Flash Zing", from_left: true, crop_y: 4,
                         caption: "ILSA: \"You leave me no choice. Gardevoir — Moonblast!\"")

        # Beat 3: MEGA GARDEVOIR ANIME MOONBLAST POSE! (Raised arm -> HUGE luminous orb right in front of her!)
        gardevoir.set_pose_sheet!("pf_pose_gardevoir_moonblast", frame_idx: 0, foot_pad: 10)
        eng.wait(0.20)
        gardevoir.set_pose_frame!(1) # Graceful arm lifted, lunar starlight igniting!
        eng.play_se("Beam charge", volume: 80, pitch: 118)
        eng.wait(0.46)
        gardevoir.set_pose_frame!(2) # HUGE glowing pink-pearl Moonblast orb hovering right in front of her!
        eng.wait(0.62)
        gardevoir.set_pose_frame!(3) # Sweeping forward release!
        eng.play_se("Beam fire", volume: 82, pitch: 116)
        # Launch the radiant Moonblast orb moving toward center court!
        moon_orb = eng.spawn_vfx("moon_orb", sheet: "pf_vfx_moonblast", tx: 19.0, ty: 18.6,
                                 grid: [4, 1], frames: [0, 1, 2, 3], ticks: 3, loops: 99,
                                 blend: :add, scale: 0.92, opacity: 245,
                                 move_to: [21.0, 18.6, 0.42])
        eng.wait(0.28)
        gardevoir.clear_pose_sheet!

        # Beat 4: MOTIVATED SIGRUN COUNTER-COMMAND CUT-IN!
        eng.anime_cutin!("SIGRUN",
                         bg_color: Color.new(10, 18, 32, 255),
                         bg_mid: Color.new(22, 46, 86, 255),
                         accent: Color.new(96, 228, 255, 255),
                         duration: 1.25, se: "Ace Eye-Flash Zing", from_left: false, crop_y: 4,
                         caption: "SIGRUN: \"Break straight through it! Dragon Rush!\"")

        # Beat 5: GARCHOMP FULL ANIME DRAGON RUSH! (Crouch -> draconic ignition -> roaring dragon head lunge!)
        garchomp.set_pose_sheet!("pf_pose_garchomp_dragonrush", frame_idx: 0, foot_pad: 14)
        eng.wait(0.18)
        garchomp.set_pose_frame!(1) # Cyan draconic flames igniting!
        eng.play_mon_cry(:GARCHOMP, volume: 80, pitch: 96)
        eng.wait(0.36)
        garchomp.set_pose_frame!(2) # FULL roaring translucent cyan/cobalt anime Dragon Rush head!
        eng.lunge_strike!(:garchomp, 21.1, 19.0, duration: 0.36, ghosts: 6,
                          ghost_tint: Color.new(72, 215, 255, 200),
                          se: "Beam clash", pitch: 96, settle: false)
        garchomp.set_pose_frame!(3) # Dragon jaws clamping straight through Moonblast!
        moon_orb.stop! if moon_orb

        # Beat 6: SINGLE EARNED CLIMAX CLASH AT CENTER COURT!
        eng.spawn_vfx("clash_burst", sheet: "pf_vfx_pokemon_moves", tx: 21.0, ty: 18.8,
                      grid: [4, 5], frames: [18, 19], ticks: 3, blend: :add, scale: 1.55)
        eng.impact_frame!(style: :bw_crimson, frames: 2, silence: 0.16,
                          se: "PF_SFX_FireForce_Shockwave", se2: nil,
                          shake_power: 11.0, shake_dur: 0.42)
        eng.stamp_ground_scar(21.0, 19.1, variant: 1, scale: 1.05)

        # Both aces skid cleanly back to their wardens' sides in poised standoff!
        garchomp.clear_pose_sheet!
        eng.knockback_slide!(:gardevoir, 17.4, 19.0, duration: 0.42, arc_h: 8.0)
        eng.knockback_slide!(:garchomp, 24.6, 19.0, duration: 0.42, arc_h: 10.0)
        eng.wait(0.65)

        eng.say(:ILSA, :neutral, "That's enough, Sigrun. Save the dragon for the war.")
        eng.say(:SIGRUN, :neutral, "Then stop hiding behind the glass, Ilsa.")
        eng.wait(0.38)
        eng.letterbox(false, duration: 0.40)
        eng.wait(0.25)
      ensure
        hidden_events.each { |ev, was| ev.transparent = was rescue nil }
        eng.dispose
      end
      true
    end
  end
end
