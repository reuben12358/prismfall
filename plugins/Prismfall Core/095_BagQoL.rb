#===============================================================================
# Prismfall Core - 095 Bag QoL Overhaul (Sort, Favorites, TM/Stone Strip & Repel)
#-------------------------------------------------------------------------------
# Upgrades stock Essentials v21.1's Bag & Item UX with zero balance shortcuts:
#   1. Pocket Sorting [AUX1 / Q]:
#        Cycles & saves per-pocket sort mode:
#          A-Z  |  Qty (High->Low)  |  Type / Category  |  Value (High->Low)
#        Favorited items ALWAYS float cleanly to the top of their pocket.
#   2. Favorite / Starred Items [SPECIAL / D]:
#        Stars/unstars any item with a crisp gold ★ badge, floats it to the top,
#        keeps the cursor locked on the item, and persists in $PokemonGlobal.
#   3. Live Midnight-Glass Compatibility & Move Strip:
#        - Scrolling a TM/HM shows Move Type badge, PHY/SPC/STA, Power/Acc/PP,
#          and all 6 party mini-icons with live ABLE / KNOWN / — status!
#        - Scrolling an Evolution Stone shows all 6 party mini-icons with live
#          EVO! highlight via Pokemon#check_evolution_on_use_item!
#        - Scrolling a Mint, Bottle Cap, Vitamin, or Field Seed shows a clean
#          tactical stat/effect preview bar.
#   4. Instant Multi-Tier Repel Re-Use Prompt:
#        Replaces the slow fade-to-Bag prompt with an instant overworld picker
#        prioritizing the last-used Repel tier (Max / Super / Repel).
#   5. Streamlined 1-Step Held-Item Swap:
#        Fixes stock Essentials' vowel bug and combines the double prompt into
#        one crisp swap confirmation (preserving full Mail & Bag-full safety).
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_bag_favorites
  attr_accessor :pf_bag_sort
  attr_accessor :pf_last_repel
end

