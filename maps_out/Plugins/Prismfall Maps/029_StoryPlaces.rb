#===============================================================================
# Prismfall Maps - 029 Story places (mapgen/ruby/029_StoryPlaces.rb, copied by build.py)
#-------------------------------------------------------------------------------
# Stage helpers for the rooms of mapgen/layouts/story_places.py (Claude-owned):
#   983 Voss's Office (Interlude III, story/31_SCRIPT_CH12.md; layer layouts/story_interlude3.py)
#     PF_IL3_CARD               "The same night. Lumen." (pfm_card)
#     pfm_il3_mark              remember the bench Kestrel's night starts from (321)
#     pfm_il3_return            ...and put the PC back on it when it ends
#     pfm_il3_photo(on)         the photograph clipped to UNIMPRINTED-01: a fifteen-year-old on a ferry's deck in
#                               the rain, not smiling (the PC's own walking sprite, from the ferry's camera)
#   955 / 956 the Mindscape (Ch13, story/32_SCRIPT_CH13.md; layer layouts/story_ch13.py)
#     pfm_mind_child(name)      the child of five on the chapel steps: the PC's own sprite, small (a too-big coat)
#     pfm_mind_frost            the townsfolk behind frosted glass (every "Townsfolk*" event: faint, slow)
#     pfm_mind_crown(on)        the Crown above Valen: eighteen colours and one clear stone, blazing
#     pfm_mind_crack(src, dst)  the clear stone splits; light, all at once; something small and sharp from the Crown
#                               into the child's chest; pain, yours and theirs (the plate-free cousin of 025's
#                               pfm_memory_crack, played over the real chapel)
#     pfm_mind_splash(name)     the light breaks on the veiled woman's back like water on a rock
#     pfm_self_on(map, name)    an event's self switch on another map, by name (the memory hands back to 344)
# All of them soften under Prismfall::Cutscene.photosensitive? (025's PrismfallLucent.safe?).
#===============================================================================
module PrismfallPlaces
  module_function

  def lucent; return defined?(PrismfallLucent) ? PrismfallLucent : nil; end
  def safe?; return defined?(PrismfallStaging) && PrismfallStaging.safe?; end

  def tick(secs, &blk)
    return lucent.tick(secs, &blk) if lucent
    t0 = System.uptime
    until System.uptime - t0 >= secs
      blk.call((System.uptime - t0) / secs) if blk
      Graphics.update
      Input.update
      pbUpdateSceneMap
    end
  end

  def viewport
    if !@vp || @vp.disposed?
      @vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @vp.z = 99980
    end
    return @vp
  end

  def char_bitmap(name)
    path = (pbResolveBitmap("Graphics/Characters/" + name.to_s) rescue nil)
    return nil if !path
    return (Bitmap.new(path) rescue nil)
  end

  # the PC's own walking sheet, even while an Interlude has the charset swapped (028's aliases keep the original)
  def pc_charset
    meta = (GameData::PlayerMetadata.get($player.character_ID) rescue nil)
    if meta
      cs = (meta.respond_to?(:pf_interlude_walk_charset) ? meta.pf_interlude_walk_charset : meta.walk_charset) rescue nil
      return cs if cs && cs.to_s != ""
    end
    return ($game_player) ? $game_player.character_name : "PLAYER_A"
  end

  def screen_xy(who)
    c = (defined?(PrismfallStaging)) ? PrismfallStaging.char(who) : nil
    return [Graphics.width / 2, Graphics.height / 2] if !c
    return [c.screen_x, c.screen_y - 16]
  end

  #----------------------------------------------------------------------------- Interlude III
  def mark
    pfm_set(:il3_back, [$game_map.map_id, $game_player.x, $game_player.y, $game_player.direction])
  end

  def return_back
    map, x, y, d = (pfm_get(:il3_back) || [321, 3, 10, 2])
    $game_temp.player_new_map_id    = map
    $game_temp.player_new_x         = x
    $game_temp.player_new_y         = y
    $game_temp.player_new_direction = d || 2
    $scene.transfer_player if $scene.respond_to?(:transfer_player)
  end

  def photo(on)
    if !on
      (@photo || []).each { |s| s.bitmap.dispose if s.bitmap && !s.bitmap.disposed?; s.dispose }
      @photo = nil
      return
    end
    photo(false)
    b = Bitmap.new(96, 72)
    b.fill_rect(0, 0, 96, 72, Color.new(236, 232, 220))                     # the print's white border
    b.fill_rect(4, 4, 88, 56, Color.new(70, 82, 96))                        # grey sky, grey sea
    b.fill_rect(4, 40, 88, 20, Color.new(52, 60, 70))
    b.fill_rect(4, 46, 88, 3, Color.new(120, 96, 70))                       # the ferry's rail
    src = char_bitmap(pc_charset)
    if src
      fw = src.width / 4; fh = src.height / 4
      b.stretch_blt(Rect.new(34, 8, fw * 3 / 4, fh * 3 / 4), src, Rect.new(0, 0, fw, fh))   # facing the camera
      src.dispose
    end
    18.times { |i| b.fill_rect(6 + (i * 29) % 84, 6 + (i * 17) % 50, 1, 6, Color.new(200, 210, 230, 150)) }   # rain
    b.font.size = 12 rescue nil
    b.draw_text(4, 60, 88, 12, "DOVETAIL", 1) rescue nil
    s = Sprite.new(viewport)
    s.bitmap = b
    s.zoom_x = s.zoom_y = 2.0
    s.x = (Graphics.width - 192) / 2
    s.y = 40
    s.opacity = 0
    @photo = [s]
    tick(0.6) { |k| s.opacity = (255 * k).round }
  end

  #----------------------------------------------------------------------------- the Mindscape
  def child(name)
    e = PrismfallStaging.char(name) rescue nil
    return if !e
    e.character_name = pc_charset
    e.instance_variable_set(:@pf_zoom, 0.72)
    e.opacity = 255
  end

  def frost
    return if !$game_map
    $game_map.events.values.each do |e|
      next if !e.name.start_with?("Townsfolk")
      e.opacity = 96
    end
  end

  def crown(on)
    if !on
      (@crown || []).each { |s| s.bitmap.dispose if s.bitmap && !s.bitmap.disposed?; s.dispose }
      @crown = nil
      return
    end
    crown(false)
    cols = (lucent) ? PrismfallLucent::TYPE_RGB : [[255, 255, 255]] * 18
    b = Bitmap.new(40, 20)
    b.fill_rect(2, 12, 36, 6, Color.new(230, 200, 90))                      # the band
    9.times { |i| b.fill_rect(3 + (i * 4), 6 + ((i % 2) * 3), 3, 7, Color.new(230, 200, 90)) }   # its points
    18.times { |i| c = cols[i]; b.fill_rect(3 + (i * 2), 13, 2, 3, Color.new(c[0], c[1], c[2])) }
    b.fill_rect(17, 3, 6, 6, Color.new(250, 252, 255))                      # one clear stone in the middle
    s = Sprite.new(viewport)
    s.bitmap = b
    s.zoom_x = s.zoom_y = 1.4
    x, y = screen_xy("Valen")
    s.x = x - 28; s.y = y - 56
    s.opacity = 0
    glow = Sprite.new(viewport)
    glow.bitmap = Bitmap.new(8, 8)
    glow.bitmap.fill_rect(0, 0, 8, 8, Color.new(255, 250, 220))
    glow.zoom_x = 10; glow.zoom_y = 6
    glow.x = x - 40; glow.y = y - 66
    glow.opacity = 0
    @crown = [glow, s]
    tick(0.8) { |k| s.opacity = (255 * k).round; glow.opacity = ((safe? ? 30 : 70) * k).round }
  end

  def white(peak, secs)
    w = Sprite.new(viewport)
    w.bitmap = Bitmap.new(8, 8)
    w.bitmap.fill_rect(0, 0, 8, 8, Color.new(255, 255, 255))
    w.zoom_x = Graphics.width / 8.0
    w.zoom_y = Graphics.height / 8.0
    w.z = 50
    peak = [peak, 120].min if safe?
    tick(secs) { |k| w.opacity = (peak * Math.sin(Math::PI * [k * 1.4, 1.0].min)).round }
    w.bitmap.dispose
    w.dispose
  end

  def crack(src, dst)
    pbSEPlay("Mirror Crack", 90, 70) rescue nil                             # a crack, like ice on a lake, inside your head
    tick(0.5)
    crown(false)                                                            # the clear stone splits
    pbSEPlay("Glass Shatter Burst", 80, 90) rescue nil                      # light comes out of it, all at once
    white(255, 0.9)
    streak = Sprite.new(viewport)                                           # something small, sharp and very fast
    streak.bitmap = Bitmap.new(10, 4)
    streak.bitmap.fill_rect(0, 1, 10, 2, Color.new(255, 255, 255))
    streak.bitmap.fill_rect(6, 0, 4, 4, Color.new(220, 250, 255))
    streak.z = 40
    x0, y0 = screen_xy(src); y0 -= 24
    x1, y1 = screen_xy(dst)
    tick(0.22) { |k| streak.x = (x0 + ((x1 - x0) * k)).round; streak.y = (y0 + ((y1 - y0) * k)).round }
    streak.bitmap.dispose
    streak.dispose
    pbSEPlay("Heartbeat Sub-Pulse", 100, 80) rescue nil                     # pain: yours, theirs, the same
    $game_screen.start_shake((safe?) ? 2 : 6, 20, 18) rescue nil
    red = Sprite.new(viewport)
    red.bitmap = Bitmap.new(8, 8)
    red.bitmap.fill_rect(0, 0, 8, 8, Color.new(200, 20, 40))
    red.zoom_x = Graphics.width / 8.0
    red.zoom_y = Graphics.height / 8.0
    red.z = 45
    tick(0.8) { |k| red.opacity = ((safe? ? 60 : 130) * Math.sin(Math::PI * k)).round }
    red.bitmap.dispose
    red.dispose
  end

  def splash(name)
    pbSEPlay("Anim/Water1", 80, 60) rescue nil                              # the light breaks on her back like water
    x, y = screen_xy(name)
    b = Bitmap.new(80, 30)
    10.times { |i| b.fill_rect(4 + (i * 7), 30 - ((i * 13) % 26), 3, 6, Color.new(255, 255, 255, 220)) }
    s = Sprite.new(viewport)
    s.bitmap = b
    s.zoom_x = s.zoom_y = 1.6
    s.x = x - 64; s.y = y - 40
    tick(0.7) { |k| s.opacity = (255 * Math.sin(Math::PI * k)).round; s.y = (y - 40) - (k * 16).round }
    b.dispose
    s.dispose
  end
