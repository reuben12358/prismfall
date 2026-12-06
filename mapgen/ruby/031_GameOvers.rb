#===============================================================================
# Prismfall Maps - 031 Game overs, the consequence played (mapgen/ruby/031_GameOvers.rb, copied by build.py)
#
# Reuben's rule (2026-12-06): a game over shows what the choice did before the card comes up. The pieces a map event
# can't do with a move route live here, drawn in code (layer: mapgen/layouts/story_gameovers.py).
#   pfm_throne_eyes        826 the Gilded Throne Vault, GO_THE_THRONE: a pair of gold eyes opens over every mural
#                          (the events named "Mural ..."), the far pair first, quicker each time; they stay lit
#   pfm_throne_eyes_off    takes them down (call it before Prismfall.game_over)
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
end

def pfm_throne_eyes;     return PrismfallGameOvers.throne_eyes; end
def pfm_throne_eyes_off; PrismfallGameOvers.clear; return true; end
