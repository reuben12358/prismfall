#===============================================================================
# Prismfall Maps - 026 Cragholm, Chapter 14 "The Deep Seams" (mapgen/ruby/026_Cragholm.rb, copied by build.py)
#-------------------------------------------------------------------------------
# story/33_SCRIPT_CH14.md; the events are mapgen/layouts/story_ch14.py on Gemini's Cragholm maps (360-374) and
# Duneholt (200-214). Stage directions with no tile art, drawn in code (no art file). All of them soften under
# Prismfall::Cutscene.photosensitive? (no white frames, no bright pulses).
#   pfm_scene_part(:QUEST, :scene, n)  plays part n of a Trials quest scene: the top-level entries between its n-th and
#                                      (n+1)-th narration line (a bare String). The narration lines are the scene's
#                                      stage directions; the map event plays them in between as staging, so the quest's
#                                      words stay in one place (plugins/Prismfall Trials). Part 0 starts the scene and
#                                      the last part ends it (the quest's own bookkeeping, then the map refreshes).
#   pfm_ring_sings(who = :player)      RD-1 "The Ring Sings" (story/13_CUTSCENES.md), shots 1-2: the gold band drops into
#                                      the palm and settles; the colourless chip breaks the lamplight into eighteen
#                                      thin colours and gathers them back to clear, under one sustained glass note
#   pfm_ring_answers                   RD-1 shot 3: one colourless star-pulse under the coat (the scar), the room
#                                      desaturates and comes back, every lamp in the room flares at once
#   pfm_lamps_out(n = 8, gap = 0.22)   the raid: the gallery lamps go out one after another, all the way down
#   pfm_ch14_shaft                     the lift-shaft tag battle: PC + Thistle (partner version 14) vs Pruitt and Vance
#                                      (:CAVE); true on a win. The partner is always deregistered.
#   pfm_selfsw(name, ch, on)           a self switch of another event on this map, by name
#===============================================================================
module PrismfallCragholm
  V_STEP = 135

  module_function

  def safe?; return defined?(PrismfallStaging) && PrismfallStaging.safe?; end

  def tick(secs)
    t0 = System.uptime
    until System.uptime - t0 >= secs
      yield((System.uptime - t0) / secs) if block_given?
      Graphics.update
      Input.update
      pbUpdateSceneMap
    end
  end

  def viewport
    if !@vp || @vp.disposed?
      @vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @vp.z = 99980                                       # over the map and its pictures, under the message box
    end
    return @vp
  end

  # --- Trials scenes in parts -------------------------------------------------------------------------------------
  def scene_parts(quest, scene)
    q = Prismfall::Trials.get(quest)
    list = (q && q[:scenes]) ? (q[:scenes][scene] || []) : []
    parts = [[]]
    list.each { |e| e.is_a?(String) ? parts.push([]) : parts.last.push(e) }
    return parts
  end

  def scene_part(quest, scene, n)
    parts = scene_parts(quest, scene)
    @ctx = { :quest => quest, :scene => scene, :result => nil, :depth => 0 } if n == 0 || !@ctx
    begin
      Prismfall::Trials::Script.exec(parts[n] || [], @ctx)
    rescue Prismfall::Trials::Script::Halt
    end
    if n >= parts.length - 1
      @ctx = nil
      Prismfall::Trials.refresh_map if Prismfall::Trials.respond_to?(:refresh_map)
    end
    return true
  end

  # --- RD-1 ---------------------------------------------------------------------------------------------------------
  HUES = (0...18).map do |i|                     # eighteen thin colours round the wheel
    h = i / 18.0
    k = ->(n) { v = (n + h * 6) % 6; 255 * (1 - [[[v, 4 - v].min, 1].min, 0].max) }
    [k.call(5).round, k.call(3).round, k.call(1).round]
  end

  def anchor(who)
    ch = (who == :player) ? $game_player : PrismfallStaging.char(who)
    ch ||= $game_player
    return [ch.screen_x, ch.screen_y - 20]
  end

  def ring_sings(who = :player)
    x, y = anchor(who)
    band = Sprite.new(viewport)                           # shot 1: the gold band drops into the palm and settles
    band.bitmap = Bitmap.new(10, 10)
    band.bitmap.fill_rect(1, 3, 8, 4, Color.new(232, 190, 70))
    band.bitmap.fill_rect(3, 4, 4, 2, Color.new(0, 0, 0, 0))
    band.bitmap.fill_rect(4, 1, 2, 3, Color.new(236, 240, 248))      # the chip with no colour at all
    band.ox = 5; band.oy = 5
    band.x = x; band.zoom_x = band.zoom_y = 2
    tick(0.6) { |k| band.y = y - 50 + (50 * k * k) }
    band.y = y
    tick(0.2) { |k| band.y = y - (k < 0.5 ? 4 * k : 4 * (1 - k)) }
    tick(0.3)
    rays = []                                             # shot 2: the chip breaks the lamplight into eighteen colours
    if !safe?
      HUES.each_with_index do |(r, g, b), i|
        s = Sprite.new(viewport)
        s.bitmap = Bitmap.new(2, 64)
        s.bitmap.fill_rect(0, 0, 2, 64, Color.new(r, g, b, 200))
        s.ox = 1; s.oy = 64
        s.x = x; s.y = y
        s.angle = i * 20
        s.zoom_y = 0
        rays << s
      end
    end
    pbSEPlay("Ring Glass Harmonic", 90, 100) rescue nil   # one sustained glass note
    tick(1.0) { |k| rays.each { |s| s.zoom_y = k; s.opacity = 255 } }
    tick(0.4)
    tick(1.0) { |k| rays.each { |s| s.zoom_y = 1 - k } }  # ...and gathers them back to clear
    rays.each { |s| s.bitmap.dispose; s.dispose }
    tick(0.3)
    tick(0.4) { |k| band.opacity = 255 * (1 - k) }
    band.bitmap.dispose; band.dispose
    return true
  end

  def ring_answers
    pfm_scar(1) if defined?(pfm_scar)                     # one colourless star-pulse under the coat
    $game_screen.start_tone_change(Tone.new(0, 0, 0, 77), 10)          # the room desaturates 30% ...
    tick(0.6)
    if safe?
      $game_screen.start_tone_change(Tone.new(30, 18, 0, 20), 8)
    else
      $game_screen.start_flash(Color.new(255, 214, 140, 150), 16)       # every lamp in the room flares at once
    end
    pbSEPlay("Anim/Fire1", 50, 140) rescue nil
    tick(0.5)
    $game_screen.start_tone_change(PrismfallStaging.map_tone, 20)      # ... and back
    tick(1.0)
    return true
  end

  # --- the raid -----------------------------------------------------------------------------------------------------
  def lamps_out(n, gap)
    base = PrismfallStaging.map_tone
    n.times do |i|
      pbSEPlay("Mining ping", 45, 60 + i * 3) rescue nil
      k = (i + 1).to_f / n
      $game_screen.start_tone_change(Tone.new(base.red - 70 * k, base.green - 70 * k, base.blue - 50 * k, base.gray + 20 * k), 4)
      tick(gap)
    end
    return true
  end

  def shaft
    Prismfall.set_field_rule(:CAVE) if defined?(Prismfall) && Prismfall.respond_to?(:set_field_rule)
    pbRegisterPartner(:HOLLOW_THISTLE, "Thistle", 14)
    won = false
    begin
      won = TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Pruitt", :MERIDIAN_DIRECTORATE, "Vance") ? true : false
    ensure
      pbDeregisterPartner rescue nil
    end
    return won
  end