end

# the child's small sprite (an event that carries @pf_zoom is drawn at that zoom; nothing else changes)
class Sprite_Character
  alias_method :pf_places_update, :update unless method_defined?(:pf_places_update)
  def update
    pf_places_update
    return if !@character
    z = @character.instance_variable_get(:@pf_zoom)
    if z
      self.zoom_x = z
      self.zoom_y = z
    end
  end
end

def pfm_il3_mark;              PrismfallPlaces.mark;              return true; end
def pfm_il3_return;            PrismfallPlaces.return_back;       return true; end
def pfm_il3_photo(on = true);  PrismfallPlaces.photo(on);         return true; end
def pfm_mind_child(name);      PrismfallPlaces.child(name);       return true; end
def pfm_mind_frost;            PrismfallPlaces.frost;             return true; end
def pfm_mind_crown(on = true); PrismfallPlaces.crown(on);         return true; end
def pfm_mind_crack(src = "Valen", dst = "Child"); PrismfallPlaces.crack(src, dst); return true; end
def pfm_mind_splash(name);     PrismfallPlaces.splash(name);      return true; end

if defined?(Prismfall::Cutscene) && Prismfall::Cutscene.respond_to?(:define)
  Prismfall::Cutscene.define(:PF_IL3_CARD) do
    background :color, color: [0, 0, 0]
    text "The same night. Lumen."
  end
end

# a self switch of an event on ANOTHER map, by the event's name (the memory hands the scene back to 344's chair)
def pfm_self_on(map_id, name, ch = "A", on = true)
  $pf_places_names ||= {}
  ids = ($pf_places_names[map_id] ||= begin
    load_data(sprintf("Data/Map%03d.rxdata", map_id)).events.map { |id, e| [e.name, id] }.to_h
  rescue StandardError
    {}
  end)
  id = ids[name.to_s]
  return false if !id
  $game_self_switches[[map_id, id, ch]] = on
  $game_map.need_refresh = true if $game_map
  return true
end
