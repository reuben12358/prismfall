#===============================================================================
# Prismfall Core - 047 Modern Prismfall Pause Menu
#-------------------------------------------------------------------------------
# Replaces stock Essentials' bare white-box Pause Menu with a sleek, modern
# Gen-5 / Rejuvenation V14-caliber Midnight-Glass HUD Pause Menu:
#   * Translucent dark veil over the live overworld map (zero jarring blank screen)
#   * Full-width Top Header Bar: Map Name · Clock · Money · Badges · Level Cap & Mode
#   * Left Panel:
#       - Live 6-Slot Party Strip (real PokemonIconSprite + Name + Lv + HP bar + Status)
#       - Pre-starter clean Guidance Card when party is empty (0 Pokémon)
#       - Bottom Main Quest Card with instant [A / Shift] Pin-to-Screen toggle!
#   * Right Command Drawer:
#       - Crisp custom pixel icon + highlighted gold bar for EVERY registered
#         MenuHandlers[:pause_menu] command (Pokédex, Pokémon, Bag, Quests,
#         Field Notes, Ledger, Town Map, Trainer Card, Save, Options, Debug, Quit)
#   * 100% API-compatible with PokemonPauseMenu, Safari Zone, Bug Contest,
#     005_LevelCap.rb, and all existing MenuHandlers!
#===============================================================================
module Prismfall
  module PauseMenuUI
    # Midnight-Slate & Warm Gold Prismfall Palette
    VEIL_COL     = Color.new(6, 10, 18, 128)
    HEADER_BG    = Color.new(12, 18, 30, 240)
    PANEL_BG     = Color.new(15, 22, 35, 232)
    CARD_BG      = Color.new(22, 32, 49, 236)
    CARD_DIM     = Color.new(18, 25, 38, 190)
    ROW_SEL_BG   = Color.new(44, 68, 92, 245)
    BORDER_SUB   = Color.new(88, 112, 142, 150)
    GOLD         = Color.new(238, 208, 122)
    GOLD_DIM     = Color.new(186, 158, 92, 160)
    CYAN         = Color.new(108, 204, 244)
    TEXT_WHITE   = Color.new(240, 244, 250)
    TEXT_MUTED   = Color.new(152, 168, 190)
    SHADOW       = Color.new(0, 0, 0, 220)
    HP_BG        = Color.new(10, 14, 22, 230)
    HP_GREEN     = Color.new(72, 214, 122)
    HP_AMBER     = Color.new(244, 196, 66)
    HP_RED       = Color.new(238, 86, 86)
    PIN_ON_BG    = Color.new(36, 98, 76, 235)
    PIN_OFF_BG   = Color.new(54, 62, 78, 220)

    # Crisp 12x12 pixel icon painter (zero external PNG dependency, razor-sharp at 1x)
    def self.draw_cmd_icon(bmp, name, x, y, active)
      col = active ? GOLD : Color.new(168, 186, 210)
      hi  = active ? TEXT_WHITE : Color.new(124, 144, 170)
      key = name.to_s.downcase
      if key.include?("pokédex") || key.include?("pokedex")
        bmp.fill_rect(x + 2, y + 1, 8, 10, col)
        bmp.fill_rect(x + 3, y + 2, 6, 4, Color.new(48, 176, 232))
        bmp.fill_rect(x + 4, y + 8, 4, 2, hi)
      elsif key.include?("pokémon") || key.include?("pokemon")
        # Poké Ball
        bmp.fill_rect(x + 3, y + 1, 6, 10, col)
        bmp.fill_rect(x + 1, y + 3, 10, 6, col)
        bmp.fill_rect(x + 2, y + 6, 8, 4, hi)
        bmp.fill_rect(x + 1, y + 5, 10, 2, Color.new(14, 20, 30))
        bmp.fill_rect(x + 5, y + 5, 2, 2, TEXT_WHITE)
      elsif key.include?("bag")
        bmp.fill_rect(x + 4, y + 1, 4, 2, col)
        bmp.fill_rect(x + 2, y + 3, 8, 8, col)
        bmp.fill_rect(x + 4, y + 5, 4, 2, Color.new(14, 20, 30))
        bmp.fill_rect(x + 5, y + 5, 2, 3, hi)
      elsif key.include?("quest")
        # Star / Scroll
        bmp.fill_rect(x + 2, y + 1, 8, 10, col)
        bmp.fill_rect(x + 4, y + 3, 4, 1, Color.new(14, 20, 30))
        bmp.fill_rect(x + 4, y + 5, 4, 1, Color.new(14, 20, 30))
        bmp.fill_rect(x + 4, y + 7, 3, 1, Color.new(14, 20, 30))
      elsif key.include?("field")
        # Leaf / Prism diamond
        bmp.fill_rect(x + 5, y + 1, 2, 10, col)
        bmp.fill_rect(x + 3, y + 3, 6, 6, col)
        bmp.fill_rect(x + 1, y + 5, 10, 2, col)
        bmp.fill_rect(x + 5, y + 5, 2, 2, hi)
      elsif key.include?("map") || key.include?("gear")
        bmp.fill_rect(x + 1, y + 2, 3, 8, col)
        bmp.fill_rect(x + 5, y + 3, 3, 8, hi)
        bmp.fill_rect(x + 9, y + 2, 2, 8, col)
      elsif key.include?("save")
        # Floppy / Disk
        bmp.fill_rect(x + 1, y + 1, 10, 10, col)
        bmp.fill_rect(x + 3, y + 1, 5, 4, hi)
        bmp.fill_rect(x + 3, y + 7, 6, 4, Color.new(14, 20, 30))
      elsif key.include?("option")
        # Gear
        bmp.fill_rect(x + 4, y + 1, 4, 10, col)
        bmp.fill_rect(x + 1, y + 4, 10, 4, col)
        bmp.fill_rect(x + 3, y + 3, 6, 6, col)
        bmp.fill_rect(x + 4, y + 4, 4, 4, Color.new(14, 20, 30))
      elsif key.include?("quit")
        bmp.fill_rect(x + 2, y + 2, 6, 8, col)
        bmp.fill_rect(x + 7, y + 5, 4, 2, hi)
        bmp.fill_rect(x + 9, y + 3, 2, 6, hi)
      elsif key.include?("debug")
        bmp.fill_rect(x + 2, y + 2, 8, 8, Color.new(236, 112, 148))
        bmp.fill_rect(x + 4, y + 4, 4, 4, TEXT_WHITE)
      else
        # Trainer Card / Ledger badge
        bmp.fill_rect(x + 1, y + 2, 10, 8, col)
        bmp.fill_rect(x + 3, y + 4, 2, 4, Color.new(14, 20, 30))
        bmp.fill_rect(x + 6, y + 4, 4, 1, hi)
        bmp.fill_rect(x + 6, y + 6, 3, 1, hi)
      end
    end

    def self.wrap_text(bmp, text, max_w, max_lines = 2)
      return Prismfall::QuestPinHUD.wrap_lines(bmp, text, max_w, max_lines) if defined?(Prismfall::QuestPinHUD)
      return [text.to_s]
    end
  end
