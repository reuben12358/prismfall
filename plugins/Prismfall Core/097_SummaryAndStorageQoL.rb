#===============================================================================
# Prismfall Core - 097 Summary Screen IV/EV + Relearner & PC Box Search
#-------------------------------------------------------------------------------
# Upgrades two high-frequency internal screens with zero balance shortcuts
# (strictly respecting "keep it hard!" — PC Search works ONLY inside Pokémon
# Center PCs, NEVER as a portable box!):
#   1. Summary Screen (PokemonSummary_Scene):
#        * Stats Page (Page 3): Press [Q / AUX1] to toggle a sleek Midnight-Glass
#          IV (0-31 color-coded + Hyper Trained ★), EV (0-252 bars + Total/510),
#          Nature ↑/↓, and Hidden Power Type overlay! Persists while flipping
#          Up/Down through your party to compare builds instantly.
#        * Moves Page (Page 4): Press [Q / AUX1] outside battle to open the free
#          Move Relearner screen directly for the inspected Pokémon!
#   2. Pokémon Center PC Box Search (PokemonStorageScene):
#        * Press [Q / AUX1] while navigating boxes to search across ALL PC boxes
#          by: Species/Name, Type, Move, Ability, Held Item, Shiny, or 31-IV!
#        * Selecting any match jumps straight to that Box & Slot with the hand
#          cursor locked onto the Pokémon.
#===============================================================================
module Prismfall
  module SummaryQoL
    STATS = [
      [:HP,              "HP"],
      [:ATTACK,          "Attack"],
      [:DEFENSE,         "Defense"],
      [:SPECIAL_ATTACK,  "Sp. Atk"],
      [:SPECIAL_DEFENSE, "Sp. Def"],
      [:SPEED,           "Speed"]
    ].freeze

    HP_TYPES = [
      :FIGHTING, :FLYING, :POISON, :GROUND, :ROCK, :BUG, :GHOST, :STEEL,
      :FIRE, :WATER, :GRASS, :ELECTRIC, :PSYCHIC, :ICE, :DRAGON, :DARK
    ].freeze

    module_function

    # Exact Gen 3-7 Hidden Power type calculation (delegates to pbHiddenPower if available)
    def hidden_power_type(pkmn)
      return :NORMAL if !pkmn
      if defined?(pbHiddenPower)
        res = pbHiddenPower(pkmn) rescue nil
        return res[0] if res.is_a?(Array) && res[0]
      end
      ivs = pkmn.iv
      bits = ((ivs[:HP].to_i & 1)) |
             ((ivs[:ATTACK].to_i & 1) << 1) |
             ((ivs[:DEFENSE].to_i & 1) << 2) |
             ((ivs[:SPEED].to_i & 1) << 3) |
             ((ivs[:SPECIAL_ATTACK].to_i & 1) << 4) |
             ((ivs[:SPECIAL_DEFENSE].to_i & 1) << 5)
      idx = (bits * 15) / 63
      return HP_TYPES[idx] || :DARK
    end

    def iv_color(val, maxed = false)
      ui = Prismfall::InternalUI
      return ui::GOLD  if maxed || val >= 31
      return ui::GREEN if val >= 26
      return ui::TEXT_WHITE if val >= 16
      return ui::RED   if val == 0
      return ui::TEXT_MUTED
    end

    def nature_sign(pkmn, stat_id)
      return 0 if !pkmn || (pkmn.respond_to?(:shadowPokemon?) && pkmn.shadowPokemon? && pkmn.heartStage > 3)
      nat = pkmn.respond_to?(:nature_for_stats) ? pkmn.nature_for_stats : nil
      return 0 if !nat || !nat.respond_to?(:stat_changes)
      nat.stat_changes.each do |ch|
        return 1  if ch[0] == stat_id && ch[1] > 0
        return -1 if ch[0] == stat_id && ch[1] < 0
      end
      return 0
    end

    def stat_rows(pkmn)
      return [] if !pkmn
      STATS.map do |id, label|
        iv_raw = pkmn.iv[id].to_i
        maxed  = (pkmn.respond_to?(:ivMaxed) && pkmn.ivMaxed && pkmn.ivMaxed[id]) ? true : false
        ev_val = pkmn.ev[id].to_i
        {
          :id    => id,
          :label => label,
          :iv    => iv_raw,
          :maxed => maxed,
          :ev    => ev_val,
          :sign  => nature_sign(pkmn, id)
        }
      end
    end

    def ev_total(pkmn)
      return 0 if !pkmn
      return STATS.sum { |id, _| pkmn.ev[id].to_i }
    end

    def iv_total(pkmn)
      return 0 if !pkmn
      return STATS.sum { |id, _| (pkmn.respond_to?(:ivMaxed) && pkmn.ivMaxed && pkmn.ivMaxed[id]) ? 31 : pkmn.iv[id].to_i }
    end
  end

  #=============================================================================
  # Velmora PC Box Search Engine & Midnight-Glass Results Viewer
  #=============================================================================
  module PCSearch
    FILTER_MODES = [
      [:species, "Species / Nickname"],
      [:type,    "Pokémon Type"],
      [:move,    "Known Move"],
      [:ability, "Ability"],
      [:item,    "Holding an Item"],
      [:shiny,   "Shiny Pokémon"],
      [:iv31,    "31-IV / Hyper Trained"]
    ].freeze

    module_function

    # Pure search engine across a PokemonStorage instance.
    # Returns Array of { :box => box_idx, :slot => slot_idx, :box_name => str, :pkmn => pkmn }
    def search(storage, mode, param = nil)
      results = []
      return results if !storage
      query = param.is_a?(String) ? param.strip.downcase : param
      max_boxes = storage.maxBoxes
      max_boxes.times do |b|
        box = storage[b]
        next if !box
        box_name = box.respond_to?(:name) ? box.name.to_s : "Box #{b + 1}"
        len = box.respond_to?(:length) ? box.length : PokemonBox::BOX_SIZE
        len.times do |s|
          pkmn = storage[b, s]
          next if !pkmn || pkmn.egg?
          if matches?(pkmn, mode, query)
            results.push({ :box => b, :slot => s, :box_name => box_name, :pkmn => pkmn })
          end
        end
      end
      return results
    end

    def matches?(pkmn, mode, query)
      case mode
      when :species
        return true if query.nil? || query.empty?
        sp_nm = (pkmn.respond_to?(:speciesName) ? pkmn.speciesName : pkmn.species.to_s).to_s.downcase
        nick  = pkmn.name.to_s.downcase
        return sp_nm.include?(query) || nick.include?(query)
      when :type
        return false if !query
        return pkmn.types.include?(query)
      when :move
        return true if query.nil? || query.empty?
        return pkmn.moves.any? do |m|
          next false if !m
          nm = (m.respond_to?(:name) ? m.name : m.id.to_s).to_s.downcase
          nm.include?(query)
        end
      when :ability
        return true if query.nil? || query.empty?
        ab = pkmn.ability
        return false if !ab
        nm = (ab.respond_to?(:name) ? ab.name : ab.to_s).to_s.downcase
        return nm.include?(query)
      when :item
        return false if !pkmn.hasItem?
        return true if query.nil? || query.empty?
        it = pkmn.item
        nm = (it && it.respond_to?(:name)) ? it.name.to_s.downcase : pkmn.item_id.to_s.downcase
        return nm.include?(query)
      when :shiny
        return !!pkmn.shiny?
      when :iv31
        if query == :ANY || query.nil?
          return Prismfall::SummaryQoL::STATS.any? do |id, _|
            pkmn.iv[id].to_i >= 31 || (pkmn.respond_to?(:ivMaxed) && pkmn.ivMaxed && pkmn.ivMaxed[id])
          end
        else
          return pkmn.iv[query].to_i >= 31 || (pkmn.respond_to?(:ivMaxed) && pkmn.ivMaxed && pkmn.ivMaxed[query])
        end
      else
        return false
      end
    rescue StandardError
      return false
    end

    # Interactive PC Search workflow -> returns [box_idx, slot_idx] or nil
    def open(storage)
      cmds = FILTER_MODES.map { |_, lbl| _INTL(lbl) } + [_INTL("Cancel")]
      pick = pbMessage(_INTL("Search across all PC Boxes by:"), cmds, cmds.length)
      return nil if pick < 0 || pick >= FILTER_MODES.length
      mode, mode_label = FILTER_MODES[pick]
      param = nil
      title_suffix = mode_label

      case mode
      when :species
        param = pbEnterText(_INTL("Species or nickname?"), 0, 16)
        return nil if param.nil? || param.strip.empty?
        title_suffix = "Name: #{param.strip}"
      when :move
        param = pbEnterText(_INTL("Move name (partial OK)?"), 0, 18)
        return nil if param.nil? || param.strip.empty?
        title_suffix = "Move: #{param.strip}"
      when :ability
        param = pbEnterText(_INTL("Ability name (partial OK)?"), 0, 18)
        return nil if param.nil? || param.strip.empty?
        title_suffix = "Ability: #{param.strip}"
      when :type
        types = []
        GameData::Type.each { |t| types.push(t) if !t.pseudo_type }
        t_pick = pbMessage(_INTL("Which Type?"), types.map(&:name) + [_INTL("Cancel")], types.length + 1)
        return nil if t_pick < 0 || t_pick >= types.length
        param = types[t_pick].id
        title_suffix = "Type: #{types[t_pick].name}"
      when :item
        param = pbEnterText(_INTL("Item name (blank = any)?"), 0, 18)
        return nil if param.nil?
        title_suffix = param.strip.empty? ? "Holding Any Item" : "Item: #{param.strip}"
      when :iv31
        stat_opts = [[:ANY, "Any 31-IV Stat"]] + Prismfall::SummaryQoL::STATS
        s_pick = pbMessage(_INTL("Which 31-IV stat?"), stat_opts.map { |_, n| _INTL(n) } + [_INTL("Cancel")], stat_opts.length + 1)
        return nil if s_pick < 0 || s_pick >= stat_opts.length
        param = stat_opts[s_pick][0]
        title_suffix = "31-IV: #{stat_opts[s_pick][1]}"
      end

      matches = search(storage, mode, param)
      if matches.empty?
        pbMessage(_INTL("No boxed Pokémon matched \"{1}\".", title_suffix))
        return nil
      end

      result = nil
      pbFadeOutIn do
        sc = ResultsScene.new(matches, title_suffix)
        sc.pbStartScene
        result = sc.pbMain
        sc.pbEndScene
      end
      return result
    end

    class ResultsScene
      VISIBLE_ROWS = 5

      def initialize(matches, subtitle)
        @matches  = matches
        @subtitle = subtitle
        @index    = 0
        @top_idx  = 0
      end

      def pbStartScene
        @ui = Prismfall::InternalUI
        @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @viewport.z = 99999
        @sprites = {}
        @icons = []
        @sprites["bg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @sprites["fg"].z = 10
        draw_all
        pbFadeInAndShow(@sprites) { pbUpdate }
      end

      def dispose_icons
        @icons.each { |s| s.dispose if s && !s.disposed? }
        @icons.clear
      end

      def draw_all
        ui = @ui
        bg = @sprites["bg"].bitmap
        bg.clear
        ui.draw_backdrop(bg)
        ui.draw_header(bg, _INTL("PC SEARCH ({1} FOUND)", @matches.length), @subtitle[0, 24])
        ui.draw_footer(bg, _INTL("[C] Jump to Box & Slot   [Arrows] Browse   [X] Back"))

        fg = @sprites["fg"].bitmap
        fg.clear
        dispose_icons

        @top_idx = @index if @index < @top_idx
        @top_idx = @index - VISIBLE_ROWS + 1 if @index >= @top_idx + VISIBLE_ROWS
        max_top = [@matches.length - VISIBLE_ROWS, 0].max
        @top_idx = @top_idx.clamp(0, max_top)

        pbSetSmallFont(fg)
        row_h = 58
        VISIBLE_ROWS.times do |slot|
          idx = @top_idx + slot
          break if idx >= @matches.length
          m = @matches[idx]
          pk = m[:pkmn]
          y = 44 + (slot * (row_h + 4))
          active = (idx == @index)
          ui.draw_box(fg, 10, y, Graphics.width - 20, row_h, active ? ui::ROW_SEL_BG : ui::CARD_BG,
                      active ? ui::GOLD : ui::BORDER_SUB)
          fg.fill_rect(12, y + 2, 4, row_h - 4, ui::GOLD) if active

          ic = PokemonIconSprite.new(pk, @viewport)
          ic.setOffset(PictureOrigin::CENTER) if ic.respond_to?(:setOffset)
          ic.x = 44
          ic.y = y + 28
          ic.z = 20
          @icons.push(ic)

          star = pk.shiny? ? "★ " : ""
          ab_nm = pk.ability ? pk.ability.name : "—"
          it_nm = pk.hasItem? ? pk.item.name : "No item"
          Prismfall::InternalUI.font(fg, 18)
          pbDrawTextPositions(fg, [
            ["#{star}#{pk.name}  Lv.#{pk.level}", 76, y + 7, :left, active ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW]
          ])
          Prismfall::InternalUI.font(fg, 14)
          pbDrawTextPositions(fg, [
            [_INTL("Ability: {1}   ·   Item: {2}", ab_nm, it_nm), 76, y + 32, :left, ui::TEXT_MUTED, ui::SHADOW]
          ])
          ui.draw_pill(fg, Graphics.width - 134, y + 16, 114, 24,
                       _INTL("{1} #{2}", m[:box_name][0, 9], m[:slot] + 1),
                       active ? ui::GOLD_PILL_BG : ui::HEADER_BG, active ? ui::GOLD : ui::BORDER_SUB,
                       active ? ui::GOLD : ui::CYAN, 13)
        end
      end

      def pbUpdate
        pbUpdateSpriteHash(@sprites)
        @icons.each { |s| s.update if s && !s.disposed? }
      end

      def pbMain
        loop do
          Graphics.update
          Input.update
          pbUpdate
          if Input.trigger?(Input::BACK)
            pbPlayCloseMenuSE
            return nil
          elsif Input.trigger?(Input::USE) && @matches[@index]
            pbPlayDecisionSE
            m = @matches[@index]
            return [m[:box], m[:slot]]
          elsif @matches.length > 1
            old = @index
            @index = (@index - 1) % @matches.length if Input.repeat?(Input::UP)
            @index = (@index + 1) % @matches.length if Input.repeat?(Input::DOWN)
            @index = [@index - VISIBLE_ROWS, 0].max if Input.repeat?(Input::LEFT)
            @index = [@index + VISIBLE_ROWS, @matches.length - 1].min if Input.repeat?(Input::RIGHT)
            if @index != old
              pbPlayCursorSE
              draw_all
            end
          end
        end
      end

      def pbEndScene
        pbFadeOutAndHide(@sprites) { pbUpdate }
        dispose_icons
        pbDisposeSpriteHash(@sprites)
        @viewport.dispose
      end
    end
  end
end

#===============================================================================
# Hook PokemonSummary_Scene: [Q] IV/EV/Hidden Power on Page 3 & Relearner on Page 4
#===============================================================================
if defined?(PokemonSummary_Scene)
  class PokemonSummary_Scene
    alias __pf_sumqol_pbStartScene pbStartScene unless method_defined?(:__pf_sumqol_pbStartScene)
    def pbStartScene(party, partyindex, inbattle = false)
      @pf_show_ivev = false
      __pf_sumqol_pbStartScene(party, partyindex, inbattle)
    end

    alias __pf_sumqol_drawPageThree drawPageThree unless method_defined?(:__pf_sumqol_drawPageThree)
    def drawPageThree
      if @pf_show_ivev && !@pokemon.egg?
        pf_draw_ivev_overlay
      else
        __pf_sumqol_drawPageThree
        if !@pokemon.egg?
          overlay = @sprites["overlay"].bitmap
          ui = Prismfall::InternalUI
          ui.draw_pill(overlay, 224, 356, 276, 22, _INTL("[Q] View IVs / EVs & Hidden Power"),
                       ui::HEADER_BG, ui::GOLD_DIM, ui::GOLD, 14)
          pbSetSystemFont(overlay)
        end
      end
    end

    def pf_draw_ivev_overlay
      overlay = @sprites["overlay"].bitmap
      ui = Prismfall::InternalUI
      # Cover right-hand stats area cleanly (x = 216..506, y = 66..378)
      px = 216; py = 66; pw = 290; ph = 312
      ui.draw_box(overlay, px, py, pw, ph, ui::PANEL_BG, ui::GOLD_DIM)
      overlay.fill_rect(px + 2, py + 2, pw - 4, 24, ui::HEADER_BG)
      overlay.fill_rect(px + 2, py + 25, pw - 4, 1, ui::GOLD_DIM)

      pbSetSmallFont(overlay)
      Prismfall::InternalUI.font(overlay, 15)
      pbDrawTextPositions(overlay, [
        [_INTL("STAT"),   px + 12,  py + 5, :left,  ui::GOLD, ui::SHADOW],
        [_INTL("IV"),     px + 122, py + 5, :right, ui::GOLD, ui::SHADOW],
        [_INTL("EV (0-252)"), px + 144, py + 5, :left, ui::CYAN, ui::SHADOW]
      ])

      rows = Prismfall::SummaryQoL.stat_rows(@pokemon)
      y = py + 34
      rows.each do |r|
        name_col = (r[:sign] > 0) ? Color.new(248, 134, 114) : ((r[:sign] < 0) ? ui::CYAN : ui::TEXT_WHITE)
        arrow    = (r[:sign] > 0) ? "↑" : ((r[:sign] < 0) ? "↓" : "")
        iv_txt   = r[:maxed] ? "31★" : r[:iv].to_s
        iv_col   = Prismfall::SummaryQoL.iv_color(r[:iv], r[:maxed])

        Prismfall::InternalUI.font(overlay, 16)
        pbDrawTextPositions(overlay, [
          ["#{r[:label]}#{arrow}", px + 12,  y, :left,  name_col, ui::SHADOW],
          [iv_txt,                 px + 122, y, :right, iv_col,   ui::SHADOW],
          [r[:ev].to_s,            px + pw - 12, y, :right, r[:ev] >= 252 ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW]
        ])
        # EV bar (96px wide)
        bar_col = (r[:ev] >= 252) ? ui::GOLD : ui::CYAN
        ui.draw_bar(overlay, px + 136, y + 6, 98, 7, r[:ev].to_f / 252.0, bar_col)
        y += 32
      end

      # Totals & Hidden Power footer section
      overlay.fill_rect(px + 10, y + 4, pw - 20, 1, ui::BORDER_SUB)
      ev_tot = Prismfall::SummaryQoL.ev_total(@pokemon)
      iv_tot = Prismfall::SummaryQoL.iv_total(@pokemon)
      ev_cap = (defined?(Pokemon::EV_LIMIT)) ? Pokemon::EV_LIMIT : 510
      hp_type = Prismfall::SummaryQoL.hidden_power_type(@pokemon)
      hp_name = GameData::Type.try_get(hp_type)&.name || hp_type.to_s.capitalize

      Prismfall::InternalUI.font(overlay, 15)
      pbDrawTextPositions(overlay, [
        [_INTL("EV Total: {1}/{2}", ev_tot, ev_cap), px + 12, y + 12, :left, ev_tot >= ev_cap ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW],
        [_INTL("IV Sum: {1}/186", iv_tot),           px + pw - 12, y + 12, :right, ui::TEXT_MUTED, ui::SHADOW]
      ])
      ui.draw_bar(overlay, px + 12, y + 32, pw - 24, 6, ev_tot.to_f / ev_cap.to_f, ev_tot >= ev_cap ? ui::GOLD : ui::GREEN)

      pbDrawTextPositions(overlay, [[_INTL("Hidden Power:"), px + 12, y + 46, :left, ui::TEXT_MUTED, ui::SHADOW]])
      ui.draw_pill(overlay, px + 124, y + 44, 92, 20, hp_name, ui.type_color(hp_type), ui::OUTER_FRAME, ui::TEXT_WHITE, 14)

      ui.draw_pill(overlay, px + 12, py + ph - 26, pw - 24, 20, _INTL("[Q] Back to Stats & Ability"),
                   ui::HEADER_BG, ui::GOLD_DIM, ui::GOLD, 13)
      pbSetSystemFont(overlay)               # every page is drawn on this one, and none of them sets its font again
    end

    alias __pf_sumqol_drawPageFour drawPageFour unless method_defined?(:__pf_sumqol_drawPageFour)
    def drawPageFour
      __pf_sumqol_drawPageFour
      if !@inbattle && !@pokemon.egg? && defined?(Prismfall::PartyQoL) &&
         !Prismfall::PartyQoL.relearnable(@pokemon).empty?
        overlay = @sprites["overlay"].bitmap
        ui = Prismfall::InternalUI
        ui.draw_pill(overlay, 248, 356, 250, 22, _INTL("[Q] Remember Moves (Free)"),
                     ui::HEADER_BG, ui::GOLD_DIM, ui::GOLD, 14)
        pbSetSystemFont(overlay)
      end
    end

    # Inject [AUX1 / Q] inside pbScene cleanly without breaking stock navigation
    alias __pf_sumqol_pbScene pbScene unless method_defined?(:__pf_sumqol_pbScene)
    def pbScene
      @pokemon.play_cry
      loop do
        Graphics.update
        Input.update
        pbUpdate
        dorefresh = false
        if Input.trigger?(Input::AUX1) && !@pokemon.egg?
          if @page == 3
            pbPlayDecisionSE
            @pf_show_ivev = !@pf_show_ivev
            dorefresh = true
          elsif @page == 4 && !@inbattle && defined?(Prismfall::PartyQoL)
            if !Prismfall::PartyQoL.relearnable(@pokemon).empty?
              pbPlayDecisionSE
              pbRelearnMoveScreen(@pokemon)
              dorefresh = true
            else
              pbPlayBuzzerSE
              pbDisplay(_INTL("{1} has no moves to remember right now.", @pokemon.name))
            end
          end
        elsif Input.trigger?(Input::ACTION)
          pbSEStop
          @pokemon.play_cry
        elsif Input.trigger?(Input::BACK)
          pbPlayCloseMenuSE
          break
        elsif Input.trigger?(Input::USE)
          if @page == 4
            pbPlayDecisionSE
            pbMoveSelection
            dorefresh = true
          elsif @page == 5
            pbPlayDecisionSE
            pbRibbonSelection
            dorefresh = true
          elsif !@inbattle
            pbPlayDecisionSE
            dorefresh = pbOptions
          end
        elsif Input.trigger?(Input::UP) && @partyindex > 0
          oldindex = @partyindex
          pbGoToPrevious
          if @partyindex != oldindex
            pbChangePokemon
            @ribbonOffset = 0
            dorefresh = true
          end
        elsif Input.trigger?(Input::DOWN) && @partyindex < @party.length - 1
          oldindex = @partyindex
          pbGoToNext
          if @partyindex != oldindex
            pbChangePokemon
            @ribbonOffset = 0
            dorefresh = true
          end
        elsif Input.trigger?(Input::LEFT) && !@pokemon.egg?
          oldpage = @page
          @page -= 1
          @page = 1 if @page < 1
          @page = 5 if @page > 5
          if @page != oldpage
            pbSEPlay("GUI summary change page")
            @ribbonOffset = 0
            dorefresh = true
          end
        elsif Input.trigger?(Input::RIGHT) && !@pokemon.egg?
          oldpage = @page
          @page += 1
          @page = 1 if @page < 1
          @page = 5 if @page > 5
          if @page != oldpage
            pbSEPlay("GUI summary change page")
            @ribbonOffset = 0
            dorefresh = true
          end
        end
        drawPage(@page) if dorefresh
      end
      return @partyindex
    end
  end
end

#===============================================================================
# Hook PokemonStorageScene: [Q] Velmora PC Box Search inside Pokémon Center PCs
#===============================================================================
if defined?(PokemonStorageScene)
  class PokemonStorageScene
    alias __pf_pcsearch_pbUpdateOverlay pbUpdateOverlay unless method_defined?(:__pf_pcsearch_pbUpdateOverlay)
    def pbUpdateOverlay(selection, party = nil)
      __pf_pcsearch_pbUpdateOverlay(selection, party)
      if @sprites && @sprites["overlay"] && !@sprites["overlay"].disposed? && !party
        ui = Prismfall::InternalUI
        ui.draw_pill(@sprites["overlay"].bitmap, 326, 336, 74, 22, _INTL("[Q] Find"),
                     ui::HEADER_BG, ui::GOLD_DIM, ui::GOLD, 13)
      end
    end

    alias __pf_pcsearch_pbSelectBoxInternal pbSelectBoxInternal unless method_defined?(:__pf_pcsearch_pbSelectBoxInternal)
    def pbSelectBoxInternal(_party)
      selection = @selection
      pbSetArrow(@sprites["arrow"], selection)
      pbUpdateOverlay(selection)
      pbSetMosaic(selection)
      loop do
        Graphics.update
        Input.update
        key = -1
        key = Input::DOWN  if Input.repeat?(Input::DOWN)
        key = Input::RIGHT if Input.repeat?(Input::RIGHT)
        key = Input::LEFT  if Input.repeat?(Input::LEFT)
        key = Input::UP    if Input.repeat?(Input::UP)
        if key >= 0
          pbPlayCursorSE
          selection = pbChangeSelection(key, selection)
          pbSetArrow(@sprites["arrow"], selection)
          case selection
          when -4
            nextbox = (@storage.currentBox + @storage.maxBoxes - 1) % @storage.maxBoxes
            pbSwitchBoxToLeft(nextbox)
            @storage.currentBox = nextbox
          when -5
            nextbox = (@storage.currentBox + 1) % @storage.maxBoxes
            pbSwitchBoxToRight(nextbox)
            @storage.currentBox = nextbox
          end
          selection = -1 if [-4, -5].include?(selection)
          pbUpdateOverlay(selection)
          pbSetMosaic(selection)
        end
        self.update
        if Input.trigger?(Input::AUX1) # [Q] Velmora PC Box Search!
          pbPlayDecisionSE
          hit = Prismfall::PCSearch.open(@storage)
          if hit
            target_box, target_slot = hit
            if target_box != @storage.currentBox
              pbJumpToBox(target_box)
              @storage.currentBox = target_box
            end
            selection = target_slot
            @selection = selection
            pbSetArrow(@sprites["arrow"], selection)
            pbUpdateOverlay(selection)
            pbSetMosaic(selection)
          end
        elsif Input.trigger?(Input::JUMPUP)
          pbPlayCursorSE
          nextbox = (@storage.currentBox + @storage.maxBoxes - 1) % @storage.maxBoxes
          pbSwitchBoxToLeft(nextbox)
          @storage.currentBox = nextbox
          pbUpdateOverlay(selection)
          pbSetMosaic(selection)
        elsif Input.trigger?(Input::JUMPDOWN)
          pbPlayCursorSE
          nextbox = (@storage.currentBox + 1) % @storage.maxBoxes
          pbSwitchBoxToRight(nextbox)
          @storage.currentBox = nextbox
          pbUpdateOverlay(selection)
          pbSetMosaic(selection)
        elsif Input.trigger?(Input::SPECIAL)
          if selection != -1
            pbPlayCursorSE
            selection = -1
            pbSetArrow(@sprites["arrow"], selection)
            pbUpdateOverlay(selection)
            pbSetMosaic(selection)
          end
        elsif Input.trigger?(Input::ACTION) && @command == 0
          pbPlayDecisionSE
          pbSetQuickSwap(!@quickswap)
        elsif Input.trigger?(Input::BACK)
          @selection = selection
          return nil
        elsif Input.trigger?(Input::USE)
          @selection = selection
          if selection >= 0
            return [@storage.currentBox, selection]
          elsif selection == -1
            return [-4, -1]
          elsif selection == -2
            return [-2, -1]
          elsif selection == -3
            return [-3, -1]
          end
        end
      end
    end
  end
end