module Prismfall
  module BagQoL
    SORT_MODES = [:alpha, :qty_desc, :category, :price_desc].freeze
    SORT_LABELS = {
      :alpha      => "A-Z",
      :qty_desc   => "QTY",
      :category   => "TYPE",
      :price_desc => "VALUE"
    }.freeze

    MINT_HINTS = {
      :LONELYMINT  => "+Atk / -Def",  :ADAMANTMINT => "+Atk / -SpA",
      :NAUGHTYMINT => "+Atk / -SpD",  :BRAVEMINT   => "+Atk / -Spe",
      :BOLDMINT    => "+Def / -Atk",  :IMPISHMINT  => "+Def / -SpA",
      :LAXMINT     => "+Def / -SpD",  :RELAXEDMINT => "+Def / -Spe",
      :MODESTMINT  => "+SpA / -Atk",  :MILDMINT    => "+SpA / -Def",
      :RASHMINT    => "+SpA / -SpD",  :QUIETMINT   => "+SpA / -Spe",
      :CALMMINT    => "+SpD / -Atk",  :GENTLEMINT  => "+SpD / -Def",
      :CAREFULMINT => "+SpD / -SpA",  :SASSYMINT   => "+SpD / -Spe",
      :TIMIDMINT   => "+Spe / -Atk",  :HASTYMINT   => "+Spe / -Def",
      :JOLLYMINT   => "+Spe / -SpA",  :NAIVEMINT   => "+Spe / -SpD",
      :SERIOUSMINT => "Neutral Nature"
    }.freeze

    VITAMIN_HINTS = {
      :HPUP      => "+10 HP EV",      :PROTEIN   => "+10 Attack EV",
      :IRON      => "+10 Defense EV", :CALCIUM   => "+10 Sp. Atk EV",
      :ZINC      => "+10 Sp. Def EV", :CARBOS    => "+10 Speed EV",
      :POMEGBERRY => "-10 HP EV / +Friend",   :KELPSYBERRY => "-10 Atk EV / +Friend",
      :QUALOTBERRY => "-10 Def EV / +Friend", :HONDEWBERRY => "-10 SpA EV / +Friend",
      :GREPABERRY => "-10 SpD EV / +Friend",  :TAMATOBERRY => "-10 Spe EV / +Friend"
    }.freeze

    SEED_HINTS = {
      :ELEMENTALSEED => "Field Seed: Fire / Water / Electric fields",
      :MAGICALSEED   => "Field Seed: Warped / Wondrous / Stage fields",
      :TELLURICSEED  => "Field Seed: Earth / Natural / Decaying fields",
      :SYNTHETICSEED => "Field Seed: Artificial / Corrupted fields"
    }.freeze

    module_function

    def favorites
      return [] if !$PokemonGlobal
      $PokemonGlobal.pf_bag_favorites ||= []
      return $PokemonGlobal.pf_bag_favorites
    end

    def sort_prefs
      return {} if !$PokemonGlobal
      $PokemonGlobal.pf_bag_sort ||= {}
      return $PokemonGlobal.pf_bag_sort
    end

    def favorite?(item_id)
      return false if !item_id
      sym = item_id.is_a?(Symbol) ? item_id : (GameData::Item.try_get(item_id)&.id || item_id)
      return favorites.include?(sym)
    end

    def mode_for(pocket)
      return sort_prefs[pocket]
    end

    def mode_label(pocket)
      m = mode_for(pocket)
      return m ? (SORT_LABELS[m] || "SORT") : "CUSTOM"
    end

    def next_mode(pocket)
      cur = mode_for(pocket)
      idx = cur ? ((SORT_MODES.index(cur) || -1) + 1) % SORT_MODES.length : 0
      return SORT_MODES[idx]
    end

    # Compute deterministic sort key for an item slot [item_id, qty].
    def sort_key(slot, mode)
      id  = slot[0]
      qty = slot[1].to_i
      fav = favorite?(id) ? 0 : 1
      data = GameData::Item.try_get(id)
      name = data ? data.name.to_s.downcase : id.to_s.downcase
      case mode
      when :qty_desc
        return [fav, -qty, name, id.to_s]
      when :price_desc
        price = data ? data.price.to_i : 0
        return [fav, -price, name, id.to_s]
      when :category
        bucket = category_bucket(data, id)
        return [fav, bucket, name, id.to_s]
      else # :alpha or default
        return [fav, name, id.to_s]
      end
    end

    def category_bucket(data, id)
      return "99_other" if !data
      if data.respond_to?(:is_machine?) && data.is_machine? && data.respond_to?(:move) && data.move
        mv = GameData::Move.try_get(data.move)
        return "01_tm_#{mv ? mv.type.to_s : 'ZZZ'}"
      end
      return "02_evo"      if data.respond_to?(:is_evolution_stone?) && data.is_evolution_stone?
      return "03_mint"     if MINT_HINTS.key?(id)
      return "04_vitamin"  if VITAMIN_HINTS.key?(id) || id == :BOTTLECAP || id == :GOLDBOTTLECAP
      return "05_seed"     if SEED_HINTS.key?(id)
      return "06_ball"     if data.respond_to?(:is_poke_ball?) && data.is_poke_ball?
      return "07_berry"    if data.respond_to?(:is_berry?) && data.is_berry?
      return "08_mega"     if data.respond_to?(:is_mega_stone?) && data.is_mega_stone?
      return "09_zcrystal" if data.respond_to?(:is_z_crystal?) && data.is_z_crystal?
      return "10_key"      if data.respond_to?(:is_key_item?) && data.is_key_item?
      return "11_valuable" if data.respond_to?(:has_flag?) && data.has_flag?("Valuable")
      return "12_field_#{data.field_use.to_i}"
    rescue StandardError
      return "99_other"
    end

    # Sort a pocket array in place. If mode is nil, only floats favorites to the
    # top while preserving relative order inside favorites and non-favorites.
    def sort_pocket!(pocket_arr, mode = nil)
      return pocket_arr if !pocket_arr || pocket_arr.length <= 1
      if mode.nil?
        favs = pocket_arr.select { |s| favorite?(s[0]) }
        rest = pocket_arr.reject { |s| favorite?(s[0]) }
        pocket_arr.replace(favs + rest)
      else
        pocket_arr.sort_by! { |slot| sort_key(slot, mode) }
      end
      return pocket_arr
    end

    def cycle_sort!(bag, pocket, current_item = nil)
      return nil if !bag || !bag.pockets[pocket]
      mode = next_mode(pocket)
      sort_prefs[pocket] = mode if $PokemonGlobal
      sort_pocket!(bag.pockets[pocket], mode)
      return find_item_index(bag.pockets[pocket], current_item)
    end

    def toggle_favorite!(bag, pocket, item_id)
      return [false, nil] if !item_id || !$PokemonGlobal
      sym = item_id.is_a?(Symbol) ? item_id : (GameData::Item.try_get(item_id)&.id || item_id)
      favs = favorites
      now_fav = false
      if favs.include?(sym)
        favs.delete(sym)
      else
        favs.push(sym)
        now_fav = true
      end
      if bag && bag.pockets[pocket]
        sort_pocket!(bag.pockets[pocket], mode_for(pocket))
        new_idx = find_item_index(bag.pockets[pocket], sym)
        return [now_fav, new_idx]
      end
      return [now_fav, nil]
    end

    def find_item_index(pocket_arr, item_id)
      return nil if !pocket_arr || !item_id
      pocket_arr.each_with_index { |slot, i| return i if slot && slot[0] == item_id }
      return nil
    end

    # Party compatibility check for TM/HM or Evolution Stone (pure logic, unit-testable)
    # Returns array of { :pkmn => pkmn, :status => :known/:able/:evo/:no/:egg }
    def party_compatibility(item_id, party = nil)
      p_list = party || ($player ? $player.party : [])
      return nil if !item_id || !p_list || p_list.empty?
      itm = GameData::Item.try_get(item_id)
      return nil if !itm
      if itm.respond_to?(:is_machine?) && itm.is_machine? && itm.respond_to?(:move) && itm.move
        mv_id = itm.move
        slots = p_list.first(6).map do |pkmn|
          st = if pkmn.egg?
            :egg
          elsif pkmn.hasMove?(mv_id)
            :known
          elsif pkmn.compatible_with_move?(mv_id)
            :able
          else
            :no
          end
          { :pkmn => pkmn, :status => st }
        end
        return { :kind => :machine, :move => mv_id, :slots => slots }
      elsif (itm.respond_to?(:is_evolution_stone?) && itm.is_evolution_stone?) ||
            item_id == :LINKINGCORD
        slots = p_list.first(6).map do |pkmn|
          st = if pkmn.egg?
            :egg
          elsif pkmn.respond_to?(:check_evolution_on_use_item) && !pkmn.check_evolution_on_use_item(item_id).nil?
            :evo
          else
            :no
          end
          { :pkmn => pkmn, :status => st }
        end
        return { :kind => :evo, :slots => slots }
      end
      return nil
    rescue StandardError
      return nil
    end

    def item_hint_line(item_id)
      return nil if !item_id
      return "Nature Mint: #{MINT_HINTS[item_id]}" if MINT_HINTS[item_id]
      return "Training Item: #{VITAMIN_HINTS[item_id]}" if VITAMIN_HINTS[item_id]
      return SEED_HINTS[item_id] if SEED_HINTS[item_id]
      return "Hyper Training: Max 1 IV to 31 (Lv.50+)" if item_id == :BOTTLECAP
      return "Hyper Training: Max ALL 6 IVs to 31 (Lv.50+)" if item_id == :GOLDBOTTLECAP
      return nil
    end

    # Ordered list of Repel item IDs currently held in bag, last-used first
    def available_repels(bag = nil)
      b = bag || $bag
      return [] if !b
      preferred = [:MAXREPEL, :SUPERREPEL, :REPEL]
      found = []
      if defined?(GameData::Item)
        GameData::Item.each { |itm| found.push(itm.id) if itm.has_flag?("Repel") && b.has?(itm.id) }
      else
        preferred.each { |id| found.push(id) if b.has?(id) }
      end
      found.sort_by! { |id| preferred.index(id) || 99 }
      last = ($PokemonGlobal && $PokemonGlobal.pf_last_repel) ? $PokemonGlobal.pf_last_repel : nil
      if last && found.include?(last)
        found.delete(last)
        found.unshift(last)
      end
      return found
    end
  end
