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
#   pfm_lamps_shot(n = 5)              785 the Darkglass gallery: a trooper shoots the work-lamps out one after another;
#                                      the crystal goes dark, and in the dark it starts to hum
#   pfm_ch14_marchetti                 Marchetti, version 1, single, :DARK_CRYSTAL; true on a win (a loss whites out)
#   pfm_dark(on)                       the gallery's dark, set again after the battle / lifted when the troopers go
#   pfm_sponsor_ship(phase)            781 Hindmoor: :in the shadow, then the Meridian airship low overhead, its banner
#                                      in letters a storey high (it stays up for the next line); :out it drones north
#                                      into the fog; :fog the fog closes behind it
#   pfm_sink(name, secs = 4.0)         783: the red rock closes over Groudon and it sinks into the floor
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

  # --- 785 the Darkglass gallery ----------------------------------------------------------------------------------
  DARK = [-96, -98, -70, 40]

  def lamps_shot(n)
    base = PrismfallStaging.map_tone
    n.times do |i|
      pbSEPlay("Glass Shatter Burst", 80, 105 + (i * 7)) rescue nil
      PrismfallStaging.flash(255, 236, 190, 3, 130)
      k = (i + 1).to_f / n
      $game_screen.start_tone_change(Tone.new(base.red + ((DARK[0] - base.red) * k), base.green + ((DARK[1] - base.green) * k),
                                              base.blue + ((DARK[2] - base.blue) * k), base.gray + ((DARK[3] - base.gray) * k)), 6)
      tick(0.45)
    end
    tick(0.5)
    3.times do |i|                                        # in the dark, it starts to hum
      pbSEPlay("Ring Glass Harmonic", 45 + (i * 15), 45) rescue nil
      $game_screen.start_flash(Color.new(120, 60, 180, 50 + (i * 20)), 16)
      tick(0.6)
    end
    return true
  end

  def dark(on)
    t = on ? Tone.new(*DARK) : PrismfallStaging.map_tone
    $game_screen.start_tone_change(t, on ? 1 : 40)
    return true
  end

  def marchetti
    Prismfall.set_field_rule(:DARK_CRYSTAL) if defined?(Prismfall) && Prismfall.respond_to?(:set_field_rule)
    setBattleRule("single")
    return TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 1) ? true : false
  end

  # --- 783 the glyph chamber --------------------------------------------------------------------------------------
  def sink(name, secs)
    ev = PrismfallStaging.char(name)
    return false if !ev || ev == $game_player
    ev.through = true
    pbSEPlay("Anim/Earth4", 70, 50) rescue nil
    PrismfallStaging.shake(2, 8, (secs * 20).round)
    o0 = ev.opacity
    tick(secs) { |k| ev.opacity = (o0 * (1.0 - k)).round }
    ev.opacity = 0
    return true
  end

  # --- 781 Hindmoor: the sponsor ship -----------------------------------------------------------------------------
  SHIP_LINES = ["FELLOWSHIP CHAMPION SERIES", "PROUDLY SPONSORING KESTREL VANE"]

  def ship_bitmap
    return Bitmap.new("Graphics/Pictures/pf_meridian_airship")
  rescue StandardError
    b = Bitmap.new(512, 256)                              # no art: a plain white envelope and a gold sun
    b.fill_rect(40, 70, 432, 110, Color.new(236, 236, 228))
    b.fill_rect(236, 105, 40, 40, Color.new(232, 190, 60))
    return b
  end

  # phase :in   the shadow goes over you, then the ship comes in low and fills the sky (it stays up for the next line)
  #       :out  it drones on north into the fog
  #       :fog  the fog closes behind it
  def sponsor_ship(phase, secs = 4.5)
    w = Graphics.width
    h = Graphics.height
    case phase
    when :in
      ship_dispose
      vp = viewport
      ship = Sprite.new(vp)
      ship.bitmap = ship_bitmap
      sw = ship.bitmap.width
      ban = Sprite.new(vp)                                # on its side, in letters a storey high
      ban.bitmap = Bitmap.new(sw, 72)
      ban.bitmap.fill_rect(0, 0, sw, 72, Color.new(240, 238, 228, 235))
      ban.bitmap.fill_rect(0, 0, sw, 4, Color.new(214, 170, 52))
      ban.bitmap.fill_rect(0, 68, sw, 4, Color.new(214, 170, 52))
      pbSetSystemFont(ban.bitmap) rescue nil
      ban.bitmap.font.bold = true
      ban.bitmap.font.size = 24
      ban.bitmap.font.color = Color.new(40, 44, 78)
      SHIP_LINES.each_with_index { |t, i| ban.bitmap.draw_text(0, 6 + (i * 30), sw, 30, t, 1) }
      shade = Sprite.new(Spriteset_Map.viewport)          # the shadow goes over you first
      shade.bitmap = Bitmap.new(sw, 150)
      150.times do |y|
        a = (110 * Math.sin(Math::PI * y / 150.0)).round
        shade.bitmap.fill_rect(0, y, sw, 1, Color.new(30, 30, 40, a)) if a > 0
      end
      shade.z = 8999
      @ship = [ship, ban, shade, sw]
      ship_place(0.0)
      ship_fly(0.0, 0.5, secs)
    when :out
      return false if !@ship
      ship_fly(0.5, 1.0, secs)
      ship_dispose
    when :fog
      ship_dispose
      base = PrismfallStaging.map_tone
      pbSEPlay("Anim/Wind1", 70, 60) rescue nil
      $game_screen.start_tone_change(Tone.new(base.red + 40, base.green + 40, base.blue + 48, [base.gray + 90, 255].min), 30)
      tick(2.0)
      $game_screen.start_tone_change(base, 40)
      tick(1.6)
    end
    return true
  end

  def ship_place(k)
    ship, ban, shade, sw = @ship
    w = Graphics.width
    x = (-sw + ((w + sw) * k)).round
    ship.x = x
    ship.y = (20 - (50 * k)).round                        # heading north
    ban.x = x
    ban.y = ship.y + ship.bitmap.height - 40
    shade.x = (-sw + ((w + sw) * [k * 1.6, 1.0].min)).round
    shade.y = (Graphics.height * 0.55).round
    fog = (k > 0.72) ? ((k - 0.72) / 0.28) : 0.0          # the fog takes it
    ship.opacity = (255 * (1.0 - fog)).round
    ban.opacity = ship.opacity
  end

  def ship_fly(k0, k1, secs)
    drone = -1
    tick(secs) do |t|
      if (t * 3).floor > drone                            # engines droning
        drone = (t * 3).floor
        pbSEPlay("Anim/Whirlwind", 70, 40) rescue nil
      end
      ship_place(k0 + ((k1 - k0) * t))
    end
    ship_place(k1)
  end

  def ship_dispose
    return if !@ship
    @ship[0, 3].each { |s| s.bitmap.dispose if s.bitmap && !s.bitmap.disposed?; s.dispose if !s.disposed? }
    @ship = nil
  end
end

def pfm_scene_part(quest, scene, n); return PrismfallCragholm.scene_part(quest, scene, n); end
def pfm_ring_sings(who = :player);   return PrismfallCragholm.ring_sings(who);             end
def pfm_ring_answers;                return PrismfallCragholm.ring_answers;                end
def pfm_lamps_out(n = 8, gap = 0.22); return PrismfallCragholm.lamps_out(n, gap);         end
def pfm_ch14_shaft;                  return PrismfallCragholm.shaft;                       end
def pfm_lamps_shot(n = 5);           return PrismfallCragholm.lamps_shot(n);               end
def pfm_ch14_marchetti;              return PrismfallCragholm.marchetti;                   end
def pfm_dark(on = true);             return PrismfallCragholm.dark(on);                    end
def pfm_sink(name, secs = 4.0);      return PrismfallCragholm.sink(name, secs);            end
def pfm_sponsor_ship(phase, secs = 4.5); return PrismfallCragholm.sponsor_ship(phase, secs); end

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