end

class PokemonPauseMenu_Scene
  # Layout constants (512 x 384)
  HEADER_H  = 34
  LEFT_X    = 10
  LEFT_W    = 306
  RIGHT_X   = 324
  RIGHT_W   = 178
  TOP_Y     = 42
  BOT_Y     = 374
  VISIBLE_CMDS = 9
  ROW_H        = 32

  def pbStartScene
    Prismfall::QuestPinHUD.dispose if defined?(Prismfall::QuestPinHUD)
    @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
    @viewport.z = 99999
    @sprites = {}
    @commands = []
    @index = 0
    @top_idx = 0
    @extra_info = nil
    @help_text = nil
    @infostate = false
    @helpstate = false

    # Translucent dark veil over live map
    @sprites["veil"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
    @sprites["veil"].bitmap.fill_rect(0, 0, Graphics.width, Graphics.height, Prismfall::PauseMenuUI::VEIL_COL)
    @sprites["veil"].z = 0

    # Main static/dynamic chrome canvas (header, party cards, quest card, command drawer)
    @sprites["ui"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
    @sprites["ui"].z = 10

    # Highlight & command text layer (fast redraw on cursor move!)
    @sprites["cmd"] = BitmapSprite.new(RIGHT_W, BOT_Y - TOP_Y, @viewport)
    @sprites["cmd"].x = RIGHT_X
    @sprites["cmd"].y = TOP_Y
    @sprites["cmd"].z = 20

    # Keep hidden dummy windows only if external scripts read @sprites["helpwindow"]
    @sprites["helpwindow"] = Window_UnformattedTextPokemon.newWithSize("", 0, 0, 32, 32, @viewport)
    @sprites["helpwindow"].visible = false
    @sprites["helpwindow"].z = 30

    # Live party icon sprites
    @party_icons = []
    build_party_icons

    pbSEPlay("GUI menu open")
    draw_static_chrome
  end

  def build_party_icons
    @party_icons.each { |s| s.dispose if s && !s.disposed? }
    @party_icons.clear
    return if !$player || !$player.party || $player.party.empty?
    $player.party.each_with_index do |pkmn, i|
      break if i >= 6
      col = i % 2
      row = i / 2
      cx = LEFT_X + (col * 156)
      cy = TOP_Y + 24 + (row * 66)
      ic = PokemonIconSprite.new(pkmn, @viewport)
      ic.setOffset(PictureOrigin::CENTER)
      ic.x = cx + 25
      ic.y = cy + 28
      ic.z = 15
      @party_icons.push(ic)
    end
  end

  # Suppress stock LevelCap infowindow (we render Level Cap & Mode cleanly in Top Header!),
  # but preserve Safari / Bug Contest custom info if active!
  def pbShowInfo(text)
    if (defined?(pbInSafari?) && pbInSafari?) || (defined?(pbInBugContest?) && pbInBugContest?)
      @extra_info = text.to_s
      @infostate = true
      draw_static_chrome
    else
      @extra_info = nil
      @infostate = false
    end
  end

  def pbShowHelp(text)
    @sprites["helpwindow"].resizeToFit(text, Graphics.height)
    @sprites["helpwindow"].text    = text
    @sprites["helpwindow"].visible = true
    pbBottomLeft(@sprites["helpwindow"])
    @helpstate = true
  end

  def pbShowMenu
    @sprites["veil"].visible = true if @sprites["veil"]
    @sprites["ui"].visible   = true if @sprites["ui"]
    @sprites["cmd"].visible  = true if @sprites["cmd"]
    @party_icons.each { |s| s.visible = true if s && !s.disposed? }
    @sprites["helpwindow"].visible = @helpstate if @sprites["helpwindow"]
  end

  def pbHideMenu
    @sprites["veil"].visible = false if @sprites["veil"]
    @sprites["ui"].visible   = false if @sprites["ui"]
    @sprites["cmd"].visible  = false if @sprites["cmd"]
    @party_icons.each { |s| s.visible = false if s && !s.disposed? }
    @sprites["helpwindow"].visible = false if @sprites["helpwindow"]
  end

  def draw_box(bmp, x, y, w, h, bg = Prismfall::PauseMenuUI::PANEL_BG, border = Prismfall::PauseMenuUI::BORDER_SUB)
    bmp.fill_rect(x, y, w, h, Color.new(4, 7, 13, 220))
    bmp.fill_rect(x + 1, y + 1, w - 2, h - 2, border)
    bmp.fill_rect(x + 2, y + 2, w - 4, h - 4, bg)
  end

  def status_pill_color(status)
    case status
    when :PARALYSIS then Color.new(196, 152, 24, 240)
    when :POISON    then Color.new(152, 62, 168, 240)
    when :BURN      then Color.new(204, 68, 52, 240)
    when :SLEEP     then Color.new(86, 114, 156, 240)
    when :FROZEN, :FROSTBITE then Color.new(64, 166, 212, 240)
    else Color.new(120, 128, 148, 235)
    end
  end

  def draw_static_chrome
    return if !@sprites["ui"] || @sprites["ui"].disposed?
    ui = Prismfall::PauseMenuUI
    bmp = @sprites["ui"].bitmap
    bmp.clear
    w = Graphics.width

    # --- 1. TOP STATUS HEADER BAR (512 x 34) ---
    bmp.fill_rect(0, 0, w, HEADER_H, ui::HEADER_BG)
    bmp.fill_rect(0, HEADER_H - 2, w, 2, ui::GOLD_DIM)

    map_name = ($game_map && $game_map.respond_to?(:name)) ? $game_map.name.to_s : "Velmora"
    map_name = "Velmora" if map_name.empty?
    money_txt = ($player) ? _INTL("${1}", $player.money.to_s_formatted) : "$0"
    badges_n  = ($player && $player.respond_to?(:badge_count)) ? $player.badge_count.to_i : 0
    cap_txt   = (defined?(Prismfall::LevelCap) && Prismfall::LevelCap.enabled?) ?
                "CAP Lv.#{Prismfall::LevelCap.current}" : "NO CAP"
    mode_txt  = (defined?(Prismfall::Difficulty)) ? Prismfall::Difficulty.label.to_s : "Standard"

    pbSetSmallFont(bmp)
    bmp.font.size = 20 if bmp.font.size > 20
    pbDrawTextPositions(bmp, [
      [map_name, 12, 6, :left, ui::TEXT_WHITE, ui::SHADOW]
    ])

    # Right header pills: Money · Badges · Level Cap · Mode
    bmp.font.size = 18 if bmp.font.size > 18
    mode_w = bmp.text_size(mode_txt).width + 14
    mx = w - 8 - mode_w
    bmp.fill_rect(mx, 7, mode_w, 20, Color.new(42, 58, 84, 235))
    bmp.fill_rect(mx, 7, mode_w, 1, ui::BORDER_SUB)

    cap_w = bmp.text_size(cap_txt).width + 14
    cx = mx - 6 - cap_w
    bmp.fill_rect(cx, 7, cap_w, 20, Color.new(78, 62, 26, 235))
    bmp.fill_rect(cx, 7, cap_w, 1, ui::GOLD_DIM)

    stat_txt = "#{money_txt}  ·  #{badges_n}/18"
    pbDrawTextPositions(bmp, [
      [mode_txt, mx + mode_w / 2, 8, :center, ui::CYAN, ui::SHADOW],
      [cap_txt,  cx + cap_w / 2,  8, :center, ui::GOLD, ui::SHADOW],
      [stat_txt, cx - 10,         8, :right,  ui::TEXT_WHITE, ui::SHADOW]
    ])

    # --- 2. LEFT PANEL: PARTY STRIP (OR PRE-STARTER CARD) ---
    if @extra_info && !@extra_info.empty?
      draw_box(bmp, LEFT_X, TOP_Y, LEFT_W, 88, ui::PANEL_BG, ui::GOLD_DIM)
      pbSetSmallFont(bmp)
      drawFormattedTextEx(bmp, LEFT_X + 12, TOP_Y + 10, LEFT_W - 24, @extra_info, ui::TEXT_WHITE, ui::SHADOW, 22)
    elsif $player && $player.party && !$player.party.empty?
      bmp.fill_rect(LEFT_X, TOP_Y, LEFT_W, 20, Color.new(12, 18, 30, 210))
      bmp.fill_rect(LEFT_X, TOP_Y, 3, 20, ui::GOLD)
      pbSetSmallFont(bmp)
      bmp.font.size = 17 if bmp.font.size > 17
      pbDrawTextPositions(bmp, [
        [_INTL("ACTIVE PARTY ({1}/6)", $player.party.length), LEFT_X + 10, TOP_Y + 1, :left, ui::GOLD, ui::SHADOW]
      ])

      6.times do |i|
        col = i % 2
        row = i / 2
        px = LEFT_X + (col * 156)
        py = TOP_Y + 24 + (row * 66)
        pw = 150
        ph = 60
        pkmn = $player.party[i]
        if pkmn
          fainted = pkmn.fainted? && !pkmn.egg?
          bg = fainted ? Color.new(44, 22, 28, 228) : ui::CARD_BG
          br = fainted ? Color.new(186, 76, 76, 175) : ui::BORDER_SUB
          draw_box(bmp, px, py, pw, ph, bg, br)
          tx = px + 48
          pbSetSmallFont(bmp)
          bmp.font.size = 17 if bmp.font.size > 17
          nm = pkmn.egg? ? _INTL("Egg") : pkmn.name.to_s
          nm = nm[0, 10] if nm.length > 10
          pbDrawTextPositions(bmp, [
            [nm, tx, py + 4, :left, fainted ? Color.new(236, 168, 168) : ui::TEXT_WHITE, ui::SHADOW]
          ])
          if !pkmn.egg?
            lv_txt = "Lv.#{pkmn.level}"
            bmp.font.size = 15 if bmp.font.size > 15
            pbDrawTextPositions(bmp, [
              [lv_txt, px + pw - 7, py + 20, :right, ui::GOLD, ui::SHADOW]
            ])
            if pkmn.status != :NONE
              st = pkmn.status.to_s[0, 3]
              bmp.fill_rect(tx, py + 21, 32, 14, status_pill_color(pkmn.status))
              pbDrawTextPositions(bmp, [[st, tx + 16, py + 20, :center, ui::TEXT_WHITE, ui::SHADOW]])
            end
            # HP Bar
            bx = tx
            by = py + 37
            bw = pw - 55
            bh = 6
            bmp.fill_rect(bx, by, bw, bh, ui::HP_BG)
            ratio = (pkmn.totalhp > 0) ? (pkmn.hp.to_f / pkmn.totalhp.to_f).clamp(0.0, 1.0) : 0.0
            hp_col = (ratio > 0.5) ? ui::HP_GREEN : ((ratio > 0.2) ? ui::HP_AMBER : ui::HP_RED)
            fill_w = (bw * ratio).round
            fill_w = 2 if pkmn.hp > 0 && fill_w < 2
            bmp.fill_rect(bx, by, fill_w, bh, hp_col) if fill_w > 0
            hp_str = "#{pkmn.hp}/#{pkmn.totalhp}"
            pbDrawTextPositions(bmp, [
              [hp_str, px + pw - 7, py + 44, :right, ui::TEXT_MUTED, ui::SHADOW]
            ])
          end
        else
          draw_box(bmp, px, py, pw, ph, ui::CARD_DIM, Color.new(54, 68, 88, 90))
        end
      end
    else
      # Pre-Starter Clean Guidance Card (0 Pokémon — streamlined intro!)
      draw_box(bmp, LEFT_X, TOP_Y, LEFT_W, 118, ui::PANEL_BG, ui::GOLD_DIM)
      bmp.fill_rect(LEFT_X + 2, TOP_Y + 2, 4, 114, ui::GOLD)
      pbSetSmallFont(bmp)
      bmp.font.size = 19 if bmp.font.size > 19
      pbDrawTextPositions(bmp, [
        [_INTL("JOURNEY BEGINNING"), LEFT_X + 16, TOP_Y + 10, :left, ui::GOLD, ui::SHADOW]
      ])
      bmp.font.size = 18 if bmp.font.size > 18
      lines = ui.wrap_text(bmp, _INTL("You don't have a Pokémon partner yet. Follow your Main Quest below to meet Professor Larch and receive your first partner."), LEFT_W - 30, 4)
      lines.each_with_index do |ln, idx|
        pbDrawTextPositions(bmp, [[ln, LEFT_X + 16, TOP_Y + 36 + (idx * 19), :left, ui::TEXT_WHITE, ui::SHADOW]])
      end
    end

    # --- 3. BOTTOM-LEFT MAIN QUEST & PIN CARD ---
    qy = 270
    qh = BOT_Y - qy
    draw_box(bmp, LEFT_X, qy, LEFT_W, qh, ui::PANEL_BG, ui::GOLD_DIM)
    bmp.fill_rect(LEFT_X + 2, qy + 2, 4, qh - 4, ui::GOLD)

    if defined?(Prismfall::MainQuest)
      cur = Prismfall::MainQuest.current
      pinned = defined?(Prismfall::QuestPinHUD) && Prismfall::QuestPinHUD.pinned?
      pbSetSmallFont(bmp)
      bmp.font.size = 16 if bmp.font.size > 16
      pbDrawTextPositions(bmp, [
        [_INTL("MAIN QUEST"), LEFT_X + 14, qy + 6, :left, ui::GOLD, ui::SHADOW]
      ])
      pill_txt = pinned ? _INTL("PINNED: ON") : _INTL("PINNED: OFF")
      pill_w = bmp.text_size(pill_txt).width + 14
      pill_x = LEFT_X + LEFT_W - pill_w - 8
      bmp.fill_rect(pill_x, qy + 5, pill_w, 18, pinned ? ui::PIN_ON_BG : ui::PIN_OFF_BG)
      bmp.fill_rect(pill_x, qy + 5, pill_w, 1, pinned ? ui::HP_GREEN : ui::BORDER_SUB)
      pbDrawTextPositions(bmp, [
        [pill_txt, pill_x + pill_w / 2, qy + 6, :center, ui::TEXT_WHITE, ui::SHADOW]
      ])

      bmp.font.size = 18 if bmp.font.size > 18
      pbDrawTextPositions(bmp, [
        [_INTL(cur[:title]), LEFT_X + 14, qy + 25, :left, ui::TEXT_WHITE, ui::SHADOW]
      ])
      bmp.font.size = 16 if bmp.font.size > 16
      qlines = ui.wrap_text(bmp, _INTL(cur[:text]), LEFT_W - 26, 2)
      qlines.each_with_index do |ln, idx|
        pbDrawTextPositions(bmp, [[ln, LEFT_X + 14, qy + 45 + (idx * 16), :left, ui::TEXT_MUTED, ui::SHADOW]])
      end
      bmp.font.size = 15 if bmp.font.size > 15
      pbDrawTextPositions(bmp, [
        [_INTL("[Shift / Special] Pin Quest to Screen"), LEFT_X + 14, qy + qh - 19, :left, ui::CYAN, ui::SHADOW]
      ])
    end

    # --- 4. RIGHT COMMAND DRAWER BACKGROUND ---
    draw_box(bmp, RIGHT_X, TOP_Y, RIGHT_W, BOT_Y - TOP_Y, ui::PANEL_BG, ui::GOLD_DIM)
  end

  def draw_commands
    return if !@sprites["cmd"] || @sprites["cmd"].disposed?
    ui = Prismfall::PauseMenuUI
    bmp = @sprites["cmd"].bitmap
    bmp.clear
    return if @commands.empty?

    # Keep @index inside visible window
    if @index < @top_idx
      @top_idx = @index
    elsif @index >= @top_idx + VISIBLE_CMDS
      @top_idx = @index - VISIBLE_CMDS + 1
    end
    max_top = [@commands.length - VISIBLE_CMDS, 0].max
    @top_idx = @top_idx.clamp(0, max_top)

    pbSetSmallFont(bmp)
    bmp.font.size = 20 if bmp.font.size > 20
    pad_top = 12
    VISIBLE_CMDS.times do |slot|
      idx = @top_idx + slot
      break if idx >= @commands.length
      name = @commands[idx].to_s
      if name.start_with?("Quest Pin:") && defined?(Prismfall::QuestPinHUD)
        name = Prismfall::QuestPinHUD.pinned? ? _INTL("Quest Pin: ON") : _INTL("Quest Pin: OFF")
      end
      y = pad_top + (slot * ROW_H)
      active = (idx == @index)
      if active
        bmp.fill_rect(6, y, RIGHT_W - 12, ROW_H - 2, ui::ROW_SEL_BG)
        bmp.fill_rect(6, y, 4, ROW_H - 2, ui::GOLD)
        bmp.fill_rect(6, y, RIGHT_W - 12, 1, ui::GOLD_DIM)
        bmp.fill_rect(6, y + ROW_H - 3, RIGHT_W - 12, 1, ui::GOLD_DIM)
      end
      ui.draw_cmd_icon(bmp, name, 18, y + 9, active)
      pbDrawTextPositions(bmp, [
        [name, 38, y + 6, :left, active ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW]
      ])
    end

    # Scroll indicator dots if more than VISIBLE_CMDS items
    if @commands.length > VISIBLE_CMDS
      bmp.font.size = 15 if bmp.font.size > 15
      pbDrawTextPositions(bmp, [["▲", RIGHT_W / 2, 0, :center, ui::GOLD, ui::SHADOW]]) if @top_idx > 0
      pbDrawTextPositions(bmp, [["▼", RIGHT_W / 2, BOT_Y - TOP_Y - 18, :center, ui::GOLD, ui::SHADOW]]) if @top_idx + VISIBLE_CMDS < @commands.length
    end
  end

  def pbShowCommands(commands)
    @commands = commands || []
    @index = ($game_temp.menu_last_choice || 0).clamp(0, [@commands.length - 1, 0].max)
    draw_static_chrome
    draw_commands
    ret = -1
    loop do
      Graphics.update
      Input.update
      @party_icons.each { |s| s.update if s && !s.disposed? }
      pbUpdateSceneMap
      if Input.trigger?(Input::BACK) || Input.trigger?(Input::ACTION)
        ret = -1
        break
      elsif Input.trigger?(Input::USE)
        ret = @index
        $game_temp.menu_last_choice = ret
        break
      elsif (Input.trigger?(Input::SPECIAL) || Input.trigger?(Input::AUX1) || Input.trigger?(Input::AUX2)) &&
            defined?(Prismfall::QuestPinHUD)
        Prismfall::QuestPinHUD.toggle!
        pbPlayDecisionSE
        draw_static_chrome
      elsif Input.repeat?(Input::UP) && @commands.length > 1
        @index = (@index - 1) % @commands.length
        pbPlayCursorSE
        draw_commands
      elsif Input.repeat?(Input::DOWN) && @commands.length > 1
        @index = (@index + 1) % @commands.length
        pbPlayCursorSE
        draw_commands
      end
    end
    return ret
  end

  def pbRefresh
    build_party_icons
    draw_static_chrome
    draw_commands
  end

  def pbEndScene
    @party_icons.each { |s| s.dispose if s && !s.disposed? }
    @party_icons.clear
    pbDisposeSpriteHash(@sprites)
    @viewport.dispose
  end
end

# Also add a quick Pause Menu command right below Quests to toggle Pin Quest for mouse/arrow-only players!
if defined?(MenuHandlers)
  MenuHandlers.add(:pause_menu, :prismfall_pin_quest, {
    "name"      => proc {
      on = defined?(Prismfall::QuestPinHUD) && Prismfall::QuestPinHUD.pinned?
      next on ? _INTL("Quest Pin: ON") : _INTL("Quest Pin: OFF")
    },
    "order"     => 45,
    "condition" => proc { next defined?(Prismfall::QuestPinHUD) && defined?(Prismfall::MainQuest) },
    "effect"    => proc { |menu|
      Prismfall::QuestPinHUD.toggle!
      pbPlayDecisionSE
      menu.pbRefresh
      next false
    }
  })
end