end

#===============================================================================
# Keep Favorites & User Sort Order Respected When Items Are Added to Bag
#===============================================================================
if defined?(PokemonBag)
  class PokemonBag
    alias __pf_bagqol_add add unless method_defined?(:__pf_bagqol_add)
    def add(item, qty = 1)
      ret = __pf_bagqol_add(item, qty)
      if ret
        item_data = GameData::Item.try_get(item)
        if item_data
          pocket = item_data.pocket
          mode = Prismfall::BagQoL.mode_for(pocket)
          if mode || !Prismfall::BagQoL.favorites.empty?
            Prismfall::BagQoL.sort_pocket!(@pockets[pocket], mode)
          end
        end
      end
      return ret
    end
  end
end

#===============================================================================
# Gold ★ Badge on Favorited Items in Window_PokemonBag
#===============================================================================
if defined?(Window_PokemonBag)
  class Window_PokemonBag
    alias __pf_bagqol_drawItem drawItem unless method_defined?(:__pf_bagqol_drawItem)
    def drawItem(index, _count, rect)
      if index < self.itemCount - 1
        thispocket = @bag.pockets[@pocket]
        slot_idx = (@filterlist) ? @filterlist[@pocket][index] : index
        item = (slot_idx && thispocket[slot_idx]) ? thispocket[slot_idx][0] : nil
        if item && Prismfall::BagQoL.favorite?(item)
          textpos = []
          r = Rect.new(rect.x + 16, rect.y + 16, rect.width - 16, rect.height)
          baseColor   = self.baseColor
          shadowColor = self.shadowColor
          if @sorting && index == self.index
            baseColor   = Color.new(224, 0, 0)
            shadowColor = Color.new(248, 144, 144)
          end
          star_col    = Color.new(196, 128, 0)
          star_shadow = Color.new(248, 224, 140)
          textpos.push(["★", r.x, r.y + 2, :left, star_col, star_shadow])
          textpos.push([@adapter.getDisplayName(item), r.x + 18, r.y + 2, :left, baseColor, shadowColor])
          item_data = GameData::Item.get(item)
          showing_register_icon = false
          if item_data.is_important?
            if @bag.registered?(item)
              pbDrawImagePositions(self.contents, [[_INTL("Graphics/UI/Bag/icon_register"), r.x + r.width - 72, r.y + 8, 0, 0, -1, 24]])
              showing_register_icon = true
            elsif pbCanRegisterItem?(item)
              pbDrawImagePositions(self.contents, [[_INTL("Graphics/UI/Bag/icon_register"), r.x + r.width - 72, r.y + 8, 0, 24, -1, 24]])
              showing_register_icon = true
            end
          end
          if item_data.show_quantity? && !showing_register_icon
            qty = thispocket[slot_idx][1]
            qtytext = _ISPRINTF("x{1: 3d}", qty)
            xQty    = r.x + r.width - self.contents.text_size(qtytext).width - 16
            textpos.push([qtytext, xQty, r.y + 2, :left, baseColor, shadowColor])
          end
          pbDrawTextPositions(self.contents, textpos)
          return
        end
      end
      __pf_bagqol_drawItem(index, _count, rect)
    end
  end
