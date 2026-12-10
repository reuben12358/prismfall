#===============================================================================
# Prismfall EBDX Bridge - Battle Presentation Polish
#-------------------------------------------------------------------------------
# Solves three core Gen-5 B2W2 battle presentation issues cleanly on top of EBDX:
#
# 1. Global Battle Sprite Scale Reduction & Bounding-Box Screen-Coverage Clamp
#    - EBDX prescales back bitmaps by BACK_SPRITE_SCALE (2x) and then multiplies
#      player zoom_x/zoom_y by an additional 2x in Battle::Scene#animateScene
#      (= 4.0x native pixel size!), causing large Pokemon (Volcarona, Gardevoir,
#      Zacian, Rayquaza, Wailord, Kyogre, Mega Metagross, etc.) to swallow half
#      or all of the 512x384 viewport and overlap HUD databoxes.
#    - Applies crisp Gen-5 B2W2 base multipliers plus a cached visible-pixel
#      bounding clamp (Singles & Doubles, front & back) so every species keeps
#      natural size hierarchy with clean breathing room around the battlefield
#      and all databoxes.
#    - Consistent across Pokeball send-out, mid-battle switch-in, Mega Evolution
#      (:MEGAEVOLUTION2), Form Change (:FORMCHANGE), Substitute, Fainting,
#      Dynamax, and Kestrel K5 pf_k5_fast_materialize.
#
# 2. Gen-5 B/W/B2W2 "Heavy" Pokemon Landing Mechanic
#    - Stock EBDX gated heavy landings at >= 291.0 kg (missing Emboar 150 kg,
#      Milotic 162 kg, Tyranitar 202 kg, Rhyperior 282.8 kg, Ursaluna 290 kg),
#      dropped linearly, shifted @vector/@orgPos, and leaked EBDustParticle
#      sprites on non-heavy send-outs.
#    - Implements PrismfallEBDX.heavy_landing_pokemon?(battler) (>= 100.0 kg /
#      1000 tenths-of-kg, grounded, !airborne?, !floating?), gravity-accelerated
#      airborne drop (~26 px over 8 frames), verified heavy thud SE
#      ("EBDX/Drop Heavy" with fallback "Battle damage super"), damped vertical
#      viewport micro-shake (+/-4px -> +/-2px -> 0, guaranteed restored in
#      ensure), and handcrafted crisp 2px pixel-art ground shockwave ring +
#      twin left/right dust puffs (all guaranteed disposed in ensure).
#===============================================================================
module PrismfallEBDX
  #-----------------------------------------------------------------------------
  # Global Battle Sprite Scale & Screen-Coverage Clamp Settings
  #-----------------------------------------------------------------------------
  BATTLE_SPRITE_SCALING = true

  # Multiplier applied on top of EBDX's logical zoom (front = 1x on 2x bitmap,
  # back = 2x on 2x bitmap = 4x raw -> crisp Gen-5 B2W2 ~2.68x / ~2.32x ally foreground).
  SPRITE_BASE_MULT = {
    :front_single => 0.85,   # effective ~1.70x native px
    :front_double => 0.78,   # effective ~1.56x native px
    :back_single  => 0.67,   # effective ~2.68x native px (~1.58x front foreshortening)
    :back_double  => 0.58    # effective ~2.32x native px (~1.49x front foreshortening)
  }

  # Maximum rendered visible bounding box [max_w, max_h] in screen px at camera zoom1 = 1.0.
  # Keeps massive Pokemon (Rayquaza, Wailord, Kyogre, Zacian, Volcarona, Mega Metagross,
  # Miraidon, etc.) imposing without ever swallowing the 512x384 screen or HUD databoxes.
  SPRITE_MAX_BOX = {
    :front_single => [148, 140],
    :front_double => [132, 128],
    :back_single  => [214, 198],
    :back_double  => [182, 176]
  }

  #-----------------------------------------------------------------------------
  # Gen-5 Heavy Pokemon Landing Settings
  #-----------------------------------------------------------------------------
  HEAVY_LANDING_ENABLED     = true
  HEAVY_LANDING_WEIGHT      = 1000   # 100.0 kg in Essentials tenths-of-kg (Emboar=1500, Milotic=1620, Tyranitar=2020)
  SUPER_HEAVY_WEIGHT        = 3000   # 300.0 kg+ colossi (Aggron=3600, Steelix=4000, Snorlax=4600, Metagross=5500, Groudon=9500)
  HEAVY_LANDING_DROP_PX     = 26.0   # Gen-5 poised airborne drop height above battlebase anchor
  HEAVY_LANDING_DROP_FRAMES = 8      # Gravity-accelerated drop duration (frames)
  HEAVY_LANDING_SE_PRIMARY  = "EBDX/Drop Heavy"
  HEAVY_LANDING_SE_FALLBACK = "Battle damage super"

  # 10-frame damped vertical viewport micro-shake offsets (px); ALWAYS decays to 0.
  HEAVY_SHAKE_OFFSETS       = [4, -4, 4, -3, 3, -2, 2, -1, 1, 0]
  SUPER_HEAVY_SHAKE_OFFSETS = [5, -5, 4, -4, 3, -2, 2, -1, 1, 0]

  @vis_bbox_cache = {}

  module_function

  #-----------------------------------------------------------------------------
  # Cached visible opaque bounding box [min_x, min_y, max_x, max_y, w, h, cx, cy]
  # of a BitmapEBDX in bitmap px. Samples start/mid/end frames so wingspans and
  # motion arcs are captured cleanly for both scaling clamps and move targeting.
  #-----------------------------------------------------------------------------
  def sprite_visible_bbox(anim)
    return nil if !anim
    file = anim.instance_variable_get(:@bitmapFile)
    frames = anim.instance_variable_get(:@bitmaps) || []
    frames = [anim.bitmap] if frames.empty? && anim.respond_to?(:bitmap) && anim.bitmap
    return nil if frames.empty?
    bmp0 = frames[0]
    return nil if !bmp0 || bmp0.disposed?
    w = bmp0.width
    h = bmp0.height
    return nil if w <= 0 || h <= 0
    scale = (anim.respond_to?(:scale) ? anim.scale : 1).to_f
    key = file.is_a?(String) ? [file, scale, frames.length, w, h] : nil
    return @vis_bbox_cache[key] if key && @vis_bbox_cache.key?(key)

    step = (scale >= 2 && scale == scale.floor) ? scale.to_i : 2
    step = 2 if step < 2
    step = 3 if h >= 240 && step < 3
    picks = if frames.length <= 1
              [0]
            elsif frames.length <= 4
              [0, frames.length / 2]
            else
              [0, frames.length / 2, frames.length - 1]
            end
    min_x = w
    max_x = -1
    min_y = h
    max_y = -1
    picks.each do |idx|
      bmp = frames[idx]
      next if !bmp || bmp.disposed?
      y = 0
      while y < h
        x = 0
        while x < w
          if bmp.get_pixel(x, y).alpha > 40
            min_x = x if x < min_x
            max_x = x if x > max_x
            min_y = y if y < min_y
            max_y = y if y > max_y
          end
          x += step
        end
        y += step
      end
    end
    res = if max_x >= min_x && max_y >= min_y
            vw = max_x - min_x + step
            vh = max_y - min_y + step
            [min_x, min_y, max_x, max_y, vw, vh, (min_x + max_x) / 2.0, (min_y + max_y) / 2.0]
          else
            [0, 0, w - 1, h - 1, w, h, w / 2.0, h / 2.0]
          end
    @vis_bbox_cache[key] = res if key
    return res
  end

  def sprite_visible_size(anim)
    bbox = sprite_visible_bbox(anim)
    return nil if !bbox
    return [bbox[4], bbox[5]]
  end

  #-----------------------------------------------------------------------------
  # Computes presentation scale multiplier for a battler bitmap (base * clamp).
  #-----------------------------------------------------------------------------
  def battler_scale_mult(anim, back, is_double)
    return 1.0 if !BATTLE_SPRITE_SCALING
    slot = if back
             is_double ? :back_double : :back_single
           else
             is_double ? :front_double : :front_single
           end
    base_mult = SPRITE_BASE_MULT[slot] || 1.0
    vis = sprite_visible_size(anim)
    return base_mult if !vis
    vis_w, vis_h = vis
    return base_mult if vis_w <= 0 || vis_h <= 0
    raw_zoom = back ? 2.0 : 1.0
    max_w, max_h = SPRITE_MAX_BOX[slot]
    eff_w = vis_w * raw_zoom * base_mult
    eff_h = vis_h * raw_zoom * base_mult
    clamp = [1.0, max_w.to_f / eff_w, max_h.to_f / eff_h].min
    clamp = 0.25 if clamp < 0.25
    return base_mult * clamp
  end

  #-----------------------------------------------------------------------------
  # Displayed species weight in Essentials tenths-of-kg (1000 == 100.0 kg).
  #-----------------------------------------------------------------------------
  def battler_display_weight(battler)
    return 0 if !battler
    pkmn = (battler.respond_to?(:displayPokemon) ? battler.displayPokemon : nil) ||
           (battler.respond_to?(:pokemon) ? battler.pokemon : nil)
    species = pkmn ? pkmn.species : (battler.respond_to?(:species) ? battler.species : nil)
    form    = pkmn ? (pkmn.form rescue 0) : (battler.respond_to?(:form) ? (battler.form rescue 0) : 0)
    return 0 if !species || !defined?(GameData::Species)
    sdata = (GameData::Species.get_species_form(species, form) rescue nil)
    return sdata ? sdata.weight.to_i : 0
  end

  #-----------------------------------------------------------------------------
  # Authentic Gen-5 Heavy Landing eligibility predicate.
  # True for grounded Pokemon >= 100.0 kg (Emboar 150 kg, Milotic 162 kg,
  # Tyranitar 202 kg, Aggron 360 kg, Steelix 400 kg, Snorlax 460 kg,
  # Metagross 550 kg, Groudon 950 kg, etc.); false for airborne/levitating,
  # burrowing (:GROUNDED), or hovering/floating species.
  #-----------------------------------------------------------------------------
  def heavy_landing_pokemon?(battler)
    return false if !HEAVY_LANDING_ENABLED || !battler
    pkmn = (battler.respond_to?(:displayPokemon) ? battler.displayPokemon : nil) ||
           (battler.respond_to?(:pokemon) ? battler.pokemon : nil)
    species = pkmn ? pkmn.species : (battler.respond_to?(:species) ? battler.species : nil)
    form    = pkmn ? (pkmn.form rescue 0) : (battler.respond_to?(:form) ? (battler.form rescue 0) : 0)
    return false if !species || !defined?(GameData::Species)
    sdata = (GameData::Species.get_species_form(species, form) rescue nil)
    return false if !sdata

    # Essentials stores weight in tenths of a kilogram (1000 == 100.0 kg).
    return false if sdata.weight.to_i < HEAVY_LANDING_WEIGHT

    # Exclude airborne battlers (Flying-type, Levitate, Air Balloon, Magnet Rise, etc.).
    is_illusion = battler.respond_to?(:effects) && defined?(PBEffects::Illusion) &&
                  !battler.effects[PBEffects::Illusion].nil?
    if !is_illusion && battler.respond_to?(:airborne?)
      return false if (battler.airborne? rescue false)
    else
      types = (sdata.types || [])
      return false if types.include?(:FLYING)
      abils = ((sdata.abilities || []) + (sdata.hidden_abilities || []))
      return false if abils.include?(:LEVITATE)
    end

    # Exclude EBDX burrowing species (Diglett/Dugtrio etc.) that never drop from above.
    if defined?(EliteBattle) && EliteBattle.respond_to?(:get_data)
      dig = (EliteBattle.get_data(species, :Species, :GROUNDED, form) rescue nil)
      return false if dig
    end

    # Exclude clearly floating/hovering species (e.g. Dusknoir, Magnezone, Lunala, Miraidon).
    # Grounded heavy species like :MILOTIC are explicitly marked false in FLOATING (007).
    return false if respond_to?(:floating?) && floating?(species, form)

    return true
  end

  #-----------------------------------------------------------------------------
  # Plays verified heavy landing thud SE from disk.
  #-----------------------------------------------------------------------------
  def play_heavy_landing_se(weight = HEAVY_LANDING_WEIGHT)
    pitch = (weight.to_i >= SUPER_HEAVY_WEIGHT) ? 84 : 92
    if defined?(pbResolveAudioSE) && pbResolveAudioSE(HEAVY_LANDING_SE_PRIMARY)
      pbSEPlay(HEAVY_LANDING_SE_PRIMARY, 100, pitch)
    elsif defined?(pbResolveAudioSE) && pbResolveAudioSE(HEAVY_LANDING_SE_FALLBACK)
      pbSEPlay(HEAVY_LANDING_SE_FALLBACK, 90, 78)
    else
      pbSEPlay(HEAVY_LANDING_SE_PRIMARY, 100, pitch) rescue nil
    end
  end
