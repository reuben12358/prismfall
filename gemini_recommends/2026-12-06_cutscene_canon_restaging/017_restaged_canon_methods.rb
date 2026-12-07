#===============================================================================
# Prismfall Cutscenes — Restaged Canon-Map Scene Methods (C-2 Backlog Proposal)
#-------------------------------------------------------------------------------
# Drop-in replacement methods for plugins/Prismfall Cutscenes/017_AdvancedAnimations.rb
# Restages all 7 stand-in scenes onto their built canon maps:
#   1. :CH8_CALDERA      play_ch8_caldera               [255, 928] -> [255, 244]
#   2. :CH11_RETHINK     play_ch11_kyogre_rethink       [563]      -> [309]
#   3. :CH15_GLASSFALL   pf_play_ch15_glassfall_rethink [295]      -> [391]
#   4. :CH16_WENLOW      play_ch16_wenlow               [104, 544] -> [223, 363]
#   5. :CH17_SUN_COURT   pf_play_ch17_sun_court_breach  [186]      -> [826]
#   6. :CH21_ARCEUS      pf_play_ch21_arceus_rethink    [285]      -> [491]
#   7. :RUIN_AURELIUS_DC play_ruin_aurelius_dc          [186]      -> [491]
#      (+ split wrappers play_ruin_aurelius_arrival / play_ruin_aurelius_challenge)
#
# All coordinates verified walkable against maps_out/Data/Map<ID>.rxdata via
# verify_canon_coords.py. All static NPC hiding uses event names (never fragile
# numeric event IDs). Preserves 100% verbatim dialogue, audio tags, pixel VFX,
# and <= 3 emotes per scene.
#===============================================================================

