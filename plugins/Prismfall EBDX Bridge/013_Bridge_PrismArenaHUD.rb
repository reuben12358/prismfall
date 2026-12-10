#===============================================================================
# Prismfall EBDX Bridge - 013_Bridge_PrismArenaHUD.rb
#-------------------------------------------------------------------------------
# Live 18-Plate Prism Arena Ring HUD + Flare / Ascension / Chord Battle VFX.
# Reads the read-only contract FieldEffects.prism_ring(battle) from
# plugins/Prismfall Field Effects/136_Field_PrismArena.rb:
#   :mode      => :answer / :curated / :custom
#   :ascendant => Symbol type or nil
#   :field     => Symbol gym field or nil
#   :pending   => Symbol gym field or nil
#   :lit       => { 0 => [types], 1 => [types] }
#   :spent     => [types]
#   :chord     => { 0 => bool, 1 => bool }
#   :chord_at  => Integer (6)
#
# Placement: upper-right clear sky/arch band (x=204..508, y=4..46, 304x42px) so
# it never collides with top-left foe databoxes, bottom-right player databoxes,
# or battler sprites in Singles or Doubles.
#===============================================================================
module PrismfallEBDX
  module PrismArenaHUD
    PLATE_ORDER = [
      :NORMAL, :FIRE, :WATER, :ELECTRIC, :GRASS, :ICE,
      :FIGHTING, :POISON, :GROUND, :FLYING, :PSYCHIC, :BUG,
      :ROCK, :GHOST, :DRAGON, :DARK, :STEEL, :FAIRY
    ].freeze

    TYPE_COLORS = {
      :NORMAL   => [216, 214, 198],
      :FIRE     => [248, 108,  52],
      :WATER    => [ 68, 168, 252],
      :ELECTRIC => [252, 214,  52],
      :GRASS    => [ 88, 208,  92],
      :ICE      => [132, 234, 248],
      :FIGHTING => [222,  76,  62],
      :POISON   => [186,  84, 214],
      :GROUND   => [224, 174,  92],
      :FLYING   => [156, 174, 250],
      :PSYCHIC  => [248,  98, 156],
      :BUG      => [164, 204,  54],
      :ROCK     => [198, 172, 106],
      :GHOST    => [138, 104, 214],
      :DRAGON   => [112,  98, 252],
      :DARK     => [116,  96, 128],
      :STEEL    => [176, 190, 212],
      :FAIRY    => [250, 152, 216]
    }.freeze

    HUD_X = 222
    HUD_Y = 4
    HUD_W = 286
    HUD_H = 44
    GEM_X0 = 32
    GEM_W  = 11
    GEM_H  = 8
    GEM_DX = 13
    ROW_FOE_Y = 20
    ROW_YOU_Y = 31

    def self.rgb(type, alpha = 255)
      c = TYPE_COLORS[type] || [220, 224, 240]
      Color.new(c[0], c[1], c[2], alpha)
    end

    def self.bright(type, boost = 58, alpha = 255)
      c = TYPE_COLORS[type] || [220, 224, 240]
      Color.new([c[0] + boost, 255].min, [c[1] + boost, 255].min, [c[2] + boost, 255].min, alpha)
    end

    def self.dim(type, factor = 0.30, alpha = 255)
      c = TYPE_COLORS[type] || [140, 148, 170]
      Color.new((c[0] * factor).to_i, (c[1] * factor).to_i, (c[2] * factor).to_i, alpha)
    end

    class Controller
      def initialize(scene, battle)
        @scene  = scene
        @battle = battle
        @vp     = nil
        @hud    = nil
        @fx     = nil
        @disposed = false
        @tick   = 0
        @last_sig = nil
        @prev_lit = { 0 => [], 1 => [] }
        @prev_asc = nil
        @prev_chord = { 0 => false, 1 => false }
        @fx_queue = []
        @pending_type = nil
      end

      def disposed?
        @disposed
      end

      def ensure_sprites
        return false if @disposed
        return false if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap) || !defined?(Graphics)
        return true if @hud && !@hud.disposed?
        scene_vp = nil
        if @scene
          scene_vp = @scene.viewport if @scene.respond_to?(:viewport)
          scene_vp ||= @scene.instance_variable_get(:@viewport)
        end
        if scene_vp && !(scene_vp.respond_to?(:disposed?) && scene_vp.disposed?)
          @vp = scene_vp
          @owns_vp = false
        else
          @vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
          @vp.z = 100_002
          @owns_vp = true
        end
        @hud = Sprite.new(@vp)
        @hud.bitmap = Bitmap.new(HUD_W, HUD_H)
        @hud.x = HUD_X
        @hud.y = HUD_Y
        @hud.z = 95
        @hud.visible = false
        @fx = Sprite.new(@vp)
        @fx.bitmap = Bitmap.new(Graphics.width, Graphics.height)
        @fx.z = 94
        @fx.visible = false
        true
      rescue StandardError
        false
      end

      def ring_data
        return nil if !@battle || !defined?(FieldEffects) || !FieldEffects.respond_to?(:prism_ring)
        FieldEffects.prism_ring(@battle)
      rescue StandardError
        nil
      end

      def pending_type_for(ring)
        return nil if !ring || !ring[:pending]
        pr = (FieldEffects.state(@battle) || {})[:prism] rescue nil
        return pr[:type_map][ring[:pending]] if pr && pr[:type_map]
        nil
      end

      def field_short_name(field_id)
        return nil if !field_id
        if defined?(FieldEffects) && FieldEffects.respond_to?(:name_of)
          n = FieldEffects.name_of(field_id).to_s
          return n.length > 16 ? "#{n[0, 15]}." : n
        end
        field_id.to_s.tr("_", " ").capitalize
      rescue StandardError
        field_id.to_s
      end

      def update
        return if @disposed
        ring = ring_data
        if !ring
          if @hud && !@hud.disposed?
            @hud.visible = false
            @fx.visible = false if @fx && !@fx.disposed?
          end
          return
        end
        return if !ensure_sprites
        # Show cleanly once battlers are on the field (keeps Beat 1-5 intro uncluttered!)
        has_battlers = @battle && @battle.respond_to?(:battlers) && @battle.battlers.any? { |b| b && !b.fainted? }
        bg = (@scene.respond_to?(:sprites) && @scene.sprites) ? @scene.sprites["battlebg"] : nil
        show_hud = has_battlers && (!bg || (!bg.disposed? && (!bg.respond_to?(:visible) || bg.visible)))
        @hud.visible = show_hud
        @tick += 1

        # Detect Flare, Ascension, and Chord transitions for live VFX
        detect_events(ring)

        # Redraw HUD whenever state changes OR every 6 ticks for gentle Ascendant/Pending shimmer
        pend_t = pending_type_for(ring)
        @pending_type = pend_t
        pulse = (@tick / 8) % 4
        sig = [ring[:mode], ring[:ascendant], ring[:field], pend_t,
               ring[:lit][0], ring[:lit][1], ring[:spent], ring[:chord][0], ring[:chord][1],
               (ring[:ascendant] || pend_t) ? pulse : 0]
        if sig != @last_sig
          draw_hud(ring, pend_t, pulse)
          @last_sig = sig
        end

        update_fx(show_hud)
      rescue StandardError => e
        PrismfallEBDX.log_error("PrismArenaHUD#update", e) if defined?(PrismfallEBDX) && PrismfallEBDX.respond_to?(:log_error)
      end

      def detect_events(ring)
        [0, 1].each do |side|
          cur = ring[:lit][side] || []
          old = @prev_lit[side] || []
          if cur.length > old.length
            (cur - old).each do |type|
              spawn_flare_fx(side, type)
            end
          end
          @prev_lit[side] = cur.dup

          if ring[:chord][side] && !@prev_chord[side]
            spawn_chord_fx(side)
          end
          @prev_chord[side] = !!ring[:chord][side]
        end

        if ring[:ascendant] && ring[:ascendant] != @prev_asc
          spawn_ascend_fx(ring[:ascendant])
        end
        @prev_asc = ring[:ascendant]
      end

      def gem_screen_center(side, type)
        idx = PLATE_ORDER.index(type) || 0
        gx = HUD_X + GEM_X0 + idx * GEM_DX + (GEM_W / 2)
        gy = HUD_Y + (side == 1 ? ROW_FOE_Y : ROW_YOU_Y) + (GEM_H / 2)
        [gx, gy]
      end

      def spawn_flare_fx(side, type)
        gx, gy = gem_screen_center(side, type)
        tx = (side == 1) ? 355 : 155
        ty = (side == 1) ? 132 : 215
        @fx_queue << { :kind => :flare, :frame => 0, :max => 20, :side => side, :type => type,
                       :gx => gx, :gy => gy, :tx => tx, :ty => ty }
        if defined?(pbSEPlay) && defined?(FileTest) && FileTest.respond_to?(:audio_exist?)
          se = FileTest.audio_exist?("Audio/SE/EBDX/Ability") ? "EBDX/Ability" : nil
          pbSEPlay(se, 65, 122) rescue nil if se
        end
      end

      def spawn_ascend_fx(type)
        idx = PLATE_ORDER.index(type) || 0
        gx = HUD_X + GEM_X0 + idx * GEM_DX + (GEM_W / 2)
        gy = HUD_Y + ROW_FOE_Y + 9
        motes = 16.times.map do |k|
          { :x => 40 + ((k * 29) % 432), :y => 250 + ((k * 17) % 45),
            :vy => 2.8 + (k % 4) * 0.9, :sz => (k % 3 == 0 ? 4 : 2) }
        end
        @fx_queue << { :kind => :ascend, :frame => 0, :max => 34, :type => type,
                       :gx => gx, :gy => gy, :motes => motes }
      end

      def spawn_chord_fx(side)
        tx = (side == 1) ? 355 : 155
        ty = (side == 1) ? 132 : 215
        @fx_queue << { :kind => :chord, :frame => 0, :max => 36, :side => side, :tx => tx, :ty => ty }
      end

      def draw_hud(ring, pend_t, pulse)
        bmp = @hud.bitmap
        bmp.clear

        # Outer ceremonial obsidian & antique gold frame
        bmp.fill_rect(0, 0, HUD_W, HUD_H, Color.new(12, 15, 24, 232))
        bmp.fill_rect(1, 1, HUD_W - 2, HUD_H - 2, Color.new(212, 172, 82, 220))
        bmp.fill_rect(2, 2, HUD_W - 4, HUD_H - 4, Color.new(17, 22, 36, 218))
        # Subtle top sheen + divider
        bmp.fill_rect(3, 3, HUD_W - 6, 13, Color.new(28, 36, 58, 195))
        bmp.fill_rect(3, 16, HUD_W - 6, 1, Color.new(96, 108, 142, 160))

        # Crisp micro font for header & side labels
        bmp.font.name = ["Power Green Small", "Power Green", "DejaVu Sans", "Arial"]
        bmp.font.size = 13
        bmp.font.bold = true

        # Header left: Active Ascendant Plate/Field OR Prism Ring title
        if ring[:ascendant]
          tname = ring[:ascendant].to_s.capitalize
          fname = field_short_name(ring[:field])
          label = "#{tname} · #{fname}"
          col_hdr = PrismArenaHUD.bright(ring[:ascendant], 42)
        elsif pend_t
          label = "Rising: #{pend_t.to_s.capitalize} Plate"
          col_hdr = PrismArenaHUD.bright(pend_t, 55)
        elsif ring[:mode] != :answer
          label = "PRISM PLATES · TIMED"
          col_hdr = Color.new(246, 214, 128)
        else
          label = "18 PRISM PLATES"
          col_hdr = Color.new(246, 214, 128)
        end
        draw_shadow_text(bmp, 6, 2, 162, 14, label, col_hdr, 0)

        # Header right: Chord counters
        c_at = ring[:chord_at] || 6
        y_cnt = (ring[:lit][0] || []).length
        f_cnt = (ring[:lit][1] || []).length
        y_str = ring[:chord][0] ? "Y:CHORD!" : "Y:#{y_cnt}/#{c_at}"
        f_str = ring[:chord][1] ? "F:CHORD!" : "F:#{f_cnt}/#{c_at}"
        y_col = ring[:chord][0] ? Color.new(124, 248, 176) : (y_cnt >= c_at - 1 ? Color.new(255, 226, 108) : Color.new(152, 220, 255))
        f_col = ring[:chord][1] ? Color.new(255, 168, 220) : (f_cnt >= c_at - 1 ? Color.new(255, 210, 108) : Color.new(244, 162, 152))
        draw_shadow_text(bmp, 170, 2, 54, 14, y_str, y_col, 2)
        draw_shadow_text(bmp, 226, 2, 54, 14, f_str, f_col, 2)

        # Side labels
        bmp.font.size = 12
        draw_shadow_text(bmp, 5, ROW_FOE_Y - 3, 28, 13, "FOE", Color.new(242, 168, 158), 0)
        draw_shadow_text(bmp, 5, ROW_YOU_Y - 3, 28, 13, "YOU", Color.new(146, 218, 255), 0)

        lit_you = ring[:lit][0] || []
        lit_foe = ring[:lit][1] || []
        spent   = ring[:spent]  || []
        asc     = ring[:ascendant]

        PLATE_ORDER.each_with_index do |type, i|
          gx = GEM_X0 + i * GEM_DX
          is_asc   = (asc == type)
          is_pend  = (pend_t == type)
          is_spent = spent.include?(type)

          # Vertical column highlight if Ascendant or Pending
          if is_asc
            glow_a = (pulse == 0 || pulse == 2) ? 235 : 165
            bmp.fill_rect(gx - 1, ROW_FOE_Y - 2, GEM_W + 2, (ROW_YOU_Y + GEM_H - ROW_FOE_Y) + 4, Color.new(255, 222, 108, glow_a))
            bmp.fill_rect(gx, ROW_FOE_Y - 1, GEM_W, (ROW_YOU_Y + GEM_H - ROW_FOE_Y) + 2, Color.new(28, 32, 48, 230))
          elsif is_pend
            glow_a = (pulse % 2 == 0) ? 225 : 110
            bmp.fill_rect(gx - 1, ROW_FOE_Y - 2, GEM_W + 2, (ROW_YOU_Y + GEM_H - ROW_FOE_Y) + 4, Color.new(124, 236, 255, glow_a))
            bmp.fill_rect(gx, ROW_FOE_Y - 1, GEM_W, (ROW_YOU_Y + GEM_H - ROW_FOE_Y) + 2, Color.new(24, 30, 46, 225))
          end

          draw_plate_gem(bmp, gx, ROW_FOE_Y, type, lit_foe.include?(type), is_asc, is_spent)
          draw_plate_gem(bmp, gx, ROW_YOU_Y, type, lit_you.include?(type), is_asc, is_spent)
        end
      end

      def draw_plate_gem(bmp, x, y, type, lit, is_asc, is_spent)
        # 1px obsidian border
        bmp.fill_rect(x, y, GEM_W, GEM_H, Color.new(10, 12, 20, 255))
        if lit
          bmp.fill_rect(x + 1, y + 1, GEM_W - 2, GEM_H - 2, PrismArenaHUD.rgb(type, 255))
          # Specular top-left bevel & white gem gleam
          bmp.fill_rect(x + 1, y + 1, GEM_W - 2, 2, PrismArenaHUD.bright(type, 65, 255))
          bmp.fill_rect(x + 2, y + 2, 2, 1, Color.new(255, 255, 255, 240))
          # Bottom shadow
          bmp.fill_rect(x + 1, y + GEM_H - 2, GEM_W - 2, 1, PrismArenaHUD.dim(type, 0.55, 255))
        else
          # Unlit recessed slot with subtle type hint
          bmp.fill_rect(x + 1, y + 1, GEM_W - 2, GEM_H - 2, Color.new(26, 30, 44, 240))
          bmp.fill_rect(x + 2, y + 2, GEM_W - 4, GEM_H - 4, PrismArenaHUD.dim(type, is_asc ? 0.65 : 0.34, 255))
        end
        # Ascendant center crown pip OR spent notch
        if is_asc
          bmp.fill_rect(x + 4, y + 3, 4, 2, Color.new(255, 252, 220, 255))
        elsif is_spent
          bmp.fill_rect(x + 5, y + 3, 2, 2, Color.new(18, 20, 30, 210))
        end
      end

      def draw_shadow_text(bmp, x, y, w, h, str, color, align = 0)
        bmp.font.color = Color.new(8, 10, 18, 235)
        bmp.draw_text(x + 1, y + 1, w, h, str, align)
        bmp.font.color = color
        bmp.draw_text(x, y, w, h, str, align)
      end

      def update_fx(show_hud)
        return if !@fx || @fx.disposed?
        if @fx_queue.empty? || !show_hud
          @fx.visible = false
          return
        end
        @fx.visible = true
        bmp = @fx.bitmap
        bmp.clear
        @fx_queue.reject! do |ev|
          ev[:frame] += 1
          f = ev[:frame]
          m = ev[:max]
          t = f.to_f / m.to_f
          alpha = ((1.0 - t) * 235).to_i.clamp(0, 255)
          case ev[:kind]
          when :flare
            col = PrismArenaHUD.bright(ev[:type], 48, alpha)
            core = Color.new(255, 255, 240, alpha)
            # Expanding starburst at the lit Plate gem
            r = (4 + f * 1.4).to_i
            bmp.fill_rect(ev[:gx] - r, ev[:gy] - 1, r * 2, 2, col)
            bmp.fill_rect(ev[:gx] - 1, ev[:gy] - r, 2, r * 2, col)
            # Crisp prismatic spark streaming from Plate gem to attacking side
            px = (ev[:gx] + (ev[:tx] - ev[:gx]) * [t * 1.4, 1.0].min).to_i
            py = (ev[:gy] + (ev[:ty] - ev[:gy]) * [t * 1.4, 1.0].min).to_i
            bmp.fill_rect(px - 6, py - 6, 12, 12, col)
            bmp.fill_rect(px - 3, py - 3, 6, 6, core)
          when :ascend
            # Translucent vertical prismatic shaft + rising motes across arena
            shaft_a = (Math.sin(t * Math::PI) * 92).to_i.clamp(0, 255)
            shaft_w = (44 + Math.sin(t * Math::PI) * 84).to_i
            bmp.fill_rect(256 - shaft_w / 2, 46, shaft_w, 240, PrismArenaHUD.rgb(ev[:type], shaft_a))
            bmp.fill_rect(256 - shaft_w / 6, 46, [shaft_w / 3, 4].max, 240, Color.new(255, 252, 236, shaft_a))
            # Plate gem beacon flash
            br = (6 + f * 1.1).to_i
            bmp.fill_rect(ev[:gx] - br, ev[:gy] - 2, br * 2, 4, Color.new(255, 236, 148, alpha))
            bmp.fill_rect(ev[:gx] - 2, ev[:gy] - br, 4, br * 2, Color.new(255, 236, 148, alpha))
            ev[:motes].each do |mt|
              my = (mt[:y] - f * mt[:vy]).to_i
              next if my < 48 || my > 286
              bmp.fill_rect(mt[:x], my, mt[:sz], mt[:sz], PrismArenaHUD.bright(ev[:type], 64, alpha))
              bmp.fill_rect(mt[:x] + 1, my + 1, 1, 1, Color.new(255, 255, 255, alpha))
            end
          when :chord
            # 6 golden harmonic beams sweeping from the Plate ring into the active side
            gold = Color.new(255, 224, 108, alpha)
            white = Color.new(255, 252, 232, alpha)
            6.times do |k|
              sx = HUD_X + GEM_X0 + (k * 3 + 1) * GEM_DX
              sy = HUD_Y + HUD_H
              steps = 12
              steps.times do |s|
                frac = s.to_f / steps
                bx = (sx + (ev[:tx] - sx) * frac).to_i
                by = (sy + (ev[:ty] - sy) * frac).to_i
                bmp.fill_rect(bx - 1, by - 1, 3, 3, (s % 2 == 0) ? gold : white)
              end
            end
            # Expanding golden shockwave ring around target side
            rad = (12 + f * 3).to_i
            bmp.fill_rect(ev[:tx] - rad, ev[:ty] - 1, rad * 2, 2, gold)
            bmp.fill_rect(ev[:tx] - 1, ev[:ty] - rad / 2, 2, rad, gold)
          end
          f >= m
        end
      end

      def dispose
        return if @disposed
        @disposed = true
        begin
          if @hud && !@hud.disposed?
            @hud.bitmap.dispose if @hud.bitmap && !@hud.bitmap.disposed?
            @hud.dispose
          end
          if @fx && !@fx.disposed?
            @fx.bitmap.dispose if @fx.bitmap && !@fx.bitmap.disposed?
            @fx.dispose
          end
          @vp.dispose if @owns_vp && @vp && !@vp.disposed?
        rescue StandardError
        end
        @hud = nil
        @fx  = nil
        @vp  = nil
      end
    end
  end
end

if defined?(Battle::Scene) && !defined?(Harness)
  class Battle::Scene
    alias pf_prism_hud_pbStartBattle pbStartBattle unless method_defined?(:pf_prism_hud_pbStartBattle)
    def pbStartBattle(battle)
      pf_prism_hud_pbStartBattle(battle)
      @pf_prism_hud.dispose if @pf_prism_hud && !@pf_prism_hud.disposed?
      @pf_prism_hud = PrismfallEBDX::PrismArenaHUD::Controller.new(self, battle)
    end

    alias pf_prism_hud_pbGraphicsUpdate pbGraphicsUpdate unless method_defined?(:pf_prism_hud_pbGraphicsUpdate)
    def pbGraphicsUpdate
      pf_prism_hud_pbGraphicsUpdate
      @pf_prism_hud.update if @pf_prism_hud && !@pf_prism_hud.disposed?
    end

    alias pf_prism_hud_pbEndBattle pbEndBattle unless method_defined?(:pf_prism_hud_pbEndBattle)
    def pbEndBattle(result)
      @pf_prism_hud.dispose if @pf_prism_hud && !@pf_prism_hud.disposed?
      @pf_prism_hud = nil
      pf_prism_hud_pbEndBattle(result)
    end
  end
end