end

#===============================================================================
# Handcrafted Gen-5 Pixel-Art Heavy Landing VFX
#   - Crisp 2px-grid pixel-art perspective ground shockwave ring (z = sprite.z - 1)
#   - Twin symmetrical pixel-art dust puffs bursting left & right from base feet
#   - Tiny kicked-up pixel clods arcing outward
#   - All Sprites & Bitmaps cleanly disposed in #dispose (called from ensure)
#===============================================================================
class PrismfallHeavyLandingFX
  TOTAL_FRAMES = 18

  # 16x13 crisp pixel-art cloud puff (rendered at 2px = 32x26, hard 0/255 alpha)
  PUFF_GRID = [
    ".....1111.......",
    "...11111111.....",
    "..1111111111....",
    ".111111111211...",
    ".1111111222211..",
    "111112222222211.",
    "1122222222222211",
    "1222222222222221",
    "1222222222222321",
    ".22222222233332.",
    ".2322223333333..",
    "..33333333333...",
    "....3333333....."
  ]

  def initialize(viewport, sprite, super_heavy = false)
    @viewport = viewport
    @sprites = []
    @owned_bitmaps = []
    @puffs = []
    @clods = []
    @ring = nil
    @frame = 0
    @disposed = false
    return if !viewport || viewport.disposed? || !sprite || sprite.disposed?

    is_back = (sprite.respond_to?(:index) && (sprite.index % 2 == 0))
    base_z  = sprite.z.to_i
    # Scale VFX cleanly to sprite plane (foe back-plane vs player foreground)
    sc = is_back ? 1.05 : 0.85
    sc *= 1.15 if super_heavy
    # Keep VFX proportional if camera is zoomed out (e.g. :SENDOUT vector zoom 0.5)
    z_ref = is_back ? [sprite.zoom_x.to_f, 0.45].max : [sprite.zoom_x.to_f / 0.80, 0.55].max
    sc *= [[z_ref, 0.65].max, 1.25].min

    # Anchor VFX right at the Pokemon's base feet (FOOT_LINE below sprite.y)
    foot_dy = (is_back ? 2.0 : 12.0) * [sprite.zoom_y.to_f, 0.5].max
    ax = sprite.x.to_f
    ay = sprite.y.to_f + foot_dy
    vp_h = viewport.rect ? viewport.rect.height : Graphics.height
    ay = [ay, vp_h - 8.0].min

    # 1. Build crisp pixel-art bitmaps (owned by this FX instance -> disposed in ensure)
    puff_bmp = build_puff_bitmap
    ring_bmp = build_ring_bitmap
    clod_bmp = build_clod_bitmap
    @owned_bitmaps.push(puff_bmp, ring_bmp, clod_bmp)

    # 2. Ground-impact perspective shockwave ring beneath the Pokemon's feet
    ring = Sprite.new(viewport)
    ring.bitmap = ring_bmp
    ring.ox = ring_bmp.width / 2
    ring.oy = ring_bmp.height / 2
    ring.x = ax.round
    ring.y = (ay - 2).round
    ring.z = [base_z - 1, 2].max
    ring.zoom_x = 0.45 * sc
    ring.zoom_y = 0.45 * sc
    ring.opacity = 245
    @ring = { :sprite => ring, :sc => sc }
    @sprites.push(ring)

    # 3. Twin symmetrical pixel-art dust puffs bursting left & right
    # [side (-1/+1), start_dx, start_dy, vx, vy, z_offset, base_zoom, mirror]
    specs = [
      [-1, -10, -2, -4.2, -1.2,  1, 0.95, true],
      [-1,  -6, -5, -2.8, -1.9, -1, 0.80, true],
      [-1, -14,  1, -5.0, -0.5,  1, 0.68, true],
      [-1,  -4,  2, -1.8, -0.7,  1, 0.72, false],
      [ 1,  10, -2,  4.2, -1.2,  1, 0.95, false],
      [ 1,   6, -5,  2.8, -1.9, -1, 0.80, false],
      [ 1,  14,  1,  5.0, -0.5,  1, 0.68, false],
      [ 1,   4,  2,  1.8, -0.7,  1, 0.72, true]
    ]
    specs.each do |side, dx0, dy0, vx, vy, dz, z0, mir|
      spr = Sprite.new(viewport)
      spr.bitmap = puff_bmp
      spr.ox = puff_bmp.width / 2
      spr.oy = puff_bmp.height / 2
      spr.mirror = mir
      spr.z = [base_z + dz, 2].max
      px = ax + dx0 * sc
      py = ay + dy0 * sc
      spr.x = px.round
      spr.y = py.round
      spr.zoom_x = z0 * 0.75 * sc
      spr.zoom_y = z0 * 0.75 * sc
      spr.opacity = 240
      @sprites.push(spr)
      @puffs.push({
        :sprite => spr, :x => px, :y => py,
        :vx => vx * sc, :vy => vy * sc,
        :zoom => z0 * 0.75 * sc, :zgrow => 0.028 * sc,
        :side => side
      })
    end

    # 4. Crisp 4x4 kicked-up pixel pebbles/clods arcing left & right
    [[-1, -12, -3.4, -3.2], [1, 12, 3.4, -3.2], [-1, -6, -2.0, -4.0], [1, 6, 2.0, -4.0]].each do |_s, dx0, vx, vy|
      spr = Sprite.new(viewport)
      spr.bitmap = clod_bmp
      spr.ox = clod_bmp.width / 2
      spr.oy = clod_bmp.height / 2
      spr.z = [base_z + 2, 3].max
      px = ax + dx0 * sc
      py = ay - 2.0 * sc
      spr.x = px.round
      spr.y = py.round
      spr.opacity = 255
      @sprites.push(spr)
      @clods.push({ :sprite => spr, :x => px, :y => py, :vx => vx * sc, :vy => vy * sc, :g => 0.45 * sc })
    end
  end

  def update
    return if @disposed
    @frame += 1

    # Expanding ground shockwave ring (fades cleanly over first 12 frames)
    if @ring && @ring[:sprite] && !@ring[:sprite].disposed?
      spr = @ring[:sprite]
      if @frame <= 12
        t = @frame / 12.0
        ease = 1.0 - ((1.0 - t)**2)
        spr.zoom_x = (0.45 + 0.90 * ease) * @ring[:sc]
        spr.zoom_y = (0.45 + 0.60 * ease) * @ring[:sc]
        spr.opacity = [(245 * (1.0 - t)).round, 0].max
      else
        spr.opacity = 0
        spr.visible = false
      end
    end

    # Twin outward pixel-art dust puffs (decelerate + gently swell + fade)
    @puffs.each do |p|
      spr = p[:sprite]
      next if !spr || spr.disposed?
      p[:x] += p[:vx]
      p[:y] += p[:vy]
      p[:vx] *= 0.85
      p[:vy] *= 0.86
      p[:zoom] += p[:zgrow]
      spr.x = p[:x].round
      spr.y = p[:y].round
      spr.zoom_x = p[:zoom]
      spr.zoom_y = p[:zoom]
      if @frame >= 7
        fade = (@frame - 6) / (TOTAL_FRAMES - 6).to_f
        spr.opacity = [(240 * (1.0 - fade)).round, 0].max
      end
    end

    # Kicked-up pixel clods following short gravity arc
    @clods.each do |c|
      spr = c[:sprite]
      next if !spr || spr.disposed?
      c[:x] += c[:vx]
      c[:y] += c[:vy]
      c[:vy] += c[:g]
      spr.x = c[:x].round
      spr.y = c[:y].round
      if @frame >= 10
        spr.opacity = [spr.opacity - 36, 0].max
      end
    end
  end

  def dispose
    return if @disposed
    @disposed = true
    @sprites.each { |s| s.dispose if s && !s.disposed? }
    @sprites.clear
    @owned_bitmaps.each { |b| b.dispose if b && !b.disposed? }
    @owned_bitmaps.clear
    @puffs.clear
    @clods.clear
    @ring = nil
  end

  private

  def build_puff_bitmap
    pw = PUFF_GRID[0].length
    ph = PUFF_GRID.length
    bmp = Bitmap.new(pw * 2, ph * 2)
    pal = {
      "1" => Color.new(248, 242, 224, 255), # warm cream highlight
      "2" => Color.new(214, 198, 168, 255), # dusty tan midtone
      "3" => Color.new(152, 134, 108, 255)  # grounded earth shadow
    }
    PUFF_GRID.each_with_index do |row, y|
      row.each_char.with_index do |ch, x|
        col = pal[ch]
        bmp.fill_rect(x * 2, y * 2, 2, 2, col) if col
      end
    end
    return bmp
  end

  def build_ring_bitmap
    rw = 56
    rh = 16
    bmp = Bitmap.new(rw * 2, rh * 2)
    cx = (rw - 1) / 2.0
    cy = (rh - 1) / 2.0
    rx = 25.5
    ry = 6.2
    c_hi  = Color.new(248, 242, 224, 255)
    c_rim = Color.new(178, 162, 136, 255)
    rh.times do |y|
      rw.times do |x|
        d = Math.sqrt((((x - cx) / rx)**2) + (((y - cy) / ry)**2))
        if d >= 0.80 && d <= 1.02
          col = (d >= 0.86 && d <= 0.96) ? c_hi : c_rim
          bmp.fill_rect(x * 2, y * 2, 2, 2, col)
        end
      end
    end
    return bmp
  end

  def build_clod_bitmap
    bmp = Bitmap.new(4, 4)
    bmp.fill_rect(0, 0, 4, 4, Color.new(148, 130, 104, 255))
    bmp.fill_rect(0, 0, 2, 2, Color.new(236, 224, 198, 255))
    return bmp
  end