end

def pfm_scene_part(quest, scene, n); return PrismfallCragholm.scene_part(quest, scene, n); end
def pfm_ring_sings(who = :player);   return PrismfallCragholm.ring_sings(who);             end
def pfm_ring_answers;                return PrismfallCragholm.ring_answers;                end
def pfm_lamps_out(n = 8, gap = 0.22); return PrismfallCragholm.lamps_out(n, gap);         end
def pfm_ch14_shaft;                  return PrismfallCragholm.shaft;                       end

def pfm_selfsw(name, ch = "A", on = true)
  ev = PrismfallStaging.char(name)
  return false if !ev || !ev.respond_to?(:id) || ev == $game_player
  $game_self_switches[[$game_map.map_id, ev.id, ch]] = on
  $game_map.need_refresh = true
  return true
end

# The deep seams by night: the raid (CH14_STEP 9, before CH14_RAID_DONE) runs in the dark the lamps left behind.
if defined?(PrismfallStaging) && PrismfallStaging.respond_to?(:tone_rule)
  PrismfallStaging.tone_rule do
    if $game_map && $game_variables && $game_switches && $game_map.map_id == 363 &&
       $game_variables[PrismfallCragholm::V_STEP].to_i == 9 && !$game_switches[139]
      next Tone.new(-80, -82, -60, 30)
    end
    next nil
  end
end