module Prismfall
  module AdvancedAnimations
    class << self
      #-------------------------------------------------------------------------
      # Helper: hide map events strictly by exact name or prefix (never numeric ID)
      #-------------------------------------------------------------------------
      def hide_map_events_by_name(names, prefixes: [])
        return if !$game_map
        $game_map.events.each_value do |ev|
          if names.include?(ev.name) || prefixes.any? { |pre| ev.name.start_with?(pre) }
            ev.transparent = true
          end
        end
      end

      #=========================================================================
      # 1. :CH8_CALDERA — Ch8: "Five Bells", "Three Doctors" & "Whose Is It"
      # Live Maps: Canon Map 255 (Cindervault Tap Chamber, 27x21)
      #         -> Canon Map 244 (Hearthguild Hall, 21x18; replaces stand-in 928)
      # Canon: story/29_SCRIPT_CH8.md ("Five Bells", "Three Doctors", "Whose Is It")
      # Restraint: <= 3 emotes | 0px static portraits | grounded PC | 0 MS-Paint shapes!
      #=========================================================================
      def play_ch8_caldera(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        begin
          #---------------------------------------------------------------------
          # ACT I (0.0–17.5s) — "FIVE BELLS" & TAP SEVEN CRISIS (Canon Map 255!)
          #---------------------------------------------------------------------
          eng.transfer_map(255, 13.0, 12.2, hide_player: true)
          # Hide static NPC events by name; KEEP "Gauge ring" & "Emergency lever"!
          hide_map_events_by_name([
            "Quent", "Wick", "Larch", "Directorate soldier",
            "Directorate soldier b", "Hammer Bomber", "Brann",
            "Hammer a", "Hammer b"
          ])

          eng.set_tone(-14, -30, -44, 14, duration: 0.0)
          eng.set_emergency_vignette([218, 62, 22], max_alpha: 46, pulse_hz: 0.85)
          eng.letterbox(true, height: 32, duration: 0.0)

          # Three Doctors + Hammer Bomber + Litwick cleanly staged on Map 255 walkable steel catwalks!
          eng.spawn_actor(:wick,    sheet: "WICK",    tx: 8.0,  ty: 13.0, dir: :right, is_charset: true)
          eng.spawn_actor(:quent,   sheet: "QUENT",   tx: 18.0, ty: 13.0, dir: :left,  is_charset: true)
          eng.spawn_actor(:dir1,    sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 18.0, ty: 10.0, dir: :down, is_charset: true)
          eng.spawn_actor(:dir2,    sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 19.2, ty: 10.0, dir: :down, is_charset: true)
          eng.spawn_actor(:bomber,  sheet: "trainer_HOLLOW_ADMIN",         tx: 13.0, ty: 8.0,  dir: :down, is_charset: true)
          eng.spawn_actor(:litwick, sheet: "Followers/LITWICK",            tx: 9.5,  ty: 16.0, dir: :up,   is_charset: true)

          # Blinking brass Splitter strapped to Tap Seven collar + rising volcanic embers & steam!
          eng.spawn_vfx(:tap_splitter, sheet: "pf_vfx_splitter_beacon", tx: 13.0, ty: 8.9,
                        grid: [4, 1], frames: [0, 1, 2, 1], ticks: [6, 6, 6, 6], loops: :forever,
                        blend: :add, opacity: 220, scale: 0.78, z_layer: :above)
          [[11.4, 10.6, 0], [14.6, 10.6, 2], [13.0, 9.8, 1]].each_with_index do |(ex, ey, ph), ei|
            eng.spawn_vfx(:"caldera_ember_#{ei}", sheet: "pf_vfx_ch8_caldera_fx", tx: ex, ty: ey,
                          grid: [4, 2], frames: [ph % 4, (ph + 1) % 4, (ph + 2) % 4, (ph + 3) % 4],
                          ticks: [8, 8, 8, 8], loops: :forever,
                          blend: :add, opacity: 155, scale: 1.05, z_layer: :above)
          end

          # Brann, Sigrun, grounded PC, and Larch hurry up from the south service stair!
          eng.spawn_actor(:brann,  sheet: "BRANN",    tx: 11.0, ty: 16.0, dir: :up, is_charset: true)
          eng.spawn_actor(:sigrun, sheet: "SIGRUN",   tx: 12.2, ty: 16.4, dir: :up, is_charset: true)
          eng.spawn_actor(:pc,     sheet: "PLAYER_A", tx: 13.5, ty: 16.8, dir: :up, is_charset: true)
          eng.spawn_actor(:larch,  sheet: "LARCH",    tx: 15.0, ty: 16.0, dir: :up, is_charset: true)

          # THE FIVE BELLS: 1... 2... 3... 4... [0.90s dread pause] ...5!
          4.times do |_bi|
            eng.play_se("ch8_foundry_bell", volume: 86, pitch: 100)
            eng.shake(power: 2, duration: 0.16)
            eng.wait(0.42)
          end
          eng.wait(0.68)
          eng.play_se("ch8_foundry_bell", volume: 100, pitch: 90)
          eng.shake(power: 5, duration: 0.36)
          eng.flash(color: [255, 168, 88], power: 110, duration: 0.24)

          eng.play_bgm("ch8_caldera_crisis", volume: 82, tag: "ch8_caldera_crisis")
          eng.actor(:brann).move_to(11.0, 14.0,  duration: 0.90, walk: true, dir: :up)
          eng.actor(:sigrun).move_to(12.2, 14.0, duration: 0.95, walk: true, dir: :up)
          eng.actor(:pc).move_to(13.5, 14.5,     duration: 1.00, walk: true, dir: :up)
          eng.actor(:larch).move_to(15.0, 14.0,  duration: 0.95, walk: true, dir: :up)
          eng.wait(0.45)

          eng.say(nil, :neutral, "FIVE! Off the mountain! FIVE!", hold: 0.65, name: "Bell-Ringer")

          # Emote #1 of 3: Larch alarmed checking the pressure gauge ring!
          eng.actor(:larch).show_emote(:exclaim, duration: 0.55)
          eng.play_se("Exclaim", volume: 78)
          eng.say(:BRANN, :angry, "That's the tap! Imelda, the gauge—what's it say?", hold: 0.72)
          eng.say(:LARCH, :shocked, "It's in the red and still climbing. Under an hour.", hold: 0.75)
          eng.say(:BRANN, :sad, "To the mountain doing what mountains do.", hold: 0.75)

          # Zoom up toward the steaming magma core & Hammer Bomber strapping the Splitter to Tap Seven!
          eng.zoom_map(1.26, duration: 0.85, focus: [13.0, 10.6], ease: :in_out)
          eng.wait(0.40)
          eng.say(nil, :neutral, "They'll cover up a fever. They can't cover up a mountain! There were families in the Lowlight!", hold: 0.95, name: "Hammer Bomber")

          eng.zoom_map(1.0, duration: 0.45, ease: :out)
          eng.say(:BRANN, :angry, "TAP SEVEN. DESTINATION: RIMEHOLT. Our fire, piped over the mountains—and none of us was asked!", hold: 0.95)

          # Grounded PC takes ONE calm half-step to the rail; magma pressure surges -> ALL-CLEAR SINGLE BELL!
          eng.actor(:pc).move_to(13.5, 14.0, duration: 0.45, walk: true, dir: :up)
          eng.wait(0.50)
          eng.bgm_cut
          eng.play_se("ch8_foundry_bell", volume: 92, pitch: 112)
          eng.flash(color: [16, 14, 18], power: 240, duration: 0.55)
          eng.wait(0.45)

          #---------------------------------------------------------------------
          # ACT II–III (17.5–34.8s) — MIDNIGHT HEARTHGUILD HALL: "WHOSE IS IT"
          #   Canon Map 244 (21x18 Hearthguild Hall — central Basalt Council Table
          #   at (10,10), Light Stone Grille at (10,4), crimson runner y=8..16!)
          #---------------------------------------------------------------------
          eng.clear_vignette
          eng.transfer_map(244, 10.0, 10.5, hide_player: true)
          hide_map_events_by_name([
            "Hearthguild Apprentice", "Elder Smith", "Envoy Haskar",
            "Oath-guard 1", "Oath-guard 2", "Brann", "Larch", "Sigrun",
            "Salamence", "Haskar (night)", "Oath-guard (night) 1",
            "Oath-guard (night) 2", "Brann (chestnuts)", "Larch (chestnuts)",
            "Brann (Hearthguild)"
          ])
          # Legible dark-stone midnight tone (keeps crimson banners, lanterns, floor masonry & dark basalt table crisp!)
          eng.set_tone(-10, -14, -12, 16, duration: 0.0)

          # Envoy Haskar & 2 Ashkaar oath-guards caught north of the Basalt Council Table lifting the Light Stone!
          eng.spawn_actor(:haskar, sheet: "NPC 05",              tx: 10.0, ty: 9.0, dir: :down, is_charset: true)
          eng.spawn_actor(:guard1, sheet: "pfw_soldier_ashkaar", tx: 9.0,  ty: 8.0, dir: :down, is_charset: true)
          eng.spawn_actor(:guard2, sheet: "pfw_soldier_ashkaar", tx: 11.0, ty: 8.0, dir: :down, is_charset: true)

          # Pure-pixel faceted cold-white Light Stone glowing upward from the Basalt Council Table at (10, 10)!
          eng.spawn_vfx(:light_stone, sheet: "pf_vfx_ch8_caldera_fx", tx: 10.0, ty: 10.4,
                        grid: [4, 2], frames: [4, 5, 6, 7], ticks: [9, 9, 9, 9], loops: :forever,
                        blend: :add, opacity: 225, scale: 0.95, z_layer: :above)

          eng.flash(color: [0, 0, 0], power: 220, duration: 0.50)
          eng.wait(0.55)
          eng.say(nil, :neutral, "The Warden was occupied. The city was in danger. The Stone was safest with—", hold: 0.72, name: "Envoy Haskar")

          # Guttural Salamence growl from the dark yard door! Sigrun steps in backlit by caldera embers!
          eng.play_cry(:SALAMENCE, volume: 96)
          eng.shake(power: 4, duration: 0.30)
          eng.spawn_vfx(:door_embers, sheet: "pf_vfx_ch8_caldera_fx", tx: 10.0, ty: 15.2,
                        grid: [4, 2], frames: [0, 1, 2, 3], ticks: [9, 9, 9, 9], loops: :forever,
                        blend: :add, opacity: 145, scale: 1.0, z_layer: :above)
          eng.spawn_actor(:sigrun,    sheet: "SIGRUN",              tx: 10.0, ty: 15.5, dir: :up, is_charset: true)
          eng.spawn_actor(:salamence, sheet: "Followers/SALAMENCE", tx: 11.0, ty: 15.5, dir: :up, is_charset: true)
          eng.spawn_actor(:pc,        sheet: "PLAYER_A",            tx: 9.0,  ty: 15.5, dir: :up, is_charset: true)

          eng.actor(:sigrun).move_to(10.0, 13.0,    duration: 0.75, walk: true, dir: :up)
          eng.actor(:salamence).move_to(11.0, 13.6, duration: 0.85, walk: true, dir: :up)
          eng.actor(:pc).move_to(9.0, 13.6,         duration: 0.85, walk: true, dir: :up)
          eng.wait(0.85)
          eng.actor(:sigrun).set_pose("act_ch8_sigrun_brann", 0) # Commanding doorway stance!

          # Emote #2 of 3: Envoy Haskar jolts caught red-handed!
          eng.actor(:haskar).show_emote(:exclaim, duration: 0.55)
          eng.play_se("Exclaim", volume: 82)
          eng.wait(0.30)

          eng.say(:SIGRUN, :angry, "Say true, Haskar.", hold: 0.75)
          eng.say(nil, :neutral, "...The Dominar told me to take it while everyone was looking at the mountain.", hold: 0.90, name: "Envoy Haskar")
          eng.say(:SIGRUN, :neutral, "Thank you. Put it down.", hold: 0.72)

          # Light Stone settles cleanly on the basalt table; exhausted Brann enters under solitary burden theme!
          eng.play_se("Anim/HealBell", volume: 78, pitch: 128)
          eng.flash(color: [220, 240, 255], power: 115, duration: 0.35)
          eng.play_bgm("ch8_lightstone_burden", volume: 80, tag: "ch8_lightstone_burden")

          eng.spawn_actor(:brann, sheet: "BRANN", tx: 5.0, ty: 12.0, dir: :right, is_charset: true)
          eng.actor(:brann).move_to(7.0, 12.0, duration: 0.85, walk: true, dir: :right)
          eng.wait_for_move(:brann)
          eng.actor(:brann).play_clip(
            sheet: "act_ch8_sigrun_brann", grid: [4, 1], frames: [2, 3],
            ticks: [16, 40], loops: 1, stay: true
          )
          # Emote #3 of 3: Brann's quiet exhausted grief beside the glowing stone
          eng.actor(:brann).show_emote(:dots, duration: 0.85)
          eng.zoom_map(1.26, duration: 1.00, focus: [10.0, 11.2], ease: :in_out)
          eng.wait(0.95)

          eng.say(:BRANN, :sad, "Thirty years it's been on that wall. I was carrying a woman's grandmother up four hundred steps.", hold: 1.00)

          eng.actor(:sigrun).set_pose("act_ch8_sigrun_brann", 1) # Turns calmly toward grounded PC!
          eng.say(:SIGRUN, :neutral, "My father will send another envoy, and one day a legion. Say it. Who should keep it?", hold: 1.15)

          eng.wait(0.65)
          eng.zoom_map(1.0, duration: 0.45, ease: :out)
          eng.letterbox(false, duration: 0.45)
          eng.wait(0.45)
        ensure
          cues = eng.cues.dup
          fc   = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end

      #=========================================================================
      # 2. :CH11_RETHINK — Ch11: "The Lake Breathes" (Kyogre Awakens)
      # Target Duration: ~36.0s (~1,080 frames @ 30fps)
      # Live Map: Canon Map 309 (Rimeholt Sinking Quarter, 40x32; replaces 563)
      # ZERO MS-Paint geometry | <= 3 restrained emotes | 90° Pier Apex Plate!
      #=========================================================================
      def play_ch11_kyogre_rethink(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        begin
          #---------------------------------------------------------------------
          # ACT I (0.0–5.5s) — Wet Midnight Ice, Emerald Aurora & Rising Gale
          #---------------------------------------------------------------------
          eng.transfer_map(309, 20.0, 21.5, hide_player: true)
          hide_map_events_by_name(
            [
              "Alexandra", "Lower-Shelf Fisher", "Harbour Bell-Ringer",
              "Meridian Line-Tech", "Quarter Sounder", "Item (Net Ball)",
              "Item (Hyper Potion)", "Post-Thaw Rescue Boatman W",
              "Post-Thaw Rescue Boatman E", "Fixed fisher 1",
              "Fixed fisher 2", "Fixed fisher 3", "The eye"
            ],
            prefixes: ["Rescue Skiff", "Thaw Flood Water", "Sunken Roof Wreck"]
          )

          eng.set_tone(-56, -46, -14, 32, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.0)
          eng.play_bgm("ch11_ominous", volume: 80, tag: "ch11_ominous")
          eng.play_se("Anim/Whirlwind", volume: 58, pitch: 82)

          # NEW pure pixel-art emerald aurora ribbons (staged pf_vfx_deluge_rain Row 1)
          [[16.0, 17.6, 0], [20.0, 17.3, 1], [24.0, 17.6, 2]].each_with_index do |(ax, ay, ph), ai|
            eng.spawn_vfx(:"aurora_#{ai}", sheet: "pf_vfx_deluge_rain", tx: ax, ty: ay,
                          grid: [4, 2], frames: [4 + (ph % 4), 4 + ((ph + 1) % 4), 4 + ((ph + 2) % 4), 4 + ((ph + 3) % 4)],
                          ticks: [8, 8, 8, 8], loops: :forever,
                          blend: :add, opacity: 185, scale: 1.15, z_layer: :above)
          end

          # Cast walking onto the open south snow spit looking north across Rimeholt Harbour Basin!
          eng.spawn_actor(:anja, sheet: "ANJA",     tx: 16.0, ty: 26.0, dir: :up, is_charset: true)
          eng.spawn_actor(:pc,   sheet: "PLAYER_A", tx: 18.0, ty: 26.0, dir: :up, is_charset: true)
          eng.spawn_actor(:juno, sheet: "JUNO",     tx: 20.2, ty: 26.0, dir: :up, is_charset: true)

          eng.actor(:anja).move_to(16.0, 24.4, duration: 1.45, walk: true, dir: :up)
          eng.actor(:pc).move_to(18.0, 24.8,   duration: 1.55, walk: true, dir: :up)
          eng.actor(:juno).move_to(20.2, 24.4, duration: 1.50, walk: true, dir: :up)
          eng.pan_camera_to(20.0, 21.8, duration: 1.65, ease: :in_out)
          eng.wait(1.65)

          # Gale wind strikes! Anja leans in (scarf whipping), Juno grips blossom wreath!
          eng.actor(:anja).play_clip(
            sheet: "act_ch11_anja_brace", grid: [4, 4], frames: [0, 1, 2, 3],
            ticks: [8, 8, 8, 12], loops: 1, stay: true
          )
          eng.actor(:juno).play_clip(
            sheet: "act_ch11_juno_pier", grid: [4, 4], frames: [0, 1, 2, 3],
            ticks: [8, 8, 8, 12], loops: 1, stay: true
          )
          eng.wait(1.10)

          # Box 1 — Canon alarm beat (story/30_SCRIPT_CH11.md line 231)
          eng.say(:JUNO, :panic, "The lamps on the towers— they've gone from red to white!", hold: 1.25)
          eng.wait(0.35)

          #---------------------------------------------------------------------
          # ACT II (5.5–12.0s) — The Ice Tears Like a Page & Juno Stumbles!
          #---------------------------------------------------------------------
          eng.pan_camera_to(20.0, 20.6, duration: 0.70, ease: :in_out)
          eng.play_se("Anim/Earth3", volume: 86, pitch: 88)
          eng.shake(power: 3, duration: 1.10, decay: false)

          # Staggered NEW organic black-blue sea-ice fissures across Rimeholt Harbour Basin (ZERO zigzags!)
          [[16.8, 20.4], [20.5, 20.0], [24.2, 20.4]].each_with_index do |(fx, fy), fi|
            eng.spawn_vfx(:"fissure_#{fi}", sheet: "pf_vfx_ice_fissure", tx: fx, ty: fy,
                          grid: [4, 2], frames: 0..3, ticks: [5, 5, 6, 10],
                          stay: :forever, blend: :normal, untoned: false,
                          scale: 1.18, z_layer: :floor)
            eng.play_se(fi == 1 ? "Anim/Ice5" : "Anim/Ice2", volume: 84, pitch: 90 + fi * 8)
            eng.wait(0.34)
          end

          # Emote #1 of 3 (restrained!): Juno jolts as tidal spray hits shore & stumbles back!
          eng.pan_camera_to(20.0, 22.2, duration: 0.55, ease: :out)
          eng.actor(:juno).show_emote(:exclaim, duration: 0.65)
          eng.play_se("Exclaim", volume: 84)
          eng.play_se("Anim/Water2", volume: 78, pitch: 108)
          eng.actor(:juno).play_clip(
            sheet: "act_ch11_juno_pier", grid: [4, 4], frames: [4, 5, 6, 7],
            ticks: [6, 7, 8, 14], stay: true
          )
          eng.actor(:juno).move_to(20.6, 25.0, duration: 0.52, walk: false, arc_h: 8.0, ease: :out)
          # Grounded, natural Protagonist reaction: turns calmly to check on Juno, then back north
          eng.wait(0.24)
          eng.actor(:pc).set_dir(:right)
          eng.wait(0.70)
          eng.actor(:pc).set_dir(:up)

          # Multi-box canon reaction with breathing pause!
          eng.say(:JUNO, :shocked, "The ice isn't cracking— it's tearing like a page!", hold: 1.10)
          eng.wait(0.45)
          eng.say(:JUNO, :panic, "The lanterns on Net Row are sliding into black water!", hold: 1.15)
          eng.wait(0.35)

          #---------------------------------------------------------------------
          # ACT IIIA (12.0–20.5s) — "The Lake Breathes" & Anja's Evacuation Order
          #---------------------------------------------------------------------
          # Dead stillness: BGM drops to eerie sub-bass water sigh as the whole harbour inhales!
          eng.bgm_fade(0.45)
          eng.pan_camera_to(20.0, 20.2, duration: 0.75, ease: :in_out)
          eng.set_tone(-84, -74, -26, 54, duration: 1.15)
          eng.play_se("Anim/Water2", volume: 82, pitch: 66)

          # Slow chest-filling inhale zoom (1.0 -> 1.36 -> 1.24 exhale sway!)
          eng.zoom_map(1.36, duration: 1.45, focus: [20.5, 20.5], ease: :in_out)
          # Submerged Leviathan beneath drifting ice floes (staged pf_vfx_ice_fissure Row 1: frames 4->5->6, ZERO oval eye!)
          eng.spawn_vfx(:submerged_abyss, sheet: "pf_vfx_ice_fissure", tx: 20.5, ty: 20.5,
                        grid: [4, 2], frames: [4, 5, 6], ticks: [14, 16, 40],
                        stay: :forever, blend: :normal, untoned: false,
                        scale: 1.45, z_layer: :floor)
          eng.wait(1.50)
          eng.zoom_map(1.24, duration: 0.90, focus: [20.5, 20.8], ease: :in_out)
          eng.play_se("Anim/Earth4", volume: 72, pitch: 72)

          # Grounded Protagonist takes one measured half-step north; colorless scar hums -> Emote #2 of 3!
          eng.actor(:pc).move_to(18.0, 24.2, duration: 0.75, walk: true, dir: :up)
          eng.wait(0.55)
          eng.actor(:pc).show_emote(:double_exclaim, duration: 0.70)
          eng.play_se("Anim/HealBell", volume: 64, pitch: 136)
          eng.flash(color: [240, 248, 255], power: 92, duration: 0.16)
          eng.wait(0.75)

          # Anja recoils, pivots right pointing urgently toward Tower 4, shouting!
          eng.zoom_map(1.0, duration: 0.50, ease: :out)
          eng.pan_camera_to(20.0, 22.4, duration: 0.50, ease: :out)
          eng.actor(:anja).play_clip(
            sheet: "act_ch11_anja_brace", grid: [4, 4], frames: [4, 5, 6, 7],
            ticks: [6, 6, 10, 14], stay: true
          )
          eng.actor(:pc).set_dir(:left)
          eng.wait(0.55)

          eng.say(:ANJA, :panic, "That's not a Pokémon— that's WEATHER!", hold: 1.00)
          eng.wait(0.35)
          eng.say(:ANJA, :angry, "TOWERS! EVERYBODY TO THE TOWERS!", hold: 1.05)

          # Physical Rescue Acting: Anja & Juno brace firmly on snow shore (railing-free rows 0-1!); PC faces lake!
          eng.actor(:anja).move_to(16.4, 24.2, duration: 0.45, walk: false)
          eng.actor(:anja).play_clip(
            sheet: "act_ch11_anja_brace", grid: [4, 4], frames: [0, 1, 2, 3],
            ticks: [7, 7, 8, 16], stay: true
          )
          eng.actor(:juno).move_to(19.8, 24.4, duration: 0.52, walk: false, arc_h: 8.0)
          eng.actor(:juno).play_clip(
            sheet: "act_ch11_juno_pier", grid: [4, 4], frames: [0, 1, 2, 3],
            ticks: [7, 7, 8, 16], stay: true
          )
          eng.actor(:pc).set_dir(:up)
          eng.wait(0.55)

          # Crater flares blinding cyan-white (frame 7) + LAW 2 0.42s DEAD-SILENCE VACUUM!
          eng.stop_vfx(:submerged_abyss)
          eng.spawn_vfx(:crater_burst, sheet: "pf_vfx_ice_fissure", tx: 20.5, ty: 20.5,
                        grid: [4, 2], frames: [7], hold: 0.55, stay: :forever,
                        blend: :add, opacity: 235, scale: 1.52, z_layer: :above)
          eng.bgm_cut
          eng.play_se("Anim/Ice8", volume: 100, pitch: 86)
          eng.wait(0.42)

          #---------------------------------------------------------------------
          # ACT IIIB (20.5–28.5s) — 90° BANQUET-STYLE APEX CUT: cut_ch11_kyogre_90deg!
          #   Crisp 512x384 exact2x=True pier illustration + live @vfx_vp diagonal
          #   rain + Primal Kyogre cry + Kevin Penkin orchestral swell!
          #---------------------------------------------------------------------
          eng.stop_vfx(:crater_burst)
          3.times { |ai| eng.stop_vfx(:"aurora_#{ai}") }
          eng.play_cry(:KYOGRE_1, volume: 100)
          eng.play_se("Anim/Water5", volume: 96)
          eng.play_bgm("ch11_kyogre_thaw", volume: 92, tag: "ch11_kyogre_thaw")
          eng.flash(color: [198, 242, 255], power: 220, duration: 0.28)

          # Spawn crisp live diagonal pixel rain across full 512x384 @vfx_vp (balanced opacity 72 over plate!)
          [14.0, 18.0, 22.0, 26.0].each_with_index do |rx, xi|
            [17.5, 21.5, 25.5].each_with_index do |ry, yi|
              ph = (xi + yi) % 4
              eng.spawn_vfx(:"plate_rain_#{xi}_#{yi}", sheet: "pf_vfx_deluge_rain", tx: rx, ty: ry,
                            grid: [4, 2], frames: [ph, (ph + 1) % 4, (ph + 2) % 4, (ph + 3) % 4],
                            ticks: [2, 2, 2, 2], loops: :forever,
                            blend: :add, opacity: 72, scale: 1.05, z_layer: :above)
            end
          end

          eng.show_cut_plate(
            "Graphics/Pictures/cut_ch11_kyogre_90deg",
            fade_in: 0.18, hold: 7.4, fade_out: 0.30,
            pan: { [4, 0] => [-12, -4] }, zoom: [1.0, 1.07], shake: 2
          ) do |e|
            # Hold 3.1s completely text-free so the colossal tidal wall & Kyogre register!
            e.wait(3.10)
            e.say(:JUNO, :shocked, "It's bigger than the harbour...", hold: 1.05)
            e.wait(0.45)
            e.say(:JUNO, :panic, "...the whole sea stood up!", hold: 1.15)
            e.wait(0.65)
          end

          #---------------------------------------------------------------------
          # ACT IV (28.5–36.0s) — Return to Deluge Lake Rime: Primal Breach & Warm Rain!
          #---------------------------------------------------------------------
          eng.flash_ramp(color: [190, 242, 255], steps: [48, 132, 220, 255],
                         step_dur: 0.025, hold_dur: 0.08, fade_dur: 0.36)
          eng.set_tone(-44, -22, 18, 20, duration: 0.0)
          eng.pan_camera_to(20.0, 21.0, duration: 0.0)
          eng.play_se("Anim/Explosion7", volume: 92)
          eng.play_se("Anim/Water3", volume: 96)
          eng.impact_beat(hitstop_sec: 0.14)
          eng.shake(power: 6, duration: 0.55, decay: true)

          # Metal-Slug-tier curling sea-foam ocean geysers flanking Primal Kyogre (staged pf_vfx_origin_pulse Row 1!)
          [[17.2, 20.8, 1.15], [20.5, 21.0, 1.32], [23.8, 20.8, 1.15]].each do |gx, gy, gsc|
            eng.spawn_vfx(nil, sheet: "pf_vfx_origin_pulse", tx: gx, ty: gy,
                          grid: [4, 2], frames: 4..7, ticks: [4, 4, 5, 6],
                          blend: :add, scale: gsc, z_layer: :above, origin: :foot)
          end

          # Primal Kyogre breaches vertically out of Rimeholt Harbour Basin water (intentional water spawn)!
          eng.spawn_actor(:kyogre, sheet: "act_war1_primal_kyogre", tx: 20.5, ty: 21.2,
                          grid: [4, 2], is_charset: false, z_bias: 20)
          eng.actor(:kyogre).play_clip(
            sheet: "act_war1_primal_kyogre", grid: [4, 2], frames: [0, 1, 2, 3, 4, 5, 3],
            ticks: [5, 5, 6, 10, 6, 8, 28], loops: 1, stay: true
          )
          eng.wait(0.25)

          # Swirling anime-pixel Origin Pulse plasma orbs framing Kyogre cleanly (staged pf_vfx_origin_pulse Row 0!)
          [[17.2, 18.4], [23.8, 18.4], [20.5, 17.4]].each_with_index do |(ox, oy), oi|
            eng.spawn_vfx(nil, sheet: "pf_vfx_origin_pulse", tx: ox, ty: oy,
                          grid: [4, 2], frames: 0..3, ticks: [4, 4, 4, 5],
                          blend: :add, scale: 0.92, z_layer: :above)
            eng.wait(0.10) if oi < 2
          end

          # Anja & Juno brace against shockwave on open snow shore (railing-free rows 0-1!) into warm midnight rain!
          eng.actor(:anja).play_clip(
            sheet: "act_ch11_anja_brace", grid: [4, 4], frames: [4, 5, 3, 2, 1, 0],
            ticks: [7, 8, 10, 12, 14, 30], stay: true
          )
          eng.actor(:juno).play_clip(
            sheet: "act_ch11_juno_pier", grid: [4, 4], frames: [4, 5, 2, 1, 0],
            ticks: [7, 8, 12, 14, 30], stay: true
          )
          eng.actor(:pc).set_dir(:up)
          eng.wait(1.35)

          # Emote #3 of 3 (restrained!): quiet (...) on Anja feeling warm tropical rain on frozen sea!
          eng.play_se("Anim/Water1", volume: 78)
          eng.actor(:anja).show_emote(:dots, duration: 0.90)
          eng.wait(0.65)

          eng.say(:ANJA, :shocked, "Warm rain... at midnight on a frozen sea.", hold: 1.25)
          eng.wait(0.55)
          eng.say(:ANJA, :neutral, "Hold the platform— the Deep is awake!", hold: 1.35)

          # Long quiet aftermath hold under pouring warm rain before boss battle handoff
          eng.wait(1.30)
          eng.letterbox(false, duration: 0.45)
          eng.wait(0.45)
        ensure
          cues = eng.cues.dup
          fc   = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end

      #=========================================================================
      # 3. :CH15_GLASSFALL — Ch15 Cathedral Echo CE-1 (~36s)
      # Live Map: Canon Map 391 (Gravenmoor Gym Living Nave, 29x25; replaces 295)
      #   Staged strictly on the solid, chasm-free Upper Sanctuary Chancel
      #   (x=10..19, y=6..10) directly before the High Altar at (14,5)!
      # Emote Count: STRICTLY 2 (:exclaim Young Voss, :ellipsis present-day Kestrel)
      # Pure-Pixel VFX: pf_vfx_w3_glass_curtain, pf_vfx_w3_prism_light.
      # Acting Sheet:   act_ch15_glassfall_brace (JUNO.png anchored).
      # 90° Apex Plate: cut_ch15_glassfall_90deg.png (3.8s silent text-free hold!).
      #=========================================================================
      def pf_play_ch15_glassfall_rethink(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        begin
          #---------------------------------------------------------------------
          # ACT I — Present-Day Hollow Cathedral Framing (~0.0s .. 6.8s)
          #---------------------------------------------------------------------
          eng.transfer_map(391, 14.0, 8.8, hide_player: true)
          hide_map_events_by_name([
            "Kestrel at Altar Step (K6)", "Choir Loft Ines Echo (GO_ECHO)",
            "Ysolde (nave)", "Morwen (echo)", "Nave Sexton (Reset/Hint)",
            "Trainer(2)", "Nave Bell 1 (to Dead Nave)",
            "Nave Bell 2 (to Dead Nave)", "Nave Bell 3 (to Dead Nave)",
            "Pew1L", "Pew1R", "Pew2L", "Pew2R", "Pew3L", "Pew3R"
          ])

          eng.set_tone(-46, -42, -18, 38, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.0)
          eng.play_bgm("ch15_ominous", volume: 80, tag: "ch15_ominous")

          # Present-day party standing calmly and naturally on the Upper Chancel (ZERO chasm/pew clip!)
          eng.spawn_actor(:kestrel, sheet: "KESTREL",                  tx: 14.0, ty: 7.0,  dir: :down, is_charset: true)
          eng.spawn_actor(:ysolde,  sheet: "YSOLDE",                   tx: 12.0, ty: 9.4,  dir: :up,   is_charset: true)
          eng.spawn_actor(:juno,    sheet: "act_ch15_glassfall_brace", tx: 16.0, ty: 9.4,  grid: [4, 4], is_charset: false)
          eng.spawn_actor(:pc,      sheet: "PLAYER_A",                 tx: 14.0, ty: 10.2, dir: :up,   is_charset: true)
          eng.actor(:juno).set_cell(15)

          eng.wait(1.05)
          eng.play_se("Anim/HealBell", volume: 90, pitch: 112)
          eng.play_se("Anim/Saint7", volume: 84)
          eng.flash(color: [228, 244, 255], power: 175, duration: 0.25)
          eng.shake(power: 3, duration: 0.30)
          eng.spawn_vfx(nil, sheet: "pf_vfx_w3_prism_light", tx: 14.0, ty: 7.0,
                        grid: [4, 2], frames: [4, 5, 4, 5], ticks: [4, 4, 4, 4],
                        blend: :add, scale: 0.95, z_layer: :above)
          eng.wait(0.85)

          eng.say(:KESTREL, :angry, "Ten years, Ysolde. 'When he's ready.'", hold: 0.95)
          eng.wait(0.28)
          eng.say(:KESTREL, :angry, "I'm ready. Watch what really happened.", hold: 1.15)
          eng.wait(0.35)

          #---------------------------------------------------------------------
          # ACT II — AF 290 HISTORICAL VISION (STRICTLY ZERO PROTAGONIST!!)
          # (~6.8s .. 21.0s)
          #---------------------------------------------------------------------
          eng.flash_ramp(color: [255, 240, 206], steps: [44, 128, 214, 255],
                         step_dur: 0.03, hold_dur: 0.12, fade_dur: 0.40)
          eng.wait(0.45)
          eng.clear_actors
          eng.clear_vfxs
          # Iconic warm AF 290 sepia memory tone
          eng.set_tone(28, 12, -26, 95, duration: 0.0)

          # Historical AF 290 Sanctuary Cast — ZERO PLAYER_A ANYWHERE IN THIS VISION!
          eng.spawn_actor(:valen,   sheet: "VALEN",                    tx: 14.0, ty: 6.2, dir: :down,  is_charset: true)
          eng.spawn_actor(:ines,    sheet: "trainer_LADY",             tx: 12.8, ty: 7.0, dir: :down,  is_charset: true)
          eng.spawn_actor(:ch1,     sheet: "trainer_LASS",             tx: 11.5, ty: 7.0, dir: :down,  is_charset: true)
          eng.spawn_actor(:ch2,     sheet: "NPC 04",                   tx: 15.2, ty: 7.0, dir: :down,  is_charset: true)
          eng.spawn_actor(:ch3,     sheet: "NPC 11",                   tx: 16.5, ty: 7.0, dir: :down,  is_charset: true)
          eng.spawn_actor(:voss,    sheet: "VOSS",                     tx: 18.0, ty: 7.0, dir: :left,  is_charset: true)
          eng.spawn_actor(:obs,     sheet: "trainer_SCIENTIST",        tx: 19.0, ty: 7.4, dir: :left,  is_charset: true)
          eng.spawn_actor(:child,   sheet: "NPC 02",                   tx: 14.0, ty: 9.6, dir: :up,    is_charset: true)
          eng.spawn_actor(:morwen,  sheet: "MORWEN",                   tx: 11.0, ty: 9.8, dir: :right, is_charset: true)
          # Archivist Witness bracing across the chancel using our bespoke 4x4 brace sheet!
          eng.spawn_actor(:witness, sheet: "act_ch15_glassfall_brace", tx: 17.2, ty: 9.6, grid: [4, 4], is_charset: false)
          eng.actor(:witness).set_cell(0)

          # Soft luminous memory motes drifting slowly through the AF 290 nave
          [[11.0, 8.2], [14.0, 8.4], [17.0, 8.2]].each_with_index do |(mx, my), mi|
            eng.spawn_vfx(:"mote_#{mi}", sheet: "pf_vfx_w3_prism_light", tx: mx, ty: my,
                          grid: [4, 2], frames: [4, 5], ticks: [10, 10], loops: :forever,
                          blend: :add, opacity: 125, scale: 0.72, z_layer: :above)
          end

          eng.zoom_map(1.22, duration: 1.35, focus: [16.6, 7.4], ease: :in_out)
          eng.wait(1.55)
          eng.say(:VOSS, :neutral, "The Choir's note is climbing.", hold: 0.90, name: "Young Voss")
          eng.wait(0.28)
          eng.say(:VOSS, :neutral, "Hold the Crown steady— eighteen Plates, one reading.", hold: 1.15, name: "Young Voss")

          # Pressure drops -> witness's veil lifts -> sky cracks cleanly overhead!
          eng.zoom_map(1.26, duration: 0.90, focus: [14.0, 8.2], ease: :in_out)
          eng.actor(:witness).play_clip(
            sheet: "act_ch15_glassfall_brace", grid: [4, 4],
            frames: [1, 2, 3], ticks: [7, 8, 8], stay: true
          )
          # EMOTE #1 (Earned!): Young Voss snaps up as the harmonic overloads!
          eng.actor(:voss).show_emote(:exclaim, duration: 0.65)
          eng.play_se("Anim/Saint7", volume: 88, pitch: 118)
          eng.play_se("Anim/Ice5", volume: 84)
          eng.spawn_vfx(:fracture_hi, sheet: "pf_vfx_w3_glass_curtain", tx: 14.0, ty: 5.8,
                        grid: [4, 2], frames: [4, 5, 6], ticks: [4, 4, 8], stay: 0.65,
                        blend: :add, opacity: 195, scale: 0.85, z_layer: :above)
          eng.wait(1.05)

          # LAW 2: 0.40s DIGITAL-ZERO DEAD-SILENCE VACUUM + CRACKING BELL!
          eng.bgm_cut
          eng.play_se("Anim/HealBell", volume: 100, pitch: 70)
          eng.play_se("Anim/Ice8", volume: 92, pitch: 112)
          eng.wait(0.40)

          # THE GLASSFALL SHARD CURTAIN DROPS!!
          eng.impact_beat(hitstop_sec: 0.14)
          eng.flash(color: [224, 255, 240], power: 235, duration: 0.28)
          eng.shake(power: 6, duration: 0.70)
          eng.play_bgm("ch15_decretum", volume: 88, tag: "ch15_decretum")
          eng.zoom_map(1.0, duration: 0.55, ease: :out_cubic)

          # Witness drops into crisp high-contrast eye-shield forearm crouch (frames 4..7)!
          eng.actor(:witness).play_clip(
            sheet: "act_ch15_glassfall_brace", grid: [4, 4],
            frames: [4, 5, 6, 7, 9, 10], ticks: [6, 7, 7, 8, 8, 8], stay: true
          )
          # Morwen dashes to shield the 5-year-old child!
          eng.actor(:morwen).move_to(13.0, 9.6, duration: 0.60, walk: true, dir: :right)

          # Pure-pixel diagonal emerald shard curtain raining across chancel & creeping vitrified floor cracks!
          [[10.8, 7.4], [14.0, 7.6], [17.2, 7.4], [12.0, 9.8], [16.4, 9.8]].each_with_index do |(rx, ry), ri|
            eng.spawn_vfx(nil, sheet: "pf_vfx_w3_glass_curtain", tx: rx, ty: ry,
                          grid: [4, 2], frames: 0..3, ticks: [3, 3, 4, 4], loops: 2,
                          blend: :add, scale: 1.15, z_layer: :above)
            eng.wait(0.14) if ri.even?
          end
          eng.play_se("Anim/Ice8", volume: 94, pitch: 86)

          [[10.2, 8.4], [17.8, 8.4], [10.4, 10.2], [17.6, 10.2]].each_with_index do |(cx, cy), ci|
            eng.spawn_vfx(:"gspire_#{ci}", sheet: "pf_vfx_w3_glass_curtain", tx: cx, ty: cy,
                          grid: [4, 2], frames: 4..7, ticks: [4, 4, 5, 14], stay: :forever,
                          blend: :normal, untoned: false, scale: 0.90, z_layer: :mid, origin: :foot)
            eng.play_se("Anim/Ice2", volume: 72, pitch: 92 + ci * 8) if ci.even?
            eng.wait(0.28)
          end

          # Morwen's Mismagius rises calmly over the shielded child
          eng.spawn_actor(:mismagius, sheet: "Followers/MISMAGIUS", tx: 15.0, ty: 9.5,
                          dir: :left, grid: [4, 4], is_charset: true)
          eng.actor(:mismagius).opacity = 225
          eng.play_cry(:MISMAGIUS, volume: 82)
          eng.wait(1.35)

          #---------------------------------------------------------------------
          # ACT III — 90° BANQUET-STYLE APEX PLATE (cut_ch15_glassfall_90deg.png)
          # (~21.0s .. 30.2s | 3.8s Pure Silent Text-Free Contemplation!)
          #---------------------------------------------------------------------
          eng.show_cut_plate(
            "cut_ch15_glassfall_90deg",
            fade_in: 0.25, hold: 9.0, fade_out: 0.30,
            pan: { [0, 6] => [0, -6] }, zoom: [1.02, 1.08], shake: 0
          ) do |e|
            # Live pure-pixel falling prism motes drifting gently over the cathedral arches!
            e.spawn_vfx(:p15_motes, sheet: "pf_vfx_w3_prism_light", tx: 14.0, ty: 8.4,
                        grid: [4, 2], frames: [4, 5, 4, 5], ticks: [8, 8, 8, 8], loops: :forever,
                        blend: :add, opacity: 120, scale: 1.05, z_layer: :above)
            # 3.8s PURE SILENT TEXT-FREE HOLD letting Decretum & Morwen's embrace breathe!
            e.wait(3.80)
            e.say(:VALEN, :angry, "Find the child. Whatever it costs.", hold: 1.15)
            e.wait(0.32)
            e.say(:MORWEN, :sad, "Take them to Edda's boat at midnight.", hold: 1.05)
            e.wait(0.28)
            e.say(:MORWEN, :crying, "I'll carry the name... Kestrel, I'm sorry.", hold: 1.30)
            e.wait(0.40)
            e.stop_vfx(:p15_motes)
          end

          #---------------------------------------------------------------------
          # ACT IV — RETURN TO PRESENT-DAY CATHEDRAL (Grounded PC & Echo Morwen)
          # (~30.2s .. 36.2s)
          #---------------------------------------------------------------------
          eng.flash(color: [192, 224, 255], power: 185, duration: 0.42)
          eng.clear_actors
          eng.clear_vfxs
          eng.set_tone(-38, -28, 4, 62, duration: 0.90)
          eng.pan_camera_to(14.0, 8.8, duration: 0.65, ease: :in_out)

          # Present-day Protagonist stands calmly and naturally beside Kestrel, Ysolde & grieving Juno!
          eng.spawn_actor(:pc,          sheet: "PLAYER_A",                 tx: 14.0, ty: 10.2, dir: :up,   is_charset: true)
          eng.spawn_actor(:kestrel,     sheet: "KESTREL",                  tx: 11.8, ty: 7.6,  dir: :down, is_charset: true)
          eng.spawn_actor(:ysolde,      sheet: "YSOLDE",                   tx: 16.2, ty: 7.6,  dir: :down, is_charset: true)
          eng.spawn_actor(:juno,        sheet: "act_ch15_glassfall_brace", tx: 16.2, ty: 9.8,  grid: [4, 4], is_charset: false)
          eng.spawn_actor(:echo_morwen, sheet: "trainer_ECHO_MORWEN",      tx: 14.0, ty: 8.0,  dir: :up,   is_charset: true)
          eng.actor(:juno).play_clip(
            sheet: "act_ch15_glassfall_brace", grid: [4, 4], frames: [15, 14, 15], ticks: [10, 12, 20], stay: true
          )
          eng.actor(:echo_morwen).opacity = 205
          # Render spectral halo BEHIND Echo Morwen (:floor) so her face & 10-year turn read razor clear!
          eng.spawn_vfx(:echo_halo, sheet: "pf_vfx_w3_prism_light", tx: 14.0, ty: 8.0,
                        grid: [4, 2], frames: [4, 5], ticks: [8, 8], loops: :forever,
                        blend: :add, opacity: 145, scale: 0.66, z_layer: :floor)
          eng.wait(1.25)

          # Impossibly across ten years, Echo Morwen turns straight :down at the Protagonist!
          eng.actor(:echo_morwen).set_dir(:down)
          # EMOTE #2 (Quiet stunned hush!): Kestrel freezes witnessing the impossible turn
          eng.actor(:kestrel).show_emote(:ellipsis, duration: 0.90)
          eng.play_se("Anim/HealBell", volume: 84, pitch: 105)
          eng.zoom_map(1.26, duration: 0.95, focus: :echo_morwen, ease: :in_out)
          eng.wait(1.10)

          eng.say(:MORWEN, :neutral, "Little one. You came back.", hold: 1.05, name: "Echo Morwen")
          eng.wait(0.32)
          eng.say(:MORWEN, :sad, "I told her not to let you.", hold: 1.35, name: "Echo Morwen")

          # Echo Morwen dissolves softly into pure-pixel golden-silver motes
          eng.stop_vfx(:echo_halo)
          eng.spawn_vfx(nil, sheet: "pf_vfx_w3_prism_light", tx: 14.0, ty: 8.0,
                        grid: [4, 2], frames: [5, 4, 5], ticks: [6, 6, 8], fade: 0.45,
                        blend: :add, scale: 0.85, z_layer: :above)
          24.times do |fi|
            eng.actor(:echo_morwen).opacity = (205 * (1.0 - (fi + 1) / 24.0)).round
            eng.step_frame
          end
          eng.remove_actor(:echo_morwen)
          eng.actor(:juno).set_cell(15)
          eng.zoom_map(1.0, duration: 0.70, ease: :out)
          eng.wait(0.55)
          eng.letterbox(false, duration: 0.45)
          eng.wait(0.55)
        ensure
          cues = eng.cues.dup
          fc   = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end

      #=========================================================================
      # 4. :CH16_WENLOW — Ch16: "Clear Air — Wenlow's Stand"
      # Target Duration: ~34.5s (~1,035 frames @ 30fps)
      # Live Maps: Canon Map 223 (Corvin's Infirmary, 47x19; replaces 104)
      #         -> 0-frame #000000 Black (1 dry gunshot SE + 120f unbroken silence)
      #         -> Canon Map 363 (Cragholm Lift Galleries Hospital Alcove, 48x54; replaces 544)
      # Canon: story/35_SCRIPT_CH16.md (Interlude IV) + REVIEW.md #20 dead-silence rule!
      # Restraint: <= 3 emotes | 0px static portraits | grounded PC | 0 MS-Paint shapes!
      #=========================================================================
      def play_ch16_wenlow(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        begin
          #---------------------------------------------------------------------
          # ACT I (0.0–12.5s) — Evening Rounds & Radio Warning (Canon Map 223)
          #   Quiet Ward occupies the white-tiled north wing (y=2..7), opening
          #   south through the 3-tile doorway at x=11..13, y=8..9 onto the
          #   crimson carpet runner down to the front door at x=11..13, y=17!
          #---------------------------------------------------------------------
          eng.transfer_map(223, 12.0, 10.5, hide_player: true)
          hide_map_events_by_name(
            [
              "Wenlow", "Matron the Audino", "Corvin Mott", "Juno Hale",
              "Recovering Sump-Worker", "Wenlow (night)", "Juno (night)",
              "Ama", "Lieutenant"
            ],
            prefixes: ["Walking patient", "Sweetrot patient", "Grey coat"]
          )

          eng.set_tone(-14, -18, -8, 12, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.0)
          eng.play_bgm("ch16_wenlow_warm", volume: 82, tag: "ch16_wenlow_warm")

          # Sleeping Quiet Ward patients behind the north bead curtain + left-cot patient
          eng.spawn_actor(:pat_left,  sheet: "NPC 06", tx: 5.0,  ty: 13.0, dir: :down, is_charset: true)
          eng.spawn_actor(:pat_ward1, sheet: "NPC 02", tx: 8.0,  ty: 6.0,  dir: :down, is_charset: true)
          eng.spawn_actor(:pat_ward2, sheet: "NPC 04", tx: 16.0, ty: 6.0,  dir: :down, is_charset: true)

          # Delicate pure-pixel glass-bead curtain framing the north Quiet Ward doorway (Y-sorted behind Wenlow!)
          eng.spawn_vfx(:beads_ward, sheet: "pf_vfx_ch16_ward_fx", tx: 12.0, ty: 8.6,
                        grid: [4, 2], frames: [0, 1, 2, 3], ticks: [10, 10, 10, 10], loops: :forever,
                        blend: :normal, untoned: false, opacity: 195, scale: 0.72, z_layer: :mid)

          # 17-year-old Wenlow doing warm evening rounds beside the left patient cot
          eng.spawn_actor(:wenlow, sheet: "WENLOW", tx: 6.0, ty: 13.0, dir: :left, is_charset: true)
          eng.wait(0.55)
          eng.actor(:wenlow).move_to(6.0, 13.8, duration: 0.40, walk: true, dir: :down)
          eng.wait_for_move(:wenlow)
          eng.actor(:wenlow).move_to(11.0, 13.8, duration: 1.15, walk: true, dir: :right)
          eng.wait(0.65)

          eng.say(:WENLOW, :happy, "Right! Evening rounds! Mrs. Pell, water. Old Fisk, the green one, not the brown one—yes, that one.", hold: 1.00)

          eng.wait_for_move(:wenlow)
          eng.actor(:wenlow).move_to(11.0, 12.0, duration: 0.55, walk: true, dir: :up)
          eng.wait_for_move(:wenlow)
          eng.actor(:wenlow).move_to(7.5, 12.0, duration: 0.65, walk: true, dir: :left)
          eng.wait_for_move(:wenlow)
          eng.actor(:wenlow).set_dir(:up)

          # Radio crackles on the Infirmary Short-Wave Radio desk at (6,11)! Emote #1 of 3!
          eng.play_se("Battle catch click", volume: 84, pitch: 122)
          eng.actor(:wenlow).show_emote(:exclaim, duration: 0.60)
          eng.play_se("Exclaim", volume: 78)
          eng.wait(0.55)

          eng.say(nil, :neutral, "Infirmary? Grey coats at the east walks. Lots. They've got the Sweetrot list.", hold: 1.05, name: "Radio")

          # Wenlow steadies himself, walks calmly onto the Quiet Ward threshold in front of the bead curtain
          eng.set_tone(-26, -28, -14, 28, duration: 0.75)
          eng.wait(0.30)
          eng.actor(:wenlow).move_to(12.0, 12.0, duration: 0.65, walk: true, dir: :right)
          eng.wait_for_move(:wenlow)
          eng.actor(:wenlow).move_to(12.0, 9.6, duration: 0.65, walk: true, dir: :up)
          eng.wait_for_move(:wenlow)
          eng.wait(0.30)

          eng.say(:WENLOW, :neutral, "...Okay. Okay. I've read the book twice. Nobody ever looks at the glass ones.", hold: 1.00)

          #---------------------------------------------------------------------
          # ACT II (12.5–21.5s) — MANDATORY HARD bgm_cut TOTAL DEAD SILENCE!
          #   Canon REVIEW.md #20: silence from the Ward doorway through the shot!
          #---------------------------------------------------------------------
          eng.bgm_cut
          eng.set_tone(-38, -40, -24, 46, duration: 0.55)
          # Wenlow turns south facing the front entrance directly before the Quiet Ward curtain
          eng.actor(:wenlow).set_dir(:down)
          eng.pan_camera_to(12.0, 11.4, duration: 0.65, ease: :in_out)
          eng.wait(0.35)

          # Front Infirmary door swings open; Directorate squad marches silently up the crimson runner!
          eng.play_se("Door enter", volume: 88, pitch: 86)
          eng.spawn_actor(:lt,   sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 12.0, ty: 16.2, dir: :up, is_charset: true)
          eng.spawn_actor(:off1, sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 10.8, ty: 16.6, dir: :up, is_charset: true)
          eng.spawn_actor(:off2, sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 13.2, ty: 16.6, dir: :up, is_charset: true)
          eng.spawn_actor(:off3, sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 12.0, ty: 17.2, dir: :up, is_charset: true)

          eng.actor(:lt).move_to(11.4, 12.2,   duration: 0.85, walk: true, dir: :up)
          eng.actor(:off1).move_to(10.2, 13.2, duration: 0.90, walk: true, dir: :up)
          eng.actor(:off2).move_to(13.6, 13.2, duration: 0.80, walk: true, dir: :up)
          eng.actor(:off3).move_to(12.0, 14.2, duration: 0.95, walk: true, dir: :up)
          eng.wait(0.95)
          [:lt, :off1, :off2, :off3].each { |id| eng.actor(id).set_dir(:up) }

          # Unmirrored Bayer-dithered Directorate lantern beam projecting up-right from Lieutenant onto Wenlow!
          eng.spawn_vfx(:lantern_cone, sheet: "pf_vfx_ch16_ward_fx", tx: 11.8, ty: 10.9,
                        grid: [4, 2], frames: [4, 5, 6, 7], ticks: [9, 9, 9, 9], loops: :forever,
                        blend: :add, mirror: false, opacity: 105, scale: 0.82, z_layer: :above)
          eng.wait(0.35)

          eng.say(nil, :neutral, "Medical facility. We have reason to believe Sweetrot users are being harboured on these premises.", hold: 1.15, name: "Lieutenant")

          # Intimate zoom framing Lieutenant & Wenlow raising both open palms (front-facing frames 2..3!)
          eng.zoom_map(1.30, duration: 1.10, focus: [12.0, 10.9], ease: :in_out)
          eng.actor(:wenlow).play_clip(
            sheet: "act_ch16_wenlow_stand", grid: [4, 1], frames: [2, 3],
            ticks: [14, 34], loops: 1, stay: true
          )
          # Emote #2 of 3: quiet resolve before speaking
          eng.actor(:wenlow).show_emote(:dots, duration: 0.65)
          eng.wait(1.15)

          eng.say(:WENLOW, :neutral, "This is a hospital.", hold: 1.05)

          # Lieutenant steps half a pace closer; Wenlow begins his final sentence — cut off at 0 frames!
          eng.actor(:lt).move_to(11.6, 11.6, duration: 0.45, walk: true, dir: :up)
          eng.wait(0.50)
          eng.say(:WENLOW, :neutral, "You have to —", hold: 0.25)

          #---------------------------------------------------------------------
          # ACT III (21.5–25.6s) — 0-FRAME HARD CUT TO PURE #000000 BLACK
          #   ONE SINGLE DRY GUNSHOT SE — 120 FULL FRAMES (4.00s) DEAD SILENCE!
          #---------------------------------------------------------------------
          eng.set_blackout(true)
          eng.wait(0.06)
          eng.play_se("ch16_gunshot", volume: 100)
          eng.wait(4.00)

          #---------------------------------------------------------------------
          # ACT IV (25.6–34.5s) — Cragholm Deep Seams Hospital Aftermath (Canon Map 363)
          #   Solo violin enters STRICTLY here, after the full 4.0s silent black!
          #   Staged in the east hospital alcove (x=34..41, y=32..36) matching story_ch16.py!
          #---------------------------------------------------------------------
          eng.transfer_map(363, 39.0, 34.0, hide_player: true)
          hide_map_events_by_name([
            "Doctor Corvin", "Medic Wenlow", "Lantern Hollow Leader",
            "Thistle (Hollow Alcove)", "Corvin (radio)", "Pip (doorway)",
            "Bastian (doorway)", "Squeezebox Miner", "Duneholt Depot Clerk"
          ])
          eng.set_tone(-34, -36, -28, 38, duration: 0.0)

          # Motionless Corvin beside the pit-prop radio; Pip & Bastian in doorway; grounded PC cleanly framed!
          eng.spawn_actor(:corvin,  sheet: "CORVIN",   tx: 39.5, ty: 33.0, dir: :down,  is_charset: true)
          eng.spawn_actor(:pip,     sheet: "PIP",      tx: 35.5, ty: 35.8, dir: :right, is_charset: true)
          eng.spawn_actor(:bastian, sheet: "BASTIAN",  tx: 34.5, ty: 36.2, dir: :right, is_charset: true)
          eng.spawn_actor(:pc,      sheet: "PLAYER_A", tx: 34.0, ty: 35.0, dir: :right, is_charset: true)

          eng.play_bgm("ch16_aftermath_violin", volume: 78, tag: "ch16_aftermath_violin")
          eng.flash(color: [0, 0, 0], power: 255, duration: 1.35)
          eng.wait(1.45)

          eng.play_se("Battle catch click", volume: 70, pitch: 90)
          eng.say(nil, :neutral, "...Infirmary to Cragholm. Infirmary to — (static) — is anyone — the boy, Doctor. The boy.", hold: 1.40, name: "Radio")

          # Corvin never moves. Pip takes a step in; Bastian calmly steps up behind her and stops her.
          eng.zoom_map(1.22, duration: 1.30, focus: [38.2, 34.0], ease: :in_out)
          eng.actor(:pip).move_to(36.8, 34.8, duration: 0.85, walk: true, dir: :right)
          eng.wait(0.30)
          eng.actor(:bastian).move_to(35.8, 35.0, duration: 0.75, walk: true, dir: :right)
          eng.wait_for_move(:bastian)
          eng.actor(:pip).set_dir(:left)
          eng.wait(0.45)
          eng.actor(:pip).set_dir(:right)

          # Emote #3 of 3: unbroken stillness over Corvin
          eng.actor(:corvin).show_emote(:dots, duration: 1.10)
          eng.wait(1.50)

          eng.zoom_map(1.0, duration: 0.50, ease: :out)
          eng.letterbox(false, duration: 0.50)
          eng.wait(0.50)
        ensure
          cues = eng.cues.dup
          fc   = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end

      #=========================================================================
      # 5. :CH17_SUN_COURT — Ch17 Drowned Aurelia Sun Court: The Missing Piece &
      #                      Voss's Torch Breach (~38s)
      # Live Map: Canon Map 826 (Aurelia Gilded Throne Vault, 45x50; replaces 186)
      #        -> cut_ch17_voss_breach_90deg -> Canon Map 826 (Breached Sun Court)
      #   Golden Hand Keystone Cradle is at canon (22, 16); murals along x=15 & x=29;
      #   crimson carpet x=20..24, y=10..20!
      # Emote Count: STRICTLY 3 (:exclaim Nyx, :exclaim Sahar, :ellipsis PC)
      #=========================================================================
      def pf_play_ch17_sun_court_breach(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        begin
          #---------------------------------------------------------------------
          # ACT I — Sunken Sun Court & Eighteen Awakening Colors (Canon Map 826)
          #---------------------------------------------------------------------
          eng.transfer_map(826, 22.0, 15.6, hide_player: true)
          hide_map_events_by_name([
            "Aurelian Voss (Sun Court Climax)",
            "Nyx Return Line to Sump Docks"
          ])

          # Deep 300-year-old sunken lapis-and-gold vault gloom so prismatic light shafts, 18 colors & torch breach POP!
          eng.set_tone(-44, -48, -16, 26, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.0)
          eng.play_bgm("ch17_murals", volume: 82, tag: "ch17_murals")

          # Door-sized Broken Golden Hand Keystone Cradle resting squarely on the canon plinth at (22, 16)!
          eng.spawn_vfx(:golden_hand, sheet: "pf_vfx_ch17_golden_hand", tx: 22.0, ty: 15.8,
                        grid: [4, 2], frames: [0], ticks: [30], loops: :forever,
                        blend: :normal, untoned: false, scale: 0.82, z_layer: :mid)

          # Ethereal slanting golden-prismatic sunken temple light shafts cutting through the gloom
          eng.spawn_vfx(:shaft_l, sheet: "pf_vfx_ch17_sun_court", tx: 19.0, ty: 14.0,
                        grid: [4, 2], frames: [0, 1, 2, 3], ticks: [10, 10, 10, 10], loops: :forever,
                        blend: :add, opacity: 165, scale: 1.05, z_layer: :above)
          eng.spawn_vfx(:shaft_r, sheet: "pf_vfx_ch17_sun_court", tx: 25.0, ty: 14.0,
                        grid: [4, 2], frames: [2, 3, 0, 1], ticks: [10, 10, 10, 10], loops: :forever,
                        blend: :add, opacity: 165, scale: 1.05, z_layer: :above)

          # Cast: Sahar studying inscription beside cradle, Nyx near upper stair, calm PC approaching!
          eng.spawn_actor(:sahar, sheet: "SAHAR",    tx: 19.6, ty: 16.4, dir: :right, is_charset: true)
          eng.spawn_actor(:nyx,   sheet: "NYX",      tx: 24.2, ty: 13.8, dir: :down,  is_charset: true)
          eng.spawn_actor(:pc,    sheet: "PLAYER_A", tx: 22.0, ty: 19.6, dir: :up,    is_charset: true)

          # Calm, natural walk up to the giant broken golden hand (clean breathing room below plinth!)
          eng.wait(0.65)
          eng.actor(:pc).move_to(22.0, 18.0, duration: 1.25, walk: true, dir: :up)
          eng.wait(1.35)

          # THE EIGHTEEN COLORS KINDLE ONE BY ONE AROUND THE GOLDEN MEDALLION!!
          eng.play_se("Anim/Shiny sparkle", volume: 90, pitch: 96)
          eng.play_se("Anim/Saint7", volume: 86, pitch: 108)
          eng.flash(color: [255, 250, 224], power: 165, duration: 0.30)

          # Broken Golden Hand awakens through frames 1 -> 2 -> 3 (colorless fingertips -> radiant prismatic halo!)
          eng.stop_vfx(:golden_hand)
          eng.spawn_vfx(:golden_hand, sheet: "pf_vfx_ch17_golden_hand", tx: 22.0, ty: 15.8,
                        grid: [4, 2], frames: [1, 2, 3], ticks: [10, 12, 30], stay: :forever,
                        blend: :normal, untoned: true, scale: 0.82, z_layer: :mid)

          # Staggered 18-color prismatic sanctuary rings kindling vividly around the Sun Court!
          [
            [19.5, 14.4], [24.5, 14.4], [19.5, 17.6], [24.5, 17.6]
          ].each_with_index do |(mx, my), mi|
            eng.spawn_vfx(:"prism_#{mi}", sheet: "pf_vfx_ch17_golden_hand", tx: mx, ty: my,
                          grid: [4, 2], frames: [4, 5, 6, 7], ticks: [8, 8, 8, 8], loops: :forever,
                          blend: :add, opacity: 225, scale: 0.84, z_layer: :floor)
            eng.play_se("Anim/HealBell", volume: 68, pitch: 96 + mi * 8) if mi.even?
            eng.wait(0.32)
          end

          #---------------------------------------------------------------------
          # ACT II — "You're The Missing Piece" & PC's 4th Authored Line (~11.8s..20.4s)
          #---------------------------------------------------------------------
          eng.zoom_map(1.18, duration: 0.90, focus: [22.0, 16.4], ease: :in_out)
          # EMOTE #1 (Earned!): Nyx gasps stepping softly down beside the glowing medallion
          eng.actor(:nyx).show_emote(:exclaim, duration: 0.65)
          eng.actor(:nyx).move_to(24.2, 15.6, duration: 0.70, walk: true, dir: :left)
          eng.wait(0.80)

          eng.say(:NYX, :shocked, "Oh...", hold: 0.65)
          eng.wait(0.22)
          eng.say(:NYX, :sad, "Oh, darling. You're the missing piece.", hold: 1.05)
          eng.wait(0.28)
          eng.say(:SAHAR, :neutral, "'Here rests the One that is every color and none.'", hold: 1.05)
          eng.wait(0.26)
          eng.say(:SAHAR, :sad, "It's the Legend Plate. You're carrying what was torn from this hand.", hold: 1.10)
          eng.wait(0.36)
          # Protagonist's canonical fourth authored line!
          eng.say(:PLAYER_A, :neutral, "...I know. I think I always knew. I just didn't have the word.", hold: 1.25)
          eng.wait(0.35)

          #---------------------------------------------------------------------
          # ACT III — 0.42s bgm_cut -> PLASMA TORCH BREACH -> 90° VOSS BREACH PLATE!
          # (~20.4s .. 31.6s | 3.6s Pure Silent Text-Free Contemplation!)
          #---------------------------------------------------------------------
          eng.zoom_map(1.0, duration: 0.40, ease: :out)
          # LAW 2: 0.42s DIGITAL-ZERO AUDIO VACUUM + RAZOR PLASMA TORCH IGNITION!
          eng.bgm_cut
          eng.play_se("Anim/Slash1", volume: 96, pitch: 125)
          eng.play_se("Anim/Fire6", volume: 94, pitch: 112)
          eng.wait(0.42)

          # Blinding white-hot plasma cutting-torch arc slices through the dark eastern golden wall!
          eng.impact_beat(hitstop_sec: 0.12)
          eng.flash(color: [255, 224, 148], power: 215, duration: 0.24)
          eng.shake(power: 5, duration: 0.65)
          eng.play_se("Anim/Explosion7", volume: 90, pitch: 108)
          eng.play_se("Anim/Fire4", volume: 88)
          eng.spawn_vfx(:torch_arc, sheet: "pf_vfx_ch17_sun_court", tx: 27.6, ty: 15.2,
                        grid: [4, 2], frames: [4, 5, 4, 5], ticks: [5, 6, 5, 6],
                        blend: :add, scale: 1.25, z_layer: :above)
          eng.spawn_vfx(:breach_sparks, sheet: "pf_vfx_ch17_sun_court", tx: 27.6, ty: 15.6,
                        grid: [4, 2], frames: [6, 7], ticks: [5, 5], loops: :forever,
                        blend: :add, opacity: 235, scale: 1.02, z_layer: :above)

          # EMOTE #2 (Earned!): Sahar & PC spin right toward the blazing molten wall breach!
          eng.actor(:sahar).show_emote(:exclaim, duration: 0.60)
          eng.actor(:pc).set_dir(:right)
          eng.actor(:nyx).set_dir(:right)
          eng.wait(1.05)

          # Clear all untoned @vfx_vp map VFX before cutting to 90° plate so ZERO top-down sprites bleed onto plate!
          eng.stop_vfx(:golden_hand)
          eng.stop_vfx(:shaft_l)
          eng.stop_vfx(:shaft_r)
          eng.stop_vfx(:breach_sparks)

          # 90° BANQUET-STYLE APEX PLATE: Voss stepping through molten breach extending bare open palm!
          eng.play_bgm("ch17_voss_treachery", volume: 84, tag: "ch17_voss_treachery")
          eng.show_cut_plate(
            "cut_ch17_voss_breach_90deg",
            fade_in: 0.22, hold: 8.8, fade_out: 0.30,
            pan: { [8, 4] => [-8, -3] }, zoom: [1.02, 1.08], shake: 0.6
          ) do |e|
            # Subtle molten spark shower drifting cleanly on the far right breach edge without blocking Voss or Hand!
            e.spawn_vfx(:p17_sparks, sheet: "pf_vfx_ch17_sun_court", tx: 28.2, ty: 15.2,
                        grid: [4, 2], frames: [6, 7], ticks: [6, 6], loops: :forever,
                        blend: :add, opacity: 80, scale: 0.66, z_layer: :above)
            # 3.6s PURE SILENT TEXT-FREE HOLD letting the double-open-palm visual rhyme land!
            e.wait(3.60)
            e.say(:VOSS, :happy, "Oh, look at that. Ten years of telemetry... nothing compares to seeing it live.", hold: 1.15)
            e.wait(0.28)
            e.say(:VOSS, :neutral, "Gods are absentee landlords. I'm making sure we never need one again.", hold: 1.15)
            e.stop_vfx(:p17_sparks)
          end

          #---------------------------------------------------------------------
          # ACT IV — Breached Sun Court & Voss's Open Palm Offer (~31.6s..39.0s)
          #---------------------------------------------------------------------
          eng.set_tone(-38, -42, -14, 24, duration: 0.65)
          # Cleanly restore the awakened Broken Golden Hand, sunken light shafts & molten breach embers!
          eng.spawn_vfx(:golden_hand, sheet: "pf_vfx_ch17_golden_hand", tx: 22.0, ty: 15.8,
                        grid: [4, 2], frames: [3], ticks: [30], loops: :forever,
                        blend: :normal, untoned: true, scale: 0.82, z_layer: :mid)
          eng.spawn_vfx(:shaft_l, sheet: "pf_vfx_ch17_sun_court", tx: 19.0, ty: 14.0,
                        grid: [4, 2], frames: [0, 1, 2, 3], ticks: [10, 10, 10, 10], loops: :forever,
                        blend: :add, opacity: 145, scale: 1.05, z_layer: :above)
          eng.spawn_vfx(:shaft_r, sheet: "pf_vfx_ch17_sun_court", tx: 25.0, ty: 14.0,
                        grid: [4, 2], frames: [2, 3, 0, 1], ticks: [10, 10, 10, 10], loops: :forever,
                        blend: :add, opacity: 145, scale: 1.05, z_layer: :above)
          eng.spawn_vfx(:breach_embers, sheet: "pf_vfx_ch17_sun_court", tx: 27.6, ty: 15.4,
                        grid: [4, 2], frames: [6, 7], ticks: [7, 7], loops: :forever,
                        blend: :add, opacity: 185, scale: 0.85, z_layer: :above)

          # Voss steps smoothly into the Sun Court flanked by two Meridian salvage divers!
          eng.spawn_actor(:voss,   sheet: "act_ch17_voss_palm",           tx: 26.8, ty: 17.0, grid: [4, 4], is_charset: false, z_bias: 8)
          eng.spawn_actor(:crew_1, sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 27.6, ty: 15.0, dir: :left, is_charset: true)
          eng.spawn_actor(:crew_2, sheet: "trainer_MERIDIAN_DIRECTORATE", tx: 27.6, ty: 17.6, dir: :left, is_charset: true)
          eng.actor(:voss).set_cell(3)

          eng.actor(:voss).play_clip(
            sheet: "act_ch17_voss_palm", grid: [4, 4],
            frames: [3, 4, 5, 7], ticks: [7, 7, 7, 8], stay: true
          )
          eng.actor(:voss).move_to(24.6, 17.4, duration: 0.95, walk: false, ease: :out_cubic)
          eng.actor(:nyx).move_to(24.0, 14.0, duration: 0.65, walk: true, dir: :down)
          eng.zoom_map(1.14, duration: 0.90, focus: [23.2, 16.8], ease: :in_out)
          eng.wait(1.05)

          # Voss smoothly extends his bare right palm open — echoing the Broken Golden Hand directly beside him!
          eng.play_se("Anim/HealBell", volume: 74, pitch: 90)
          eng.actor(:voss).play_clip(
            sheet: "act_ch17_voss_palm", grid: [4, 4],
            frames: [8, 9, 10, 11, 12], ticks: [6, 7, 8, 12, 24], stay: true
          )
          eng.wait(0.85)

          eng.say(:VOSS, :neutral, "Stand with me at the Festival. No child in Velmora will ever be Fixed again.", hold: 1.15)
          eng.wait(0.30)
          eng.say(:VOSS, :sad, "Your mother wilted in exile because of a broken god. I can fix the god.", hold: 1.30)

          # EMOTE #3 (Quiet stunned weight!): Calm Protagonist stares at Voss's open palm
          eng.actor(:pc).show_emote(:ellipsis, duration: 0.95)
          eng.wait(1.10)
          eng.zoom_map(1.0, duration: 0.65, ease: :out)
          eng.letterbox(false, duration: 0.45)
          eng.wait(0.55)
        ensure
          cues = eng.cues.dup
          fc   = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end

      #=========================================================================
      # 6. :CH21_ARCEUS — Ch21 Arceus Finale Rethink (~44s)
      # Live Map: Canon Map 491 (Prism Arena / Temple Arena Altar Stage, 25x19;
      #           replaces stand-in 285)
      #   Framed cleanly inside the 18-Pylon Ring around the circular Sunburst
      #   Medallion at (12, 10) below the Altar of the Blessing at (12, 5)!
      # Emote Count: STRICTLY 2 (:exclaim Voss, :ellipsis Ilsa)
      # Pure-Pixel VFX: pf_vfx_w3_arceus_locks, pf_vfx_w3_prism_light.
      # Acting Sheets:  act_ch21_valen_kneel, act_ch21_arceus_bound.
      # 90° Apex Plate: cut_ch21_valen_90deg.png (4.2s silent text-free hold!).
      #=========================================================================
      def pf_play_ch21_arceus_rethink(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        begin
          #---------------------------------------------------------------------
          # ACT I — Bound Creator & Ornate Golden Astral Locks (Canon Map 491)
          #---------------------------------------------------------------------
          eng.transfer_map(491, 12.0, 9.6, hide_player: true)
          # Hide static center-ring actor events by name; KEEP 18 Pylons, Altar, Cradle & stands!
          hide_map_events_by_name(["Valen", "Voss", "Quent", "Aurelius"])

          eng.set_tone(-48, -64, -18, 46, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.0)
          eng.play_bgm("ch21_arceus_bound", volume: 84, tag: "ch21_arceus_bound")

          # Cast staged cleanly inside Map 491's 18-Pylon Ring (PC balanced right, clear view of Valen & Crown!)
          eng.spawn_actor(:valen,     sheet: "act_ch21_valen_kneel", tx: 12.0, ty: 11.4, grid: [4, 4], is_charset: false, z_bias: 6)
          eng.spawn_actor(:ilsa,      sheet: "ILSA",                 tx: 10.4, ty: 11.8, dir: :up, is_charset: true)
          eng.spawn_actor(:voss,      sheet: "VOSS",                 tx: 15.2, ty: 10.8, dir: :up, is_charset: true)
          eng.spawn_actor(:pc,        sheet: "PLAYER_A",             tx: 13.2, ty: 13.2, dir: :up, is_charset: true)
          eng.spawn_actor(:celestine, sheet: "CELESTINE",            tx: 8.2,  ty: 12.4, dir: :up, is_charset: true)
          eng.spawn_actor(:kestrel,   sheet: "KESTREL",              tx: 15.8, ty: 12.4, dir: :up, is_charset: true)
          eng.actor(:valen).set_cell(0)

          # Bound Arceus suspended above the Prism Arena center framed by pure-pixel Golden Astral Rune Seals!
          eng.spawn_actor(:arceus, sheet: "act_ch21_arceus_bound", tx: 12.0, ty: 8.2,
                          grid: [4, 2], is_charset: false, z_bias: 35)
          eng.actor(:arceus).play_clip(
            sheet: "act_ch21_arceus_bound", grid: [4, 2], frames: [0, 1, 0, 1],
            ticks: [10, 10, 10, 10], loops: :forever
          )
          eng.spawn_vfx(:locks_main, sheet: "pf_vfx_w3_arceus_locks", tx: 12.0, ty: 7.0,
                        grid: [4, 2], frames: [0, 1], ticks: [9, 9], loops: :forever,
                        blend: :add, scale: 1.04, z_layer: :above)
          eng.spawn_vfx(:lock_l, sheet: "pf_vfx_w3_arceus_locks", tx: 9.6, ty: 7.8,
                        grid: [4, 2], frames: [0, 1], ticks: [11, 11], loops: :forever,
                        blend: :add, opacity: 175, scale: 0.56, z_layer: :above)
          eng.spawn_vfx(:lock_r, sheet: "pf_vfx_w3_arceus_locks", tx: 14.4, ty: 7.8,
                        grid: [4, 2], frames: [1, 0], ticks: [11, 11], loops: :forever,
                        blend: :add, opacity: 175, scale: 0.56, z_layer: :above)

          eng.play_cry(:ARCEUS, volume: 100)
          eng.shake(power: 4, duration: 0.55)
          eng.zoom_map(1.24, duration: 1.25, focus: [12.0, 7.8], ease: :in_out)
          eng.wait(1.85)
          eng.zoom_map(1.0, duration: 0.55, ease: :out)
          eng.pan_camera_to(12.0, 9.8, duration: 0.55, ease: :in_out)
          eng.wait(0.75)

          eng.say(:VOSS, :shocked, "Eighteen Plates. Eighteen golden locks.", hold: 1.05)
          eng.wait(0.32)
          eng.say(:VOSS, :happy, "Look at it— it's magnificent!", hold: 1.15)

          #---------------------------------------------------------------------
          # ACT II — Holding the Door & Pure-Pixel Dawn Pillar Shattering Lock #18
          # (~8.8s .. 20.2s)
          #---------------------------------------------------------------------
          eng.zoom_map(1.16, duration: 0.80, focus: [12.0, 11.0], ease: :in_out)
          eng.play_se("Anim/Saint7", volume: 84)
          # Valen spreads both hands wide gripping the Concordance Ring pylons!
          eng.actor(:valen).play_clip(
            sheet: "act_ch21_valen_kneel", grid: [4, 4],
            frames: [1, 2, 3, 2], ticks: [8, 8, 8, 8], loops: :forever
          )
          eng.wait(1.05)

          eng.say(:ILSA, :neutral, "I've got you, Father. Little owl's got you.", hold: 1.25)
          eng.wait(0.34)
          eng.say(:VALEN, :neutral, "Go. Free it.", hold: 0.85)
          eng.wait(0.28)
          eng.say(:VALEN, :neutral, "I'll hold the door. I've had thirty years of practice.", hold: 1.35)
          eng.wait(0.40)

          # Grounded, calm Protagonist takes ONE steady purposeful step forward (unobstructed center view!)
          eng.actor(:pc).move_to(13.2, 12.4, duration: 0.65, walk: true, dir: :up)
          eng.pan_camera_to(12.0, 9.2, duration: 0.60, ease: :in_out)
          eng.zoom_map(1.0, duration: 0.55, ease: :out)
          eng.set_tone(-74, -76, -44, 62, duration: 0.65)

          # Lock #18 overheats white-gold as pure-pixel divine prism pillar ascends!
          eng.stop_vfx(:locks_main)
          eng.stop_vfx(:lock_l)
          eng.stop_vfx(:lock_r)
          eng.spawn_vfx(:lock_overheat, sheet: "pf_vfx_w3_arceus_locks", tx: 12.0, ty: 7.0,
                        grid: [4, 2], frames: [2, 3], ticks: [10, 12], stay: :forever,
                        blend: :add, scale: 1.12, z_layer: :above)
          eng.actor(:arceus).play_clip(
            sheet: "act_ch21_arceus_bound", grid: [4, 2], frames: [2, 3], ticks: [14, 16], stay: true
          )

          # Continuous spiraling pure-pixel divine light pillar (ZERO flat pink rectangle!)
          eng.play_se("Anim/Charge_Beam", volume: 95)
          eng.play_se("Anim/HyperBeam", volume: 88, pitch: 112)
          eng.shake(power: 5, duration: 1.65, decay: false)
          eng.spawn_vfx(:pillar_bot, sheet: "pf_vfx_w3_prism_light", tx: 12.0, ty: 10.6,
                        grid: [4, 2], frames: 0..3, ticks: [3, 3, 3, 3], loops: :forever,
                        blend: :add, scale: 1.05, z_layer: :above)
          eng.spawn_vfx(:pillar_top, sheet: "pf_vfx_w3_prism_light", tx: 12.0, ty: 7.4,
                        grid: [4, 2], frames: [2, 3, 0, 1], ticks: [3, 3, 3, 3], loops: :forever,
                        blend: :add, scale: 1.05, z_layer: :above)
          eng.zoom_map(1.22, duration: 1.35, focus: [12.0, 8.0], ease: :in_out)
          eng.wait(1.75)

          # LOCK #18 SHATTERS!! Chain explosion + flying golden lock fragments + radiant starburst!
          eng.stop_vfx(:lock_overheat)
          eng.spawn_vfx(nil, sheet: "pf_vfx_w3_arceus_locks", tx: 12.0, ty: 7.0,
                        grid: [4, 2], frames: [4, 5, 6, 7], ticks: [4, 5, 5, 6],
                        blend: :add, scale: 1.35, z_layer: :above)
          eng.spawn_vfx(nil, sheet: "pf_vfx_w3_prism_light", tx: 12.0, ty: 7.0,
                        grid: [4, 2], frames: [6, 7], ticks: [5, 7],
                        blend: :add, scale: 1.0, grow: [0.85, 2.35, 0.55], fade: 0.25, z_layer: :above)
          # EMOTE #1 (Earned!): Voss reels in shock as all eighteen golden locks burst!
          eng.actor(:voss).show_emote(:exclaim, duration: 0.65)
          eng.play_se("Anim/Explosion7", volume: 96)
          eng.play_se("Anim/Ice8", volume: 94, pitch: 115)
          eng.impact_beat(hitstop_sec: 0.14)
          eng.flash_ramp(color: [255, 248, 224], steps: [64, 152, 232, 255],
                         step_dur: 0.025, hold_dur: 0.10, fade_dur: 0.35)
          eng.wait(0.65)

          #---------------------------------------------------------------------
          # ACT III — 0.45s DEAD-SILENCE VACUUM -> VALEN DROPS TO ONE KNEE!
          # (~20.2s .. 28.4s)
          #---------------------------------------------------------------------
          eng.stop_vfx(:pillar_bot)
          eng.stop_vfx(:pillar_top)

          # LAW 2: 0.45s DIGITAL-ZERO AUDIO VACUUM + SOLITARY CHIME!
          eng.bgm_cut
          eng.play_se("Anim/HealBell", volume: 98, pitch: 100)
          eng.wait(0.45)

          # T-KT enters warmly as dawn tone washes across the Prism Arena!
          eng.play_bgm("ch21_tkt", volume: 88, tag: "ch21_tkt")
          eng.set_tone(12, 8, -4, 16, duration: 1.25)
          eng.zoom_map(1.14, duration: 1.05, focus: [12.0, 10.6], ease: :in_out)

          # Valen recoils -> Crown slips off brow -> drops to ONE KNEE -> Crown clatters on marble -> looks UP in peace!
          eng.actor(:valen).play_clip(
            sheet: "act_ch21_valen_kneel", grid: [4, 4],
            frames: [4, 5, 6, 7, 8, 9, 10],
            ticks: [5, 7, 6, 8, 12, 12, 18],
            se: { 3 => "Anim/HealBell" },
            stay: true
          )
          eng.spawn_vfx(:valen_motes, sheet: "pf_vfx_w3_prism_light", tx: 12.0, ty: 11.2,
                        grid: [4, 2], frames: [4, 5], ticks: [9, 9], loops: :forever,
                        blend: :add, opacity: 145, scale: 0.78, z_layer: :floor)
          eng.wait(3.15)

          eng.say(:VALEN, :happy, "Little owl...", hold: 0.95)
          eng.wait(0.38)
          eng.say(:VALEN, :happy, "Velmora is free.", hold: 1.25)
          eng.wait(0.40)

          #---------------------------------------------------------------------
          # ACT IV — 90° BANQUET-STYLE APEX PLATE (cut_ch21_valen_90deg.png)
          # (~28.4s .. 35.8s | 4.2s Pure Silent Text-Free Emotional Peak!)
          #---------------------------------------------------------------------
          eng.show_cut_plate(
            "cut_ch21_valen_90deg",
            fade_in: 0.28, hold: 7.4, fade_out: 0.35,
            pan: { [-8, 4] => [8, -4] }, zoom: [1.02, 1.08], shake: 0
          ) do |e|
            # Live falling golden dawn motes floating over Ilsa, Valen, cracked Crown & Arceus!
            e.spawn_vfx(:p21_motes, sheet: "pf_vfx_w3_prism_light", tx: 12.0, ty: 9.8,
                        grid: [4, 2], frames: [4, 5, 4, 5], ticks: [9, 9, 9, 9], loops: :forever,
                        blend: :add, opacity: 120, scale: 0.96, z_layer: :above)
            # 4.2s COMPLETELY SILENT, TEXT-FREE CONTEMPLATION at T-KT's soaring peak!
            e.wait(4.20)
            e.say(:ILSA, :crying, "...Father.", hold: 1.55)
            e.wait(0.55)
            e.stop_vfx(:p21_motes)
          end

          #---------------------------------------------------------------------
          # ACT V — EMPTY CRACKED CROWN, FREED ARCEUS & GOLDEN DAWN (~35.8s .. 44.3s)
          #---------------------------------------------------------------------
          eng.set_tone(24, 18, 4, 6, duration: 1.25)
          eng.zoom_map(1.0, duration: 0.85, ease: :out_cubic)
          eng.pan_camera_to(12.0, 9.8, duration: 0.85, ease: :in_out)

          # Valen ascends gently into sunlit golden motes -> ONLY the empty cracked Crown stays on the stone (frame 15)!
          eng.actor(:valen).play_clip(
            sheet: "act_ch21_valen_kneel", grid: [4, 4],
            frames: [11, 12, 13, 14, 15],
            ticks: [8, 9, 9, 10, 24],
            se: { 4 => "Anim/HealBell" },
            stay: true
          )
          eng.actor(:ilsa).move_to(10.8, 11.6, duration: 0.70, walk: true, dir: :right)
          eng.wait(1.95)
          eng.stop_vfx(:valen_motes)

          # EMOTE #2 (Quiet reverent grief!): Ilsa pauses beside the empty cracked Sovereign Crown
          eng.actor(:ilsa).show_emote(:ellipsis, duration: 0.95)
          eng.wait(0.85)

          # Freed Radiant Arceus descends serenely IN FRONT OF pure-pixel golden starburst (:floor z=5 BEHIND Arceus!)
          eng.actor(:arceus).play_clip(
            sheet: "act_ch21_arceus_bound", grid: [4, 2], frames: [4, 5, 6, 7],
            ticks: [7, 8, 10, 24], stay: true
          )
          eng.actor(:arceus).move_to(12.0, 9.0, duration: 1.40, walk: false, ease: :out_cubic)
          eng.spawn_vfx(:arceus_dawn, sheet: "pf_vfx_w3_prism_light", tx: 12.0, ty: 7.8,
                        grid: [4, 2], frames: [6, 7], ticks: [10, 10], loops: :forever,
                        blend: :add, opacity: 150, scale: 1.18, spin: 12.0, z_layer: :floor)
          eng.wait(1.45)

          eng.play_cry(:ARCEUS, volume: 95)
          eng.play_se("Anim/Saint7", volume: 90, pitch: 108)
          eng.flash(color: [255, 248, 214], power: 185, duration: 0.36)
          eng.spawn_vfx(:dawn_spark_l, sheet: "pf_vfx_w3_prism_light", tx: 10.0, ty: 10.0,
                        grid: [4, 2], frames: [4, 5], ticks: [9, 9], loops: :forever,
                        blend: :add, opacity: 145, scale: 0.72, z_layer: :above)
          eng.spawn_vfx(:dawn_spark_r, sheet: "pf_vfx_w3_prism_light", tx: 14.0, ty: 10.0,
                        grid: [4, 2], frames: [5, 4], ticks: [9, 9], loops: :forever,
                        blend: :add, opacity: 145, scale: 0.72, z_layer: :above)
          eng.wait(1.10)

          eng.say(:ILSA, :crying, "Little light. You have carried me far.", hold: 1.25, name: "Arceus (via Ilsa)")
          eng.wait(0.36)
          eng.say(:ILSA, :happy, "I will not take what is not given.", hold: 1.45, name: "Arceus (via Ilsa)")

          eng.wait(1.15)
          eng.letterbox(false, duration: 0.45)
          eng.wait(0.65)
        ensure
          cues = eng.cues.dup
          fc   = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end

      #=========================================================================
      # 7. :RUIN_AURELIUS_DC — Ruin R7: "Gilded King Aurelius" (Canon Map 491)
      # Target Duration: ~36.2s (~1,086 frames @ 30fps) for part: :all
      # Live Map: Canon Map 491 (Prism Arena — 5x5 Golden Sunburst Medallion at
      #           (12, 10), Altar of the Blessing at (12, 5), 18 Pylons; replaces 186)
      # Canon: story/42_SCRIPT_RUIN_KING.md (R7 "The mirror breach" -> "The challenge").
      # Split at Kneel choice (TODO_QUOTA L77 / 017 L5012):
      #   - part: :arrival   (or play_ruin_aurelius_arrival)   -> Acts I–III ending at "Kneel, mongrel..."
      #                                                           Map 491 event then runs GO_R_KNEEL + :ruin_voss!
      #   - part: :challenge (or play_ruin_aurelius_challenge) -> Refusal step + Act IV into Aurelius battle!
      #   - part: :all       (default)                         -> Full continuous Director's Cut (Acts I–IV)!
      # CRITICAL GUARDRAIL (Reuben): personality only, never Fate powers!
      #   ZERO Gate of Babylon portals | ZERO floating swords/spears/halberds |
      #   ZERO Enkidu-from-portals whips | ONE single gilded Poke Ball | <= 3 emotes!
      #=========================================================================
      def play_ruin_aurelius_arrival(capture_dir: nil, capture_fps: 30)
        return play_ruin_aurelius_dc(capture_dir: capture_dir, capture_fps: capture_fps, part: :arrival)
      end

      def play_ruin_aurelius_challenge(capture_dir: nil, capture_fps: 30)
        return play_ruin_aurelius_dc(capture_dir: capture_dir, capture_fps: capture_fps, part: :challenge)
      end

      def play_ruin_aurelius_dc(capture_dir: nil, capture_fps: 30, part: :all)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        begin
          if part == :all || part == :arrival
            #-------------------------------------------------------------------
            # ACT I (0.0–6.0s) — The Mirror Breach & Slow Sovereign Descent
            #-------------------------------------------------------------------
            eng.transfer_map(491, 12.0, 9.8, hide_player: true)
            # Hide static center-ring actor events by name; KEEP 18 Pylons, Altar, Cradle & Crown!
            hide_map_events_by_name(["Valen", "Voss", "Quent", "Aurelius"])

            eng.set_tone(-44, -44, -30, 48, duration: 0.0)
            eng.letterbox(true, height: 32, duration: 0.0)
            eng.play_bgm("ruin_intro_organ", volume: 82, tag: "ruin_intro_organ")

            # Cast positioned strictly on Canon Map 491 Prism Arena marble & crimson runner (zero pylon clip!)
            eng.spawn_actor(:valen, sheet: "VALEN",    tx: 8.6,  ty: 10.4, dir: :right, is_charset: true)
            eng.spawn_actor(:pc,    sheet: "PLAYER_A", tx: 12.0, ty: 13.8, dir: :up,    is_charset: true)
            eng.spawn_actor(:voss,  sheet: "VOSS",     tx: 13.2, ty: 13.8, dir: :up,    is_charset: true)

            # Camera tilts up to the Altar of the Blessing as the Keystone Cradle flares rich antique gold!
            eng.pan_camera_to(12.0, 7.6, duration: 0.75, ease: :in_out)
            eng.wait(0.60)
            eng.play_se("Anim/HealBell", volume: 88, pitch: 118)
            eng.play_se("Anim/Saint7", volume: 86, pitch: 96)
            eng.flash(color: [255, 224, 132], power: 195, duration: 0.45)
            # Rich antique-gold cathedral tone over Prism Arena marble & 5x5 golden sunburst medallion!
            eng.set_tone(-18, -24, -46, 12, duration: 0.85)

            # Pure-pixel Aureate cathedral light shafts & drifting gold leaf (ZERO portals/swords!)
            [[9.8, 7.2, 0], [12.0, 6.4, 1], [14.2, 7.2, 2]].each_with_index do |(sx, sy, ph), si|
              eng.spawn_vfx(:"gold_shaft_#{si}", sheet: "pf_vfx_ruin_gold_aura", tx: sx, ty: sy,
                            grid: [4, 2], frames: [ph % 4, (ph + 1) % 4, (ph + 2) % 4, (ph + 3) % 4],
                            ticks: [12, 12, 12, 12], loops: :forever,
                            blend: :add, opacity: 96, scale: 1.30, z_layer: :above)
            end
            [[9.2, 9.8, 0], [14.8, 9.8, 2], [12.0, 11.2, 1]].each_with_index do |(mx, my, ph), mi|
              eng.spawn_vfx(:"gold_leaf_#{mi}", sheet: "pf_vfx_ruin_gold_aura", tx: mx, ty: my,
                            grid: [4, 2], frames: [4 + (ph % 4), 4 + ((ph + 1) % 4), 4 + ((ph + 2) % 4), 4 + ((ph + 3) % 4)],
                            ticks: [10, 10, 10, 10], loops: :forever,
                            blend: :add, opacity: 165, scale: 0.96, z_layer: :above)
            end

            # Gilded King Aurelius manifests atop the Altar step and descends slowly onto the arena floor!
            eng.spawn_actor(:aurelius, sheet: "AURELIUS", tx: 12.0, ty: 6.2, dir: :down, is_charset: true)
            eng.wait(0.40)
            eng.actor(:aurelius).move_to(12.0, 8.6, duration: 2.15, walk: true, dir: :down)
            eng.actor(:voss).move_to(13.6, 9.2, duration: 1.75, walk: true, dir: :up)
            eng.pan_camera_to(12.0, 10.0, duration: 2.05, ease: :in_out)
            eng.wait(2.15)
            eng.actor(:voss).set_dir(:left)

            eng.say(:VOSS, :happy, "Your Majesty! Look at what House Aurel built for you! Eighteen locks, calibrated to the splinter. No crude iron: pure current! The god will have nowhere left to—", hold: 0.85)

            #-------------------------------------------------------------------
            # ACT II (6.0–17.2s) — Contempt, Cosmic Air Drop & Physical Voss Toss!
            #   Proposal §3.4: NO Enkidu chains/portals — pure physical gauntlet flick!
            #-------------------------------------------------------------------
            eng.bgm_cut
            eng.actor(:aurelius).set_pose("act_ruin_aurelius_pose", 0) # Arms crossed, imperious royal stance
            eng.play_se("Anim/metal", volume: 82, pitch: 122)          # Hollow tinny knuckle tap on Voss's harness
            eng.wait(0.35)

            # [PF] PROVISIONAL: the King's theme is on hold (Reuben). The tag is Gemini's; 016_Movies.rb maps it
            # to a stand-in until the pick is made.
            eng.play_bgm("ruin_cosmic_air", volume: 86, tag: "ruin_cosmic_air")
            eng.zoom_map(1.24, duration: 0.80, focus: :aurelius, ease: :in_out)
            eng.wait(0.40)

            eng.say(:AURELIUS, :smug, "...That's it?", hold: 0.92)
            eng.say(:AURELIUS, :deadpan, "Three hundred years, and this tin-plated parlour trick is what House Aurel calls ambition?", hold: 0.92)

            # Emote #1 of 3: Voss jolts in shocked disbelief
            eng.actor(:voss).show_emote(:exclaim, duration: 0.50)
            eng.play_se("Exclaim", volume: 80)
            eng.wait(0.25)
            eng.say(:VOSS, :shocked, "My lord? It draws on all eighteen Imprints. I spent thirty years—", hold: 0.72)

            eng.say(:AURELIUS, :angry, "You built a shopkeeper's tower on my drowned roof, wired a clerk's harness out of scraps from my sewers, and crawled to my glass on your knees!", hold: 0.92)
            eng.say(:AURELIUS, :smug, "And they named you for me. \"Aurelian\": heir of Aurelius. A copper coin stamped with the sovereign's face.", hold: 0.92)
            eng.say(:AURELIUS, :neutral, "Know your place, mongrel.", hold: 0.92)

            # Physical gauntlet flick tosses Voss cleanly onto open east arena marble (ZERO portals/chains!)
            eng.zoom_map(1.04, duration: 0.25, ease: :out)
            eng.actor(:aurelius).set_pose("act_ruin_aurelius_pose", 1) # Contemptuous right gauntlet flick
            eng.play_se("Anim/hit", volume: 96, pitch: 88)
            eng.shake(power: 5, duration: 0.30)
            eng.flash(color: [255, 224, 124], power: 130, duration: 0.16)
            eng.actor(:voss).move_to(16.0, 11.2, duration: 0.48, walk: false, arc_h: 20.0, ease: :out)
            eng.wait_for_move(:voss)
            eng.play_se("Anim/Earth3", volume: 78, pitch: 112)
            eng.shake(power: 3, duration: 0.20)
            eng.actor(:voss).tremble(duration: 0.50, amp: 1.5, freq: 44.0)
            eng.wait(0.30)

            eng.say(:VOSS, :panic, "No, Your Majesty, I'm your heir—!", hold: 0.70)
            eng.say(:AURELIUS, :deadpan, "A king has no heirs while he is standing in the room.", hold: 0.85)

            #-------------------------------------------------------------------
            # ACT III (17.2–25.8s) — Sovereign Audience Atop the 5x5 Golden Sunburst!
            #-------------------------------------------------------------------
            eng.actor(:aurelius).restore_charset("AURELIUS", dir: :down)
            eng.actor(:aurelius).move_to(12.0, 10.2, duration: 0.95, walk: true, dir: :down)
            eng.pan_camera_to(12.0, 10.6, duration: 0.95, ease: :in_out)
            eng.wait_for_move(:aurelius)

            # Open gauntleted hand extended directly over the 5x5 golden sunburst medallion!
            eng.actor(:aurelius).set_pose("act_ruin_aurelius_pose", 2)
            eng.zoom_map(1.26, duration: 0.85, focus: [12.0, 11.2], ease: :in_out)
            eng.wait(0.35)

            eng.say(:AURELIUS, :smug, "Now, then. The clerk is out of the way, and the sky is already listening.", hold: 0.92)
            eng.say(:AURELIUS, :neutral, "Every Plate, every crown, every worthy specimen in this land was mine before your grandparents learned to breathe. I am merely collecting interest.", hold: 0.92)
            eng.say(:AURELIUS, :smug, "You walked through twenty-three graves to open my door. A finer errand than any servant I left in the salt.", hold: 0.92)
            eng.wait(0.20)
            eng.say(:AURELIUS, :smug, "Kneel, mongrel. Set that little hoop at my feet, and I will be generous. I am always generous to things that know their station.", hold: 0.92)

            if part == :arrival
              eng.zoom_map(1.0, duration: 0.35, ease: :out)
              eng.letterbox(false, duration: 0.35)
              eng.wait(0.35)
            end
          end

          if part == :challenge
            # Standalone resume directly after the Map 491 Kneel/Refuse & :ruin_voss choices!
            eng.transfer_map(491, 12.0, 10.6, hide_player: true)
            hide_map_events_by_name(["Valen", "Voss", "Quent", "Aurelius"])
            eng.set_tone(-18, -24, -46, 12, duration: 0.0)
            eng.letterbox(true, height: 32, duration: 0.0)
            eng.play_bgm("ruin_cosmic_air", volume: 86, tag: "ruin_cosmic_air")

            [[9.8, 7.2, 0], [12.0, 6.4, 1], [14.2, 7.2, 2]].each_with_index do |(sx, sy, ph), si|
              eng.spawn_vfx(:"gold_shaft_#{si}", sheet: "pf_vfx_ruin_gold_aura", tx: sx, ty: sy,
                            grid: [4, 2], frames: [ph % 4, (ph + 1) % 4, (ph + 2) % 4, (ph + 3) % 4],
                            ticks: [12, 12, 12, 12], loops: :forever,
                            blend: :add, opacity: 96, scale: 1.30, z_layer: :above)
            end
            [[9.2, 9.8, 0], [14.8, 9.8, 2], [12.0, 11.2, 1]].each_with_index do |(mx, my, ph), mi|
              eng.spawn_vfx(:"gold_leaf_#{mi}", sheet: "pf_vfx_ruin_gold_aura", tx: mx, ty: my,
                            grid: [4, 2], frames: [4 + (ph % 4), 4 + ((ph + 1) % 4), 4 + ((ph + 2) % 4), 4 + ((ph + 3) % 4)],
                            ticks: [10, 10, 10, 10], loops: :forever,
                            blend: :add, opacity: 165, scale: 0.96, z_layer: :above)
            end

            eng.spawn_actor(:valen,    sheet: "VALEN",    tx: 8.6,  ty: 10.4, dir: :right, is_charset: true)
            eng.spawn_actor(:aurelius, sheet: "AURELIUS", tx: 12.0, ty: 10.2, dir: :down,  is_charset: true)
            eng.actor(:aurelius).set_pose("act_ruin_aurelius_pose", 2)
            eng.spawn_actor(:pc,       sheet: "PLAYER_A", tx: 12.0, ty: 13.8, dir: :up,    is_charset: true)
            voss_abandoned = (defined?(pfm?) && pfm?(:ruin_voss, :abandon)) rescue false
            if !voss_abandoned
              eng.spawn_actor(:voss, sheet: "VOSS", tx: 16.0, ty: 11.2, dir: :left, is_charset: true)
            end
            eng.zoom_map(1.26, duration: 0.0, focus: [12.0, 11.2])
          end

          if part == :all || part == :challenge
            # Grounded Protagonist refusal: calm steady silence, ONE deliberate step onto sunburst rim!
            eng.wait(0.40)
            eng.actor(:pc).move_to(12.0, 12.6, duration: 0.60, walk: true, dir: :up)
            eng.wait_for_move(:pc)
            eng.play_se("Anim/metal", volume: 80, pitch: 134)

            # Emote #2 of 3: Aurelius pauses a heartbeat in genuine surprise before laughing!
            eng.actor(:aurelius).show_emote(:dots, duration: 0.60)
            eng.wait(0.55)

            #-------------------------------------------------------------------
            # ACT IV (25.8–36.2s) — Earned Amusement, Single Gilded Poke Ball & Challenge!
            #   Proposal §3.6: ZERO Gate of Babylon portals/swords — ONE gilded Poke Ball!
            #-------------------------------------------------------------------
            eng.say(:AURELIUS, :happy, "Ha! Look at those eyes. Not a shred of fear, not a whisper of devotion!", hold: 0.85)

            # Aurelius raises ONE single gilded Poke Ball atop the 5x5 sunburst as the hall inverts royal gold!
            eng.actor(:aurelius).set_pose("act_ruin_aurelius_pose", 3)
            eng.play_se("Anim/Saint7", volume: 94, pitch: 108)
            eng.flash(color: [255, 224, 120], power: 185, duration: 0.38)
            eng.shake(power: 4, duration: 0.34)
            eng.set_tone(-22, -34, -58, 22, duration: 0.65)

            # Extra pure-pixel gold-leaf flakes drifting gently around the golden sunburst (ZERO portals/blades!)
            [[10.2, 9.6, 0], [13.8, 9.6, 1], [10.6, 11.4, 2], [13.4, 11.4, 3]].each_with_index do |(gx, gy, ph), gi|
              eng.spawn_vfx(:"gold_invert_#{gi}", sheet: "pf_vfx_ruin_gold_aura", tx: gx, ty: gy,
                            grid: [4, 2], frames: [4 + (ph % 4), 4 + ((ph + 1) % 4), 4 + ((ph + 2) % 4), 4 + ((ph + 3) % 4)],
                            ticks: [8, 8, 8, 8], loops: :forever,
                            blend: :add, opacity: 195, scale: 1.0, z_layer: :above)
            end

            # Emote #3 of 3: Grounded PC holds rock-steady facing the First Sovereign!
            eng.actor(:pc).show_emote(:double_exclaim, duration: 0.60)
            eng.zoom_map(1.34, duration: 0.80, focus: :aurelius, ease: :in_out)
            eng.wait(0.60)

            eng.say(:AURELIUS, :smug, "Look up, mongrel. Let us see what three hundred years of mortal mediocrity has produced.", hold: 0.82)
            eng.say(:AURELIUS, :neutral, "You mean to unmake the sky? To erase the eighteen Plates I spent a kingdom's blood to claim?", hold: 0.82)
            eng.say(:AURELIUS, :happy, "Hahaha! Audacious! Unforgivable! Utterly magnificent!", hold: 0.82)
            eng.say(:AURELIUS, :angry, "Stand your ground, insolent mongrel! Face the First Sovereign of Aurelia and prove you have the spine to look heaven in the eye!", hold: 1.15)

            eng.wait(0.65)
            eng.zoom_map(1.0, duration: 0.45, ease: :out)
            eng.letterbox(false, duration: 0.45)
            eng.wait(0.45)
          end
        ensure
          cues = eng.cues.dup
          fc   = eng.frames_captured
          eng.dispose
        end
        return { :cues => cues, :frames => fc }
      end
    end
  end
end
