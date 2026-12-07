#===============================================================================
# Prismfall Maps - 031 Game overs, the consequence played (mapgen/ruby/031_GameOvers.rb, copied by build.py)
#
# Reuben's rule (2026-12-06): a game over shows what the choice did before the card comes up. The pieces a map event
# can't do with a move route live here, drawn in code (layer: mapgen/layouts/story_gameovers.py).
#   pfm_throne_eyes        826 the Gilded Throne Vault, GO_THE_THRONE: a pair of gold eyes opens over every mural
#                          (the events named "Mural ..."), the far pair first, quicker each time; they stay lit
#   pfm_throne_eyes_off    takes them down (call it before Prismfall.game_over)
#   pfm_throne_eye         826: Gemini's big Sovereign Eye (Pictures/pf_go_throne_eye) opens over the whole court, last
#   pfm_go_sinkfield       628: the sand takes you in four steps (bush depth), then only the hat bobs (pf_go_sinkfield_hat)
#   pfm_go_moths           440: the lantern-moths gather on you and lift you off the cobbles (pf_go_moth_swarm)
#   pfm_go_curtain         547: a spotlight, the mask, the red curtain from both sides (pf_go_curtain_mask)
#   pfm_go_chains          963 / 487: gilded chains grow round you and the clasp shuts (pf_go_gilded_chains)
#   pfm_go_behind          960: you walk in behind the Glass; your Reflection stays outside, turns and goes
#   (the pf_go_* sheets are Gemini's, 4 x 4 frames; every effect leaves the screen dark for the card)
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

  def tick(n = 1)
    n.times do
      Graphics.update
      Input.update
      pbUpdateSceneMap
    end
  end

  # one cell of a 4-column sheet as a free sprite at a screen position (its own Bitmap, so clear may dispose it)
  def cell_sprite(folder, name, sx, sy, rows = 4)
    path = "Graphics/#{folder}/#{name}"
    return nil if !pbResolveBitmap(path)
    s = Sprite.new
    s.bitmap = Bitmap.new(path)
    fw = s.bitmap.width / 4
    fh = s.bitmap.height / rows
    s.src_rect = Rect.new(0, 0, fw, fh)
    s.ox = fw / 2
    s.oy = fh
    s.x = sx
    s.y = sy
    s.z = 500
    @sprites << s
    return s
  end

  def cell(s, col, row)
    return if !s
    s.src_rect = Rect.new(col * s.src_rect.width, row * s.src_rect.height, s.src_rect.width, s.src_rect.height)
  end

  def player_xy; return [$game_player.screen_x, $game_player.screen_y]; end
  def dark(frames = 20); pfm_tone(-255, -255, -255, 0, frames); pbWait(frames / 40.0 + 0.3); end
  def restore_player
    $game_player.opacity = 255
    $game_player.instance_variable_set(:@bush_depth, 0)
  end

  def throne_eye
    return true if !pbResolveBitmap("Graphics/Pictures/pf_go_throne_eye")
    s = Sprite.new
    s.bitmap = Bitmap.new("Graphics/Pictures/pf_go_throne_eye")
    s.z = 600
    s.opacity = 0
    @sprites << s
    pbSEPlay("Mining ping", 90, 45) rescue nil
    12.times do |k|
      s.opacity = [(k + 1) * 22, 255].min
      tick(2)
    end
    pbWait(0.9)
    return true
  end

  def sinkfield
    clear
    px, py = player_xy
    [8, 16, 24, 32].each_with_index do |d, i|
      $game_player.instance_variable_set(:@bush_depth, d)
      pbSEPlay("Mining reveal", 80, 70 - (i * 8)) rescue nil
      pfm_shake(1 + i, 8, 8)
      pbWait(0.55)
    end
    $game_player.opacity = 0
    hat = cell_sprite("Characters", "pf_go_sinkfield_hat", px, py)
    4.times do |row|                                              # it bobs, settles, and the sand closes over it
      (row == 0 ? 8 : 4).times do |k|
        cell(hat, k % 4, row)
        tick(8)
      end
    end
    hat.opacity = 0 if hat
    pbWait(0.5)
    dark(24)
    clear
    restore_player
    return true
  end

  def moths
    clear
    px, py = player_xy
    pbSEPlay("Anim/Wind8", 70, 130) rescue nil
    swarm = [[-96, -40], [96, -30], [-70, 50], [80, 60], [0, -90]].map { |dx, dy| [cell_sprite("Characters", "pf_go_moth_swarm", px + dx, py + dy), dx, dy] }
    24.times do |k|                                               # they come in to the jar in your hand
      t = (k + 1) / 24.0
      swarm.each_with_index do |(sp, dx, dy), i|
        next if !sp
        cell(sp, (k / 3 + i) % 4, i % 4)
        sp.x = px + (dx * (1 - t)).round
        sp.y = py + (dy * (1 - t)).round - 12
      end
      tick(2)
    end
    pfm_flash(255, 215, 115, 10, 160)
    30.times do |k|                                               # and up, with you in the middle of them
      swarm.each_with_index do |(sp, _dx, _dy), i|
        next if !sp
        cell(sp, (k / 2 + i) % 4, i % 4)
        sp.y -= 5
        sp.x += ((i.even? ? 1 : -1) * ((k % 6) < 3 ? 2 : -2))
      end
      $game_player.opacity = [255 - (k * 12), 0].max
      tick(2)
    end
    pbWait(0.4)
    dark(24)
    clear
    restore_player
    return true
  end

  def curtain
    clear
    px, py = player_xy
    ring = cell_sprite("Characters", "pf_go_curtain_mask", px, py + 6)
    cell(ring, 0, 3)
    pfm_tone(-90, -90, -70, 0, 20)                                # the house lights; one spot
    8.times { |k| cell(ring, k % 4, 3); tick(6) }
    mask = cell_sprite("Characters", "pf_go_curtain_mask", px, py - 60)
    cell(mask, 0, 1)
    12.times do |k|                                               # the mask comes down to your face
      mask.y = py - 60 + (k * 4) if mask
      cell(mask, k % 4, 1)
      tick(3)
    end
    cell(mask, 0, 0)
    $game_player.opacity = 0                                      # it is the mask's bust that takes the bow
    pbSEPlay("Crowd gasp", 80, 90) rescue nil
    8.times { |k| cell(mask, k % 4, 0); tick(8) }
    w = Graphics.width / 2
    sides = [-1, 1].map do |sd|
      c = Sprite.new
      c.bitmap = Bitmap.new(w, Graphics.height)
      c.bitmap.fill_rect(0, 0, w, Graphics.height, Color.new(150, 24, 36))
      (0...w).step(16) { |x| c.bitmap.fill_rect(x, 0, 3, Graphics.height, Color.new(110, 14, 26)) }   # the folds
      c.bitmap.fill_rect(0, Graphics.height - 10, w, 10, Color.new(232, 190, 80))                      # the gold hem
      c.x = (sd < 0) ? -w : Graphics.width
      c.z = 700
      @sprites << c
      [c, sd]
    end
    pbSEPlay("Door slide", 90, 60) rescue nil
    16.times do
      sides.each { |c, sd| c.x -= sd * (w / 16) }
      tick(2)
    end
    pbWait(0.8)
    dark(10)
    clear
    restore_player
    return true
  end

  def chains
    clear
    px, py = player_xy
    spots = [[-34, 0], [34, 0], [-22, -40], [22, -40]]
    links = spots.map { |dx, dy| cell_sprite("Characters", "pf_go_gilded_chains", px + dx, py + dy) }
    4.times do |k|                                                # they grow out of the gold floor, link by link
      links.each { |l| cell(l, k, 0) }
      pbSEPlay("Mining ping", 70, 80 + (k * 14)) rescue nil
      tick(10)
    end
    4.times { |k| links.each { |l| cell(l, k, 1) }; tick(6) }     # and cross
    clasp = cell_sprite("Characters", "pf_go_gilded_chains", px, py + 4)
    cell(clasp, 0, 2)
    pbSEPlay("Door exit", 100, 60) rescue nil
    pfm_shake(4, 12, 12)
    pfm_flash(255, 214, 96, 12, 200)
    8.times { |k| cell(clasp, k % 4, (k < 4) ? 2 : 3); tick(6) }
    pfm_tone(255, 210, 110, 0, 40)                                # gold, all of it
    pbWait(1.2)
    dark(20)
    clear
    restore_player
    return true
  end

  def behind
    clear
    px, py = player_xy
    shade = cell_sprite("Characters", "pf_reflection_pc", px, py)   # your Reflection stays where you stood
    cell(shade, 0, 3)                                             # (row 3: facing up, watching you go)
    pfm_tone(-30, -10, 40, 80, 40)
    pbSEPlay("Door slide", 80, 70) rescue nil
    route = [PBMoveRoute::THROUGH_ON, PBMoveRoute::CHANGE_SPEED, 2, PBMoveRoute::UP, PBMoveRoute::OPACITY, 190,
             PBMoveRoute::UP, PBMoveRoute::OPACITY, 120, PBMoveRoute::UP, PBMoveRoute::OPACITY, 60, PBMoveRoute::THROUGH_OFF]
    pbMoveRoute($game_player, route) rescue nil
    90.times do
      break if !$game_player.move_route_forcing
      tick
    end
    pbSEPlay("Mirror Crack", 80, 60) rescue nil
    pfm_flash(200, 220, 255, 10, 140)
    cell(shade, 0, 0)                                             # it turns its back on the Glass
    pbWait(0.8)
    12.times do |k|
      if shade
        shade.y += 3
        shade.opacity = 255 - (k * 20)
      end
      tick(3)
    end
    dark(24)
    clear
    restore_player
    $game_player.through = false
    return true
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
    # Gemini's crimson Rift-fire sheet (4x4 of 32x48: embers, tongues, roaring, white-hot); the drawn flame without it
    has_sheet = !pbResolveBitmap("Graphics/Characters/pf_go_liars_pyre").nil?
    pbSEPlay("Anim/Fire4", 100, 60) rescue nil
    pfm_shake(5, 12, 20)
    flames = []
    6.times do |i|                                                # the tongue of flame, a tile at a time
      t = (i + 1) / 6.0
      fx = (sx + ((px - sx) * t)).round
      fy = (sy + ((py - sy) * t)).round
      if has_sheet
        s = cell_sprite("Characters", "pf_go_liars_pyre", fx, fy)
        cell(s, i % 4, (i == 0) ? 0 : ((i < 4) ? 1 : 2))
      else
        s = Sprite.new
        s.bitmap = flame_bitmap(28, 46)
        s.ox = 14
        s.oy = 46
        s.x = fx
        s.y = fy
        s.z = 500
        @sprites << s
      end
      flames << s if s
      pbSEPlay("Anim/Fire2", 80, 80 + (i * 8)) rescue nil
      4.times do |step|
        flames.each_with_index { |fs, idx| cell(fs, (idx + step) % 4, (idx == 0) ? 0 : ((idx < 4) ? 1 : 2)) } if has_sheet
        tick(1)
      end
    end
    border = picture_sprite("pf_go_liars_pyre", 0)                # the fire closes round the screen as it takes the liar
    Pokemon.play_cry(:RESHIRAM) rescue nil
    8.times do |k|                                                # the liar: white, then nothing
      $game_player.opacity = [255 - ((k + 1) * 32), 0].max
      border.opacity = [(k + 1) * 34, 255].min if border
      flames.each_with_index do |fs, idx|
        fs.zoom_y = 1.0 + (k * 0.12)
        cell(fs, (idx + k) % 4, (k < 4) ? 2 : 3) if has_sheet
      end
      pfm_flash(255, 240, 230, 4, 60 + (k * 20)) if k.even?
      tick(3)
    end
    pfm_flash(255, 240, 230, 30, 255)
    pbWait(0.7)
    clear                                                         # under the white: nothing is left burning on the black
    pfm_tone(-255, -255, -255, 0, 16)
    pbWait(0.6)
    $game_player.opacity = 255                                    # under the black; the reload brings its own player
    return true
  end

  # A full-screen picture of Gemini's (Graphics/Pictures, 512x384) over the map, above the map's own pictures.
  def picture_sprite(name, opacity = 255)
    path = "Graphics/Pictures/#{name}"
    return nil if !pbResolveBitmap(path)
    s = Sprite.new
    s.bitmap = Bitmap.new(path)
    s.z = 600
    s.opacity = opacity
    @sprites << s
    return s
  end

  # Fade one in over `frames` (0 = at once) up to `peak`; it stays until overlay_off, clear, or the game-over card.
  def overlay(name, frames = 20, peak = 255)
    s = picture_sprite(name, (frames <= 0) ? peak : 0)
    return true if !s || frames <= 0
    frames.times do |i|
      s.opacity = (peak * (i + 1) / frames.to_f).round
      tick(1)
    end
    return true
  end

  def overlay_off(frames = 16)
    frames.times do |i|
      @sprites.each { |s| s.opacity = [s.opacity - (255.0 / frames).ceil, 0].max }
      tick(1)
    end
    clear
    return true
  end
end

def pfm_throne_eyes;     return PrismfallGameOvers.throne_eyes; end
def pfm_throne_eye;      return PrismfallGameOvers.throne_eye; end
def pfm_go_sinkfield;    return PrismfallGameOvers.sinkfield; end
def pfm_go_moths;        return PrismfallGameOvers.moths; end
def pfm_go_curtain;      return PrismfallGameOvers.curtain; end
def pfm_go_chains;       return PrismfallGameOvers.chains; end
def pfm_go_behind;       return PrismfallGameOvers.behind; end
def pfm_liars_pyre(source = nil); return PrismfallGameOvers.liars_pyre(source); end
def pfm_go_overlay(name, frames = 20, peak = 255); return PrismfallGameOvers.overlay(name, frames, peak); end
def pfm_go_overlay_off(frames = 16); return PrismfallGameOvers.overlay_off(frames); end
def pfm_throne_eyes_off; PrismfallGameOvers.clear; return true; end

# Whatever a staging left on screen goes when the card comes up (the card draws over everything; a sprite left behind
# would still be there on the reloaded map).
EventHandlers.add(:prismfall_game_over, :prismfall_go_sprites,
  proc { |_id, _first| PrismfallGameOvers.clear }
)
