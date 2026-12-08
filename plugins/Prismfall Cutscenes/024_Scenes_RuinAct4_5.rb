#===============================================================================
# Prismfall Cutscenes - 024 P3 Ruin Route Act IV & Act V Verbatim In-Engine Scenes
#-------------------------------------------------------------------------------
# Pure in-engine tilemap choreography (ZERO .ogv movies, ZERO narration boxes),
# staged directly on each beat's real canon map with verbatim lines from
# story/43_SCRIPT_RUIN_ACT4.md & story/44_SCRIPT_RUIN_ACT5.md:
#   1. :RUIN_CH13_SPLINTER      (Map 743) - 19th Fault Splinter -> Altered Act IV
#   2. :RUIN_CH17_DROP_MASK     (Map 826) - Drowned Aurelia Hard PONR -> Act V Ruin
#   3. :RUIN_CH20_KESTREL_STAND (Map 482) - Eighteen Gates Kestrel Hero Last Stand
#   4. :RUIN_CH21_ZERO_LIGHT    (Map 491) - Temple-Arena 18-Plate Shatter / Mirror Pact
#===============================================================================
module Prismfall
  module AdvancedAnimations
    class << self
      # Helper: hide overlapping static story NPCs during live-map choreography,
      # returning their prior transparency states for clean restoration in ensure.
      def pf_ruin_hide_static_events(pattern)
        saved = []
        return saved unless $game_map && $game_map.events
        $game_map.events.each do |_eid, ev|
          next unless ev.name.to_s =~ pattern
          saved << [ev, ev.transparent]
          ev.transparent = true
        end
        saved
      end

      def pf_ruin_restore_static_events(saved)
        return unless saved
        saved.each { |ev, was| ev.transparent = was rescue nil }
      end

      #-------------------------------------------------------------------------
      # 1. Ch13 Antumbra Fault (Map 743, 76x56) - The 19th Colorless Splinter
      #    Staged at central Fault dais around (38, 28)
      #-------------------------------------------------------------------------
      def play_ruin_ch13_splinter(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        cues = nil; fc = 0; hidden = []
        begin
          eng.transfer_map(743, 38.0, 29.0, hide_player: true)
          hidden = pf_ruin_hide_static_events(/Ruin|Dask/i)
          eng.set_tone(-14, -18, 6, 22, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.35)
          eng.spawn_actor(:pc,   sheet: player_key.to_s, tx: 38.0, ty: 31.0, dir: :up,   is_charset: true)
          eng.spawn_actor(:dask, sheet: "DASK",          tx: 38.0, ty: 27.5, dir: :down, is_charset: true)
          eng.play_bgm("ch13_fault_dread", volume: 82, tag: "ch13_fault_dread")
          eng.wait(0.35)

          eng.actor(:dask).show_emote(:exclaim, duration: 0.55)
          eng.say(:DASK, :shocked, "Wait... I can hear the dead timelines rattling inside your scar! You remember every grave Velmora offered you.", hold: 0.85)

          eng.spawn_vfx(:splinter, sheet: "pf_vfx_ruin_gold_aura", tx: 38.0, ty: 29.2,
                        grid: [4, 2], frames: [0, 1, 2, 3], ticks: [6, 6, 6, 6],
                        loops: :forever, blend: :add, opacity: 210, scale: 1.0, z_layer: :above)
          eng.play_se("Anim/Saint7", volume: 88, pitch: 118)
          eng.flash(color: [220, 210, 255], power: 165, duration: 0.35)
          eng.shake(power: 3, duration: 0.30)
          eng.set_tone(12, -4, -10, 24, duration: 0.65)

          eng.actor(:pc).move_to(38.0, 29.6, duration: 0.55, walk: true, dir: :up)
          eng.wait_for_move(:pc)
          eng.say(:DASK, :neutral, "The nineteenth colorless splinter is inside your coat now.", hold: 0.85)
          eng.say(:DASK, :neutral, "Walk north to Cragholm — smile for every Warden while the floor gives way.", hold: 0.90)

          eng.letterbox(false, duration: 0.40)
          eng.wait(0.35)
        ensure
          pf_ruin_restore_static_events(hidden)
          cues = eng.cues.dup; fc = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end

      #-------------------------------------------------------------------------
      # 2. Ch17 Drowned Aurelia Sun Court (Map 826, 45x50) - Drop the Mask (PONR)
      #    Staged at central Sun Court aisle around (22, 26)
      #-------------------------------------------------------------------------
      def play_ruin_ch17_drop_mask(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        cues = nil; fc = 0; hidden = []
        begin
          eng.transfer_map(826, 22.0, 26.5, hide_player: true)
          hidden = pf_ruin_hide_static_events(/Ruin|Aurelius/i)
          eng.set_tone(-16, -16, -12, 32, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.35)
          eng.spawn_actor(:aurelius, sheet: "AURELIUS",      tx: 22.0, ty: 24.0, dir: :down, is_charset: true)
          eng.spawn_actor(:pc,       sheet: player_key.to_s, tx: 22.0, ty: 27.0, dir: :up,   is_charset: true)
          eng.spawn_actor(:juno,     sheet: "JUNO",          tx: 20.5, ty: 29.0, dir: :up,   is_charset: true)
          eng.spawn_actor(:kestrel,  sheet: "KESTREL",       tx: 23.5, ty: 29.0, dir: :up,   is_charset: true)
          eng.play_bgm("ruin_cosmic_air", volume: 85, tag: "ruin_cosmic_air")
          eng.wait(0.35)

          eng.say(:AURELIUS, :happy, "Ha! All those graves, and you wear your own corpse for a shadow.", hold: 0.85)
          eng.say(:AURELIUS, :smug, "Four kingdoms already burning behind your polite smile!", hold: 0.85)

          eng.actor(:juno).move_to(20.5, 27.5, duration: 0.45, walk: true, dir: :up)
          eng.actor(:kestrel).move_to(23.5, 27.5, duration: 0.45, walk: true, dir: :up)
          eng.wait_for_move(:juno)
          eng.actor(:juno).show_emote(:shock, duration: 0.55)
          eng.say(:JUNO, :crying, "Wait — from the airlock — you leaked BOTH sides' codes?!", hold: 0.85)
          eng.actor(:kestrel).show_emote(:exclaim, duration: 0.55)
          eng.say(:KESTREL, :angry, "Drop the mask right now, or walk back through that door with us!", hold: 0.90)

          # The Hollow Mask shatters: gold-to-ash burst!
          eng.play_se("Anim/Glass", volume: 95, pitch: 95)
          eng.flash(color: [255, 215, 110], power: 200, duration: 0.40)
          eng.shake(power: 5, duration: 0.45)
          eng.set_tone(-24, -24, -14, 58, duration: 0.75)
          eng.spawn_vfx(:mask_shatter, sheet: "pf_vfx_ruin_gold_aura", tx: 22.0, ty: 26.5,
                        grid: [4, 2], frames: [4, 5, 6, 7], ticks: [7, 7, 7, 7],
                        loops: :forever, blend: :add, opacity: 200, scale: 1.0, z_layer: :above)

          eng.actor(:pc).move_to(22.0, 26.0, duration: 0.45, walk: true, dir: :up)
          eng.wait_for_move(:pc)
          eng.say(:AURELIUS, :smug, "Seven Crowns, Zero Light. Elowen's roots are waiting, hollow one.", hold: 0.90)

          eng.letterbox(false, duration: 0.40)
          eng.wait(0.35)
        ensure
          pf_ruin_restore_static_events(hidden)
          cues = eng.cues.dup; fc = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end

      #-------------------------------------------------------------------------
      # 3. Ch20 Crownhaven Eighteen Gates (Map 482, 64x48) - Kestrel Hero Stand
      #    Staged on the open stone courtyard directly south of the main gate
      #-------------------------------------------------------------------------
      def play_ruin_ch20_kestrel_stand(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        cues = nil; fc = 0; hidden = []
        begin
          eng.transfer_map(482, 31.5, 31.5, hide_player: true)
          hidden = pf_ruin_hide_static_events(/Ruin|Kestrel|Dask/i)
          eng.set_tone(-24, -24, -10, 52, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.35)
          eng.spawn_actor(:kestrel, sheet: "KESTREL",       tx: 31.5, ty: 30.2, dir: :down, is_charset: true)
          eng.spawn_actor(:pc,      sheet: player_key.to_s, tx: 31.5, ty: 33.4, dir: :up,   is_charset: true)
          eng.play_bgm("ruin_intro_organ", volume: 86, tag: "ruin_intro_organ")
          eng.wait(0.35)

          high_bond = (Prismfall::Bonds.get(:KESTREL) >= 7 rescue false)
          if high_bond
            eng.say(:KESTREL, :sad, "You pulled me out of the dark in Elowen... and now you're burning the sky.", hold: 0.90)
            eng.say(:KESTREL, :angry, "I can't save you anymore — so I'll be the wall at Crownhaven's gates!", hold: 0.90)
          else
            eng.say(:KESTREL, :angry, "Six crowns broken behind you. You aren't walking past these gates.", hold: 0.90)
          end

          eng.actor(:kestrel).move_to(31.5, 31.2, duration: 0.40, walk: true, dir: :down)
          eng.wait_for_move(:kestrel)
          eng.play_se("Anim/Thunder9", volume: 90, pitch: 105)
          eng.flash(color: [220, 70, 90], power: 180, duration: 0.35)
          eng.shake(power: 4, duration: 0.35)
          eng.actor(:kestrel).show_emote(:double_exclaim, duration: 0.55)
          eng.zoom_map(1.24, duration: 0.65, focus: :kestrel, ease: :in_out)
          eng.wait(0.55)

          eng.zoom_map(1.0, duration: 0.40, ease: :out)
          eng.letterbox(false, duration: 0.40)
          eng.wait(0.35)
        ensure
          pf_ruin_restore_static_events(hidden)
          cues = eng.cues.dup; fc = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end

      #-------------------------------------------------------------------------
      # 4. Ch21 Crownhaven Temple-Arena (Map 491, 25x19) - Zero Light / Throne
      #    Staged squarely on the 18-Plate marble arena ring around (12, 9.5)
      #-------------------------------------------------------------------------
      def play_ruin_ch21_zero_light(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        cues = nil; fc = 0; hidden = []
        begin
          eng.transfer_map(491, 12.0, 9.5, hide_player: true)
          if $game_map && $game_map.events
            $game_map.events.each do |eid, ev|
              next if eid <= 3 # preserve exit warps
              hidden << [ev, ev.transparent]
              ev.transparent = true
            end
          end
          eng.set_tone(-28, -28, -14, 64, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.35)
          eng.spawn_actor(:valen,    sheet: "VALEN",         tx: 10.5, ty: 7.5,  dir: :down, is_charset: true)
          eng.spawn_actor(:aurelius, sheet: "AURELIUS",      tx: 13.5, ty: 7.5,  dir: :down, is_charset: true)
          eng.spawn_actor(:pc,       sheet: player_key.to_s, tx: 12.0, ty: 11.8, dir: :up,   is_charset: true)
          eng.play_bgm("ruin_cosmic_air", volume: 88, tag: "ruin_cosmic_air")
          eng.wait(0.35)

          walk_choice = (Prismfall.state.narrative[:choices][:ruin_walk] rescue :me)
          if walk_choice == :reflection
            eng.say(:AURELIUS, :happy, "Take my hand, hollow sovereign — Velmora wakes beneath unbreakable gold!", hold: 0.90)
            eng.flash(color: [255, 224, 120], power: 215, duration: 0.50)
            eng.set_tone(26, 12, -34, 24, duration: 0.80)
          else
            eng.say(:VALEN, :sad, "Then unmake it... and be the last thing this continent remembers.", hold: 0.90)
            eng.say(:AURELIUS, :angry, "You refuse EVEN ME?! Shatter the eighteen Plates and rule an ash-pit!", hold: 0.90)
            eng.play_se("Anim/Glass", volume: 100, pitch: 82)
            eng.flash(color: [245, 245, 255], power: 235, duration: 0.55)
            eng.shake(power: 6, duration: 0.55)
            eng.set_tone(-48, -48, -48, 120, duration: 0.85)
          end

          eng.wait(0.60)
          eng.letterbox(false, duration: 0.45)
          eng.wait(0.40)
        ensure
          pf_ruin_restore_static_events(hidden)
          cues = eng.cues.dup; fc = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end
    end
  end
end
