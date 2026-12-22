#===============================================================================
# Prismfall EBDX Bridge - 018_Bridge_EclipseHUD.rb
#-------------------------------------------------------------------------------
# Live Black Sun / Eclipse Finalis Battle HUD + Corona/Toll VFX.
# Reads live state from plugins/Prismfall Field Effects/148_Field_EclipseFinalis.rb:
#   - FieldEffects::Eclipse.on?(battle)
#   - FieldEffects::Eclipse.state(battle)  # { :sapped => { idx => { :stat, :count } }, :warded => { idx => true } }
#   - FieldEffects::Eclipse.warded?(battle, battler)
#   - FieldEffects::Eclipse.spared?(battle, battler)
#   - FieldEffects::Eclipse.taken(battle, battler)
#
# Placement: upper-right clear sky band (x=222..508, y=4..48, 286x44px), matching
# 013_Bridge_PrismArenaHUD.rb so it never collides with databoxes or battlers in
# Singles or Doubles.
#===============================================================================
module PrismfallEBDX
  module EclipseHUD
    HUD_X = 222
    HUD_Y = 4
    HUD_W = 286
    HUD_H = 44

    STAT_SHORT = {
      :ATTACK          => "ATK",
      :DEFENSE         => "DEF",
      :SPECIAL_ATTACK  => "SPA",
      :SPECIAL_DEFENSE => "SPD"
    }.freeze

    class Controller
      def initialize(scene, battle)
        @scene    = scene
        @battle   = battle
        @vp       = nil
        @owns_vp  = false
        @hud      = nil
        @fx       = nil
        @disposed = false
        @tick     = 0
        @last_sig = nil
        @prev_sap = {}
        @prev_ward = {}
        @fx_queue = []
      end

      def disposed?
        @disposed
      end

      def eclipse_active?
        return false if !@battle || !defined?(FieldEffects::Eclipse)
        FieldEffects::Eclipse.on?(@battle)
      rescue StandardError
        false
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
          @vp.z = 100_003
          @owns_vp = true
        end
        @hud = Sprite.new(@vp)
        @hud.bitmap = Bitmap.new(HUD_W, HUD_H)
        @hud.x = HUD_X
        @hud.y = HUD_Y
        @hud.z = 96
        @hud.visible = false
        @fx = Sprite.new(@vp)
        @fx.bitmap = Bitmap.new(Graphics.width, Graphics.height)
        @fx.z = 95
        @fx.visible = false
        true
      rescue StandardError
        false
      end

      def snapshot
        return nil if !eclipse_active?
        active = []
        (@battle.battlers || []).each do |b|
          next if !b || b.fainted?
          idx = b.index
          rec = FieldEffects::Eclipse.taken(@battle, b)
          warded = FieldEffects::Eclipse.warded?(@battle, b)
          spared = FieldEffects::Eclipse.spared?(@battle, b)
          active << {
            :idx    => idx,
            :foe    => b.opposes?(0),
            :name   => b.name.to_s,
            :warded => warded,
            :spared => spared,
            :stat   => rec ? rec[:stat] : nil,
            :count  => rec ? rec[:count].to_i : 0
          }
        end
        active
      rescue StandardError
        nil
      end

      def update
        return if @disposed
        snap = snapshot
        if !snap
          if @hud && !@hud.disposed?
            @hud.visible = false
            @fx.visible = false if @fx && !@fx.disposed?
          end
          return
        end
        return if !ensure_sprites
        has_battlers = !snap.empty?
        bg = (@scene.respond_to?(:sprites) && @scene.sprites) ? @scene.sprites["battlebg"] : nil
        @hud.visible = has_battlers && (!bg || (!bg.disposed? && (!bg.respond_to?(:visible) || bg.visible)))
        @tick += 1

        detect_transitions(snap)
        pulse = (@tick / 10) % 4
        sig = [pulse, snap]
        if sig != @last_sig
          @last_sig = sig
          redraw_hud(snap, pulse)
        end
        update_fx
      rescue StandardError
        nil
      end

      def detect_transitions(snap)
        toll_sfx = false
        corona_sfx = false
        snap.each do |entry|
          idx = entry[:idx]
          old_c = @prev_sap[idx].to_i
          if entry[:count] > old_c
            @fx_queue << { :kind => :toll, :foe => entry[:foe], :frame => 0, :max => 24 }
            toll_sfx = true
          elsif entry[:warded] && !@prev_ward[idx]
            @fx_queue << { :kind => :corona, :foe => entry[:foe], :frame => 0, :max => 28 }
            corona_sfx = true
          end
          @prev_sap[idx] = entry[:count]
          @prev_ward[idx] = entry[:warded]
        end
        if toll_sfx && defined?(pbSEPlay)
          pbSEPlay("PF_Eclipse_Toll", 78, 100) if (FileTest.audio_exist?("Audio/SE/PF_Eclipse_Toll") rescue false)
        elsif corona_sfx && defined?(pbSEPlay)
          pbSEPlay("PF_Eclipse_Blind", 76, 100) if (FileTest.audio_exist?("Audio/SE/PF_Eclipse_Blind") rescue false)
        end
      end

      def draw_black_sun(bmp, cx, cy, pulse)
        # Pulsing molten corona halo
        r_out = 13 + ((pulse == 1 || pulse == 3) ? 1 : 0)
        corona_outer = Color.new(245, 118, 36, 130)
        corona_inner = Color.new(255, 212, 92, 235)
        obsidian     = Color.new(12, 10, 22, 255)
        rim          = Color.new(255, 246, 200, 255)

        (-r_out..r_out).each do |dy|
          (-r_out..r_out).each do |dx|
            d2 = dx * dx + dy * dy
            next if d2 > r_out * r_out
            if d2 <= 8 * 8
              bmp.fill_rect(cx + dx, cy + dy, 1, 1, obsidian)
            elsif d2 <= 10 * 10
              bmp.fill_rect(cx + dx, cy + dy, 1, 1, (dx + dy + pulse) % 3 == 0 ? rim : corona_inner)
            else
              bmp.fill_rect(cx + dx, cy + dy, 1, 1, corona_outer)
            end
          end
        end
      end

      def redraw_hud(snap, pulse)
        return if !@hud || @hud.disposed? || !@hud.bitmap || @hud.bitmap.disposed?
        bmp = @hud.bitmap
        bmp.clear

        # Deep obsidian-violet frame with molten-gold border
        bmp.fill_rect(0, 0, HUD_W, HUD_H, Color.new(14, 10, 24, 218))
        bmp.fill_rect(0, 0, HUD_W, 1, Color.new(236, 174, 68, 240))
        bmp.fill_rect(0, HUD_H - 1, HUD_W, 1, Color.new(142, 72, 178, 220))
        bmp.fill_rect(0, 0, 1, HUD_H, Color.new(236, 174, 68, 200))
        bmp.fill_rect(HUD_W - 1, 0, 1, HUD_H, Color.new(236, 174, 68, 200))

        draw_black_sun(bmp, 18, 22, pulse)

        bmp.font.name = MessageConfig.pbGetSystemFontName rescue "Power Green"
        bmp.font.size = 14
        bmp.font.bold = true
        bmp.font.color = Color.new(255, 224, 128)
        bmp.draw_text(36, 2, 136, 16, "ECLIPSE FINALIS", 0)

        bmp.font.size = 12
        bmp.font.bold = false
        bmp.font.color = Color.new(210, 178, 242)
        bmp.draw_text(168, 2, 114, 16, "SUN · DARK · TOLL", 2)

        # Render compact status pills for Foe (top row y=19) and Player (bottom row y=31)
        foes = snap.select { |e| e[:foe] }
        yous = snap.reject { |e| e[:foe] }
        draw_side_row(bmp, 36, 18, "FOE", foes)
        draw_side_row(bmp, 36, 30, "YOU", yous)
      end

      def draw_side_row(bmp, x0, y0, label, entries)
        bmp.font.size = 11
        bmp.font.bold = true
        bmp.font.color = Color.new(172, 164, 192)
        bmp.draw_text(x0, y0, 28, 12, label, 0)
        cx = x0 + 30
        max_len = entries.length > 1 ? 7 : 12
        entries.first(2).each do |e|
          nm = e[:name][0, max_len]
          if e[:warded]
            bg = Color.new(186, 134, 30, 220)
            fg = Color.new(255, 250, 214)
            txt = "#{nm} CORONA"
          elsif e[:spared]
            bg = Color.new(72, 54, 116, 215)
            fg = Color.new(222, 208, 255)
            txt = "#{nm} SPARED"
          elsif e[:count] > 0
            bg = Color.new(152, 32, 48, 225)
            fg = Color.new(255, 226, 226)
            st = STAT_SHORT[e[:stat]] || "STAT"
            txt = "#{nm} -#{e[:count]} #{st}"
          else
            bg = Color.new(44, 40, 60, 205)
            fg = Color.new(210, 208, 224)
            txt = "#{nm} -0"
          end
          w = entries.length > 1 ? 106 : 214
          bmp.fill_rect(cx, y0 + 1, w, 11, bg)
          bmp.font.color = fg
          bmp.draw_text(cx + 3, y0, w - 6, 12, txt, 0)
          cx += w + 4
        end
      end

      def update_fx
        return if !@fx || @fx.disposed? || !@fx.bitmap || @fx.bitmap.disposed?
        if @fx_queue.empty?
          @fx.visible = false
          return
        end
        @fx.visible = true
        bmp = @fx.bitmap
        bmp.clear
        @fx_queue.delete_if do |ev|
          ev[:frame] += 1
          f = ev[:frame]
          m = ev[:max]
          t = f.to_f / m
          alpha = ((1.0 - t) * 190).to_i.clamp(0, 255)
          tx = ev[:foe] ? 372 : 132
          ty = ev[:foe] ? 132 : 242
          if ev[:kind] == :corona
            rad = (16 + f * 2).to_i
            gold = Color.new(255, 218, 96, alpha)
            bmp.fill_rect(tx - rad, ty - 2, rad * 2, 4, gold)
            bmp.fill_rect(tx - 2, ty - rad / 2, 4, rad, gold)
          else
            # Eclipse Toll shadow ring closing inward
            rad = [54 - f * 2, 8].max
            viol = Color.new(138, 42, 188, alpha)
            bmp.fill_rect(tx - rad, ty - 1, rad * 2, 2, viol)
            bmp.fill_rect(tx - 1, ty - rad / 2, 2, rad, viol)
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
    alias pf_eclipse_hud_pbStartBattle pbStartBattle unless method_defined?(:pf_eclipse_hud_pbStartBattle)
    def pbStartBattle(battle)
      pf_eclipse_hud_pbStartBattle(battle)
      @pf_eclipse_hud.dispose if @pf_eclipse_hud && !@pf_eclipse_hud.disposed?
      @pf_eclipse_hud = PrismfallEBDX::EclipseHUD::Controller.new(self, battle)
    end

    alias pf_eclipse_hud_pbGraphicsUpdate pbGraphicsUpdate unless method_defined?(:pf_eclipse_hud_pbGraphicsUpdate)
    def pbGraphicsUpdate
      pf_eclipse_hud_pbGraphicsUpdate
      @pf_eclipse_hud.update if @pf_eclipse_hud && !@pf_eclipse_hud.disposed?
    end

    alias pf_eclipse_hud_pbEndBattle pbEndBattle unless method_defined?(:pf_eclipse_hud_pbEndBattle)
    def pbEndBattle(result)
      @pf_eclipse_hud.dispose if @pf_eclipse_hud && !@pf_eclipse_hud.disposed?
      @pf_eclipse_hud = nil
      pf_eclipse_hud_pbEndBattle(result)
    end
  end
end
