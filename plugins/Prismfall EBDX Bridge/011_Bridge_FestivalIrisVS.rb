#===============================================================================
# Prismfall EBDX Bridge - 011 B2W2 Champion / Festival of Champions VS Cut-In
#-------------------------------------------------------------------------------
# Adapted from our verified 1:1 B2W2 Champion Iris cut-in for Pokémon Prismfall:
#
#   * Triggers automatically for ALL Festival of Champions rounds on Map 491
#     (Temple-Arena of the Blessing - Altar Stage: R16 Juno/Astrid, QF Tessa/Mila,
#      SF Reid/Roman, Grand Final Champion Harlan, Crucible Climax Director Orin),
#     plus Champion Harlan / Director Orin anywhere, or `force_next = true`.
#   * Dynamically matches the post-reveal VS background (3.30 - 5.84s) to the
#     EXACT real battle arena for the fight (`field_prism_arena_hd`, `field_colosseum`,
#     `field_eclipse_finalis`, `field_mountain`, `field_grand_stage`, etc.) via
#     `$game_temp.battle_rules["field"]` -> `FieldEffects` -> `PrismfallEBDX`.
#   * Dynamically resolves ALL 6 protagonists (`PLAYER_A..F`) on the left and
#     any Festival opponent (dedicated `iris_<CAST>_full.png` when present, else
#     crisp Frame 0 from their `Graphics/Trainers/<TRAINER_TYPE>.png` full-body
#     strip) on the right, preserving exact B2W2 Champion proportions & eye-lines.
#   * Hands off seamlessly into `010_Bridge_VersusIntro.rb`'s B2W2 silhouette
#     camera pullback & 16-frame pose on the exact same live EBDX battle arena.
#===============================================================================
module PrismfallFestivalVS
  ENABLED       = true
  ALWAYS_TYPES  = [:CHAMPION_HARLAN, :CHAMPION_VALEN, :DIRECTOR_ORIN]
  FESTIVAL_MAPS = [491]   # Temple-Arena of the Blessing - Altar Stage
  TOTAL_SECONDS = 7.55

  # Subtle opponent-side pre-reveal spotlight accent RGBs matching PrismfallVS::THEMES
  CURTAIN_RGB = {
    :gold   => [72, 54, 18],
    :violet => [46, 22, 74],
    :blue   => [16, 36, 76],
    :teal   => [14, 58, 66],
    :red    => [74, 20, 30],
    :rose   => [72, 24, 52],
    :green  => [18, 60, 36],
    :grey   => [38, 42, 58]
  }

  # Fields where a subtle drifting starlight/prismatic shimmer complements the arena
  SHIMMER_FIELDS = [:PRISM_ARENA, :STARLIGHT, :ECLIPSE_FINALIS, :MIRROR_ARENA, :CRYSTAL_CAVERN, :DARK_CRYSTAL]

  @force_next = false
  class << self; attr_accessor :force_next; end

  def self.has_full_art?(trainer)
    return false if !trainer
    fid = (defined?(PrismfallVS) ? PrismfallVS.cast_id(trainer) : nil) || trainer.name.to_s.upcase
    return true if pbResolveBitmap("Graphics/EBDX/VS/iris_#{fid.to_s.downcase}_full")
    return false
  end

  def self.applies?(battle_type, foe)
    return false if !ENABLED || !defined?(PrismfallVS) || !PrismfallVS::ENABLED
    return false if !foe || foe.length != 1 || battle_type.even?
    return false if PrismfallVS::OFF_SWITCH && $game_switches && $game_switches[PrismfallVS::OFF_SWITCH]
    if @force_next
      @force_next = false
      return true
    end
    return false if !has_full_art?(foe[0])
    return true if ALWAYS_TYPES.include?(foe[0].trainer_type)
    map_id = ($game_map ? $game_map.map_id : nil)
    return true if map_id && FESTIVAL_MAPS.include?(map_id)
    return false
  end

  # Resolves [field_id, stage] for the upcoming battle before Battle::Scene starts.
  def self.resolve_upcoming_field(trainer = nil)
    rules = ($game_temp && $game_temp.respond_to?(:battle_rules) && $game_temp.battle_rules.is_a?(Hash)) ? $game_temp.battle_rules : {}
    if rules.key?("field")
      fid = rules["field"]
      stg = rules["fieldStage"] || 1
      return [fid, stg] if fid && fid != :NONE
    end
    map_id = ($game_map ? $game_map.map_id : nil)
    if defined?(FieldEffects) && map_id
      entry = FieldEffects::MAP_FIELDS[map_id] || FieldEffects::MAP_DEFAULT_FIELDS[map_id]
      if FieldEffects::MAP_NIGHT_FIELDS[map_id] && (FieldEffects.night? rescue false)
        ne = FieldEffects::MAP_NIGHT_FIELDS[map_id]
        nid = FieldEffects.split_field_entry(ne)[0] rescue nil
        entry = ne if nid && (FieldEffects.exists?(nid) rescue false)
      end
      fid, stg = (FieldEffects.split_field_entry(entry) rescue [entry, 1])
      stg = rules["fieldStage"] if rules["fieldStage"]
      return [fid, stg || 1] if fid && fid != :NONE
    end
    return [:PRISM_ARENA, 1] if map_id && FESTIVAL_MAPS.include?(map_id)
    return [:PRISM_ARENA, 1] if trainer && ALWAYS_TYPES.include?(trainer.trainer_type)
    return [:COLOSSEUM, 1]
  end

  # Resolves the exact EBDX battleback path matching the upcoming arena.
  def self.resolve_arena_bitmap_path(field_id, stage = 1)
    bd = nil
    if defined?(PrismfallEBDX) && PrismfallEBDX.respond_to?(:backdrop_name)
      bd = PrismfallEBDX.backdrop_name(field_id, stage)
    end
    bd = "field_#{field_id.to_s.downcase}" if (bd.nil? || bd.empty?) && field_id && field_id != :NONE
    bd = "field_prism_arena" if bd.nil? || bd.empty?
    base_dir = "Graphics/EBDX/Battlebacks/battlebg/"
    ["#{base_dir}#{bd}_hd", "#{base_dir}#{bd}", "#{base_dir}field_prism_arena_hd", "#{base_dir}field_prism_arena"].each do |p|
      return p if pbResolveBitmap(p)
    end
    return nil
  end

  #=============================================================================
  class Sequence
    # 7 drifting pure-white 4-point diamond sparkles (2x coords + drift vector)
    FLARE_COORDS = [
      [48,  104, 0.92, -12,  8],
      [36,  256, 0.78, -10, 10],
      [152, 336, 0.72,  -8,  8],
      [348,  48, 0.85,  10, -8],
      [468,  96, 0.95,  12,  6],
      [456, 268, 0.82,  10, 10],
      [304, 328, 0.70,   8,  8]
    ]

    def initialize(viewport, trainer)
      @vp = viewport
      @trainer = trainer
      @s = {}
      @flares = []
      @bolts = []
      @owned_bmps = []
      @disposed = false
      @w = Graphics.width
      @h = Graphics.height
      @cx = @w / 2
      @cy = @h / 2
      base_z = @vp.z

      @pl_id  = (defined?(PrismfallVS) ? PrismfallVS.player_id : "PLAYER_A")
      @foe_id = (defined?(PrismfallVS) ? PrismfallVS.cast_id(@trainer) : nil) || "HARLAN"
      @foe_theme = (defined?(PrismfallVS) && PrismfallVS::THEMES[@foe_id]) || :violet
      @field_id, @field_stage = PrismfallFestivalVS.resolve_upcoming_field(@trainer)

      # --- 0. Overworld snap + encounter flash + fast bulging round black iris wipe
      @s["world"] = Sprite.new(@vp)
      @s["world"].snap_screen
      @s["world"].z = 1

      @s["iris_wipe"] = Sprite.new(@vp)
      @s["iris_wipe"].bitmap = build_bulging_iris_wipe(260)
      @s["iris_wipe"].ox = 130; @s["iris_wipe"].oy = 130
      @s["iris_wipe"].x = @cx; @s["iris_wipe"].y = @cy
      @s["iris_wipe"].zoom_x = @s["iris_wipe"].zoom_y = 0.0
      @s["iris_wipe"].z = 3

      # --- 1. Solid black backdrop + pre-reveal rose-crimson / opponent-themed curtains
      @s["black_bg"] = Sprite.new(@vp)
      @s["black_bg"].bitmap = make_bmp(@w, @h)
      @s["black_bg"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["black_bg"].visible = false; @s["black_bg"].z = 4

      @s["crimson_bg"] = Sprite.new(@vp)
      @s["crimson_bg"].bitmap = build_crimson_spotlight(@cx, @h)
      @s["crimson_bg"].x = 0; @s["crimson_bg"].y = 0
      @s["crimson_bg"].opacity = 0; @s["crimson_bg"].visible = false; @s["crimson_bg"].z = 5

      accent = PrismfallFestivalVS::CURTAIN_RGB[@foe_theme] || [38, 18, 68]
      @s["cobalt_bg"] = Sprite.new(@vp)
      @s["cobalt_bg"].bitmap = build_foe_spotlight(@cx, @h, accent)
      @s["cobalt_bg"].x = @cx; @s["cobalt_bg"].y = 0
      @s["cobalt_bg"].opacity = 0; @s["cobalt_bg"].visible = false; @s["cobalt_bg"].z = 5

      # --- 2. EXACT ARENA-MATCHED POST-REVEAL BACKDROP (slow breathing zoom + vignette!)
      arena_path = PrismfallFestivalVS.resolve_arena_bitmap_path(@field_id, @field_stage)
      arena_bmp  = build_arena_backdrop(arena_path)
      @s["arena_bg"] = Sprite.new(@vp)
      @s["arena_bg"].bitmap = arena_bmp
      @s["arena_bg"].ox = arena_bmp.width / 2
      @s["arena_bg"].oy = arena_bmp.height / 2
      @s["arena_bg"].x = @cx; @s["arena_bg"].y = @cy
      @s["arena_bg"].tone = Tone.new(-62, -66, -54, 0)
      @s["arena_bg"].visible = false
      @s["arena_bg"].z = 6

      # Subtle prismatic/starlight shimmer veil over cosmic/prism arenas (keeps arena 100% readable!)
      @use_shimmer = PrismfallFestivalVS::SHIMMER_FIELDS.include?(@field_id)
      @space_plane = Plane.new(@vp)
      @space_plane.bitmap = load_ebdx_vs("iris_space_tile") || build_fallback_space(@w, @h)
      @space_plane.blend_type = 1
      @space_plane.opacity = @use_shimmer ? 54 : 0
      @space_plane.visible = false
      @space_plane.z = 7

      @s["arena_vig"] = Sprite.new(@vp)
      @s["arena_vig"].bitmap = build_arena_vignette(@w, @h)
      @s["arena_vig"].visible = false
      @s["arena_vig"].z = 8

      # --- 3. Strict 50/50 clipped viewports for full-body Player (A-F) & Opponent VS illustrations
      @left_vp  = Viewport.new(0, 0, @cx, @h);   @left_vp.z  = base_z + 10
      @right_vp = Viewport.new(@cx, 0, @cx, @h); @right_vp.z = base_z + 10
      @over     = Viewport.new(0, 0, @w, @h);    @over.z     = base_z + 20

      pl_bmp, pl_zoom, pl_y_off   = resolve_player_full_art(@pl_id)
      foe_bmp, foe_zoom, foe_y_off = resolve_foe_full_art(@trainer, @foe_id)
      @pl_base_y  = @h + pl_y_off
      @foe_base_y = @h + foe_y_off

      @s["player"] = Sprite.new(@left_vp)
      @s["player"].bitmap = pl_bmp if pl_bmp
      if pl_bmp
        @s["player"].ox = pl_bmp.width / 2
        @s["player"].oy = pl_bmp.height
      end
      @s["player"].zoom_x = @s["player"].zoom_y = pl_zoom
      @s["player"].x = @cx / 2 + 4
      @s["player"].y = -@h
      @s["player"].visible = false
      @s["player"].z = 10

      @s["foe"] = Sprite.new(@right_vp)
      @s["foe"].bitmap = foe_bmp if foe_bmp
      if foe_bmp
        @s["foe"].ox = foe_bmp.width / 2
        @s["foe"].oy = foe_bmp.height
      end
      @s["foe"].zoom_x = @s["foe"].zoom_y = foe_zoom
      @s["foe"].x = @cx / 2 + 12
      @s["foe"].y = @foe_base_y
      @s["foe"].tone = Tone.new(-140, -172, -135, 30)
      @s["foe"].opacity = 0
      @s["foe"].visible = false
      @s["foe"].z = 10

      # --- 4. Real-DS feathered plasma bolt column (iris_bolt0..5.png)
      6.times { |i| @bolts << load_ebdx_vs("iris_bolt#{i}") }
      @s["bolt"] = Sprite.new(@over)
      @s["bolt"].bitmap = @bolts[0] if @bolts[0]
      if @bolts[0]
        @s["bolt"].ox = @bolts[0].width / 2
        @s["bolt"].oy = @bolts[0].height / 2
      end
      @s["bolt"].x = @cx; @s["bolt"].y = @cy
      @s["bolt"].blend_type = 1
      @s["bolt"].visible = false; @s["bolt"].z = 14

      # --- 5. Pure-white vertical seam slivers during wide cock-back (2.95 - 3.28s)
      slv_bmp = build_seam_sliver(8, 190)
      @s["sliver_top"] = Sprite.new(@over)
      @s["sliver_top"].bitmap = slv_bmp
      @s["sliver_top"].ox = 4; @s["sliver_top"].oy = 0
      @s["sliver_top"].x = @cx; @s["sliver_top"].y = -190
      @s["sliver_top"].blend_type = 1
      @s["sliver_top"].visible = false; @s["sliver_top"].z = 15

      @s["sliver_bot"] = Sprite.new(@over)
      @s["sliver_bot"].bitmap = slv_bmp
      @s["sliver_bot"].ox = 4; @s["sliver_bot"].oy = 190
      @s["sliver_bot"].x = @cx; @s["sliver_bot"].y = @h + 190
      @s["sliver_bot"].blend_type = 1
      @s["sliver_bot"].visible = false; @s["sliver_bot"].z = 15

      # --- 6. Reveal shockwave glow + mid-hold pulse ring
      sw_bmp = load_ebdx_vs("iris_shockwave")
      @s["shockwave"] = Sprite.new(@over)
      @s["shockwave"].bitmap = sw_bmp if sw_bmp
      if sw_bmp
        @s["shockwave"].ox = sw_bmp.width / 2
        @s["shockwave"].oy = sw_bmp.height / 2
      end
      @s["shockwave"].x = @cx; @s["shockwave"].y = @cy + 12
      @s["shockwave"].blend_type = 1
      @s["shockwave"].visible = false; @s["shockwave"].z = 18

      ring_bmp = load_ebdx_vs("iris_ring")
      @s["ring"] = Sprite.new(@over)
      @s["ring"].bitmap = ring_bmp if ring_bmp
      if ring_bmp
        @s["ring"].ox = ring_bmp.width / 2
        @s["ring"].oy = ring_bmp.height / 2
      end
      @s["ring"].x = @cx; @s["ring"].y = @cy + 14
      @s["ring"].blend_type = 1
      @s["ring"].visible = false; @s["ring"].z = 19

      # --- 7. Upright condensed black-outlined B2W2 "V", "S", "." + plunge white silhouettes
      @v_col = load_ebdx_vs("iris_vs_v")
      @s_col = load_ebdx_vs("iris_vs_s")
      @v_wht = load_ebdx_vs("iris_vs_v_white")
      @s_wht = load_ebdx_vs("iris_vs_s_white")
      dot_bmp = load_ebdx_vs("iris_vs_dot")

      @s["vs_v"] = Sprite.new(@over)
      @s["vs_v"].bitmap = @v_wht || @v_col
      if @s["vs_v"].bitmap
        @s["vs_v"].ox = @s["vs_v"].bitmap.width / 2
        @s["vs_v"].oy = @s["vs_v"].bitmap.height / 2
      end
      @s["vs_v"].visible = false; @s["vs_v"].z = 22

      @s["vs_s"] = Sprite.new(@over)
      @s["vs_s"].bitmap = @s_wht || @s_col
      if @s["vs_s"].bitmap
        @s["vs_s"].ox = @s["vs_s"].bitmap.width / 2
        @s["vs_s"].oy = @s["vs_s"].bitmap.height / 2
      end
      @s["vs_s"].visible = false; @s["vs_s"].z = 22

      @s["vs_dot"] = Sprite.new(@over)
      @s["vs_dot"].bitmap = dot_bmp if dot_bmp
      if dot_bmp
        @s["vs_dot"].ox = dot_bmp.width / 2
        @s["vs_dot"].oy = dot_bmp.height / 2
      end
      @s["vs_dot"].x = @cx + 48; @s["vs_dot"].y = @cy + 40
      @s["vs_dot"].visible = false; @s["vs_dot"].z = 22

      # --- 8. Radiant 2.50s clash energy orb + 7 drifting pure-white 4-point diamond sparkles
      @s["clash_orb"] = Sprite.new(@over)
      @s["clash_orb"].bitmap = build_clash_orb(160)
      @s["clash_orb"].ox = 80; @s["clash_orb"].oy = 80
      @s["clash_orb"].x = @cx; @s["clash_orb"].y = @cy + 10
      @s["clash_orb"].blend_type = 1
      @s["clash_orb"].visible = false; @s["clash_orb"].z = 25

      flare_bmp = load_ebdx_vs("iris_flare")
      @s["front_spark"] = Sprite.new(@over)
      @s["front_spark"].bitmap = flare_bmp if flare_bmp
      if flare_bmp
        @s["front_spark"].ox = flare_bmp.width / 2
        @s["front_spark"].oy = flare_bmp.height / 2
      end
      @s["front_spark"].x = @cx; @s["front_spark"].y = @cy + 12
      @s["front_spark"].blend_type = 1
      @s["front_spark"].visible = false; @s["front_spark"].z = 26

      FLARE_COORDS.each do |fx, fy, _fz, _vx, _vy|
        fl = Sprite.new(@over)
        fl.bitmap = flare_bmp if flare_bmp
        if flare_bmp
          fl.ox = flare_bmp.width / 2
          fl.oy = flare_bmp.height / 2
        end
        fl.x = fx; fl.y = fy
        fl.blend_type = 1
        fl.visible = false; fl.z = 27
        @flares << fl
      end

      # --- 9. Vivid borderless slanted '/' electric-cyan DS name ribbons
      pl_name  = ($player && $player.name && !$player.name.empty?) ? $player.name : "Player"
      foe_name = (@trainer && @trainer.name && !@trainer.name.empty?) ? @trainer.name : "Harlan"

      @s["ban_pl"] = Sprite.new(@over)
      @s["ban_pl"].bitmap = build_fade_banner(pl_name, true)
      @s["ban_pl"].x = -240; @s["ban_pl"].y = 16
      @s["ban_pl"].visible = false; @s["ban_pl"].z = 24

      @s["ban_foe"] = Sprite.new(@over)
      @s["ban_foe"].bitmap = build_fade_banner(foe_name, false)
      @s["ban_foe"].x = @w; @s["ban_foe"].y = 330
      @s["ban_foe"].visible = false; @s["ban_foe"].z = 24

      # --- 10. Smooth soft-halo blinding pure-white exit orb (5.62 - 5.84s)
      @s["exit_sphere"] = Sprite.new(@over)
      @s["exit_sphere"].bitmap = build_white_sphere(200)
      @s["exit_sphere"].ox = 100; @s["exit_sphere"].oy = 100
      @s["exit_sphere"].x = @cx; @s["exit_sphere"].y = @cy + 8
      @s["exit_sphere"].zoom_x = @s["exit_sphere"].zoom_y = 0.0
      @s["exit_sphere"].visible = false; @s["exit_sphere"].z = 30

      # --- 11. Pure #FFFFFF flash & #000000 blackout exit into live arena battle!
      @s["flash"] = Sprite.new(@over)
      @s["flash"].bitmap = make_bmp(@w, @h)
      @s["flash"].bitmap.fill_rect(0, 0, @w, @h, Color.new(255, 255, 255))
      @s["flash"].opacity = 0; @s["flash"].z = 32

      @s["black_out"] = Sprite.new(@over)
      @s["black_out"].bitmap = make_bmp(@w, @h)
      @s["black_out"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["black_out"].opacity = 0; @s["black_out"].z = 35
    end

    def make_bmp(w, h)
      b = Bitmap.new(w, h)
      @owned_bmps << b
      b
    end

    def load_ebdx_vs(name)
      path = "Graphics/EBDX/VS/#{name}"
      return nil unless pbResolveBitmap(path)
      b = Bitmap.new(path)
      @owned_bmps << b
      b
    rescue StandardError
      nil
    end

    # Extracts Frame 0 of a full-body 16-frame Graphics/Trainers/<ID>.png strip, trimmed to feet.
    def load_trainer_frame0(trainer_key)
      path = "Graphics/Trainers/#{trainer_key}"
      return nil unless pbResolveBitmap(path)
      raw = Bitmap.new(path)
      begin
        fh = raw.height
        fw = (raw.width >= fh * 2) ? fh : raw.width
        # Find bottom-most opaque pixel so the trainer aligns flush to exact B2W2 baseline!
        foot_y = fh - 1
        while foot_y > 0
          found = false
          (0...fw).step(2) do |x|
            if raw.get_pixel(x, foot_y).alpha > 40
              found = true
              break
            end
          end
          break if found
          foot_y -= 1
        end
        crop_h = [foot_y + 1, 32].max
        out = make_bmp(fw, crop_h)
        out.blt(0, 0, raw, Rect.new(0, 0, fw, crop_h))
        out
      ensure
        raw.dispose if raw && !raw.disposed?
      end
    rescue StandardError
      nil
    end

    def resolve_player_full_art(pl_id)
      key = pl_id.to_s.downcase
      if (b = load_ebdx_vs("iris_#{key}_full"))
        return [b, 1.16, 64]
      end
      if pl_id == "PLAYER_A" && (b = load_ebdx_vs("iris_player_full"))
        return [b, 1.16, 64]
      end
      # Crisp full-body Frame 0 from Graphics/Trainers/PLAYER_B..F.png scaled flush to bottom edge
      if (b = load_trainer_frame0(pl_id))
        z = (372.0 / [b.height, 64].max).clamp(1.6, 2.8)
        return [b, z, 52]
      end
      return [load_ebdx_vs("iris_player_full"), 1.16, 64]
    end

    def resolve_foe_full_art(trainer, foe_id)
      key = foe_id.to_s.downcase
      if (b = load_ebdx_vs("iris_#{key}_full"))
        return [b, 0.98, 8]
      end
      tt = trainer ? trainer.trainer_type.to_s : foe_id.to_s
      if (b = load_trainer_frame0(tt))
        # Match Harlan's exact Champion eye-line (~346px tall anchored cleanly at @h + 8)
        z = (346.0 / [b.height, 64].max).clamp(1.6, 2.75)
        return [b, z, 12]
      end
      if (b = load_ebdx_vs(foe_id))
        z = (280.0 / [b.height, 64].max).clamp(1.0, 2.2)
        return [b, z, -24]
      end
      return [load_ebdx_vs("iris_harlan_full"), 0.98, 8]
    end

    # Builds a 512x384 backdrop using EBDX's EXACT :MAIN camera viewport (bblib.py:
    # HD 864x693 -> VIEW=(158.5, 149.5), 512x384; SD 384x308 -> 70.4, 66.4, 227.6x170.7)
    # so the VS-screen arena and live battle-start arena stay 100% locked with zero zoom jump!
    def build_arena_backdrop(path)
      out = make_bmp(@w, @h)
      out.fill_rect(0, 0, @w, @h, Color.new(8, 10, 24))
      return out if !path
      raw = Bitmap.new(path)
      begin
        if (raw.width - 864).abs <= 4 && (raw.height - 693).abs <= 4
          sx = 158; sy = 150; sw = 512; sh = 384
        elsif (raw.width - 384).abs <= 4 && (raw.height - 308).abs <= 4
          sx = 70; sy = 66; sw = 228; sh = 171
        else
          scale = [@w.to_f / raw.width, @h.to_f / raw.height].max
          sw = (@w / scale).round.clamp(1, raw.width)
          sh = (@h / scale).round.clamp(1, raw.height)
          sx = ((raw.width - sw) / 2.0).round.clamp(0, raw.width - sw)
          sy = ((raw.height - sh) * 0.42).round.clamp(0, raw.height - sh)
        end
        out.stretch_blt(Rect.new(0, 0, @w, @h), raw, Rect.new(sx, sy, sw, sh))
      ensure
        raw.dispose if raw && !raw.disposed?
      end
      out
    rescue StandardError
      out
    end

    # Subtle top/bottom/center contrast frame so trainers & plasma seam pop cleanly over bright arenas!
    def build_arena_vignette(w, h)
      b = make_bmp(w, h)
      (0...h).step(2) do |y|
        edge_y = ((y - h * 0.5).abs / (h * 0.5)) ** 2.0
        al_y = (96 * edge_y).round.clamp(0, 120)
        b.fill_rect(0, y, w, 2, Color.new(6, 8, 22, al_y)) if al_y > 4
      end
      # Gentle center spine contrast band right behind the white-cyan plasma bolt & VS. emblem
      ((w / 2 - 48)..(w / 2 + 48)).step(2) do |x|
        u = 1.0 - ((x - w / 2.0).abs / 48.0)
        al = (72 * (u ** 1.6)).round.clamp(0, 80)
        b.fill_rect(x, 0, 2, h, Color.new(4, 10, 28, al)) if al > 4
      end
      b
    end

    def build_bulging_iris_wipe(sz)
      b = make_bmp(sz, sz)
      c = sz / 2.0
      rx = sz * 0.49
      ry = sz * 0.40
      black = Color.new(0, 0, 0)
      (0...sz).step(2) do |y|
        dy = (y - c).abs / ry
        next if dy >= 1.0
        xlim = ((1.0 - (dy ** 1.55)) ** (1.0 / 1.55)) * rx
        x0 = (c - xlim).round.clamp(0, sz - 1)
        x1 = (c + xlim).round.clamp(0, sz - 1)
        b.fill_rect(x0, y, x1 - x0 + 1, 2, black) if x1 >= x0
      end
      b
    end

    def build_crimson_spotlight(w, h)
      b = make_bmp(w, h)
      (0...h).step(2) do |y|
        top_bias = 1.0 - ((y.to_f / h) ** 1.55) * 0.72
        top_glow = (1.0 - (y.to_f / 116.0)).clamp(0.0, 1.0) ** 2.0 * 0.34
        (0...w).step(4) do |x|
          nx = x.to_f / 2.0
          inner_r = ((nx - 104.0) / 24.0).clamp(0.0, 1.0) ** 1.85
          outer_l = ((20.0 - nx) / 20.0).clamp(0.0, 1.0) ** 1.95 * 0.85
          spec_rim = Math.exp(-(((nx - 123.5) / 2.2) ** 2)) * 0.55 * top_bias
          k = ((inner_r + outer_l) * (0.28 + 0.72 * top_bias) + top_glow).clamp(0.0, 1.0)
          r  = (10 + 206 * k + 80 * spec_rim).round.clamp(0, 255)
          g  = (2 + 45 * (k ** 1.25) + 125 * spec_rim).round.clamp(0, 255)
          bl = (4 + 72 * (k ** 1.20) + 135 * spec_rim).round.clamp(0, 255)
          b.fill_rect(x, y, 4, 2, Color.new(r, g, bl))
        end
      end
      b
    end

    def build_foe_spotlight(w, h, accent)
      b = make_bmp(w, h)
      ar, ag, ab = accent
      (0...h).step(2) do |y|
        bot_bias = (y.to_f / h) ** 1.85
        (0...w).step(4) do |x|
          nx = x.to_f / 2.0
          edge = (((nx - 86.0) / 42.0).clamp(0.0, 1.0) ** 1.9) * 0.75 + (((24.0 - nx) / 24.0).clamp(0.0, 1.0) ** 2.0) * 0.45
          k = (bot_bias * (0.14 + 0.86 * edge)).clamp(0.0, 1.0)
          r  = (3 + ar * k).round.clamp(0, 255)
          g  = (1 + ag * k).round.clamp(0, 255)
          bl = (6 + ab * k).round.clamp(0, 255)
          b.fill_rect(x, y, 4, 2, Color.new(r, g, bl))
        end
      end
      b
    end

    def build_fallback_space(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(2, 2, 6))
      rng = Random.new(202606)
      600.times do
        sx = rng.rand(w / 2) * 2
        sy = rng.rand(h / 2) * 2
        b.fill_rect(sx, sy, 2, 2, Color.new(178, 178, 200))
      end
      b
    end

    def build_seam_sliver(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(215, 228, 255, 140))
      b.fill_rect(2, 0, w - 4, h, Color.new(255, 255, 255, 255))
      b
    end

    def build_clash_orb(sz)
      b = make_bmp(sz, sz)
      c = sz / 2.0
      max_r = sz * 0.48
      (0...sz).step(2) do |y|
        dy = y - c
        (0...sz).step(2) do |x|
          u = Math.hypot(x - c, dy) / max_r
          next if u >= 1.0
          val = (1.0 - u) ** 1.4
          r  = (90 + 165 * val).round.clamp(0, 255)
          g  = (165 + 90 * val).round.clamp(0, 255)
          bl = 255
          al = (255 * val).round.clamp(0, 255)
          b.fill_rect(x, y, 2, 2, Color.new(r, g, bl, al))
        end
      end
      b
    end

    def build_white_sphere(sz)
      b = make_bmp(sz, sz)
      c = sz / 2.0
      max_r = sz * 0.49
      (0...sz).step(2) do |y|
        dy = y - c
        (0...sz).step(2) do |x|
          u = Math.hypot(x - c, dy) / max_r
          next if u >= 1.0
          if u < 0.62
            b.fill_rect(x, y, 2, 2, Color.new(255, 255, 255, 255))
          else
            t = 1.0 - (u - 0.62) / 0.38
            al = (255 * (t ** 1.4)).round.clamp(0, 255)
            b.fill_rect(x, y, 2, 2, Color.new(236, 242, 255, al))
          end
        end
      end
      b
    end

    def build_fade_banner(name, is_top_left)
      bw = 240
      bh = 46
      b = make_bmp(bw, bh)
      fade_w = 196.0
      (0...bh).step(2) do |y|
        slant = ((y.to_f / bh) * 24.0).round
        (0...bw).step(2) do |x|
          if is_top_left
            next if x > (214 - slant)
            dist = x.to_f
          else
            next if x < (48 - slant)
            dist = (bw - 2 - x).to_f
          end
          u = (dist / fade_w).clamp(0.0, 1.0)
          next if u >= 1.0
          if u < 0.55
            t = u / 0.55
            r  = (12 + 16 * t).round
            g  = (128 + 68 * t).round
            bl = (250 + 5 * t).round
            al = (246 - 16 * t).round
          else
            t = (u - 0.55) / 0.45
            r = 44; g = 212; bl = 255
            al = (230 * ((1.0 - t) ** 1.35)).round
          end
          b.fill_rect(x, y, 2, 2, Color.new(r.clamp(0, 255), g.clamp(0, 255), bl.clamp(0, 255), al.clamp(0, 255)))
        end
      end
      pbSetSystemFont(b) if respond_to?(:pbSetSystemFont)
      b.font.size = 30
      b.font.bold = true
      tx = is_top_left ? 96 : 16
      ty = 8
      align = is_top_left ? 0 : 2
      b.font.color = Color.new(6, 42, 98, 245)
      [[-2, 0], [2, 0], [0, -2], [0, 2], [2, 2]].each do |ox, oy|
        b.draw_text(tx + ox, ty + oy, 132, 34, name, align)
      end
      b.font.color = Color.new(255, 255, 255, 255)
      b.draw_text(tx, ty, 132, 34, name, align)
      b
    end

    def play
      t0 = System.uptime
      sfx_fired = {}
      begin
        loop do
          t = System.uptime - t0
          update(t, sfx_fired)
          Graphics.update
          break if t >= PrismfallFestivalVS::TOTAL_SECONDS
        end
        @s["black_out"].opacity = 255
        Graphics.update
        if defined?(PrismfallVS) && PrismfallVS.respond_to?(:hold_pose=)
          PrismfallVS.hold_pose = true
        end
      ensure
        dispose
      end
    end

    def update(t, sfx_fired)
      e = PrismfallVS
      revealed = (t >= 3.30)

      # --- Audio cues synced to exact pokebw2 SOUND_KEYS_06 beats
      if t >= 0.01 && !sfx_fired[:enc]
        sfx_fired[:enc] = true
        pbSEPlay("Battle ball shake", 70, 125) rescue nil
      end
      if t >= 0.56 && !sfx_fired[:wipe]
        sfx_fired[:wipe] = true
        pbSEPlay("Battle throw", 72, 95) rescue nil
      end
      if t >= 1.10 && !sfx_fired[:slide]
        sfx_fired[:slide] = true
        pbSEPlay("Battle throw", 85, 110) rescue nil
      end
      if t >= 2.20 && !sfx_fired[:clash1]
        sfx_fired[:clash1] = true
        pbSEPlay("Battle damage super", 92, 125) rescue nil
      end
      if t >= 2.49 && !sfx_fired[:clash2]
        sfx_fired[:clash2] = true
        pbSEPlay("Battle damage normal", 90, 132) rescue nil
      end
      if t >= 3.28 && !sfx_fired[:slam]
        sfx_fired[:slam] = true
        pbSEPlay("Battle damage super", 100, 96) rescue nil
      end
      if t >= 4.98 && !sfx_fired[:spark]
        sfx_fired[:spark] = true
        pbSEPlay("Battle ball shake", 80, 140) rescue nil
      end
      if t >= 5.62 && !sfx_fired[:exit]
        sfx_fired[:exit] = true
        pbSEPlay("Battle recall", 92, 120) rescue nil
      end

      # --- 0.00 - 1.10s: Encounter flash -> Overworld -> Fast bulging round iris wipe -> Black pause
      if t < 1.10
        if t < 0.20
          @s["flash"].opacity = 255
          @s["iris_wipe"].zoom_x = @s["iris_wipe"].zoom_y = 0.0
        elsif t < 0.82
          @s["flash"].opacity = 0
          u = e.prog(t, 0.56, 0.80)
          @s["iris_wipe"].zoom_x = @s["iris_wipe"].zoom_y = (u ** 0.95) * 4.4
        else
          @s["flash"].opacity = 0
          @s["world"].visible = false
          @s["iris_wipe"].visible = false
          @s["black_bg"].visible = true
        end
        return
      end

      @s["world"].visible = false
      @s["iris_wipe"].visible = false
      @s["black_bg"].visible = true

      # --- 6.08 - 7.55s: Solid #000000 blackout pause into live EBDX arena battle!
      if t >= 6.08
        bo = (255 * e.prog(t, 6.08, 6.14)).round.clamp(0, 255)
        @s["flash"].opacity = 255
        @s["black_out"].opacity = bo
        return
      end

      # --- Mirrored opposing trainer clash jitter (3.38 - 4.02s, exact DS B2W2!)
      pl_jx = 0; pl_jy = 0
      foe_jx = 0; foe_jy = 0
      if t >= 3.38 && t < 4.02
        j_steps = [[4, 2, -4, 2], [-4, 2, 4, 1], [4, -4, -4, -2], [-2, 1, 2, 4], [2, -3, -2, -1], [-1, 1, 1, 0]]
        fi = ((t - 3.38) * 10.0).floor.clamp(0, j_steps.length - 1)
        micro = ((t * 30.0).floor.even?) ? 1 : -1
        base = j_steps[fi]
        mag_x = base[0].abs
        pl_jx  =  mag_x * micro; pl_jy  = base[1]
        foe_jx = -mag_x * micro; foe_jy = base[3]
      end
      @left_vp.ox  = -pl_jx;  @left_vp.oy  = -pl_jy
      @right_vp.ox = -foe_jx; @right_vp.oy = -foe_jy
      @over.ox     = 0;       @over.oy     = 0

      # --- Backdrop & Trainers (1.10 - 5.84s): CONTINUOUS TOP-DOWN / BOTTOM-UP COUNTER-PAN!
      if !revealed
        c_a = e.ease_out(e.prog(t, 1.10, 1.24))
        @s["crimson_bg"].visible = true
        @s["crimson_bg"].opacity = (255 * c_a).round
        @s["arena_bg"].visible = false
        @s["arena_vig"].visible = false
        @space_plane.visible = false

        @s["player"].visible = true
        if t < 1.38
          pl_u = e.ease_out(e.prog(t, 1.10, 1.38))
          pl_dy = (-240.0 + 184.0 * pl_u).round
        else
          pl_u = e.prog(t, 1.38, 3.30)
          pl_dy = (-56.0 + 56.0 * pl_u).round
        end
        @s["player"].y = @pl_base_y + pl_dy

        if t >= 1.40
          b_a = e.ease_out(e.prog(t, 1.40, 1.68))
          @s["cobalt_bg"].visible = true
          @s["cobalt_bg"].opacity = (255 * b_a).round
        else
          @s["cobalt_bg"].visible = false
        end

        if t >= 1.55
          hr_u = e.prog(t, 1.55, 2.05)
          hr_fade = hr_u < 0.5 ? (2 * hr_u * hr_u) : (1.0 - ((-2 * hr_u + 2) ** 2) / 2.0)
          hr_dy = (60.0 * (1.0 - e.prog(t, 1.55, 3.30))).round
          @s["foe"].visible = true
          @s["foe"].y = @foe_base_y + hr_dy
          @s["foe"].opacity = (255 * hr_fade).round.clamp(0, 255)
          @s["foe"].tone = Tone.new(-140, -172, -135, 30)
        else
          @s["foe"].visible = false
        end
      else
        @s["crimson_bg"].visible = false
        @s["cobalt_bg"].visible = false

        # Exact arena backdrop with slow cinematic pull-out zoom (1.14x -> 1.03x) so the stadium feels alive!
        dt_hold = t - 3.30
        hold_u = (dt_hold / 2.54).clamp(0.0, 1.0)
        az = 1.14 - 0.11 * e.ease_out(hold_u)
        @s["arena_bg"].visible = true
        @s["arena_bg"].zoom_x = @s["arena_bg"].zoom_y = az
        @s["arena_vig"].visible = true

        if @use_shimmer
          @space_plane.visible = true
          @space_plane.ox = ((dt_hold * 52.0).to_i / 2) * 2
          @space_plane.oy = ((-dt_hold * 28.0).to_i / 2) * 2
        else
          @space_plane.visible = false
        end

        @s["player"].visible = true
        @s["player"].y = @pl_base_y
        @s["foe"].visible = true
        @s["foe"].y = @foe_base_y
        @s["foe"].opacity = 255
        @s["foe"].tone = Tone.new(20, 18, 14, 0)
      end

      # --- Pure-white vertical seam slivers during wide cock-back (2.95 - 3.28s)
      if t >= 2.95 && t < 3.28
        su = e.ease_out(e.prog(t, 2.95, 3.20))
        slv_h = (36 + 148 * su).round
        @s["sliver_top"].visible = @s["sliver_bot"].visible = true
        @s["sliver_top"].y = slv_h - 190
        @s["sliver_bot"].y = @h + 190 - slv_h
        @s["sliver_top"].opacity = @s["sliver_bot"].opacity = 255
      else
        @s["sliver_top"].visible = @s["sliver_bot"].visible = false
      end

      # --- Exact DS phase-locked V & S choreography
      if t >= 2.05
        use_white = (t < 2.22)
        vx = @cx - 22; vy = @cy + 14
        sx = @cx + 22; sy = @cy + 14
        jvx = 0; jvy = 0
        sc = 1.0

        if t < 2.22
          u = e.ease_in(e.prog(t, 2.05, 2.22))
          sc = 2.25 - 1.10 * u
          vx = (@cx - 156 + 128 * u).round; vy = (@cy - 152 + 160 * u).round
          sx = (@cx + 156 - 128 * u).round; sy = (@cy + 152 - 144 * u).round
        elsif t < 2.40
          u = e.prog(t, 2.22, 2.40)
          arc = Math.sin(u * Math::PI)
          sc = 1.12 - 0.04 * arc
          vx = (@cx - 24 - 76 * arc).round; vy = (@cy + 8 + 68 * arc).round
          sx = (@cx + 24 + 76 * arc).round; sy = (@cy + 8 - 68 * arc).round
        elsif t < 2.58
          u = e.prog(t, 2.40, 2.58)
          pinch = Math.sin(u * Math::PI)
          sc = 1.08 + 0.14 * pinch
          vx = (@cx - 32 + 14 * pinch).round; vy = @cy + 10
          sx = (@cx + 32 - 14 * pinch).round; sy = @cy + 10
        elsif t < 3.20
          spread_u = e.ease_out(e.prog(t, 2.58, 2.74))
          trem = t >= 2.86 ? (Math.sin(t * 95.0) * 3.2).round : 0
          sc = 1.06
          vx = (@cx - 32 - 60 * spread_u + trem).round; vy = @cy + 10
          sx = (@cx + 32 + 60 * spread_u - trem).round; sy = @cy + 10
        elsif t < 3.30
          u = e.ease_in(e.prog(t, 3.20, 3.29))
          sc = 1.08 + 0.16 * u
          vx = (@cx - 92 + 70 * u).round; vy = @cy + 12
          sx = (@cx + 92 - 70 * u).round; sy = @cy + 12
        else
          if t >= 3.36 && t < 4.52
            amp = (t < 4.30) ? 8.0 : (8.0 * (1.0 - e.prog(t, 4.30, 4.52)))
            step = (t * 32.0).floor
            sx_s = (step.even? ? 1.0 : -1.0) * (((step >> 1).even?) ? 1.0 : 0.72)
            sy_s = (((step + 1) % 3 == 0) ? -1.0 : 1.0) * 0.75
            jvx = (sx_s * amp).round
            jvy = (sy_s * amp).round
          end
          recoil = t < 3.56 ? (0.16 * (1.0 - e.ease_out(e.prog(t, 3.38, 3.56)))) : 0.0
          mid_pulse = (t >= 4.75 && t <= 5.05) ? (0.10 * Math.sin(e.prog(t, 4.75, 5.05) * Math::PI)) : 0.0
          sc = 0.98 + recoil + mid_pulse
          vx = @cx - 22 + jvx; vy = @cy + 14 + jvy
          sx = @cx + 22 + jvx; sy = @cy + 14 + jvy
        end

        @s["vs_v"].bitmap = use_white ? (@v_wht || @v_col) : @v_col
        @s["vs_s"].bitmap = use_white ? (@s_wht || @s_col) : @s_col
        @s["vs_v"].visible = @s["vs_s"].visible = true
        @s["vs_v"].x = vx; @s["vs_v"].y = vy
        @s["vs_s"].x = sx; @s["vs_s"].y = sy
        @s["vs_v"].zoom_x = @s["vs_v"].zoom_y = sc
        @s["vs_s"].zoom_x = @s["vs_s"].zoom_y = sc
        @s["vs_dot"].visible = revealed
        if revealed
          @s["vs_dot"].x = @cx + 46 + jvx
          @s["vs_dot"].y = @cy + 38 + jvy
          @s["vs_dot"].zoom_x = @s["vs_dot"].zoom_y = sc
        end
      else
        @s["vs_v"].visible = @s["vs_s"].visible = @s["vs_dot"].visible = false
      end

      # --- Radiant glowing white-cyan center orb at 2.50s clash!
      if t >= 2.41 && t <= 2.59
        env = Math.sin(e.prog(t, 2.41, 2.59) * Math::PI)
        @s["clash_orb"].visible = true
        @s["clash_orb"].zoom_x = @s["clash_orb"].zoom_y = 0.45 + 0.60 * env
        @s["clash_orb"].opacity = (255 * env).round.clamp(0, 255)
      else
        @s["clash_orb"].visible = false
      end

      # --- Hot white flare over V at reveal (3.40-3.56s) + front center spark (4.98-5.26s)
      if t >= 3.40 && t <= 3.56
        oa = 1.0 - e.prog(t, 3.40, 3.56)
        @s["front_spark"].visible = true
        @s["front_spark"].x = @cx - 20; @s["front_spark"].y = @cy + 8
        @s["front_spark"].zoom_x = @s["front_spark"].zoom_y = 1.25
        @s["front_spark"].opacity = (242 * oa).round.clamp(0, 255)
      elsif t >= 4.98 && t <= 5.26
        oa = Math.sin(e.prog(t, 4.98, 5.26) * Math::PI)
        @s["front_spark"].visible = true
        @s["front_spark"].x = @cx; @s["front_spark"].y = @cy + 12
        @s["front_spark"].zoom_x = @s["front_spark"].zoom_y = 0.85 + 0.95 * oa
        @s["front_spark"].opacity = (235 * oa).round.clamp(0, 255)
      else
        @s["front_spark"].visible = false
      end

      # --- Post-reveal VFX (3.30 - 5.84s)
      if revealed
        @s["bolt"].visible = true
        @s["bolt"].bitmap = @bolts[((t - 3.30) * 13.0).to_i % 6]
        @s["bolt"].opacity = 240

        if t >= 3.38 && t <= 3.84
          su = e.prog(t, 3.38, 3.84)
          @s["shockwave"].visible = true
          @s["shockwave"].zoom_x = @s["shockwave"].zoom_y = 1.08 + 0.24 * e.ease_out([1.0, su * 1.6].min)
          @s["shockwave"].opacity = (255 * ((1.0 - su) ** 1.25)).round.clamp(0, 255)
        else
          @s["shockwave"].visible = false
        end

        if t >= 4.28 && t <= 4.68
          s = Math.sin(e.prog(t, 4.28, 4.68) * Math::PI)
          @s["ring"].visible = true
          @s["ring"].zoom_x = @s["ring"].zoom_y = 0.78 + 0.34 * s
          @s["ring"].opacity = (224 * s).round.clamp(0, 255)
        else
          @s["ring"].visible = false
        end

        if t >= 3.42 && t <= 3.92
          su = e.prog(t, 3.42, 3.92)
          env = Math.sin(su * Math::PI)
          @flares.each_with_index do |fl, idx|
            fx, fy, fz, vxd, vyd = FLARE_COORDS[idx]
            fl.visible = true
            fl.x = (fx + vxd * su).round
            fl.y = (fy + vyd * su).round
            fl.opacity = (245 * env).round.clamp(0, 255)
            fl.zoom_x = fl.zoom_y = fz * (0.65 + 0.45 * env)
          end
        else
          @flares.each { |fl| fl.visible = false }
        end

        if t >= 3.38
          bu = e.ease_out(e.prog(t, 3.38, 3.46))
          shift = ((1.0 - bu) * 192).round
          @s["ban_pl"].visible = true
          @s["ban_pl"].x = -shift
          @s["ban_foe"].visible = true
          @s["ban_foe"].x = @w - 240 + shift
        else
          @s["ban_pl"].visible = @s["ban_foe"].visible = false
        end
      else
        @s["bolt"].visible = false
        @s["shockwave"].visible = false
        @s["ring"].visible = false
        @s["ban_pl"].visible = false
        @s["ban_foe"].visible = false
        @flares.each { |fl| fl.visible = false }
      end

      # --- Exact 1-frame snap to pure #FFFFFF (3.28-3.38s pure white -> 0% by 3.42s)
      wf = 0.0
      if t >= 3.28 && t < 3.42
        wf = t < 3.38 ? 1.0 : (1.0 - e.prog(t, 3.38, 3.42))
      end

      # --- Smooth soft-halo blinding pure-white exit orb (5.62 - 5.84s -> 100% #FFFFFF through 6.08s)
      if t >= 5.62
        eu = e.prog(t, 5.62, 5.84)
        if eu < 1.0
          @s["exit_sphere"].visible = true
          @s["exit_sphere"].zoom_x = @s["exit_sphere"].zoom_y = 0.16 + 4.35 * e.ease_in(eu)
          wf = [wf, e.prog(eu, 0.76, 1.0)].max if eu > 0.76
        else
          @s["exit_sphere"].visible = false
          wf = 1.0
        end
      else
        @s["exit_sphere"].visible = false
      end
      @s["flash"].opacity = (255 * wf).round.clamp(0, 255)
    end

    def dispose
      return if @disposed
      @disposed = true
      w = @s["world"]
      w.bitmap.dispose if w && !w.disposed? && w.bitmap && !w.bitmap.disposed?
      @space_plane.dispose if @space_plane && !@space_plane.disposed?
      @s.each_value { |sp| sp.dispose if sp && !sp.disposed? }
      @flares.each { |fl| fl.dispose if fl && !fl.disposed? }
      @owned_bmps.each { |b| b.dispose if b && !b.disposed? }
      [@left_vp, @right_vp, @over].each { |v| v.dispose if v && !v.disposed? }
    end
  end
end

# Priority 95 > standard PrismfallVS (90) -> Festival of Champions & Champion Climax fights
SpecialBattleIntroAnimations.register("prismfall_festival_iris_vs", 95,
  proc { |battle_type, foe, location| next PrismfallFestivalVS.applies?(battle_type, foe) },
  proc { |viewport, battle_type, foe, location|
    begin
      PrismfallFestivalVS::Sequence.new(viewport, foe[0]).play
    rescue StandardError => e
      echoln("[Prismfall Festival VS] #{e.class}: #{e.message}")
      viewport.color = Color.new(0, 0, 0, 255)
    end
  }
)
