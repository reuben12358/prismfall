#===============================================================================
# Prismfall EBDX Bridge — Live Chess Board Piece HUD (:CHESS_BOARD)
#===============================================================================
# Fulfills Claude's FIELD_BACKDROPS_NEEDED.md UI request for :CHESS_BOARD:
#   Reads FieldEffects::Chess.piece(battle, battler) live and displays crisp
#   pixel-art Chess Piece glyphs (King, Queen, Rook, Bishop, Knight, Pawn) +
#   battler names for all active battlers in the top-right ceremonial HUD slot.
#
# Mounts directly on EBDX's @viewport (z = 95), cleanly separated from Singles
# and Doubles foe HP bars, and stays 100% hidden/idle outside :CHESS_BOARD.
#===============================================================================

module PrismfallEBDX
  module ChessPieceHUD
    HUD_X = 246
    HUD_Y = 4
    HUD_W = 262
    HUD_H = 44

    # 7x7 crisp pixel-art chess piece silhouettes (drawn pixel-exact!)
    GLYPHS = {
      :KING => [
        "...#...",
        "..###..",
        "...#...",
        ".#####.",
        "..###..",
        "..###..",
        ".#####."
      ],
      :QUEEN => [
        "#..#..#",
        "#.#.#.#",
        ".#####.",
        "..###..",
        "..###..",
        ".#####.",
        "#######"
      ],
      :ROOK => [
        "#.#.#.#",
        "#######",
        ".#####.",
        "..###..",
        "..###..",
        ".#####.",
        "#######"
      ],
      :BISHOP => [
        "...#...",
        "..###..",
        ".##.##.",
        ".#####.",
        "..###..",
        ".#####.",
        "#######"
      ],
      :KNIGHT => [
        "..###..",
        ".#####.",
        "###..##",
        "..####.",
        "..###..",
        ".#####.",
        "#######"
      ],
      :PAWN => [
        ".......",
        "..###..",
        ".#####.",
        "..###..",
        "..###..",
        ".#####.",
        "#######"
      ]
    }.freeze

    PIECE_COLOR = {
      :KING   => [255, 214, 102],
      :QUEEN  => [244, 134, 218],
      :ROOK   => [142, 206, 255],
      :BISHOP => [174, 238, 168],
      :KNIGHT => [255, 174, 110],
      :PAWN   => [224, 230, 244]
    }.freeze

    SHORT_ROLE = {
      :KING   => "King",
      :QUEEN  => "Queen",
      :ROOK   => "Rook",
      :BISHOP => "Bishop",
      :KNIGHT => "Knight",
      :PAWN   => "Pawn"
    }.freeze

    class Controller
      def initialize(scene, battle)
        @scene    = scene
        @battle   = battle
        @vp       = nil
        @owns_vp  = false
        @hud      = nil
        @disposed = false
        @last_sig = nil
      end

      def disposed?
        @disposed
      end

      def chess_active?
        return false if !@battle || !defined?(FieldEffects::Chess)
        return FieldEffects::Chess.on?(@battle)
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
          @vp.z = 100_002
          @owns_vp = true
        end
        @hud = Sprite.new(@vp)
        @hud.bitmap = Bitmap.new(HUD_W, HUD_H)
        @hud.x = HUD_X
        @hud.y = HUD_Y
        @hud.z = 95
        @hud.visible = false
        true
      rescue StandardError
        false
      end

      def gather_rows
        foes = []
        yous = []
        return [foes, yous] if !@battle || !@battle.respond_to?(:battlers)
        @battle.battlers.each do |b|
          next if !b || b.fainted?
          pc = FieldEffects::Chess.piece(@battle, b)
          next if !pc
          entry = [b.index, b.name.to_s, pc, FieldEffects::Chess.pawn_stands?(@battle, b)]
          if b.opposes?
            foes << entry
          else
            yous << entry
          end
        end
        [foes, yous]
      rescue StandardError
        [[], []]
      end

      def draw_glyph(bmp, x, y, piece, color)
        rows = GLYPHS[piece] || GLYPHS[:PAWN]
        shadow = Color.new(10, 12, 20, 235)
        rows.each_with_index do |row, ry|
          row.chars.each_with_index do |ch, rx|
            next if ch != "#"
            bmp.fill_rect(x + rx + 1, y + ry + 1, 1, 1, shadow)
            bmp.fill_rect(x + rx, y + ry, 1, 1, color)
          end
        end
      end

      def draw_row(bmp, y, tag, tag_color, entries)
        bmp.font.size = 12
        bmp.font.bold = true
        bmp.font.color = tag_color
        bmp.draw_text(5, y - 1, 28, 13, tag, 0)
        return if entries.empty?
        slot_w = (entries.length == 1) ? 222 : 110
        entries.first(2).each_with_index do |(_idx, name, piece, pawn_ready), i|
          sx = 34 + i * (slot_w + 2)
          rgb = PIECE_COLOR[piece] || [224, 230, 244]
          col = Color.new(rgb[0], rgb[1], rgb[2], 255)
          # Subtle marble-tile pill behind each piece
          pill_bg = (i.even?) ? Color.new(28, 33, 48, 225) : Color.new(40, 46, 66, 225)
          bmp.fill_rect(sx, y, slot_w, 11, pill_bg)
          bmp.fill_rect(sx, y, 1, 11, col)
          draw_glyph(bmp, sx + 3, y + 2, piece, col)
          role = SHORT_ROLE[piece] || piece.to_s
          role = "#{role}*" if piece == :PAWN && pawn_ready
          short_name = (entries.length == 1) ? name[0, 11] : name[0, 6]
          label = "#{role} #{short_name}"
          bmp.font.size = 11
          bmp.font.bold = false
          bmp.font.color = Color.new(238, 242, 252, 255)
          bmp.draw_text(sx + 13, y - 1, slot_w - 15, 13, label, 0)
        end
      end

      def redraw(foes, yous)
        bmp = @hud.bitmap
        bmp.clear
        # Obsidian & ivory-gold ceremonial chess panel
        bmp.fill_rect(0, 0, HUD_W, HUD_H, Color.new(12, 15, 24, 225))
        gold = Color.new(212, 178, 96, 245)
        bmp.fill_rect(0, 0, HUD_W, 1, gold)
        bmp.fill_rect(0, HUD_H - 1, HUD_W, 1, gold)
        bmp.fill_rect(0, 0, 1, HUD_H, gold)
        bmp.fill_rect(HUD_W - 1, 0, 1, HUD_H, gold)
        # Mini checkered accent along top-right header
        6.times do |k|
          c = k.even? ? Color.new(236, 232, 220, 220) : Color.new(30, 34, 48, 235)
          bmp.fill_rect(HUD_W - 36 + k * 5, 4, 5, 5, c)
          c2 = k.odd? ? Color.new(236, 232, 220, 220) : Color.new(30, 34, 48, 235)
          bmp.fill_rect(HUD_W - 36 + k * 5, 9, 5, 5, c2)
        end
        bmp.font.name = MessageConfig.pbGetSystemFontName rescue "Power Green"
        bmp.font.size = 13
        bmp.font.bold = true
        bmp.font.color = Color.new(248, 222, 140, 255)
        bmp.draw_text(6, 1, 180, 14, "CHESS BOARD PIECES", 0)
        bmp.fill_rect(4, 16, HUD_W - 8, 1, Color.new(112, 98, 66, 210))

        draw_row(bmp, 19, "FOE", Color.new(255, 150, 164, 255), foes)
        draw_row(bmp, 31, "YOU", Color.new(138, 214, 255, 255), yous)
      end

      def update
        return if @disposed
        if !chess_active?
          @hud.visible = false if @hud && !@hud.disposed?
          return
        end
        return unless ensure_sprites
        foes, yous = gather_rows
        if foes.empty? && yous.empty?
          @hud.visible = false
          return
        end
        @hud.visible = true
        sig = [foes, yous]
        if sig != @last_sig
          @last_sig = sig
          redraw(foes, yous)
        end
      rescue StandardError
      end

      def dispose
        return if @disposed
        @disposed = true
        begin
          if @hud && !@hud.disposed?
            @hud.bitmap.dispose if @hud.bitmap && !@hud.bitmap.disposed?
            @hud.dispose
          end
          @vp.dispose if @owns_vp && @vp && !@vp.disposed?
        rescue StandardError
        end
        @hud = nil
        @vp  = nil
      end
    end
  end
end

if defined?(Battle::Scene) && !defined?(Harness)
  class Battle::Scene
    alias pf_chess_hud_pbStartBattle pbStartBattle unless method_defined?(:pf_chess_hud_pbStartBattle)
    def pbStartBattle(battle)
      pf_chess_hud_pbStartBattle(battle)
      @pf_chess_hud.dispose if @pf_chess_hud && !@pf_chess_hud.disposed?
      @pf_chess_hud = PrismfallEBDX::ChessPieceHUD::Controller.new(self, battle)
    end

    alias pf_chess_hud_pbGraphicsUpdate pbGraphicsUpdate unless method_defined?(:pf_chess_hud_pbGraphicsUpdate)
    def pbGraphicsUpdate
      pf_chess_hud_pbGraphicsUpdate
      @pf_chess_hud.update if @pf_chess_hud && !@pf_chess_hud.disposed?
    end

    alias pf_chess_hud_pbEndBattle pbEndBattle unless method_defined?(:pf_chess_hud_pbEndBattle)
    def pbEndBattle(result)
      @pf_chess_hud.dispose if @pf_chess_hud && !@pf_chess_hud.disposed?
      @pf_chess_hud = nil
      pf_chess_hud_pbEndBattle(result)
    end
  end
end
