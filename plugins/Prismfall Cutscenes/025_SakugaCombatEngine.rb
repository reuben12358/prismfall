#===============================================================================
# Prismfall Cutscenes - 025 Sakuga Combat Engine & NPC Fight Sequences
#-------------------------------------------------------------------------------
# Extends Prismfall::AdvancedAnimations::Engine (017_AdvancedAnimations.rb) to
# push RPG Maker XP / mkxp-z to true anime "sakuga" limits on the live tilemap:
#   - True 2-3 frame high-contrast anime impact frames (impact_frame!)
#   - Flickering exact2x pixel radial speedlines overlay (speedlines!)
#   - Multi-ghost glowing afterimage trails along dash / aerial arcs (dash_afterimage)
#   - Instant Amenotejikara / substitution position swap (substitution_swap!)
#   - Razor horizontal anime eye cut-in strip from real Portraits (eye_cutin!)
#   - Snappy punch-zoom camera slam & recoil (punch_zoom!)
#   - Persistent cracked-stone ground scars stamped on live map floor (stamp_ground_scar)
#   - Live Follower Pokémon actors with dynamic surging battle auras (spawn_pokemon)
#
# Flagship NPC Sakuga Fight #1 (Canon Ch17 — Underveil Hall of Whispers, Map 433):
#   play_ch17_nyx_vs_meridian_sakuga (:CH17_NYX_SAKUGA)
#   Nyx Calloway (Weavile + Zoroark Illusion-Swap) vs. Meridian Directorate
#   Breacher Captain (Collar-Overclocked Golurk).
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

    # Persistent fading afterimage ghost copy of a MapActor's current sprite cell
    class AfterimageGhost
      def initialize(engine, actor, tint:, life: 0.28, start_opacity: 195)
        @engine = engine
        @life   = [life.to_f, 0.04].max
        @age    = 0.0
        @start_op = start_opacity.to_f
        @tx = actor.tx.to_f
        @ty = actor.ty.to_f
        @off_x = actor.off_x.to_f
        @off_y = actor.off_y.to_f

        src = actor.sprite
        @sp = Sprite.new(engine.actor_vp)
        @sp.bitmap = src.bitmap
        @sp.src_rect.set(src.src_rect.x, src.src_rect.y, src.src_rect.width, src.src_rect.height)
        @sp.ox = src.ox
        @sp.oy = src.oy
        @sp.zoom_x = src.zoom_x
        @sp.zoom_y = src.zoom_y
        @sp.mirror = src.mirror
        @sp.blend_type = 1 # additive glow
        @sp.color = tint.clone if tint
        @sp.opacity = start_opacity.round
        @sp.z = [src.z - 2, 12].max
        sync_pos
      end

      def sync_pos
        sx, sy = @engine.tile_to_screen(@tx, @ty)
        @sp.x = (sx + @off_x).round
        @sp.y = (sy + @off_y).round
      end

      def update(dt)
        @age += dt
        return true if @age >= @life
        u = @age / @life
        @sp.opacity = (@start_op * ((1.0 - u) ** 1.4)).round
        sync_pos
        false
      end

      def dispose
        @sp.dispose if @sp && !@sp.disposed?
      end
    end

    # Persistent battle scar / crater stamped flat onto the map floor below actors
    class GroundScar
      def initialize(engine, tx, ty, variant: 0, scale: 1.0, opacity: 235)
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
        @sp.z = 8 # strictly above tilemap & backdrop, below every actor's feet
        sync_pos
      end

      def sync_pos
        sx, sy = @engine.tile_to_screen(@tx, @ty)
        @sp.x = sx.round
        @sp.y = (sy - 8).round
      end

      def dispose
        @sp.dispose if @sp && !@sp.disposed?
      end
    end

    # Surging pixel battle aura locked continuously behind a MapActor's feet
    class AttachedAura
      attr_reader :actor_id

      def initialize(engine, actor_id, row: 0, scale: 1.0, opacity: 195, blend: :add)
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
        @sp.oy = @ch - 10
        @sp.zoom_x = scale.to_f
        @sp.zoom_y = scale.to_f
        @sp.blend_type = (blend == :add) ? 1 : 0
        @sp.opacity = engine.photosensitive? ? [opacity, 130].min : opacity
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
        if @acc >= 0.055
          @acc -= 0.055
          @frame = (@frame + 1) % 4
        end
        sync
      end

      def dispose
        @sp.dispose if @sp && !@sp.disposed?
      end
    end

    # Sakuga Combat Engine Extensions mixed cleanly into Engine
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
        @sakuga_spd_sp = Sprite.new(@ui_vp)
        @sakuga_spd_sp.z = 9040 # right under cinema letterbox bars
        @sakuga_spd_sp.visible = false
        @sakuga_spd_sp.blend_type = 1
        @sakuga_impact_sp = Sprite.new(@ui_vp)
        @sakuga_impact_sp.z = 9250
        @sakuga_impact_sp.visible = false
      end

      def step_frame(freeze_world = false)
        sakuga_init_if_needed
        super(freeze_world)
        sakuga_post_step
      end

      def sakuga_post_step
        dt = @fixed_dt || 0.033
        # Update afterimage ghosts
        if @sakuga_ghosts && !@sakuga_ghosts.empty?
          @sakuga_ghosts.reject! do |g|
            done = g.update(dt)
            g.dispose if done
            done
          end
        end
        # Keep ground scars locked to scrolling camera
        @sakuga_scars.each(&:sync_pos) if @sakuga_scars
        # Update surging actor auras
        @sakuga_auras.each_value { |au| au.update(dt) } if @sakuga_auras
        # Animate flickering pixel radial speedlines
        if @sakuga_spd_on && @sakuga_spd_sp && !@sakuga_spd_sp.disposed?
          @sakuga_spd_acc += dt
          if @sakuga_spd_acc >= 0.05
            @sakuga_spd_acc -= 0.05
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
        end
        super
      end

      #-------------------------------------------------------------------------
      # 1) Toggle flickering anime pixel speedlines
      #-------------------------------------------------------------------------
      def speedlines!(active, opacity: 190, color: nil)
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
        @sakuga_spd_sp.opacity = photosensitive? ? [opacity, 110].min : opacity
        @sakuga_spd_sp.color = color ? color.clone : Color.new(0, 0, 0, 0)
        @sakuga_spd_sp.visible = true
      end

      #-------------------------------------------------------------------------
      # 2) Spawn a Pokémon directly from Followers/<SPECIES>.png with optional aura
      #-------------------------------------------------------------------------
      def spawn_pokemon(id, species:, tx:, ty:, dir: :down, scale: 1.0, z_bias: 0, aura_row: nil)
        sakuga_init_if_needed
        sheet = "Followers/#{species.to_s.upcase}"
        a = spawn_actor(id, sheet: sheet, tx: tx, ty: ty, dir: dir,
                        grid: [4, 4], is_charset: true, scale: scale, z_bias: z_bias)
        attach_aura(id, row: aura_row, scale: scale * 0.95) if !aura_row.nil?
        a
      end

      def attach_aura(actor_id, row: 0, scale: 1.0, opacity: 185)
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
      # 3) Persistent cracked-stone ground crater stamped on map floor
      #-------------------------------------------------------------------------
      def stamp_ground_scar(tx, ty, variant: 0, scale: 1.0, opacity: 235)
        sakuga_init_if_needed
        @sakuga_scars << GroundScar.new(self, tx, ty, variant: variant, scale: scale, opacity: opacity)
      end

      #-------------------------------------------------------------------------
      # 4) High-velocity dash / aerial leap leaving glowing silhouette afterimages
      #-------------------------------------------------------------------------
      def dash_afterimage(actor_id, tx, ty, duration: 0.22, ghosts: 6,
                          tint: Color.new(115, 220, 255, 215), arc_h: 0.0,
                          dir: nil, ease: :out_cubic, se: nil, pitch: 100, ghost_life: 0.28)
        sakuga_init_if_needed
        a = actor(actor_id)
        return if !a
        play_se(se, volume: 92, pitch: pitch) if se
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
      # 5) Amenotejikara / Illusion Substitution Swap between two actors!
      #-------------------------------------------------------------------------
      def substitution_swap!(id_a, id_b,
                             tint_a: Color.new(120, 225, 255, 230),
                             tint_b: Color.new(235, 65, 115, 230),
                             se: "PF_SFX_InstantTransmission")
        sakuga_init_if_needed
        a = actor(id_a)
        b = actor(id_b)
        return if !a || !b
        ax, ay = a.tx, a.ty
        bx, by = b.tx, b.ty
        @sakuga_ghosts << AfterimageGhost.new(self, a, tint: tint_a, life: 0.36, start_opacity: 235)
        @sakuga_ghosts << AfterimageGhost.new(self, b, tint: tint_b, life: 0.36, start_opacity: 235)
        play_se(se, volume: 96) if se
        flash(color: [185, 230, 255], power: photosensitive? ? 75 : 155, duration: 0.14)
        # Smoke / flash burst at both swap anchors
        spawn_vfx("swap_a", sheet: "pf_vfx_smoke_and_motes", tx: ax, ty: ay,
                  grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.0, opacity: 220)
        spawn_vfx("swap_b", sheet: "pf_vfx_smoke_and_motes", tx: bx, ty: by,
                  grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.0, opacity: 220)
        a.set_tile(bx, by)
        b.set_tile(ax, ay)
        a.flash_color(tint_a.red, tint_a.green, tint_a.blue, tint_a.alpha, duration: 0.22)
        b.flash_color(tint_b.red, tint_b.green, tint_b.blue, tint_b.alpha, duration: 0.22)
        wait(0.06)
      end

      #-------------------------------------------------------------------------
      # 6) True 2-3 frame Anime Impact Frame (Black/White/Crimson ink freeze!)
      #-------------------------------------------------------------------------
      def impact_frame!(style: :bw_crimson, frames: 2, silence: 0.14,
                        se: nil, se2: nil, shake_power: 11.0, shake_dur: 0.34)
        sakuga_init_if_needed
        # Optional brief digital-silence anticipation vacuum before the hit lands!
        if silence > 0.0
          wait(silence)
        end

        play_se(se, volume: 98) if se
        play_se(se2, volume: 94) if se2

        # Snapshot live scene and render high-contrast anime impact frame
        @ui_vp.visible = false
        snap = Graphics.snap_to_bitmap
        @ui_vp.visible = true

        old = @sakuga_impact_sp.bitmap
        @sakuga_impact_sp.bitmap = snap
        old.dispose if old && !old.disposed?
        @sakuga_impact_sp.x = 0
        @sakuga_impact_sp.y = 0
        @sakuga_impact_sp.visible = true
        @sakuga_impact_sp.opacity = photosensitive? ? 135 : 255

        n_fr = photosensitive? ? 1 : [frames.to_i, 1].max
        n_fr.times do |fi|
          if style == :bw_crimson && fi == 0
            # Frame 0: Blinding white-crimson negative ink flash
            @sakuga_impact_sp.tone = Tone.new(180, -40, -60, 255)
            @sakuga_impact_sp.color = Color.new(255, 248, 240, photosensitive? ? 60 : 120)
          elsif fi.odd?
            # Frame 1: Deep obsidian-noir silhouette contrast
            @sakuga_impact_sp.tone = Tone.new(-150, -165, -155, 255)
            @sakuga_impact_sp.color = Color.new(235, 35, 65, photosensitive? ? 40 : 85)
          else
            @sakuga_impact_sp.tone = Tone.new(140, 140, 140, 255)
            @sakuga_impact_sp.color = Color.new(255, 255, 255, photosensitive? ? 45 : 95)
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
      # 7) Snappy Anime Camera Punch-Zoom (slam in -> hold -> recoil)
      #-------------------------------------------------------------------------
      def punch_zoom!(scale: 1.42, focus:, in_sec: 0.08, hold_sec: 0.14, out_sec: 0.24, return_to: 1.0)
        zoom_map(scale, duration: in_sec, focus: focus, ease: :out_cubic)
        wait(in_sec + hold_sec)
        zoom_map(return_to, duration: out_sec, focus: focus, ease: :in_out)
        wait(out_sec)
      end

      #-------------------------------------------------------------------------
      # 8) Razor Horizontal Anime Eye Cut-In Strip (512x78 across center screen!)
      #-------------------------------------------------------------------------
      def eye_cutin!(portrait_name, bg_color: Color.new(20, 10, 42),
                     accent: Color.new(210, 92, 255), duration: 0.68,
                     se: "PF_SFX_EyeLockFlash", crop_y_frac: 0.20)
        sakuga_init_if_needed
        play_se(se, volume: 96) if se
        w = Graphics.width
        bh = 78
        by = (Graphics.height - bh) / 2

        strip_bmp = Bitmap.new(w, bh)
        strip_bmp.fill_rect(0, 0, w, bh, bg_color)
        # Sleek horizontal anime speed-streaks (zero vertical prison-bar look!)
        [[8, 3, 60], [16, 2, 110], [26, 4, 48], [38, 2, 130], [49, 3, 65], [60, 2, 115], [68, 3, 55]].each do |yy, hh, al|
          strip_bmp.fill_rect(0, yy, w, hh, Color.new(accent.red, accent.green, accent.blue, al))
        end
        # Crisp glowing center-slice highlight behind the portrait eyes
        strip_bmp.fill_rect(w / 2 - 140, 6, 280, bh - 12, Color.new(accent.red, accent.green, accent.blue, 36))
        # Crop eye-band from real character Portrait PNG
        port_path = "Graphics/Portraits/#{portrait_name}"
        if File.exist?("#{port_path}.png")
          pbmp = cached_bitmap(port_path)
          sy = (pbmp.height * crop_y_frac).round
          sh = [(pbmp.height * 0.44).round, pbmp.height - sy].min
          dst_w = (pbmp.width * 1.45).round
          dst_h = bh - 8
          dst_x = (w - dst_w) / 2
          strip_bmp.stretch_blt(Rect.new(dst_x, 4, dst_w, dst_h), pbmp, Rect.new(0, sy, pbmp.width, sh))
        end
        # Razor white + accent borders top & bottom
        strip_bmp.fill_rect(0, 0, w, 3, Color.new(255, 255, 255, 255))
        strip_bmp.fill_rect(0, 3, w, 3, accent)
        strip_bmp.fill_rect(0, bh - 6, w, 3, accent)
        strip_bmp.fill_rect(0, bh - 3, w, 3, Color.new(255, 255, 255, 255))

        sp = Sprite.new(@ui_vp)
        sp.bitmap = strip_bmp
        sp.y = by
        sp.z = 9180

        in_t  = 0.09
        out_t = 0.09
        hold_t = [duration - in_t - out_t, 0.16].max
        dt = @fixed_dt || 0.033

        # Whip in from right
        t = 0.0
        while t < in_t
          u = Ease.apply(:out_cubic, [t / in_t, 1.0].min)
          sp.x = (w * (1.0 - u)).round
          step_frame
          t += dt
        end
        sp.x = 0
        # Hold with crisp glint micro-slide
        t = 0.0
        while t < hold_t
          sp.x = (-8.0 * (t / hold_t)).round
          step_frame
          t += dt
        end
        # Whip out to left
        t = 0.0
        while t < out_t
          u = Ease.apply(:in_cubic, [t / out_t, 1.0].min)
          sp.x = (-8 - w * u).round
          step_frame
          t += dt
        end

        sp.dispose
        strip_bmp.dispose
      end

      #-------------------------------------------------------------------------
      # 9) Razor Crescent Slash VFX at exact tile
      #-------------------------------------------------------------------------
      def spawn_slash(id, tx, ty, red: false, scale: 1.0, mirror: false)
        row_frames = red ? [4, 5, 6, 7] : [0, 1, 2, 3]
        spawn_vfx(id, sheet: "pf_vfx_sakuga_slash", tx: tx, ty: ty,
                  grid: [4, 2], frames: row_frames, ticks: [1, 1, 2, 2],
                  blend: :add, scale: scale, mirror: mirror, opacity: 245, offset: [0, -14])
      end
    end

    Engine.prepend(SakugaExtensions)

    #===========================================================================
    # FLAGSHIP SAKUGA NPC FIGHT #1:
    # "UNDERVEIL NOCTURNE — NYX'S SHADOW INTERCEPT" (Canon Ch17, Map 433)
    #
    # Inspired by Boruto's Sasuke vs. Kinshiki choreography translated 100% into
    # authentic Pokémon Prismfall canon on Underveil's Hall of Whispers (Map 433):
    #   Nyx Calloway (Weavile speedster + Zoroark Illusion Amenotejikara Swap)
    #   vs. Meridian Directorate Breacher Captain (Collar-Overclocked Golurk).
    #===========================================================================
    module_function

    def play_ch17_nyx_vs_meridian_sakuga(capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      hidden_events = []
      begin
        eng.transfer_map(433, 11, 15, hide_player: true)
        # Hide real NPCs on Map 433 so our live Sakuga actors own the stage cleanly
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
        # ACT I — THE BREACH (Tension, Obsidian Arena, Overclock Golurk Drop-In)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.letterbox(true, height: 34, duration: 0.45)
        eng.set_tone(-34, -30, 22, 16, duration: 0.45)
        eng.set_camera_tile(11.0, 13.5)

        # Nyx calmly overlooks the obsidian court from the north dais; Meridian Captain enters south
        nyx = eng.spawn_actor(:nyx, sheet: "NYX", tx: 11.0, ty: 6.4, dir: :down)
        cap = eng.spawn_actor(:cap, sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 11.0, ty: 18.8, dir: :up)
        eng.play_bgm("Theme - Meridian", volume: 82)
        eng.wait(0.35)

        cap.move_to(11.0, 17.6, duration: 0.55, walk: true, dir: :up)
        eng.pan_camera_to(11.0, 14.8, duration: 0.65, ease: :in_out)
        eng.wait(0.60)

        # Meridian Captain signals the collared juggernaut — Willpower pressure wave!
        eng.play_se("PF_SFX_WillpowerWave", volume: 90)
        cap.hop(height: 8, duration: 0.22)
        eng.wait(0.32)

        # OVERCLOCKED GOLURK DROPS FROM THE RAFTERS — MASSIVE CRATER SLAM!
        golurk = eng.spawn_pokemon(:golurk, species: :GOLURK, tx: 11.0, ty: 15.6, dir: :up, scale: 1.25)
        golurk.off_y = -210.0
        eng.play_cry(:GOLURK, volume: 90)
        7.times do |i|
          u = Ease.apply(:in_cubic, (i + 1) / 7.0)
          golurk.off_y = -210.0 * (1.0 - u)
          eng.step_frame
        end
        golurk.off_y = 0.0

        # CRATER IMPACT + FIRE FORCE SUB-BASS BOOM!
        eng.stamp_ground_scar(11.0, 15.6, variant: 0, scale: 1.05)
        eng.play_se("PF_SFX_FireForce_Boom", volume: 98)
        eng.spawn_vfx("g_land_ring", sheet: "pf_vfx_shockwave_ring", tx: 11.0, ty: 15.6,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.15, grow: [1.0, 1.55, 0.45])
        eng.spawn_vfx("g_land_smoke", sheet: "pf_vfx_smoke_and_motes", tx: 11.0, ty: 15.6,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :normal, scale: 1.2)
        eng.shake(power: 10.0, duration: 0.42)
        eng.wait(0.32)

        # Overclock collar ignites blazing crimson aura around Golurk!
        eng.play_se("PF_SFX_AuraBurst", volume: 94)
        eng.attach_aura(:golurk, row: 1, scale: 1.25, opacity: 205)
        eng.spawn_vfx("g_bolt", sheet: "pf_vfx_prism_lightning", tx: 11.0, ty: 15.3,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.1)
        golurk.flash_color(255, 50, 75, 220, duration: 0.28)
        eng.wait(0.42)

        # Camera whips up to Nyx on the dais -> calm unsheathe cue -> Weavile emerges!
        eng.pan_camera_to(11.0, 9.6, duration: 0.45, ease: :out_cubic)
        eng.wait(0.42)
        eng.play_se("PF_SFX_SwordUnsheathe", volume: 92)
        nyx.set_pose("pose_NYX", 1)
        eng.wait(0.28)

        # Weavile leaps down from the dais onto the obsidian floor in cyan-violet shadow!
        eng.play_se("PF_SFX_StandSummon", volume: 94)
        weavile = eng.spawn_pokemon(:weavile, species: :WEAVILE, tx: 11.0, ty: 8.6, dir: :down, scale: 1.05)
        eng.attach_aura(:weavile, row: 0, scale: 0.95, opacity: 175)
        eng.pan_camera_to(11.0, 14.0, duration: 0.32, ease: :out_cubic)
        eng.dash_afterimage(:weavile, 11.0, 12.6, duration: 0.26, ghosts: 6,
                            tint: Color.new(110, 225, 255, 225), arc_h: 44.0, dir: :down,
                            se: "PF_SFX_FlashStep_Sonido")
        eng.play_cry(:WEAVILE, volume: 88)
        eng.wait(0.26)

        #-----------------------------------------------------------------------
        # ACT II — HIGH-SPEED SKIRMISH (Sasuke vs. Kinshiki Blade-vs-Heavy Dance)
        #-----------------------------------------------------------------------
        eng.bgm_cut
        eng.play_bgm("Battle - Kestrel Unbound", volume: 84)
        eng.speedlines!(true, opacity: 175)
        eng.set_tone(-44, -38, 28, 22, duration: 0.20)

        # Hexagonal Sonido blink blitz around Golurk!
        eng.dash_afterimage(:weavile, 7.2, 13.6, duration: 0.16, ghosts: 5,
                            tint: Color.new(95, 215, 255, 230), dir: :right,
                            se: "PF_SFX_FlashStep_Sonido", pitch: 108)
        eng.dash_afterimage(:weavile, 14.8, 13.8, duration: 0.16, ghosts: 5,
                            tint: Color.new(165, 115, 255, 230), dir: :left,
                            se: "PF_SFX_FlashStep_Sonido", pitch: 118)
        eng.dash_afterimage(:weavile, 12.1, 14.9, duration: 0.14, ghosts: 5,
                            tint: Color.new(120, 240, 255, 240), dir: :down, arc_h: 18.0)

        # MID-COURT CLASH #1: Weavile's Night Slash meets Golurk's Crimson Fist!
        golurk.set_dir(:up)
        eng.spawn_slash("clash_ice_1", 11.5, 15.2, red: false, scale: 1.2)
        eng.spawn_slash("clash_red_1", 11.5, 15.2, red: true, scale: 1.25)
        eng.spawn_vfx("clash_core_1", sheet: "pf_vfx_beam_clash_core", tx: 11.5, ty: 15.2,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.0)
        eng.play_se("PF_SFX_SwordParry", volume: 98)
        eng.play_se("PF_SFX_FireForce_Punch", volume: 90, pitch: 108)
        eng.shake(power: 8.5, duration: 0.24)
        eng.punch_zoom!(scale: 1.38, focus: [11.4, 15.1], in_sec: 0.06, hold_sec: 0.14, out_sec: 0.18)

        # Recoil backflip -> mid-air triple Ice-Shadow Slash barrage!
        eng.dash_afterimage(:weavile, 7.6, 12.8, duration: 0.18, ghosts: 5,
                            tint: Color.new(110, 230, 255, 220), arc_h: 32.0, dir: :right)
        3.times do |bi|
          bx = 8.4 + bi * 1.1
          by = 13.4 + bi * 0.7
          eng.spawn_vfx("proj_#{bi}", sheet: "pf_vfx_sakuga_slash", tx: bx, ty: by,
                        grid: [4, 2], frames: [0, 1, 2, 3], ticks: 2, blend: :add,
                        scale: 0.85, move_to: [11.0, 15.4, 0.24])
          eng.play_se("PF_SFX_SwordParry", volume: 82, pitch: 118 + bi * 10)
          eng.wait(0.08)
        end
        # Golurk bats the barrage apart with a red shockwave sweep!
        eng.spawn_vfx("g_bat", sheet: "pf_vfx_shockwave_ring", tx: 11.0, ty: 15.2,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.0, grow: [1.0, 1.4, 0.45])
        eng.play_se("PF_SFX_FireForce_Punch", volume: 94, pitch: 92)
        eng.shake(power: 7.0, duration: 0.20)
        eng.wait(0.16)

        #-----------------------------------------------------------------------
        # ACT III — THE OVERCLOCK SKY-SLAM & NYX'S RAZOR ANIME EYE CUT-IN!
        #-----------------------------------------------------------------------
        eng.play_se("PF_SFX_TitanLightning", volume: 96)
        eng.spawn_vfx("g_sky_bolt", sheet: "pf_vfx_prism_lightning", tx: 11.0, ty: 15.2,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.35)
        golurk.flash_color(255, 70, 90, 230, duration: 0.25)
        eng.dash_afterimage(:golurk, 8.2, 13.2, duration: 0.28, ghosts: 5,
                            tint: Color.new(255, 65, 85, 225), arc_h: 82.0, dir: :left,
                            ease: :in_cubic)

        # RAZOR ANIME EYE CUT-IN: NYX SMIRKS — "You hit the wrong shadow."
        eng.speedlines!(false)
        eng.eye_cutin!("NYX_smug", bg_color: Color.new(18, 8, 38),
                       accent: Color.new(195, 82, 255), duration: 0.66,
                       se: "PF_SFX_EyeLockFlash")

        #-----------------------------------------------------------------------
        # ACT IV — AMENOTEJIKARA: ZOROARK'S ILLUSION SUBSTITUTION SWAP!!
        #-----------------------------------------------------------------------
        eng.bgm_fade(0.15)
        eng.wait(0.16)
        eng.play_se("PF_SFX_TimeStop", volume: 98)
        eng.set_tone(-68, -64, -36, 210, duration: 0.22)
        eng.zoom_map(1.36, duration: 0.22, focus: [8.0, 13.0], ease: :out_cubic)
        eng.wait(0.32)

        # Spawn Zoroark materializing on the far eastern flank, then INSTANT SWAP!
        zoroark = eng.spawn_pokemon(:zoroark, species: :ZOROARK, tx: 14.8, ty: 14.6, dir: :left, scale: 1.12)
        eng.attach_aura(:zoroark, row: 1, scale: 1.0, opacity: 185)
        eng.play_cry(:ZOROARK, volume: 88)
        eng.wait(0.12)

        # THE SWAP! Weavile vanishes from under Golurk's fist -> appears behind Golurk's back!
        eng.substitution_swap!(:weavile, :zoroark,
                               tint_a: Color.new(110, 235, 255, 240),
                               tint_b: Color.new(225, 55, 110, 240),
                               se: "PF_SFX_InstantTransmission")
        eng.dash_afterimage(:zoroark, 6.2, 15.6, duration: 0.14, ghosts: 4,
                            tint: Color.new(225, 55, 110, 225), dir: :right)

        # TIME RESUMES! Golurk's colossal fist obliterates empty obsidian floor!
        eng.play_se("PF_SFX_TimeResume", volume: 96)
        eng.set_tone(-38, -32, 24, 18, duration: 0.16)
        eng.zoom_map(1.0, duration: 0.16, focus: [8.2, 13.2], ease: :out)
        eng.wait(0.12)

        # MASSIVE GLOWING GROUND CRATER + THE HAND SPATIAL SCRAPE!
        eng.stamp_ground_scar(7.8, 13.2, variant: 1, scale: 1.25)
        eng.play_se("PF_SFX_SpaceScrape", volume: 98)
        eng.spawn_vfx("crater_boom", sheet: "pf_vfx_shockwave_ring", tx: 7.8, ty: 13.2,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.2, grow: [1.0, 1.7, 0.45])
        eng.spawn_vfx("crater_shards", sheet: "pf_vfx_glass_shards", tx: 7.8, ty: 13.2,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.2)
        eng.shake(power: 12.0, duration: 0.36)
        eng.wait(0.26)

        #-----------------------------------------------------------------------
        # ACT V — TWIN-FANG FINISHER (CERO BEAM + BLACK FLASH IMPACT FRAME!!)
        #-----------------------------------------------------------------------
        eng.play_bgm("Battle - Kestrel Unbound", volume: 88)
        eng.speedlines!(true, opacity: 215)

        # 1) Zoroark unleashes Night Daze / Cero Beam from the west flank pinning Golurk!
        eng.play_se("PF_SFX_CeroBeam", volume: 94)
        zoroark.flash_color(235, 65, 135, 220, duration: 0.22)
        eng.spawn_vfx("z_cero_charge", sheet: "pf_vfx_beam_clash_core", tx: 6.8, ty: 15.2,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 0.95)
        eng.wait(0.24)
        eng.spawn_vfx("z_beam_hit", sheet: "pf_vfx_sakuga_slash", tx: 7.4, ty: 14.5,
                      grid: [4, 2], frames: [4, 5, 6, 7], ticks: 2, blend: :add,
                      scale: 1.35, move_to: [8.4, 13.3, 0.24])
        golurk.tremble(duration: 0.35, amp: 5.0)
        eng.shake(power: 6.5, duration: 0.25)
        eng.wait(0.22)

        # 2) Weavile rockets straight down from Golurk's blind spot in a blinding cyan-violet dive!
        eng.dash_afterimage(:weavile, 9.2, 13.2, duration: 0.22, ghosts: 8,
                            tint: Color.new(125, 240, 255, 245), arc_h: 58.0, dir: :left,
                            ease: :in_cubic, se: "PF_SFX_FlashStep_Sonido", pitch: 124)

        # 3) THE SAKUGA PEAK: 180ms SILENCE -> 3-FRAME HIGH-CONTRAST IMPACT FRAME -> BLACK FLASH + FIRE FORCE DROP!!
        eng.bgm_fade(0.14)
        eng.spawn_slash("fin_x_1", 8.5, 13.2, red: false, scale: 1.6)
        eng.spawn_slash("fin_x_2", 8.5, 13.2, red: true, scale: 1.55)
        eng.impact_frame!(style: :bw_crimson, frames: 3, silence: 0.18,
                          se: "PF_SFX_BlackFlash", se2: "PF_SFX_FireForce_Shockwave",
                          shake_power: 14.0, shake_dur: 0.48)

        # Massive shockwave + shards + Golurk blasted skidding 4 tiles back across the obsidian floor!
        eng.spawn_vfx("fin_ring", sheet: "pf_vfx_shockwave_ring", tx: 8.5, ty: 13.2,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.35, grow: [1.0, 2.1, 0.45])
        eng.spawn_vfx("fin_shards", sheet: "pf_vfx_glass_shards", tx: 8.5, ty: 13.2,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.4)
        eng.detach_aura(:golurk)
        eng.dash_afterimage(:golurk, 11.0, 16.6, duration: 0.34, ghosts: 5,
                            tint: Color.new(255, 110, 90, 190), arc_h: 22.0, dir: :up, ease: :out_cubic)
        eng.stamp_ground_scar(11.0, 16.6, variant: 0, scale: 1.1)
        eng.spawn_vfx("g_dust", sheet: "pf_vfx_smoke_and_motes", tx: 11.0, ty: 16.6,
                      grid: [4, 2], frames: 0..7, ticks: 3, blend: :normal, scale: 1.35)
        eng.speedlines!(false)

        # Overclock collar snaps off cleanly with a metallic click!
        eng.play_se("PF_SFX_DetonateClick", volume: 96, pitch: 115)
        golurk.flash_color(255, 255, 255, 200, duration: 0.25)
        golurk.crouch_to(8, duration: 0.28)
        eng.wait(0.45)

        #-----------------------------------------------------------------------
        # ACT VI — COLD AFTERMATH (Nyx's Shadow Squad Lands, Captain Retreats)
        #-----------------------------------------------------------------------
        eng.set_tone(-26, -22, 16, 12, duration: 0.65)
        eng.detach_aura(:weavile)
        eng.detach_aura(:zoroark)
        eng.dash_afterimage(:weavile, 9.4, 11.8, duration: 0.24, ghosts: 4,
                            tint: Color.new(110, 220, 255, 190), arc_h: 28.0, dir: :down)
        eng.dash_afterimage(:zoroark, 12.6, 11.8, duration: 0.24, ghosts: 4,
                            tint: Color.new(220, 65, 115, 190), arc_h: 28.0, dir: :down)
        eng.pan_camera_to(11.0, 10.2, duration: 0.65, ease: :in_out)
        eng.wait(0.55)

        # Meridian Captain backs off in shock and recalls Golurk
        cap.show_emote(:shock, duration: 0.55)
        eng.play_se("Battle recall", volume: 88)
        golurk.visible = false
        cap.move_to(11.0, 19.6, duration: 0.65, walk: true, dir: :down)
        eng.wait(0.65)
        cap.visible = false

        # Nyx's razor-sharp Underveil mic-drop
        eng.say(:NYX, :smug, "Tell Voss his freight-shaft toys cost more than they're worth.")
        eng.say(:NYX, :neutral, "Down here, shadows bite first.")
        eng.wait(0.45)
        eng.letterbox(false, duration: 0.45)
        eng.wait(0.35)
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
    # KESTREL ACT 5 LIVE-MAP IN-ENGINE OVERDRIVE ANIM #1 (Replaces still plates!)
    # Runs directly on the current map (Map 485 / Map 482) with Kestrel's real
    # 8-frame acting sheet (act_k5_kestrel_unbound.png), 6 orbiting Poké Ball
    # energy orbs, pixel speedlines, eye cut-in, TimeStop, and warm-white handoff
    # straight into kestrel_gauntlet_shatter(from_white: true)!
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
        eng.letterbox(true, height: 30, duration: 0.36)

        # Spawn Kestrel at his EXACT map tile in Frame 0 (identical to KESTREL.png idle!)
        k = eng.spawn_actor(:kestrel, sheet: "act_k5_kestrel_unbound", tx: kx, ty: ky,
                            dir: :down, grid: [4, 2], is_charset: false)
        k.set_cell(0)
        eng.pan_camera_to(kx, ky - 0.25, duration: 0.55, ease: :in_out)
        eng.zoom_map(1.36, duration: 0.65, focus: :kestrel, ease: :in_out)
        eng.set_tone(-54, -72, -32, 92, duration: 0.65)
        eng.wait(0.48)

        # Beat 1: Head bows -> two tense heartbeat pulses -> gauntlet clenches at chest
        k.set_cell(1)
        eng.play_se("Heartbeat Sub-Pulse", volume: 92, pitch: 96)
        eng.wait(0.55)
        eng.play_se("PF_SFX_PrecogFlash", volume: 84, pitch: 102)
        k.set_cell(2)
        eng.spawn_vfx("k1_lit_chest", sheet: "pf_vfx_prism_lightning", tx: kx, ty: ky - 0.15,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 0.80)
        eng.shake(power: 3.0, duration: 0.24)
        eng.wait(0.58)

        # Beat 2: Raises fractured gauntlet -> surging violet-cyan aura ignites!
        k.set_cell(3)
        eng.play_se("PF_SFX_AuraBurst", volume: 96)
        eng.attach_aura(:kestrel, row: 0, scale: 0.78, opacity: 190)
        eng.spawn_vfx("k1_lit_hand", sheet: "pf_vfx_prism_lightning", tx: kx - 0.25, ty: ky - 0.55,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 0.95)
        eng.shake(power: 4.5, duration: 0.28)
        eng.wait(0.38)

        # Beat 3: Six Poké Ball energy orbs rise one-by-one and orbit Kestrel in a 3D ellipse!
        orbs = []
        6.times do |oi|
          ang0 = (oi / 6.0) * Math::PI * 2.0
          ox = kx + Math.cos(ang0) * 1.40
          oy = ky - 0.35 + Math.sin(ang0) * 0.58
          v = eng.spawn_vfx("k5_orb_#{oi}", sheet: "pf_vfx_k5_orbs", tx: ox, ty: oy,
                            grid: [4, 1], frames: [0, 1, 2, 3], ticks: 3, loops: 99,
                            blend: :add, scale: 0.66, opacity: 235)
          orbs << [v, ang0]
          eng.play_se("Ring Glass Harmonic", volume: 82, pitch: 100 + oi * 10)
          5.times do
            orbs.each_with_index do |(ov, _), idx|
              orbs[idx][1] += 0.11
              a = orbs[idx][1]
              ov.set_tile(kx + Math.cos(a) * 1.45, ky - 0.40 + Math.sin(a) * 0.58)
            end
            eng.step_frame
          end
        end

        # Beat 4: Orbit accelerates -> Frame 4 blazing overload tremble -> speedlines + Eye Cut-In!
        k.set_cell(4)
        k.tremble(duration: 1.5, amp: 2.5, freq: 52.0)
        eng.speedlines!(true, opacity: 185)
        eng.zoom_map(1.62, duration: 0.95, focus: :kestrel, ease: :in_cubic)
        eng.shake(power: 5.5, duration: 0.90)
        eng.spawn_vfx("k1_aura_floor", sheet: "pf_vfx_ruin_gold_aura", tx: kx, ty: ky,
                      grid: [4, 2], frames: 0..7, ticks: 2, loops: 3, blend: :add, scale: 1.05)

        32.times do |fi|
          speed = 0.13 + fi * 0.011
          rad_x = 1.45 - fi * 0.015
          rad_y = 0.58 - fi * 0.005
          orbs.each_with_index do |(ov, _), idx|
            orbs[idx][1] += speed
            a = orbs[idx][1]
            ov.set_tile(kx + Math.cos(a) * rad_x, ky - 0.45 + Math.sin(a) * rad_y)
          end
          eng.step_frame
        end

        # Razor Anime Eye Cut-In: Kestrel's gaze locks in!
        eng.speedlines!(false)
        eng.eye_cutin!("KESTREL_angry", bg_color: Color.new(26, 10, 42),
                       accent: Color.new(255, 192, 74), duration: 0.62,
                       se: "PF_SFX_EyeLockFlash")

        # Climax: ZA WARUDO TimeStop + warm-gold flash ramp to full white handoff!
        eng.play_se("PF_SFX_TimeStop", volume: 96)
        eng.flash_ramp(color: [255, 242, 212], steps: [48, 110, 175, 230, 255], step_dur: 0.04, hold_dur: 0.25, fade_dur: 0.02)
        eng.wait(0.28)

        # Hold seamless warm-white curtain straight into kestrel_gauntlet_shatter(from_white: true)!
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
    # KESTREL ACT 5 LIVE-MAP IN-ENGINE OVERDRIVE ANIM #2 (Replaces still plates!)
    # Continues DIRECTLY on the same live map tile (Map 485 / Map 482) from the
    # warm-white Shatter CG handoff: 3-frame Black Flash impact -> gauntlet
    # explodes & cracks the floor -> all 6 orbiting orbs slam back into his belt
    # -> Frame 7 Unbound Stance captured LIVE onto curtain for the VS Cut-In!
    #---------------------------------------------------------------------------
    def play_k5_overdrive_anim_2(route: :normal, capture_dir: nil, capture_fps: 30)
      eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
      ev, kx, ky = pf_find_kestrel_stage
      was_trans = ev ? ev.transparent : nil
      begin
        ev.transparent = true if ev
        eng.letterbox(true, height: 30, duration: 0.01)

        # Pick up DIRECTLY at the exact same live-map tile, zoom, aura, and 6 orbiting orbs!
        k = eng.spawn_actor(:kestrel, sheet: "act_k5_kestrel_unbound", tx: kx, ty: ky,
                            dir: :down, grid: [4, 2], is_charset: false)
        k.set_cell(4)
        eng.attach_aura(:kestrel, row: 1, scale: 0.82, opacity: 200)
        eng.set_camera_tile(kx, ky - 0.25)
        eng.zoom_map(1.56, duration: 0.01, focus: :kestrel)
        eng.set_tone(32, -16, -24, 18, duration: 0.01)

        orbs = []
        6.times do |oi|
          ang0 = (oi / 6.0) * Math::PI * 2.0
          v = eng.spawn_vfx("k5_orb2_#{oi}", sheet: "pf_vfx_k5_orbs",
                            tx: kx + Math.cos(ang0) * 1.15, ty: ky - 0.45 + Math.sin(ang0) * 0.48,
                            grid: [4, 1], frames: [1, 2, 3, 0], ticks: 2, loops: 99,
                            blend: :add, scale: 0.68, opacity: 240)
          orbs << [v, ang0]
        end

        # Start from bright warm-white flash and dissolve curtain cleanly underneath!
        eng.flash(color: [255, 242, 212], power: 255, duration: 0.34)
        eng.step_frame
        if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
          Prismfall::KestrelMemoryGauntlet.lower_curtain!
        end
        10.times do
          orbs.each_with_index do |(ov, _), idx|
            orbs[idx][1] += 0.22
            a = orbs[idx][1]
            ov.set_tile(kx + Math.cos(a) * 1.15, ky - 0.45 + Math.sin(a) * 0.48)
          end
          eng.step_frame
        end

        # Beat 1: GAUNTLET SHATTER! 3-frame Black Flash impact frame + Fire Force Boom!
        k.set_cell(5)
        eng.stamp_ground_scar(kx, ky, variant: 1, scale: 1.05)
        eng.impact_frame!(style: :bw_crimson, frames: 3, silence: 0.16,
                          se: "PF_SFX_BlackFlash", se2: "PF_SFX_FireForce_Boom",
                          shake_power: 13.0, shake_dur: 0.46)
        eng.spawn_vfx("k2_shards", sheet: "pf_vfx_glass_shards", tx: kx, ty: ky - 0.35,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.35)
        eng.spawn_vfx("k2_ring", sheet: "pf_vfx_shockwave_ring", tx: kx, ty: ky - 0.20,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 1.15, grow: [1.0, 1.95, 0.45])
        eng.speedlines!(true, opacity: 205)

        16.times do
          orbs.each_with_index do |(ov, _), idx|
            orbs[idx][1] += 0.26
            a = orbs[idx][1]
            ov.set_tile(kx + Math.cos(a) * 1.45, ky - 0.45 + Math.sin(a) * 0.58)
          end
          eng.step_frame
        end

        # Beat 2: Bare right hand glowing gold (Frame 6) -> 6 orbs slam back into his belt 1-by-1!
        k.set_cell(6)
        orbs.each_with_index do |(ov, _), idx|
          5.times do |si|
            u = (si + 1) / 5.0
            a = orbs[idx][1]
            ov.set_tile(kx + Math.cos(a) * 1.45 * (1.0 - u), ky - 0.45 + Math.sin(a) * 0.58 * (1.0 - u) + u * 0.25)
            eng.step_frame
          end
          ov.stop!
          eng.play_se("PF_SFX_InstantTransmission", volume: 82, pitch: 105 + idx * 7)
          k.flash_color(255, 212, 110, 210, duration: 0.12)
        end

        # Beat 3: Heroic crimson-gold Eclipse tone -> camera pulls out -> Frame 7 Unbound Stance!
        eng.speedlines!(false)
        eng.set_tone(36, -18, -26, 10, duration: 0.42)
        eng.zoom_map(1.24, duration: 0.52, focus: :kestrel, ease: :out_cubic)
        eng.play_se("PF_SFX_SwordUnsheathe", volume: 96)
        k.set_cell(7)
        eng.spawn_vfx("k2_final_ring", sheet: "pf_vfx_shockwave_ring", tx: kx, ty: ky - 0.15,
                      grid: [4, 2], frames: 0..7, ticks: 2, blend: :add, scale: 0.95, grow: [1.0, 1.65, 0.45])
        eng.shake(power: 5.0, duration: 0.24)
        eng.wait(0.95)

        # Capture the LIVE blazing Unbound Blade live-map frame directly onto the curtain
        # so the retriggered B2W2 VS Cut-In slashes straight across Kestrel's live stance!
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
  end
end
