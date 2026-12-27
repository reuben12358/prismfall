#===============================================================================
# Prismfall Core - 101 Velmora Trainer Card Dossier (18 Seals) & Poké Mart QoL
#-------------------------------------------------------------------------------
# Extends the Trainer Card (cooperating cleanly with 007_TrainerCard.rb) and
# Poké Mart shopping screens using Prismfall's Midnight-Slate & Warm Gold UI:
#   1. Trainer Card Back Page — Velmora Accord Dossier (PokemonTrainerCard_Scene):
#        * Front page preserves 100% of 007_TrainerCard.rb's 18-badge layout
#          and EBDX front-sprite crop, adding a crisp "[C / Q] Velmora Dossier"
#          prompt pill at top-right.
#        * Pressing [C], [Q], [Left], or [Right] flips to the Midnight-Glass
#          Velmora Accord Dossier:
#            - Full 3x6 grid of all 18 Wardens, Cities, Type Medallions & status
#              (highlighting earned seals & the next unchallenged Warden)
#            - Live Velmora Telemetry bar: Fernveil Rank & Vault Savings,
#              Guild Licences (N/9), Field Notes cataloged, Mode & Level Cap.
#   2. Poké Mart Shopper Telemetry & Bulk Shortcuts (PokemonMart_Scene):
#        * Live Midnight-Glass Shopper Card in the left sidebar (x=4, y=100,
#          176x114 — zero overlap with money/qty/list windows):
#            - TMs/HMs: Move Type, PHY/SPC/STA, Power/Acc/PP & live party
#              "X Able / Y Known" count (via 095_BagQoL.rb).
#            - Evolution Stones: live "X/6 Party Ready!" + ready Pokémon names.
#            - Mints/Vitamins/Bottle Caps/Field Seeds: tactical effect preview.
#            - Balls & General Stock: Max Affordable count, Sell Value, and
#              Premier Ball bonus threshold reminder.
#        * Quantity Picker Shortcuts (pbChooseNumber):
#            - [Q / AUX1] toggles 1 <-> Max affordable/sellable instantly.
#            - [D / SPECIAL] jumps straight to 10 (Premier Ball threshold).
#===============================================================================
module Prismfall
  module TrainerDossier
    module_function

    def badge_entries(player = nil)
      p = player || $player
      gyms = defined?(Prismfall::GYMS) ? Prismfall::GYMS : []
      badges_arr = (p && p.respond_to?(:badges) && p.badges) ? p.badges : []
      earned_n = (p && p.respond_to?(:badge_count)) ? p.badge_count.to_i : badges_arr.count(true)
      gyms.each_with_index.map do |g, i|
        owned = (badges_arr[i] == true)
        {
          :index  => g[:index] || (i + 1),
          :name   => g[:trainer_name] || g[:warden].to_s.split.first,
          :city   => g[:city].to_s,
          :type   => g[:type],
          :cap    => g[:cap],
          :owned  => owned,
          :is_next => (!owned && i == earned_n)
        }
      end
    end

    def telemetry(player = nil)
      p = player || $player
      badges  = (p && p.respond_to?(:badge_count)) ? p.badge_count.to_i : 0
      owned_d = (p && p.respond_to?(:pokedex) && p.pokedex) ? p.pokedex.owned_count.to_i : 0
      seen_d  = (p && p.respond_to?(:pokedex) && p.pokedex) ? p.pokedex.seen_count.to_i : 0
      guilds  = defined?(Prismfall::FieldHelp) ?
                Prismfall::FieldHelp::PARTNERS.keys.count { |m| Prismfall::FieldHelp.can_call?(m) } : 0
      fields  = defined?(FieldEffects::FieldNotes) ? FieldEffects::FieldNotes.seen_count.to_i : 0
      cap_str = (defined?(Prismfall::LevelCap) && Prismfall::LevelCap.enabled?) ?
                "Lv.#{Prismfall::LevelCap.current}" : "Off"
      mode    = defined?(Prismfall::Difficulty) ? Prismfall::Difficulty.label.to_s : "Standard"
      hub_rk  = (defined?(Prismfall::Hub) && $PokemonGlobal) ? Prismfall::Hub.rank_name.to_s : "Normal"
      vault   = (defined?(Prismfall::Hub) && $PokemonGlobal) ? Prismfall::Hub.store[:bank].to_i : 0
      return {
        :badges => badges, :dex_owned => owned_d, :dex_seen => seen_d,
        :guilds => guilds, :fields => fields, :cap => cap_str,
        :mode => mode, :hub_rank => hub_rk, :vault => vault
      }
    rescue StandardError
      return { :badges => 0, :dex_owned => 0, :dex_seen => 0, :guilds => 0, :fields => 0,
               :cap => "Lv.25", :mode => "Standard", :hub_rank => "Normal", :vault => 0 }
    end
  end

  module MartQoL
    module_function

    def max_affordable(money, price, cap = nil)
      lim = cap || (defined?(Settings::BAG_MAX_PER_SLOT) ? Settings::BAG_MAX_PER_SLOT : 999)
      return lim if price.to_i <= 0
      return [money.to_i / price.to_i, lim].min.clamp(0, lim)
    end

    # Summarize an item for the left-sidebar Mart Shopper Card (headless-testable)
    def item_card_info(item_id, money = 0, price = 0, sell_price = 0, party = nil)
      return nil if !item_id
      itm = GameData::Item.try_get(item_id)
      return nil if !itm
      max_buy = max_affordable(money, price)
      compat  = defined?(Prismfall::BagQoL) ? Prismfall::BagQoL.party_compatibility(item_id, party) : nil
      if compat && compat[:kind] == :machine
        mv = GameData::Move.try_get(compat[:move])
        able_n  = compat[:slots].count { |s| s[:status] == :able }
        known_n = compat[:slots].count { |s| s[:status] == :known }
        return {
          :kind => :machine, :move => mv, :able => able_n, :known => known_n,
          :party_n => compat[:slots].length, :max_buy => max_buy
        }
      elsif compat && compat[:kind] == :evo
        ready = compat[:slots].select { |s| s[:status] == :evo }.map { |s| s[:pkmn].name.to_s }
        return {
          :kind => :evo, :ready_names => ready, :party_n => compat[:slots].length, :max_buy => max_buy
        }
      end
      hint = defined?(Prismfall::BagQoL) ? Prismfall::BagQoL.item_hint_line(item_id) : nil
      if hint
        return { :kind => :hint, :hint => hint, :max_buy => max_buy, :sell_price => sell_price.to_i }
      end
      is_ball = itm.respond_to?(:is_poke_ball?) && itm.is_poke_ball?
      return {
        :kind => :general, :is_ball => is_ball, :max_buy => max_buy,
        :price => price.to_i, :sell_price => sell_price.to_i
      }
    rescue StandardError
      return nil
    end

    # Pure next-quantity helper for pbChooseNumber shortcuts
    def shortcut_quantity(current, maximum, action)
      max_q = [maximum.to_i, 1].max
      case action
      when :toggle_max
        return (current.to_i >= max_q) ? 1 : max_q
      when :ten
        return [10, max_q].min
      else
        return current.to_i.clamp(1, max_q)
      end
    end
  end
