#===============================================================================
# Prismfall Maps - 031 Game overs, the consequence played (mapgen/ruby/031_GameOvers.rb, copied by build.py)
#
# Reuben's rule (2026-12-06): a game over shows what the choice did before the card comes up. The pieces a map event
# can't do with a move route live here, drawn in code (layer: mapgen/layouts/story_gameovers.py).
#   pfm_throne_eyes        826 the Gilded Throne Vault, GO_THE_THRONE: a pair of gold eyes opens over every mural
#                          (the events named "Mural ..."), the far pair first, quicker each time; they stay lit
#   pfm_throne_eyes_off    takes them down (call it before Prismfall.game_over)
#   pfm_liars_pyre         865 the Draco Brazier, GO_LIARS_PYRE: the red fire leaves the brazier for the one who lied
#                          to it, a tongue of flame from the brazier to the player; the player whitens and is gone
#===============================================================================
module PrismfallGameOvers
  @sprites = []
  module_function

  def eye_bitmap
    b = Bitmap.new(30, 12)
    [0, 18].each do |x|
      b.fill_rect(x + 1, 4, 10, 4, Color.new(150, 96, 20))        # the socket
      b.fill_rect(x + 2, 3, 8, 6, Color.new(214, 150, 36))        # the lid, gold
      b.fill_rect(x + 3, 4, 6, 4, Color.new(255, 214, 96))        # the iris
      b.fill_rect(x + 5, 4, 2, 4, Color.new(255, 250, 220))       # the slit, white-hot
    end
    return b
  end

  def eye(event)
    s = Sprite.new
    s.bitmap = eye_bitmap
    s.ox = 15
    s.x = event.screen_x
    s.y = event.screen_y - 52
    s.z = 500
    s.opacity = 0
    @sprites << s
    return s
  end

  def clear
    @sprites.each { |s| s.bitmap.dispose rescue nil; s.dispose rescue nil }
    @sprites = []
  end

  def throne_eyes
    clear
    murals = $game_map.events.values.select { |e| e.name.start_with?("Mural ") }
    rows = murals.group_by(&:y).sort_by { |y, _| -y }.map { |_, evs| evs }
    rows.each_with_index do |row, i|
      lit = row.map { |e| eye(e) }
      pbSEPlay("Mining ping", 80, 60 + (i * 16)) rescue nil
      6.times do |k|
        lit.each { |s| s.opacity = [(k + 1) * 43, 255].min }
        Graphics.update
        Input.update
        pbUpdateSceneMap
      end
      pfm_flash(255, 200, 70, 6, 80)
      pbWait([0.55 - (i * 0.15), 0.2].max)
    end
    return true
  end

  def flame_bitmap(w, h)
    b = Bitmap.new(w, h)
    h.times do |y|
      t = y.to_f / h                                              # 0 at the tip
      half = [((w / 2) * (0.2 + (0.8 * t))).round, 1].max
      b.fill_rect((w / 2) - half, y, half * 2, 1, Color.new(255, 40 + (200 * (1 - t)).round, (110 * ((1 - t)**2)).round, 235))
    end
    return b
  end

  # source: the event the fire starts from (default: the event whose script is running)
  def liars_pyre(source = nil)
    clear
    src = source
    src ||= (pbMapInterpreter.get_self rescue nil)
    px = $game_player.screen_x
    py = $game_player.screen_y
    sx, sy = (src) ? [src.screen_x, src.screen_y] : [px, py - 96]
    pbSEPlay("Anim/Fire4", 100, 60) rescue nil
    pfm_shake(5, 12, 20)
    6.times do |i|                                                # the tongue of flame, a tile at a time
      t = (i + 1) / 6.0
      s = Sprite.new
      s.bitmap = flame_bitmap(28, 46)
      s.ox = 14
      s.oy = 46
      s.x = (sx + ((px - sx) * t)).round
      s.y = (sy + ((py - sy) * t)).round
      s.z = 500
      @sprites << s
      pbSEPlay("Anim/Fire2", 80, 80 + (i * 8)) rescue nil
      4.times do
        Graphics.update
        Input.update
        pbUpdateSceneMap
      end
    end
    Pokemon.play_cry(:RESHIRAM) rescue nil
    8.times do |k|                                                # the liar: white, then nothing
      $game_player.opacity = [255 - ((k + 1) * 32), 0].max
      @sprites.each { |s| s.zoom_y = 1.0 + (k * 0.14) }
      pfm_flash(255, 240, 230, 4, 60 + (k * 20)) if k.even?
      3.times do
        Graphics.update
        Input.update
        pbUpdateSceneMap
      end
    end
    pfm_flash(255, 240, 230, 30, 255)
    pbWait(0.7)
    clear                                                         # under the white: nothing is left burning on the black
    pfm_tone(-255, -255, -255, 0, 16)
    pbWait(0.6)
    $game_player.opacity = 255                                    # under the black; the reload brings its own player
    return true
  end
end

def pfm_throne_eyes;     return PrismfallGameOvers.throne_eyes; end
def pfm_liars_pyre(source = nil); return PrismfallGameOvers.liars_pyre(source); end
def pfm_throne_eyes_off; PrismfallGameOvers.clear; return true; end
