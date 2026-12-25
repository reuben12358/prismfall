#===============================================================================
# Prismfall Cutscenes - 021 Chapter 4 "Both Ways": four live-map scenes (story/23_SCRIPT_CH4.md)
#-------------------------------------------------------------------------------
# Gemini's staging, adopted per beat (gemini_recommends/REVIEW.md, "Chapter 4 story layer"):
#   :CH4_EBBMOUTH_ARRIVAL  160  the river stops on arrival      from wave 4b :CH4_EBB_STOPPED, Act I
#   :CH4_STRIKE_VOTE       167  the strike vote (CH4_STEP 2->3)   from wave 4b :CH4_EBB_STOPPED, Act II
#   :CH4_FROSTWICK_GATE    570  arrival at the East Gate          from wave 5a :CH7_FROSTWICK_HEARTH, Act I
#   :CH4_SLEEPING_WHALE    573  the bard's song                   from wave 5a :CH7_FROSTWICK_HEARTH, Act II
# What changed on install: the words are story/23's, each scene is ONE beat on ONE map (the script splits the
# arrival from Marisol's first meeting, the vote from the night; Frostwick's fishmonger and old woman keep their
# talk pages; 579's Wolfsrime act is not in the script and is not installed), map events are hidden by NAME
# (Gemini's ids shift when a layer adds events), and the Frostwick act is restaged at the East Gate where the
# built huscarl and forester stand. Map events call them through pfm_cutscene (016_Movies.rb) with the same
# lines as text for the fallback (mapgen/layouts/story_ch4.py), so a beat plays once either way.
#===============================================================================
module Prismfall
  module AdvancedAnimations
    # events that would stand in the shot: Gemini's Act I hid the organiser, the surveyor, the gull, Teo's
    # event and the Trials props by id; these are their names (and the Ch4 layer's own actors)
    CH4_EBB_HIDE  = ["Guild organiser", "Meridian surveyor", "Gull", "The Night the Ebb Stopped", "Gorm",
                     "Grant Kiosk P-3NNY/2", "Aria", "Dockworker", "Marisol (eel stall)", "Kestrel (eel stall)"]
    CH4_VOTE_HIDE = ["Striker", "Striker 2", "Miller", "The Strike Vote"]
    CH4_GATE_HIDE = ["Huscarl", "Forester", "Fishmonger"]
    CH4_INN_HIDE  = ["Bard", "Halvard (inn)", "Brannagh (inn)", "Guest", "Ingrith", "Sister Maelon", "Brenna and Sigvald"]

    class << self
      # hides the named events on the scene's map for the scene (the session restore re-sets the map)
      def ch4_hide(names)
        return if !$game_map
        $game_map.events.each_value { |ev| ev.transparent = true if names.include?(ev.name) }
      end

      def ch4_river_flow(eng, tag, spots)
        spots.each_with_index do |(tx, ty), i|
          eng.spawn_vfx(:"#{tag}_#{i}", sheet: "Graphics/Pictures/vfx_ebb_tide_current",
                        tx: tx, ty: ty, grid: [4, 2], frames: (i.even? ? [0, 1, 2, 3] : [2, 3, 0, 1]),
                        ticks: [5, 5, 5, 5], loops: :forever, blend: :add, opacity: (i.even? ? 185 : 155),
                        scale: 0.90, z_layer: :above)
        end
      end

      def ch4_river_still(eng, tag, spots)
        spots.each_with_index do |(tx, ty), i|
          eng.spawn_vfx(:"#{tag}_#{i}", sheet: "Graphics/Pictures/vfx_ebb_tide_current",
                        tx: tx, ty: ty, grid: [4, 2], frames: (i.even? ? [4, 5, 6, 7] : [6, 7, 4, 5]),
                        ticks: [16, 16, 16, 16], loops: :forever, blend: :add, opacity: 175,
                        scale: 0.95, z_layer: :above)
        end
      end

      def ch4_stop_all(eng, tag, n)
        n.times { |i| eng.stop_vfx(:"#{tag}_#{i}") }
      end

      #=========================================================================
      # 160 Ebbmouth, arrival (CH4_STEP 1): fog, gulls, the Ebb running fast; then it stops. 90 frames.
      #=========================================================================
      def play_ch4_ebbmouth_arrival(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        mill = [[32.5, 35.1], [32.5, 37.2]]
        begin
          eng.transfer_map(160, 36.0, 42.0, hide_player: true)               # over the harbour mouth
          ch4_hide(CH4_EBB_HIDE)
          eng.set_tone(-12, -10, 2, 34, duration: 0.0)                       # fog off the sea
          eng.letterbox(true, height: 32, duration: 0.0)
          eng.play_bgm("Lerucean Town", volume: 76, tag: "ch4_ebbmouth")
          ch4_river_flow(eng, :ebb, mill)
          eng.spawn_actor(:pc,      sheet: "PLAYER_A",          tx: 37.0, ty: 29.0, dir: :left, is_charset: true)
          eng.spawn_actor(:dock,    sheet: "trainer_SAILOR",    tx: 37.0, ty: 33.0, dir: :left, is_charset: true)
          eng.spawn_actor(:wingull, sheet: "Followers/WINGULL", tx: 36.0, ty: 32.0, dir: :left, is_charset: true)
          eng.play_cry(:WINGULL, volume: 70)
          # stilt houses, canals, the union halls; the river running fast toward the harbour
          eng.pan_camera_to(34.2, 32.4, duration: 2.6, ease: :in_out)
          eng.wait(1.2)
          eng.set_tone(-6, -4, 4, 8, duration: 1.2)
          eng.actor(:pc).move_to(36.0, 29.0, duration: 0.42, walk: true, dir: :left)
          eng.wait_for_move(:pc)
          eng.actor(:pc).move_to(36.0, 30.0, duration: 0.42, walk: true, dir: :down)
          eng.wait_for_move(:pc)
          eng.actor(:pc).set_dir(:left)
          eng.actor(:dock).crouch_to(3.0, duration: 0.30)                     # lifting a crate
          eng.wait(0.6)

          # Then it stops. The river's noise cuts out; every wheel freezes mid-turn; nobody moves. WAIT 90.
          eng.bgm_cut
          eng.play_se("Ring Glass Harmonic", volume: 68, pitch: 82)
          eng.set_tone(-20, -14, 12, 34, duration: 0.45)
          ch4_stop_all(eng, :ebb, mill.length)
          ch4_river_still(eng, :ebb_still, mill)
          eng.actor(:dock).show_emote(:exclaim, duration: 0.55)
          eng.zoom_map(1.10, duration: 0.85, focus: [34.2, 32.2], ease: :in_out)
          eng.wait(2.25)

          # the river comes back with a slap against the pilings; the wheels lurch and turn
          eng.play_se("Impact Hitstop Boom", volume: 78, pitch: 88)
          eng.play_se("Anim/Water5", volume: 82, pitch: 94)
          eng.shake(power: 4, duration: 0.30)
          eng.set_tone(-6, -4, 4, 8, duration: 0.50)
          ch4_stop_all(eng, :ebb_still, mill.length)
          ch4_river_flow(eng, :ebb, mill)
          eng.zoom_map(1.0, duration: 0.45, ease: :out)
          eng.actor(:dock).crouch_to(0.0, duration: 0.35)                     # breathes out, puts the crate down
          eng.wait(0.55)
          eng.play_bgm("Lerucean Town", volume: 72, tag: "ch4_ebbmouth")
          eng.say(nil, :neutral, "Forty seconds. That's the longest this week.", hold: 0.85, name: "Dockworker")
          eng.say(nil, :neutral, "Welcome to Ebbmouth. The river runs both ways.", hold: 0.80, name: "Dockworker")
          eng.say(nil, :neutral, "Lately it can't decide.", hold: 0.62, name: "Dockworker")
          eng.wait(0.35)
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
      # 167 the Mill Quay at dusk: "The Strike Vote" (CH4_STEP 2 -> 3)
      #=========================================================================
      def play_ch4_strike_vote(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        wheels = [[32.0, 17.4], [32.0, 22.4]]
        begin
          eng.transfer_map(167, 26.8, 18.8, hide_player: true)
          ch4_hide(CH4_VOTE_HIDE)
          eng.set_tone(-14, -10, 6, 14, duration: 0.0)                       # dusk
          eng.letterbox(true, height: 32, duration: 0.0)
          ch4_river_flow(eng, :mq, wheels)
          eng.spawn_actor(:marisol,   sheet: "MARISOL",           tx: 27.0, ty: 19.0, dir: :left,  is_charset: true)
          eng.spawn_actor(:teo,       sheet: "TEO",               tx: 30.0, ty: 17.0, dir: :left,  is_charset: true)
          eng.spawn_actor(:pc,        sheet: "PLAYER_A",          tx: 25.0, ty: 19.0, dir: :right, is_charset: true)
          eng.spawn_actor(:mrs_reyes, sheet: "NPC 14",            tx: 24.0, ty: 18.0, dir: :right, is_charset: true)
          eng.spawn_actor(:w1,        sheet: "NPC 21",            tx: 23.0, ty: 18.0, dir: :right, is_charset: true)
          eng.spawn_actor(:w2,        sheet: "trainer_FISHERMAN", tx: 23.0, ty: 20.0, dir: :right, is_charset: true)
          eng.spawn_actor(:w3,        sheet: "NPC 27",            tx: 24.0, ty: 20.0, dir: :right, is_charset: true)
          eng.spawn_actor(:w4,        sheet: "NPC 25",            tx: 26.0, ty: 17.0, dir: :down,  is_charset: true)
          eng.actor(:marisol).crouch_to(-6.0, duration: 0.0)                  # up on her eel barrel
          # BGM fades out. The Guild bell, three slow strokes.
          eng.bgm_fade(0.8)
          eng.wait(0.6)
          3.times { eng.play_se("Anim/HealBell", volume: 84, pitch: 60); eng.wait(0.9) }
          eng.say(:MARISOL, :neutral, "Right. Shut up. Thank you.", hold: 0.70)
          eng.say(:MARISOL, :neutral, "The Thane wants a levy on the catch.", hold: 0.75)
          eng.say(:MARISOL, :neutral, "The Directorate wants a third of the mill crews gone by spring.", hold: 0.80)
          eng.say(:MARISOL, :angry, "The river stopped forty seconds this morning, and the Lattice man says that's \"within tolerance\".", hold: 0.86)
          eng.say(:MARISOL, :neutral, "I've a motion to strike. I've a motion not to.", hold: 0.75)
          eng.say(:MARISOL, :neutral, "I'll hear both and then we'll vote like people, not gulls.", hold: 0.80)
          eng.actor(:teo).hop(height: 6, duration: 0.24)
          eng.say(nil, :neutral, "Ask her who pays the Warden's lamp oil!", hold: 0.75, name: "Young Man on the Wheel")
          eng.play_se("Crowd cheer", volume: 50, pitch: 80)                   # laughter; some of it isn't kind
          eng.actor(:w1).hop(height: 4, duration: 0.2)
          eng.wait(0.5)
          eng.actor(:marisol).set_dir(:right)
          eng.say(:MARISOL, :angry, "The Directorate pays for every lamp on this quay, Teo, yours included, and you know it.", hold: 0.86)
          eng.say(:TEO, :smug, "Then turn yours off, sis. I have.", hold: 0.75)
          eng.actor(:teo).set_dir(:down)                                     # to the crowd
          eng.actor(:teo).hop(height: 10, duration: 0.28)
          eng.say(:TEO, :smug, "They take the river at night! Every night!", hold: 0.75)
          eng.say(:TEO, :smug, "You sleep and the Ebb stops and in the morning it's \"within tolerance\"!", hold: 0.82)
          eng.say(:TEO, :angry, "Strike! Strike or drown!", hold: 0.70)
          eng.play_se("Crowd cheer", volume: 76, pitch: 100)                  # half the quay cheers
          eng.actor(:w1).hop(height: 8, duration: 0.26)
          eng.actor(:w3).hop(height: 8, duration: 0.26)
          eng.actor(:w2).set_dir(:down)                                      # the other half looks at its boots
          eng.actor(:w4).set_dir(:down)
          eng.wait(0.7)
          eng.actor(:mrs_reyes).move_to(24.0, 17.0, duration: 0.40, walk: true, dir: :up)
          eng.wait_for_move(:mrs_reyes)
          eng.actor(:mrs_reyes).set_dir(:right)
          eng.say(nil, :neutral, "TEODOR. Come down off that wheel.", hold: 0.75, name: "Mrs Reyes")
          eng.say(nil, :neutral, "You'll fall in like your father.", hold: 0.80, name: "Mrs Reyes")
          eng.actor(:teo).set_dir(:left)
          eng.actor(:teo).show_emote(:sweat, duration: 0.60)
          eng.say(:TEO, :neutral, "...Hi, Ma.", hold: 0.62)

          # The river stutters. The great wheel stops dead. Two hundred people hold their breath. WAIT 60.
          eng.bgm_cut
          eng.play_se("Void Eat Bass Implosion", volume: 72, pitch: 90)
          eng.play_se("Ring Glass Harmonic", volume: 72, pitch: 76)
          eng.set_tone(-24, -18, 12, 42, duration: 0.50)
          ch4_stop_all(eng, :mq, wheels.length)
          ch4_river_still(eng, :mq_still, wheels)
          [:marisol, :w1, :w2, :w3, :w4, :mrs_reyes].each { |a| eng.actor(a).set_dir(:right) }
          eng.zoom_map(1.10, duration: 0.90, focus: [27.8, 18.4], ease: :in_out)
          eng.wait(1.5)
          # the slap of the river coming back; the wheel lurches on
          eng.play_se("Impact Hitstop Boom", volume: 82, pitch: 86)
          eng.play_se("Anim/Water5", volume: 86, pitch: 90)
          eng.shake(power: 5, duration: 0.34)
          eng.set_tone(-14, -10, 6, 14, duration: 0.55)
          ch4_stop_all(eng, :mq_still, wheels.length)
          ch4_river_flow(eng, :mq, wheels)
          eng.zoom_map(1.06, duration: 0.55, focus: [26.8, 18.8], ease: :out)
          eng.wait(0.55)
          eng.actor(:marisol).set_dir(:left)
          eng.actor(:marisol).show_emote(:dots, duration: 0.72)
          eng.play_bgm("Mood - Tension", volume: 70, tag: "ch4_ebb_aftermath")
          eng.say(:MARISOL, :sad, "One minute. That's a minute now.", hold: 0.75)
          eng.say(:MARISOL, :neutral, "We don't vote in the dark.", hold: 0.70)
          eng.say(:MARISOL, :neutral, "Every hall votes at first light, the way we always have.", hold: 0.80)
          eng.say(:MARISOL, :neutral, "Go home. Kiss somebody. Count your nets.", hold: 0.80)

          # the crowd breaks up, muttering
          eng.actor(:marisol).crouch_to(0.0, duration: 0.25)                  # down off the barrel
          eng.actor(:w1).move_to(19.0, 18.0, duration: 1.2, walk: true, dir: :left)
          eng.actor(:w2).move_to(19.0, 20.0, duration: 1.3, walk: true, dir: :left)
          eng.actor(:w3).move_to(24.0, 24.0, duration: 1.3, walk: true, dir: :down)
          eng.actor(:w4).move_to(22.0, 17.0, duration: 1.1, walk: true, dir: :left)
          eng.actor(:mrs_reyes).move_to(20.0, 17.0, duration: 1.4, walk: true, dir: :left)
          # Teo drops down off the wheel, lands like a cat, and walks straight up to you
          eng.actor(:teo).move_to(30.0, 19.0, duration: 0.40, walk: false, dir: :down, arc_h: 14.0)
          eng.wait_for_move(:teo)
          eng.actor(:teo).move_to(30.0, 20.0, duration: 0.30, walk: true, dir: :down)
          eng.wait_for_move(:teo)
          eng.actor(:teo).move_to(26.0, 20.0, duration: 1.00, walk: true, dir: :left)
          eng.wait_for_move(:teo)
          eng.actor(:teo).move_to(26.0, 19.0, duration: 0.30, walk: true, dir: :up)
          eng.wait_for_move(:teo)
          eng.actor(:teo).set_dir(:left)
          eng.actor(:pc).set_dir(:right)
          [:w1, :w2, :w3, :w4, :mrs_reyes].each { |a| eng.remove_actor(a) }
          eng.say(:TEO, :happy, "You're the ferry kid. The null one.", hold: 0.75)
          eng.say(:TEO, :happy, "Yes, I know; the fishwives here write to the fishwives in Saltmere.", hold: 0.80)
          eng.say(:TEO, :happy, "Teo. Teo Reyes. The disaster in the family.", hold: 0.75)
          eng.say(:TEO, :happy, "Free lesson, since you came all this way.", hold: 0.75)
          eng.say(:TEO, :neutral, "The Ebb runs in on the morning tide and out at night. Three hundred years.", hold: 0.85)
          eng.say(:TEO, :neutral, "My da set his watch by it.", hold: 0.70)
          eng.say(:TEO, :angry, "Now it stops when the Directorate gets thirsty. Count it with me next time.", hold: 0.85)
          eng.say(:TEO, :angry, "One. Two. It's always on the hour. Rivers don't wear watches.", hold: 0.85)
          eng.say(:TEO, :happy, "Don't tell my sister I was charming.", hold: 0.70)
          eng.say(:TEO, :happy, "She thinks I'm a lost cause. It's the one thing we agree on.", hold: 0.80)
          # he jogs off up the quay into the dusk, toward the river mouth; he doesn't go home
          eng.actor(:teo).move_to(26.0, 22.0, duration: 0.55, walk: true, dir: :down)
          eng.wait_for_move(:teo)
          eng.actor(:teo).move_to(26.0, 27.0, duration: 1.00, walk: true, dir: :down)
          eng.actor(:marisol).set_dir(:down)
          eng.wait_for_move(:teo)
          eng.remove_actor(:teo)
          eng.say(:MARISOL, :sad, "He's nineteen. He thinks shouting is a plan.", hold: 0.78)
          eng.actor(:marisol).set_dir(:left)
          eng.say(:MARISOL, :neutral, "Gym's open at first light, after the vote.", hold: 0.75)
          eng.say(:MARISOL, :neutral, "Get some sleep, kid. There's a bed at the Center.", hold: 0.80)
          eng.wait(0.40)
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
      # 570 Frostwick, first entry by the East Gate (once)
      #=========================================================================
      def play_ch4_frostwick_gate(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        begin
          eng.transfer_map(570, 24.0, 22.0, hide_player: true)
          ch4_hide(CH4_GATE_HIDE)
          eng.set_tone(-10, -4, 14, 6, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.0)
          eng.play_bgm("Town - Isenmar", volume: 76, tag: "ch4_frostwick")
          # six giant trees glazed in clear ice; turf-roofed longhouses; the frozen brook; the silk curtains
          [[19.0, 20.8, 0], [24.0, 21.4, 2], [29.0, 20.8, 1], [21.5, 23.8, 3], [27.0, 23.8, 0],
           [49.5, 23.0, 1], [54.0, 24.5, 2]].each_with_index do |(sx, sy, ph), si|
            eng.spawn_vfx(:"fw_snow_#{si}", sheet: "Graphics/Pictures/vfx_w5a_frostwick_snow",
                          tx: sx, ty: sy, grid: [4, 2], frames: [ph % 4, (ph + 1) % 4, (ph + 2) % 4, (ph + 3) % 4],
                          ticks: [6, 6, 6, 6], loops: :forever, blend: :normal, untoned: true,
                          opacity: 215, scale: 0.96, z_layer: :above)
          end
          eng.spawn_actor(:huscarl,  sheet: "trainer_ISENMAR_HIRDMAN", tx: 57.0, ty: 26.0, dir: :left, is_charset: true)
          eng.spawn_actor(:forester, sheet: "trainer_THORNWATCH",      tx: 56.0, ty: 23.0, dir: :left, is_charset: true)
          eng.play_se("Anim/Silverwind", volume: 58, pitch: 88)
          eng.wait(1.4)
          eng.pan_camera_to(52.0, 24.5, duration: 3.2, ease: :in_out)          # across the square to the gate
          eng.wait(3.2)
          eng.spawn_actor(:pc, sheet: "PLAYER_A", tx: 60.0, ty: 25.0, dir: :left, is_charset: true)
          eng.actor(:pc).move_to(56.0, 25.0, duration: 1.40, walk: true, dir: :left)
          eng.wait(0.7)
          eng.actor(:huscarl).set_dir(:up)
          eng.actor(:forester).set_dir(:down)
          eng.wait_for_move(:pc)
          eng.actor(:pc).set_dir(:down)
          eng.actor(:huscarl).show_emote(:dots, duration: 0.60)
          eng.say(nil, :neutral, "Wipe your boots. Declare any honey.", hold: 0.72, name: "Huscarl at the gate")
          eng.actor(:pc).set_dir(:up)
          eng.say(nil, :neutral, "He means welcome. We both mean welcome.", hold: 0.75, name: "Forester at the gate")
          eng.say(nil, :neutral, "We just say it in two languages and neither of them is \"welcome\".", hold: 0.86, name: "Forester at the gate")
          eng.wait(0.40)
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
      # 573 the Two Hearths: the bard by the Isenmar hearth sings the Sleeping Whale (talk)
      #=========================================================================
      def play_ch4_sleeping_whale(capture_dir: nil, capture_fps: 30)
        eng = Engine.new(capture_dir: capture_dir, capture_fps: capture_fps)
        begin
          eng.transfer_map(573, 17.5, 7.6, hide_player: true)
          ch4_hide(CH4_INN_HIDE)
          eng.set_tone(12, 4, -10, 0, duration: 0.0)
          eng.letterbox(true, height: 32, duration: 0.0)
          eng.zoom_map(1.32, duration: 0.0, focus: :center)
          # hearth embers in the west applewood and the east whale-oil fireplaces
          eng.spawn_vfx(:hearth_west, sheet: "Graphics/Pictures/vfx_w5a_frostwick_snow", tx: 6.0, ty: 4.7, grid: [4, 2],
                        frames: [4, 5, 6, 7], ticks: [7, 7, 7, 7], loops: :forever, blend: :add, opacity: 210,
                        scale: 0.72, z_layer: :above)
          eng.spawn_vfx(:hearth_east, sheet: "Graphics/Pictures/vfx_w5a_frostwick_snow", tx: 20.0, ty: 4.7, grid: [4, 2],
                        frames: [6, 7, 4, 5], ticks: [7, 7, 7, 7], loops: :forever, blend: :add, opacity: 210,
                        scale: 0.72, z_layer: :above)
          eng.spawn_actor(:halvard, sheet: "NPC 21",   tx: 20.0, ty: 7.0, dir: :left,  is_charset: true)
          eng.spawn_actor(:bard,    sheet: "NPC 10",   tx: 18.0, ty: 8.0, dir: :left,  is_charset: true)
          eng.spawn_actor(:pc,      sheet: "PLAYER_A", tx: 16.0, ty: 8.0, dir: :right, is_charset: true)
          eng.wait(0.35)
          eng.say(nil, :neutral, "A song for the stranger?", hold: 0.70, name: "Bard")
          eng.say(nil, :neutral, "It's the only one I know all the way through. Everybody in Isenmar does.", hold: 0.85, name: "Bard")
          eng.bgm_fade(0.55)
          eng.actor(:bard).show_emote(:music, duration: 0.72)
          eng.play_se("Ring Glass Harmonic", volume: 66, pitch: 68)
          eng.set_tone(-10, -8, 12, 16, duration: 0.70)
          eng.play_bgm("Radio - Lullaby", volume: 70, tag: "ch4_sleeping_whale")
          eng.wait(0.5)
          eng.say(nil, :neutral, "♪ Sleep, old whale, under the ice.\nWe salted the sea, and we've paid the price. ♪", hold: 0.95, name: "Bard")
          eng.zoom_map(1.38, duration: 0.75, focus: :center, ease: :in_out)
          eng.say(nil, :neutral, "♪ Keep your eyes shut and your great heart slow,\nfor the day you wake, all the ice will go. ♪", hold: 0.95, name: "Bard")
          eng.wait(0.4)
          eng.actor(:halvard).set_dir(:down)
          eng.say(nil, :neutral, "My gran said the frozen sea's a blanket, and there's something asleep under it.", hold: 0.85, name: "Bard")
          eng.say(nil, :neutral, "When the whale wakes, the sea remembers it's a sea.", hold: 0.80, name: "Bard")
          eng.say(nil, :neutral, "The southerners think it's a lullaby.", hold: 0.70, name: "Bard")
          eng.say(nil, :neutral, "It's a warning. We just sing it gently.", hold: 0.80, name: "Bard")
          eng.bgm_fade(0.45)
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
    end
  end
end