end

#===============================================================================
# EBDX Hooks (only active when Elite Battle: DX is loaded)
#===============================================================================
if defined?(DynamicPokemonSprite) && defined?(EliteBattle)

  class DynamicPokemonSprite
    attr_accessor :pf_sendout_zoom_scale

    # Side-aware doubles check (2v2 uses doubles scale on both sides; 2v1 lets solo boss keep singles scale).
    def pf_double_side?
      if @battle && @battle.respond_to?(:pbSideSize)
        return @battle.pbSideSize(@index % 2) >= 2
      end
      return @doublebattle ? true : false
    end

    def pf_base_scale_mult
      return 1.0 if is_a?(DynamicTrainerSprite) || !PrismfallEBDX::BATTLE_SPRITE_SCALING
      back = (@index % 2 == 0)
      dbl = pf_double_side?
      slot = if back
               dbl ? :back_double : :back_single
             else
               dbl ? :front_double : :front_single
             end
      return PrismfallEBDX::SPRITE_BASE_MULT[slot] || 1.0
    end

    def pf_recompute_scale_mult
      return (@pf_scale_mult = 1.0) if is_a?(DynamicTrainerSprite) || !PrismfallEBDX::BATTLE_SPRITE_SCALING
      @pf_scale_mult = PrismfallEBDX.battler_scale_mult(@bitmap, (@index % 2 == 0), pf_double_side?)
      return @pf_scale_mult
    end

    def pf_scale_mult
      return 1.0 if is_a?(DynamicTrainerSprite) || !PrismfallEBDX::BATTLE_SPRITE_SCALING
      return pf_base_scale_mult if @isSub
      return @pf_scale_mult || pf_recompute_scale_mult
    end

    # Raw unscaled setters: guarantees zero double-multiplication from animateScene / Mega / FormChange.
    alias prismfall_pres_zoom_x= zoom_x= unless method_defined?(:prismfall_pres_zoom_x=)
    alias prismfall_pres_zoom_y= zoom_y= unless method_defined?(:prismfall_pres_zoom_y=)

    def pf_set_raw_zoom(zx, zy = zx)
      self.prismfall_pres_zoom_x = zx
      self.prismfall_pres_zoom_y = zy
    end

    def zoom_x=(val)
      if @pf_sendout_zoom_scale && !is_a?(DynamicTrainerSprite) && PrismfallEBDX::BATTLE_SPRITE_SCALING
        val = val.to_f * pf_scale_mult
      end
      self.prismfall_pres_zoom_x = val
    end

    def zoom_y=(val)
      if @pf_sendout_zoom_scale && !is_a?(DynamicTrainerSprite) && PrismfallEBDX::BATTLE_SPRITE_SCALING
        val = val.to_f * pf_scale_mult
      end
      self.prismfall_pres_zoom_y = val
    end

    # Recompute scale multiplier whenever a Pokemon bitmap loads; preserve live zoom smoothly across
    # Mega Evolution (:MEGAEVOLUTION2) and mid-battle Form Changes (:FORMCHANGE).
    alias prismfall_pres_setPokemonBitmap setPokemonBitmap unless method_defined?(:prismfall_pres_setPokemonBitmap)
    def setPokemonBitmap(pokemon, back = false, species = nil)
      old_mult = (@pf_scale_mult && @pf_scale_mult > 0) ? @pf_scale_mult : nil
      prev_zx = (@sprite && !@sprite.disposed?) ? @sprite.zoom_x.to_f : 0.0
      prev_zy = (@sprite && !@sprite.disposed?) ? @sprite.zoom_y.to_f : 0.0
      prismfall_pres_setPokemonBitmap(pokemon, back, species)
      return if is_a?(DynamicTrainerSprite) || !PrismfallEBDX::BATTLE_SPRITE_SCALING
      new_mult = pf_recompute_scale_mult
      if old_mult && prev_zx > 0 && prev_zy > 0 && !@pf_sendout_zoom_scale
        ratio = new_mult.to_f / old_mult.to_f
        pf_set_raw_zoom(prev_zx * ratio, prev_zy * ratio)
      end
    end

    # Keep Substitute doll scale clean even on massive clamped species (e.g. Wailord/Rayquaza).
    alias prismfall_pres_setSubstitute setSubstitute unless method_defined?(:prismfall_pres_setSubstitute)
    def setSubstitute
      old_mult = pf_scale_mult
      prev_zx = (@sprite && !@sprite.disposed?) ? @sprite.zoom_x.to_f : 0.0
      prev_zy = (@sprite && !@sprite.disposed?) ? @sprite.zoom_y.to_f : 0.0
      prismfall_pres_setSubstitute
      return if is_a?(DynamicTrainerSprite) || !PrismfallEBDX::BATTLE_SPRITE_SCALING
      new_mult = pf_scale_mult
      if old_mult > 0 && prev_zx > 0 && prev_zy > 0
        ratio = new_mult.to_f / old_mult.to_f
        pf_set_raw_zoom(prev_zx * ratio, prev_zy * ratio)
      end
    end

    alias prismfall_pres_removeSubstitute removeSubstitute unless method_defined?(:prismfall_pres_removeSubstitute)
    def removeSubstitute
      old_mult = pf_scale_mult
      prev_zx = (@sprite && !@sprite.disposed?) ? @sprite.zoom_x.to_f : 0.0
      prev_zy = (@sprite && !@sprite.disposed?) ? @sprite.zoom_y.to_f : 0.0
      prismfall_pres_removeSubstitute
      return if is_a?(DynamicTrainerSprite) || !PrismfallEBDX::BATTLE_SPRITE_SCALING
      new_mult = pf_scale_mult
      if old_mult > 0 && prev_zx > 0 && prev_zy > 0
        ratio = new_mult.to_f / old_mult.to_f
        pf_set_raw_zoom(prev_zx * ratio, prev_zy * ratio)
      end
    end
  end

  class Battle::Scene
    #---------------------------------------------------------------------------
    # Apply global battle sprite scale & bounding clamp on every aligned frame.
    #---------------------------------------------------------------------------
    if method_defined?(:animateScene)
      alias prismfall_pres_animateScene animateScene unless method_defined?(:prismfall_pres_animateScene)
      def animateScene(align = false, smanim = false, &block)
        prismfall_pres_animateScene(align, smanim, &block)
        return if !align || !PrismfallEBDX::BATTLE_SPRITE_SCALING || !@battle || !@sprites || !@vector
        z_raw = @vector.zoom1.to_f
        z_cam = (z_raw > 0) ? (z_raw**0.75) : 0.0
        @battle.battlers.each_with_index do |b, i|
          next if !b
          sp = @sprites["pokemon_#{i}"]
          next if !sp || sp.disposed? || sp.is_a?(DynamicTrainerSprite)
          base_zoom = (i % 2 == 0) ? 2.0 : 1.0
          dmax = (i % 2 == 0) ? (4.0 / EliteBattle::BACK_SPRITE_SCALE) : 4.0
          z = z_cam * base_zoom * (sp.dynamax ? dmax : 1.0) * sp.pf_scale_mult
          sp.pf_set_raw_zoom(z, z)
        end
      end
    end

    #---------------------------------------------------------------------------
    # Scale Pokeball release pop-out curve seamlessly to target clamped size.
    #---------------------------------------------------------------------------
    if method_defined?(:trainerBattlerSendOut)
      alias prismfall_pres_trainerBattlerSendOut trainerBattlerSendOut unless method_defined?(:prismfall_pres_trainerBattlerSendOut)
      def trainerBattlerSendOut(sendOuts, startBattle = false)
        flagged = []
        if PrismfallEBDX::BATTLE_SPRITE_SCALING && sendOuts.is_a?(Array) && @sprites
          sendOuts.each do |b|
            battler = @battlers[b[0]]
            next if !battler
            sp = @sprites["pokemon_#{battler.index}"]
            next if !sp || sp.disposed? || sp.is_a?(DynamicTrainerSprite)
            sp.pf_sendout_zoom_scale = true
            flagged.push(sp)
          end
        end
        begin
          return prismfall_pres_trainerBattlerSendOut(sendOuts, startBattle)
        ensure
          flagged.each { |sp| sp.pf_sendout_zoom_scale = false if sp && !sp.disposed? }
        end
      end
    end

    if method_defined?(:playerBattlerSendOut)
      alias prismfall_pres_playerBattlerSendOut playerBattlerSendOut unless method_defined?(:prismfall_pres_playerBattlerSendOut)
      def playerBattlerSendOut(sendOuts, startBattle = false)
        flagged = []
        if PrismfallEBDX::BATTLE_SPRITE_SCALING && sendOuts.is_a?(Array) && @sprites
          sendOuts.each do |b|
            battler = @battlers[b[0]]
            next if !battler
            sp = @sprites["pokemon_#{battler.index}"]
            next if !sp || sp.disposed? || sp.is_a?(DynamicTrainerSprite)
            sp.pf_sendout_zoom_scale = true
            flagged.push(sp)
          end
        end
        begin
          return prismfall_pres_playerBattlerSendOut(sendOuts, startBattle)
        ensure
          flagged.each { |sp| sp.pf_sendout_zoom_scale = false if sp && !sp.disposed? }
        end
      end
    end

    #---------------------------------------------------------------------------
    # Gen-5 Heavy Landing: gravity-accelerated airborne drop onto battlebase.
    #---------------------------------------------------------------------------
    if method_defined?(:sendoutDropPkmn)
      alias prismfall_pres_sendoutDropPkmn sendoutDropPkmn unless method_defined?(:prismfall_pres_sendoutDropPkmn)
      def sendoutDropPkmn(sendOuts, orgcord, dig, z3, drop)
        return prismfall_pres_sendoutDropPkmn(sendOuts, orgcord, dig, z3, drop) if !PrismfallEBDX::HEAVY_LANDING_ENABLED
        follower_idx = (EliteBattle.follower(@battle) rescue nil)
        shadowless = (@sprites["battlebg"] && @sprites["battlebg"].data.is_a?(Hash) &&
                      @sprites["battlebg"].data["noshadow"] == true)

        entries = []
        has_heavy = false
        sendOuts.each_with_index do |b, m|
          battler = @battlers[b[0]]
          next if !battler
          i = battler.index
          next if i == follower_idx
          sp = @sprites["pokemon_#{i}"]
          next if !sp || sp.disposed?
          is_dig = dig[m] ? true : false
          if !is_dig
            sp.y += (orgcord[m] - sp.oy) * z3
            sp.oy = orgcord[m]
          end
          start_y  = sp.y.to_f
          target_y = is_dig ? start_y : (start_y + (drop.to_f * 10.0))
          is_heavy = !is_dig && !shadowless && PrismfallEBDX.heavy_landing_pokemon?(battler)
          has_heavy = true if is_heavy
          hover_y = target_y - PrismfallEBDX::HEAVY_LANDING_DROP_PX
          entries.push({
            :sprite => sp, :dig => is_dig, :heavy => is_heavy,
            :start_y => start_y, :target_y => target_y, :hover_y => hover_y
          })
        end

        drop_frames = PrismfallEBDX::HEAVY_LANDING_DROP_FRAMES
        if has_heavy
          # 3 frames into poised ~26px airborne drop height + 2-frame weight hang + 8-frame gravity slam
          pre_frames   = 3
          hang_frames  = 2
          total_frames = pre_frames + hang_frames + drop_frames
          light_frames = 8
          total_frames.times do |f|
            entries.each do |e|
              sp = e[:sprite]
              next if !sp || sp.disposed?
              if e[:dig]
                sp.showshadow = true if f == total_frames - 1
              elsif e[:heavy]
                if f < pre_frames
                  t = (f + 1) / pre_frames.to_f
                  sp.y = (e[:start_y] + (e[:hover_y] - e[:start_y]) * t).round
                elsif f < pre_frames + hang_frames
                  sp.y = e[:hover_y].round
                else
                  k = f - (pre_frames + hang_frames) + 1
                  t = k / drop_frames.to_f
                  sp.y = (e[:hover_y] + (e[:target_y] - e[:hover_y]) * (t * t)).round
                  if k >= drop_frames
                    sp.y = e[:target_y].round
                    sp.showshadow = true
                  end
                end
              else
                if f < light_frames
                  t = (f + 1) / light_frames.to_f
                  sp.y = (e[:start_y] + (e[:target_y] - e[:start_y]) * (t**1.3)).round
                  if f == light_frames - 1
                    sp.y = e[:target_y].round
                    sp.showshadow = true
                  end
                end
              end
            end
            self.wait(1, false)
          end
        else
          # Light/airborne send-out: crisp 8-frame smooth drop
          light_frames = 8
          light_frames.times do |f|
            t = (f + 1) / light_frames.to_f
            entries.each do |e|
              sp = e[:sprite]
              next if !sp || sp.disposed?
              if e[:dig]
                sp.showshadow = true if f == light_frames - 1
              else
                sp.y = (e[:start_y] + (e[:target_y] - e[:start_y]) * (t**1.3)).round
                if f == light_frames - 1
                  sp.y = e[:target_y].round
                  sp.showshadow = true
                end
              end
            end
            self.wait(1, false)
          end
        end
      end
    end

    #---------------------------------------------------------------------------
    # Gen-5 Heavy Landing: Impact SE + damped vertical viewport micro-shake +
    # handcrafted pixel-art ground ring & twin dust puffs (strict ensure cleanup).
    #---------------------------------------------------------------------------
    if method_defined?(:sendoutScreenShake)
      alias prismfall_pres_sendoutScreenShake sendoutScreenShake unless method_defined?(:prismfall_pres_sendoutScreenShake)
      def sendoutScreenShake(sendOuts, dig, startBattle, alt, dust)
        return prismfall_pres_sendoutScreenShake(sendOuts, dig, startBattle, alt, dust) if !PrismfallEBDX::HEAVY_LANDING_ENABLED
        follower_idx = (EliteBattle.follower(@battle) rescue nil)
        shadowless = (@sprites["battlebg"] && @sprites["battlebg"].data.is_a?(Hash) &&
                      @sprites["battlebg"].data["noshadow"] == true)

        heavy_entries = []
        light_grounded = false
        max_weight = 0

        sendOuts.each_with_index do |b, m|
          battler = @battlers[b[0]]
          next if !battler
          i = battler.index
          val = (defined?(getBattlerAltitude) ? getBattlerAltitude(battler) : 0)
          val = 0 if val.nil?
          val = 1 if dig[m]
          alt.push(val)
          next if i == follower_idx
          if @sprites["pokeball#{i}"] && !@sprites["pokeball#{i}"].disposed?
            @sprites["pokeball#{i}"].dispose
          end
          next if shadowless || dig[m]
          if PrismfallEBDX.heavy_landing_pokemon?(battler)
            wt = PrismfallEBDX.battler_display_weight(battler)
            max_weight = wt if wt > max_weight
            heavy_entries.push([i, wt])
          elsif val < 1
            light_grounded = true
          end
        end

        if !heavy_entries.empty?
          PrismfallEBDX.play_heavy_landing_se(max_weight)
          offsets = (max_weight >= PrismfallEBDX::SUPER_HEAVY_WEIGHT) ?
                    PrismfallEBDX::SUPER_HEAVY_SHAKE_OFFSETS :
                    PrismfallEBDX::HEAVY_SHAKE_OFFSETS
          orig_vp_oy = (@viewport && !@viewport.disposed?) ? @viewport.oy : 0
          fx_list = []
          begin
            heavy_entries.each do |idx, wt|
              sp = @sprites["pokemon_#{idx}"]
              next if !sp || sp.disposed?
              fx_list.push(PrismfallHeavyLandingFX.new(@viewport, sp, wt >= PrismfallEBDX::SUPER_HEAVY_WEIGHT))
            end
            PrismfallHeavyLandingFX::TOTAL_FRAMES.times do |f|
              if @viewport && !@viewport.disposed?
                dy = (f < offsets.length) ? offsets[f] : 0
                @viewport.oy = orig_vp_oy + dy
              end
              fx_list.each(&:update)
              self.wait(1, false)
            end
          ensure
            @viewport.oy = orig_vp_oy if @viewport && !@viewport.disposed?
            fx_list.each(&:dispose)
          end
          return true
        end

        # Light grounded Pokemon: subtle tap SE + minimal 1px settle (zero heavy tremor/dust)
        if light_grounded
          pbSEPlay("EBDX/Drop") rescue nil
          orig_vp_oy = (@viewport && !@viewport.disposed?) ? @viewport.oy : 0
          begin
            [1, 1, 0, 0].each do |dy|
              @viewport.oy = orig_vp_oy + dy if @viewport && !@viewport.disposed?
              self.wait(1, false)
            end
          ensure
            @viewport.oy = orig_vp_oy if @viewport && !@viewport.disposed?
          end
        end
        return false
      end
    end

    #---------------------------------------------------------------------------
    # Clean disposal guard for EBDX's sendoutDustAnim (avoids EBDX's sprite leak).
    #---------------------------------------------------------------------------
    if method_defined?(:sendoutDustAnim)
      alias prismfall_pres_sendoutDustAnim sendoutDustAnim unless method_defined?(:prismfall_pres_sendoutDustAnim)
      def sendoutDustAnim(sendOuts, heavy, dust, alt)
        return prismfall_pres_sendoutDustAnim(sendOuts, heavy, dust, alt) if !PrismfallEBDX::HEAVY_LANDING_ENABLED
        if dust.is_a?(Hash)
          dust.each_value { |d| d.dispose if d && d.respond_to?(:dispose) }
          dust.clear
        end
      end
    end
  end
end
