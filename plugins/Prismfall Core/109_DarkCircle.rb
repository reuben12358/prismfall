#===============================================================================
# Prismfall Core - 109 The circle of light goes where you go (Claude, 2027-01-02)
#-------------------------------------------------------------------------------
# On a dark map Essentials cuts a round hole in the black, in the middle of the screen, and counts on you being there. On
# a map that stops at its edges (SnapEdges, as Brinecut's lower level does) you aren't: by the west wall you'd stand in
# the dark with a circle of nobody beside you. Here the black is twice the size of the screen, and the hole sits on you.
#===============================================================================
class DarknessSprite
  alias pf_dc_initialize initialize unless private_method_defined?(:pf_dc_initialize)
  def initialize(viewport = nil)
    pf_dc_initialize(viewport)
    small = @darkness
    @darkness = Bitmap.new(Graphics.width * 2, Graphics.height * 2)
    self.bitmap = @darkness
    small.dispose
    self.ox = Graphics.width
    self.oy = Graphics.height
    refresh
    pf_follow
  end

  def refresh
    wide, high = Graphics.width * 2, Graphics.height * 2
    return if @darkness.width < wide                          # (Essentials' own first drawing, on its small one)
    @darkness.fill_rect(0, 0, wide, high, Color.black)
    cx, cy = wide / 2, high / 2
    cradius = @radius
    numfades = 5
    (1..numfades).each do |i|
      (cx - cradius..cx + cradius).each do |j|
        diff = Math.sqrt([(cradius * cradius) - ((j - cx) * (j - cx)), 0].max)
        @darkness.fill_rect(j, cy - diff, 1, diff * 2, Color.new(0, 0, 0, 255.0 * (numfades - i) / numfades))
      end
      cradius = (cradius * 0.9).floor
    end
  end

  def update
    super
    pf_follow
  end

  # Essentials' middle is the middle of the screen, which is where you are from the knees up
  def pf_follow
    return if !$game_player || !$game_map
    self.x = $game_player.screen_x
    self.y = $game_player.screen_y - (Game_Map::TILE_HEIGHT / 2)
  end
end