end

#===============================================================================
# Midnight-Glass Context Strip & [Q] Sort / [D] Favorite Keys in PokemonBag_Scene
#===============================================================================
if defined?(PokemonBag_Scene)
  class PokemonBag_Scene
    alias __pf_bagqol_pbStartScene pbStartScene unless method_defined?(:__pf_bagqol_pbStartScene)
    def pbStartScene(bag, choosing = false, filterproc = nil, resetpocket = true)
      @pf_compat_icons = []
      __pf_bagqol_pbStartScene(bag, choosing, filterproc, resetpocket)
      @sprites["pf_bag_hud"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
      @sprites["pf_bag_hud"].z = 12
      pf_refresh_bag_hud
    end

    alias __pf_bagqol_pbUpdate pbUpdate unless method_defined?(:__pf_bagqol_pbUpdate)
    def pbUpdate
      __pf_bagqol_pbUpdate
      if @pf_compat_icons
        @pf_compat_icons.each { |s| s.update if s && !s.disposed? }
      end
    end

    alias __pf_bagqol_dispose dispose unless method_defined?(:__pf_bagqol_dispose)
    def dispose
      pf_dispose_compat_icons
      __pf_bagqol_dispose
    end

    alias __pf_bagqol_pbRefreshIndexChanged pbRefreshIndexChanged unless method_defined?(:__pf_bagqol_pbRefreshIndexChanged)
    def pbRefreshIndexChanged
      __pf_bagqol_pbRefreshIndexChanged
      pf_refresh_bag_hud if @sprites && @sprites["pf_bag_hud"] && !@sprites["pf_bag_hud"].disposed?
    end

    # Hide compact bottom icons while command/message windows overlap bottom area
    [:pbShowCommands, :pbDisplay, :pbConfirm, :pbChooseNumber].each do |meth|
      orig = :"__pf_bagqol_#{meth}"
      next if method_defined?(orig) || !method_defined?(meth)
      alias_method orig, meth
      define_method(meth) do |*args, &blk|
        pf_set_compat_visible(false)
        begin
          send(orig, *args, &blk)
        ensure
          pf_set_compat_visible(true)
        end
      end
    end

    def pf_dispose_compat_icons
      return if !@pf_compat_icons
      @pf_compat_icons.each { |s| s.dispose if s && !s.disposed? }
      @pf_compat_icons.clear
    end

    def pf_set_compat_visible(val)
      if @sprites && @sprites["pf_bag_hud"] && !@sprites["pf_bag_hud"].disposed?
        @sprites["pf_bag_hud"].visible = val
      end
      if @pf_compat_icons
        @pf_compat_icons.each { |s| s.visible = val if s && !s.disposed? }
      end
    end

    def pf_refresh_bag_hud
      return if !@sprites || !@sprites["pf_bag_hud"] || @sprites["pf_bag_hud"].disposed?
      ui = Prismfall::InternalUI
      bmp = @sprites["pf_bag_hud"].bitmap
      bmp.clear
      pf_dispose_compat_icons

      itemlist = @sprites["itemlist"]
      pocket   = itemlist.pocket
      item_id  = itemlist.item

      # 1. Compact Top-Left Sort & Favorite Pill (when browsing Bag normally)
      if !@choosing
        sort_lbl = Prismfall::BagQoL.mode_label(pocket)
        ui.draw_box(bmp, 4, 2, 162, 22, ui::HEADER_BG, ui::GOLD_DIM)
        pbSetSmallFont(bmp)
        bmp.font.size = 14 if bmp.font.size > 14
        pbDrawTextPositions(bmp, [
          [_INTL("[Q] {1}", sort_lbl), 11, 5, :left, ui::GOLD, ui::SHADOW],
          [_INTL("[D] ★Fav"), 159, 5, :right, ui::CYAN, ui::SHADOW]
        ])
      end

      # 2. Live Party Compatibility / Move / Tactical Hint Strip (bottom-right of icon)
      compat = Prismfall::BagQoL.party_compatibility(item_id)
      hint   = compat ? nil : Prismfall::BagQoL.item_hint_line(item_id)

      if compat
        @sprites["itemtext"].y = 262
        @sprites["itemtext"].height = 70
        sx = 76; sy = 330; sw = 430; sh = 50
        ui.draw_box(bmp, sx, sy, sw, sh, ui::HEADER_BG, ui::GOLD_DIM)

        # Left zone: 6 party mini-icons + live badge (40px each)
        compat[:slots].each_with_index do |slot, i|
          cx = sx + 6 + (i * 41)
          st = slot[:status]
          ic = PokemonIconSprite.new(slot[:pkmn], @viewport)
          ic.setOffset(PictureOrigin::CENTER) if ic.respond_to?(:setOffset)
          ic.zoom_x = 0.62 if ic.respond_to?(:zoom_x=)
          ic.zoom_y = 0.62 if ic.respond_to?(:zoom_y=)
          ic.x = cx + 20
          ic.y = sy + 18
          ic.z = 16
          ic.tone = Tone.new(-140, -140, -140, 180) if st == :no || st == :egg
          @pf_compat_icons.push(ic)

          badge_txt, b_bg, b_br, b_fg = case st
          when :able  then ["ABLE",  ui::GREEN_BG,     ui::GREEN,      ui::TEXT_WHITE]
          when :known then ["KNOW",  ui::CYAN_PILL_BG, ui::CYAN,       ui::TEXT_WHITE]
          when :evo   then ["EVO!",  ui::GOLD_PILL_BG, ui::GOLD,       ui::GOLD]
          when :egg   then ["EGG",   ui::CARD_DIM,     ui::BORDER_SUB, ui::TEXT_DIM]
          else             ["—",     ui::CARD_DIM,     ui::BORDER_SUB, ui::TEXT_DIM]
          end
          ui.draw_pill(bmp, cx + 1, sy + 32, 38, 15, badge_txt, b_bg, b_br, b_fg, 12)
        end

        # Right zone: Move stats (TM/HM) or Evolution summary
        rx = sx + 256
        bmp.fill_rect(rx - 4, sy + 5, 1, sh - 10, ui::BORDER_SUB)
        pbSetSmallFont(bmp)
        if compat[:kind] == :machine
          mv = GameData::Move.try_get(compat[:move])
          if mv
            tcol = ui.type_color(mv.type)
            ui.draw_pill(bmp, rx + 2, sy + 6, 76, 18, mv.type.to_s, tcol, ui::OUTER_FRAME, ui::TEXT_WHITE, 13)
            cat_str, cat_bg = case mv.category
            when 0 then ["PHY", Color.new(178, 62, 48, 240)]
            when 1 then ["SPC", Color.new(58, 108, 184, 240)]
            else        ["STA", Color.new(104, 114, 132, 240)]
            end
            ui.draw_pill(bmp, rx + 82, sy + 6, 46, 18, cat_str, cat_bg, ui::BORDER_SUB, ui::TEXT_WHITE, 13)
            pwr = (mv.power > 0) ? mv.power.to_s : "—"
            acc = (mv.accuracy > 0) ? "#{mv.accuracy}%" : "—"
            bmp.font.size = 14 if bmp.font.size > 14
            pbDrawTextPositions(bmp, [
              [_INTL("Pwr {1}  Acc {2}  PP {3}", pwr, acc, mv.total_pp), rx + 4, sy + 28, :left, ui::TEXT_WHITE, ui::SHADOW]
            ])
          end
        else # :evo
          ready_n = compat[:slots].count { |s| s[:status] == :evo }
          bmp.font.size = 15 if bmp.font.size > 15
          pbDrawTextPositions(bmp, [
            [_INTL("EVOLUTION ITEM"), rx + 4, sy + 8, :left, ui::GOLD, ui::SHADOW],
            [ready_n > 0 ? _INTL("{1} in party ready!", ready_n) : _INTL("No party match"),
             rx + 4, sy + 27, :left, ready_n > 0 ? ui::GREEN : ui::TEXT_MUTED, ui::SHADOW]
          ])
        end
      elsif hint
        @sprites["itemtext"].y = 266
        @sprites["itemtext"].height = 84
        ui.draw_box(bmp, 76, 354, 430, 24, ui::HEADER_BG, ui::GOLD_DIM)
        pbSetSmallFont(bmp)
        bmp.font.size = 14 if bmp.font.size > 14
        pbDrawTextPositions(bmp, [[hint, 86, 358, :left, ui::GOLD, ui::SHADOW]])
      else
        @sprites["itemtext"].y = 272
        @sprites["itemtext"].height = 128
      end
    end

    # Inject [AUX1 / Q] Sort & [SPECIAL / D] Favorite safely into pbChooseItem
    alias __pf_bagqol_pbChooseItem pbChooseItem unless method_defined?(:__pf_bagqol_pbChooseItem)
    def pbChooseItem
      return __pf_bagqol_pbChooseItem if @choosing
      @sprites["helpwindow"].visible = false
      itemwindow = @sprites["itemlist"]
      thispocket = @bag.pockets[itemwindow.pocket]
      swapinitialpos = -1
      pbActivateWindow(@sprites, "itemlist") do
        loop do
          oldindex = itemwindow.index
          Graphics.update
          Input.update
          pbUpdate
          if itemwindow.sorting && itemwindow.index >= thispocket.length
            itemwindow.index = (oldindex == thispocket.length - 1) ? 0 : thispocket.length - 1
          end
          if itemwindow.index != oldindex
            if itemwindow.sorting
              thispocket.insert(itemwindow.index, thispocket.delete_at(oldindex))
            end
            @bag.set_last_viewed_index(itemwindow.pocket, itemwindow.index)
            pbRefresh
          end
          if itemwindow.sorting
            if Input.trigger?(Input::ACTION) || Input.trigger?(Input::USE)
              itemwindow.sorting = false
              pbPlayDecisionSE
              pbRefresh
            elsif Input.trigger?(Input::BACK)
              thispocket.insert(swapinitialpos, thispocket.delete_at(itemwindow.index))
              itemwindow.index = swapinitialpos
              itemwindow.sorting = false
              pbPlayCancelSE
              pbRefresh
            end
          else
            if Input.trigger?(Input::LEFT)
              newpocket = (itemwindow.pocket == 1) ? PokemonBag.pocket_count : itemwindow.pocket - 1
              if itemwindow.pocket != newpocket
                itemwindow.pocket = newpocket
                @bag.last_viewed_pocket = itemwindow.pocket
                thispocket = @bag.pockets[itemwindow.pocket]
                pbPlayCursorSE
                pbRefresh
              end
            elsif Input.trigger?(Input::RIGHT)
              newpocket = (itemwindow.pocket == PokemonBag.pocket_count) ? 1 : itemwindow.pocket + 1
              if itemwindow.pocket != newpocket
                itemwindow.pocket = newpocket
                @bag.last_viewed_pocket = itemwindow.pocket
                thispocket = @bag.pockets[itemwindow.pocket]
                pbPlayCursorSE
                pbRefresh
              end
            elsif Input.trigger?(Input::SPECIAL) # [D] Star / Unstar Favorite!
              if itemwindow.item
                cur_item = itemwindow.item
                _now_fav, new_idx = Prismfall::BagQoL.toggle_favorite!(@bag, itemwindow.pocket, cur_item)
                thispocket = @bag.pockets[itemwindow.pocket]
                if new_idx
                  itemwindow.index = new_idx
                  @bag.set_last_viewed_index(itemwindow.pocket, new_idx)
                end
                pbPlayDecisionSE
                pbRefresh
              end
            elsif Input.trigger?(Input::AUX1) # [Q] Cycle Pocket Sort!
              if thispocket.length > 1
                cur_item = itemwindow.item
                new_idx = Prismfall::BagQoL.cycle_sort!(@bag, itemwindow.pocket, cur_item)
                thispocket = @bag.pockets[itemwindow.pocket]
                if new_idx
                  itemwindow.index = new_idx
                  @bag.set_last_viewed_index(itemwindow.pocket, new_idx)
                end
                pbPlayDecisionSE
                pbRefresh
              end
            elsif Input.trigger?(Input::ACTION)
              if thispocket.length > 1 && itemwindow.index < thispocket.length &&
                 !Settings::BAG_POCKET_AUTO_SORT[itemwindow.pocket - 1]
                itemwindow.sorting = true
                swapinitialpos = itemwindow.index
                pbPlayDecisionSE
                pbRefresh
              end
            elsif Input.trigger?(Input::BACK)
              pbPlayCloseMenuSE
              return nil
            elsif Input.trigger?(Input::USE)
              (itemwindow.item) ? pbPlayDecisionSE : pbPlayCloseMenuSE
              return itemwindow.item
            end
          end
        end
      end
    end
  end
end

#===============================================================================
# Instant Multi-Tier Repel Re-Use Prompt (Zero Fade-to-Bag Delay!)
#===============================================================================
if defined?(pbRepel) && !defined?(__pf_bagqol_pbRepel)
  alias __pf_bagqol_pbRepel pbRepel
  def pbRepel(item, steps)
    ok = __pf_bagqol_pbRepel(item, steps)
    $PokemonGlobal.pf_last_repel = (GameData::Item.try_get(item)&.id || item) if ok && $PokemonGlobal
    return ok
  end
end

if defined?(EventHandlers)
  EventHandlers.add(:on_player_step_taken, :repel_counter,
    proc {
      next if !$PokemonGlobal || $PokemonGlobal.repel <= 0 || $game_player.terrain_tag.ice
      $PokemonGlobal.repel -= 1
      next if $PokemonGlobal.repel > 0
      repels = Prismfall::BagQoL.available_repels($bag)
      if repels.empty?
        pbMessage(_INTL("The repellent's effect wore off!"))
        next
      end
      cmds = repels.map do |id|
        nm = GameData::Item.get(id).name
        _INTL("Use {1} (x{2})", nm, $bag.quantity(id))
      end
      cmds.push(_INTL("No thanks"))
      pick = pbMessage(_INTL("The repellent's effect wore off! Use another?"), cmds, cmds.length)
      if pick >= 0 && pick < repels.length
        pbUseItem($bag, repels[pick])
      end
    }
  )
end

#===============================================================================
# Streamlined 1-Step Held-Item Swap (Fixes Stock Vowel Bug Too)
#===============================================================================
if defined?(pbGiveItemToPokemon) && !defined?(__pf_bagqol_pbGiveItemToPokemon)
  alias __pf_bagqol_pbGiveItemToPokemon pbGiveItemToPokemon
  def pbGiveItemToPokemon(item, pkmn, scene, pkmnid = 0)
    new_data = GameData::Item.get(item)
    return __pf_bagqol_pbGiveItemToPokemon(item, pkmn, scene, pkmnid) if !pkmn || pkmn.egg? || pkmn.mail || !pkmn.hasItem? || new_data.is_mail?
    # A Pokemon lent for an interlude keeps what it holds (Core 028 refuses, further down this chain). Until 2026-12-26
    # the swap below ran before that refusal was ever asked, so the lent Pokemon's item went into the Bag (Claude).
    return __pf_bagqol_pbGiveItemToPokemon(item, pkmn, scene, pkmnid) if defined?(Prismfall::Interlude) && Prismfall::Interlude.loadout?(pkmn)
    olditemname = pkmn.item.portion_name
    newitemname = new_data.portion_name
    article = olditemname.starts_with_vowel? ? "an" : "a"
    if scene.pbConfirm(_INTL("{1} is holding {2} {3}. Swap it for the {4}?", pkmn.name, article, olditemname, newitemname))
      $bag.remove(item)
      if !$bag.add(pkmn.item)
        $bag.add(item)
        scene.pbDisplay(_INTL("The Bag is full. The Pokémon's item could not be removed."))
        return false
      end
      pkmn.item = item
      scene.pbDisplay(_INTL("Swapped the {1} for the {2} on {3}.", olditemname, newitemname, pkmn.name))
      return true
    end
    return false
  end
end