end

#===============================================================================
# 1. Hook PokemonTrainerCard_Scene: Front Prompt + Full 18-Seal Back Dossier
#===============================================================================
if defined?(PokemonTrainerCard_Scene)
  class PokemonTrainerCard_Scene
    alias __pf_card101_pbStartScene pbStartScene unless method_defined?(:__pf_card101_pbStartScene)
    def pbStartScene
      @pf_card_page = 0
      __pf_card101_pbStartScene
      @sprites["pf_dossier"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
      @sprites["pf_dossier"].z = 20
      @sprites["pf_dossier"].visible = false
      pf_draw_front_hint
    end

    alias __pf_card101_pbDrawTrainerCardFront pbDrawTrainerCardFront unless method_defined?(:__pf_card101_pbDrawTrainerCardFront)
    def pbDrawTrainerCardFront
      __pf_card101_pbDrawTrainerCardFront
      pf_draw_front_hint
    end

    def pf_draw_front_hint
      return if !@sprites || !@sprites["overlay"] || @sprites["overlay"].disposed?
      return if !defined?(Prismfall::InternalUI)
      ui = Prismfall::InternalUI
      ui.draw_pill(@sprites["overlay"].bitmap, 318, 6, 186, 22, _INTL("[C / Q] Velmora Dossier ▶"),
                   ui::HEADER_BG, ui::GOLD_DIM, ui::GOLD, 13)
      pbSetSystemFont(@sprites["overlay"].bitmap)        # the card draws on this too, and sets its font only once
    end

    def pf_draw_dossier
      return if !@sprites || !@sprites["pf_dossier"] || @sprites["pf_dossier"].disposed?
      ui  = Prismfall::InternalUI
      bmp = @sprites["pf_dossier"].bitmap
      bmp.clear
      ui.draw_backdrop(bmp)

      tel = Prismfall::TrainerDossier.telemetry
      pname = ($player && $player.name) ? $player.name.to_s : "Trainer"
      ui.draw_header(bmp, _INTL("VELMORA ACCORD DOSSIER"), _INTL("{1} · {2}/18 SEALS", pname, tel[:badges]))
      ui.draw_footer(bmp, _INTL("[C / Q / Arrows] Front Card   [X] Close"))

      # 3x6 Grid of all 18 Warden Seals (y = 40..292)
      entries = Prismfall::TrainerDossier.badge_entries
      cols = 3
      cw = 160; ch = 37; gx = 6; gy = 5; sx = 10; sy = 40
      pbSetSmallFont(bmp)
      entries.each_with_index do |g, i|
        col = i % cols; row = i / cols
        cx = sx + (col * (cw + gx))
        cy = sy + (row * (ch + gy))
        tcol = ui.type_color(g[:type])
        bg_c = g[:owned] ? Color.new(20, 36, 48, 242) : (g[:is_next] ? Color.new(44, 38, 24, 240) : ui::CARD_DIM)
        br_c = g[:owned] ? ui::GOLD : (g[:is_next] ? ui::AMBER : ui::BORDER_SUB)
        ui.draw_box(bmp, cx, cy, cw, ch, bg_c, br_c)

        # Medallion swatch
        med_bg = g[:owned] ? tcol : Color.new(34, 42, 56, 230)
        med_fg = g[:owned] ? ui::TEXT_WHITE : ui::TEXT_DIM
        ui.draw_pill(bmp, cx + 5, cy + 7, 26, 23, g[:index].to_s, med_bg, ui::OUTER_FRAME, med_fg, 13)

        # Warden + City + Type
        Prismfall::InternalUI.font(bmp, 15)
        name_col = g[:owned] ? ui::GOLD : (g[:is_next] ? ui::TEXT_WHITE : ui::TEXT_MUTED)
        pbDrawTextPositions(bmp, [[g[:name], cx + 36, cy + 3, :left, name_col, ui::SHADOW]])
        Prismfall::InternalUI.font(bmp, 12)
        sub_txt = g[:owned] ? "#{g[:city]} · #{g[:type].to_s.capitalize}" : (g[:is_next] ? "NEXT · #{g[:city]}" : g[:city])
        sub_col = g[:owned] ? ui::CYAN : (g[:is_next] ? ui::AMBER : ui::TEXT_DIM)
        pbDrawTextPositions(bmp, [[sub_txt[0, 19], cx + 36, cy + 20, :left, sub_col, ui::SHADOW]])
      end

      # Bottom Velmora Telemetry Strip (y = 296..352)
      ui.draw_box(bmp, 10, 296, Graphics.width - 20, 56, ui::PANEL_BG, ui::GOLD_DIM)
      Prismfall::InternalUI.font(bmp, 15)
      pbDrawTextPositions(bmp, [
        [_INTL("Mode: {1} ({2})", tel[:mode], tel[:cap]),                 22, 303, :left,  ui::GOLD,       ui::SHADOW],
        [_INTL("Guild Licences: {1}/9", tel[:guilds]),                   268, 303, :center, ui::GREEN,      ui::SHADOW],
        [_INTL("Field Notes: {1}", tel[:fields]),        Graphics.width - 22, 303, :right, ui::CYAN,       ui::SHADOW],
        [_INTL("Fernveil: {1} Rank", tel[:hub_rank]),                     22, 326, :left,  ui::TEXT_WHITE, ui::SHADOW],
        [_INTL("Vault: ${1}", tel[:vault].to_s_formatted),               268, 326, :center, ui::GOLD,       ui::SHADOW],
        [_INTL("Dex: {1}/{2}", tel[:dex_owned], tel[:dex_seen]), Graphics.width - 22, 326, :right, ui::TEXT_MUTED, ui::SHADOW]
      ])
    end

    def pf_set_card_page(page)
      @pf_card_page = page % 2
      on_back = (@pf_card_page == 1)
      pf_draw_dossier if on_back
      @sprites["pf_dossier"].visible = on_back if @sprites["pf_dossier"]
      @sprites["card"].visible       = !on_back if @sprites["card"]
      @sprites["overlay"].visible    = !on_back if @sprites["overlay"]
      @sprites["trainer"].visible    = !on_back if @sprites["trainer"]
    end

    alias __pf_card101_pbTrainerCard pbTrainerCard unless method_defined?(:__pf_card101_pbTrainerCard)
    def pbTrainerCard
      pbSEPlay("GUI trainer card open")
      loop do
        Graphics.update
        Input.update
        pbUpdate
        if Input.trigger?(Input::BACK)
          pbPlayCloseMenuSE
          break
        elsif Input.trigger?(Input::USE) || Input.trigger?(Input::AUX1) ||
              Input.trigger?(Input::LEFT) || Input.trigger?(Input::RIGHT)
          pbSEPlay("GUI summary change page")
          pf_set_card_page(@pf_card_page + 1)
        end
      end
    end
  end
end

#===============================================================================
# 2. Hook PokemonMart_Scene: Midnight-Glass Shopper Card + [Q] Max / [D] 10 Keys
#===============================================================================
if defined?(PokemonMart_Scene)
  class PokemonMart_Scene
    alias __pf_mart101_pbStartBuyOrSellScene pbStartBuyOrSellScene unless method_defined?(:__pf_mart101_pbStartBuyOrSellScene)
    def pbStartBuyOrSellScene(buying, stock, adapter)
      __pf_mart101_pbStartBuyOrSellScene(buying, stock, adapter)
      if buying && defined?(Prismfall::InternalUI)
        @sprites["pf_mart_card"] = BitmapSprite.new(176, 114, @viewport)
        @sprites["pf_mart_card"].x = 4
        @sprites["pf_mart_card"].y = 100
        @sprites["pf_mart_card"].z = 12
        pf_refresh_mart_card
      end
    end

    alias __pf_mart101_pbRefresh pbRefresh unless method_defined?(:__pf_mart101_pbRefresh)
    def pbRefresh
      __pf_mart101_pbRefresh
      pf_refresh_mart_card if @buying && !@subscene
    end

    def pf_refresh_mart_card
      return if !@sprites || !@sprites["pf_mart_card"] || @sprites["pf_mart_card"].disposed?
      return if !defined?(Prismfall::InternalUI)
      sp = @sprites["pf_mart_card"]
      item_id = @sprites["itemwindow"]&.item
      if !item_id
        sp.visible = false
        return
      end
      price      = (@adapter.getPrice(item_id, false) rescue 0)
      sell_price = (@adapter.getPrice(item_id, true) rescue 0)
      money      = (@adapter.getMoney rescue 0)
      info = Prismfall::MartQoL.item_card_info(item_id, money, price, sell_price)
      if !info
        sp.visible = false
        return
      end

      sp.visible = true
      ui  = Prismfall::InternalUI
      bmp = sp.bitmap
      bmp.clear
      w = bmp.width; h = bmp.height
      ui.draw_box(bmp, 0, 0, w, h, ui::HEADER_BG, ui::GOLD_DIM)
      bmp.fill_rect(2, 2, w - 4, 3, ui::GOLD)
      pbSetSmallFont(bmp)

      case info[:kind]
      when :machine
        mv = info[:move]
        if mv
          ui.draw_pill(bmp, 8, 10, 82, 20, mv.type.to_s, ui.type_color(mv.type), ui::OUTER_FRAME, ui::TEXT_WHITE, 13)
          cat_str, cat_bg = case mv.category
          when 0 then ["PHY", Color.new(178, 62, 48, 240)]
          when 1 then ["SPC", Color.new(58, 108, 184, 240)]
          else        ["STA", Color.new(104, 114, 132, 240)]
          end
          ui.draw_pill(bmp, 96, 10, 72, 20, cat_str, cat_bg, ui::BORDER_SUB, ui::TEXT_WHITE, 13)
          pwr = (mv.power > 0) ? mv.power.to_s : "—"
          acc = (mv.accuracy > 0) ? "#{mv.accuracy}%" : "—"
          Prismfall::InternalUI.font(bmp, 14)
          pbDrawTextPositions(bmp, [
            [_INTL("Pwr {1}  Acc {2}", pwr, acc), 10, 38, :left, ui::TEXT_WHITE, ui::SHADOW],
            [_INTL("PP: {1}", mv.total_pp),       10, 56, :left, ui::TEXT_MUTED, ui::SHADOW]
          ])
        end
        bmp.fill_rect(8, 78, w - 16, 1, ui::BORDER_SUB)
        pcol = (info[:able] > 0) ? ui::GREEN : ((info[:known] > 0) ? ui::CYAN : ui::TEXT_MUTED)
        pbDrawTextPositions(bmp, [
          [_INTL("Party: {1} Able · {2} Know", info[:able], info[:known]), 10, 86, :left, pcol, ui::SHADOW]
        ])

      when :evo
        Prismfall::InternalUI.font(bmp, 15)
        pbDrawTextPositions(bmp, [[_INTL("EVOLUTION ITEM"), 10, 10, :left, ui::GOLD, ui::SHADOW]])
        if !info[:ready_names].empty?
          pbDrawTextPositions(bmp, [
            [_INTL("{1}/{2} Party Ready!", info[:ready_names].length, info[:party_n]), 10, 34, :left, ui::GREEN, ui::SHADOW]
          ])
          Prismfall::InternalUI.font(bmp, 13)
          ui.wrap_lines(bmp, info[:ready_names].join(", "), w - 20, 2).each_with_index do |ln, k|
            pbDrawTextPositions(bmp, [[ln, 10, 56 + (k * 16), :left, ui::TEXT_WHITE, ui::SHADOW]])
          end
        else
          Prismfall::InternalUI.font(bmp, 14)
          pbDrawTextPositions(bmp, [[_INTL("No current party match."), 10, 38, :left, ui::TEXT_MUTED, ui::SHADOW]])
        end
        pbDrawTextPositions(bmp, [[_INTL("Can buy: x{1}", info[:max_buy]), 10, 90, :left, ui::CYAN, ui::SHADOW]])

      when :hint
        Prismfall::InternalUI.font(bmp, 15)
        pbDrawTextPositions(bmp, [[_INTL("ITEM EFFECT"), 10, 10, :left, ui::GOLD, ui::SHADOW]])
        Prismfall::InternalUI.font(bmp, 13)
        ui.wrap_lines(bmp, info[:hint], w - 20, 3).each_with_index do |ln, k|
          pbDrawTextPositions(bmp, [[ln, 10, 32 + (k * 16), :left, ui::TEXT_WHITE, ui::SHADOW]])
        end
        pbDrawTextPositions(bmp, [[_INTL("Can buy: x{1}", info[:max_buy]), 10, 90, :left, ui::CYAN, ui::SHADOW]])

      else # :general
        Prismfall::InternalUI.font(bmp, 15)
        pbDrawTextPositions(bmp, [[_INTL("SHOPPER INFO"), 10, 10, :left, ui::GOLD, ui::SHADOW]])
        Prismfall::InternalUI.font(bmp, 14)
        pbDrawTextPositions(bmp, [
          [_INTL("Can afford: x{1}", info[:max_buy]),                     10, 34, :left, info[:max_buy] > 0 ? ui::GREEN : ui::RED, ui::SHADOW],
          [_INTL("Resale: ${1}", info[:sell_price].to_s_formatted),       10, 56, :left, ui::TEXT_MUTED, ui::SHADOW]
        ])
        if info[:is_ball]
          ui.draw_pill(bmp, 8, 82, w - 16, 22, _INTL("Buy 10 -> +1 Premier!"), ui::GOLD_PILL_BG, ui::GOLD_DIM, ui::GOLD, 12)
        else
          pbDrawTextPositions(bmp, [[_INTL("[Q] Max · [D] x10"), 10, 88, :left, ui::CYAN, ui::SHADOW]])
        end
      end
    end

    # Enhance pbChooseNumber with [Q] Toggle 1<->Max and [D] Jump to 10!
    alias __pf_mart101_pbChooseNumber pbChooseNumber unless method_defined?(:__pf_mart101_pbChooseNumber)
    def pbChooseNumber(helptext, item, maximum)
      curnumber = 1
      ret = 0
      helpwindow = @sprites["helpwindow"]
      itemprice = @adapter.getPrice(item, !@buying)
      pbDisplay(helptext, true)
      using(numwindow = Window_AdvancedTextPokemon.new("")) do
        pbPrepareWindow(numwindow)
        numwindow.viewport = @viewport
        numwindow.width = 248
        numwindow.height = 96                              # two lines
        numwindow.baseColor = Color.new(88, 88, 80)
        numwindow.shadowColor = Color.new(168, 184, 184)
        fmt = proc { |n| _INTL("x{1}<r>$ {2}\n[Q] Max ({3})  [D] x10", n, (n * itemprice).to_s_formatted, maximum) }
        numwindow.text = fmt.call(curnumber)
        pbBottomRight(numwindow)
        numwindow.y -= helpwindow.height
        loop do
          Graphics.update
          Input.update
          numwindow.update
          update
          oldnumber = curnumber
          if Input.trigger?(Input::AUX1) # [Q] Toggle 1 <-> Max!
            curnumber = Prismfall::MartQoL.shortcut_quantity(curnumber, maximum, :toggle_max)
          elsif Input.trigger?(Input::SPECIAL) # [D] Jump to 10!
            curnumber = Prismfall::MartQoL.shortcut_quantity(curnumber, maximum, :ten)
          elsif Input.repeat?(Input::LEFT)
            curnumber = [curnumber - 10, 1].max
          elsif Input.repeat?(Input::RIGHT)
            curnumber = [curnumber + 10, maximum].min
          elsif Input.repeat?(Input::UP)
            curnumber += 1
            curnumber = 1 if curnumber > maximum
          elsif Input.repeat?(Input::DOWN)
            curnumber -= 1
            curnumber = maximum if curnumber < 1
          elsif Input.trigger?(Input::USE)
            ret = curnumber
            break
          elsif Input.trigger?(Input::BACK)
            pbPlayCancelSE
            ret = 0
            break
          end
          if curnumber != oldnumber
            numwindow.text = fmt.call(curnumber)
            pbPlayCursorSE
          end
        end
      end
      helpwindow.visible = false
      return ret
    end
  end
end
