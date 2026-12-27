#===============================================================================
# Prismfall Core - 096 Interactive Key Item Handlers & Controls Guide
#-------------------------------------------------------------------------------
# Gives Prismfall's custom Key Items meaningful interactive use/inspection so
# pressing Use in the Bag never hits dead stock text, and adds a Reborn-style
# Midnight-Glass Controls & Shortcuts Reference accessible from Options and
# PrismNav:
#   * :LIVINGATLAS        -> Interactive 2-page Velmora Living Atlas Viewer
#   * :SALTMEREHARBOURKEY -> Interactive Tide & Grey Saltings padlock briefing
#   * :SMUGGLERSPASS      -> Nadir chalk pass inspection
#   * :SPLITRING          -> Brann's split band inspection (forging hint)
#   * :MEGARING / :ZPOWERRING -> Live Keystone resonance & party/Bag stone audit
#   * ControlsScene       -> 2-page Controls & Shortcuts guide in Options & PrismNav
#===============================================================================
module Prismfall
  module KeyItems
    # Velmora's 8 provinces -> Gym indices (1-based, matching Prismfall::GYMS)
    PROVINCES = [
      { :name => "Elowen",     :desc => "Saltmere · Briarwick · Verdance · Gloaming", :gyms => [1, 2, 9, 17] },
      { :name => "Isenmar",    :desc => "Ebbmouth · Rimeholt",                        :gyms => [3, 10] },
      { :name => "Zenith",     :desc => "Lumen City · Skyreach · Cogsworth",          :gyms => [4, 11, 15] },
      { :name => "Ossaria",    :desc => "Duneholt · Cragholm",                        :gyms => [5, 13] },
      { :name => "Nadir",      :desc => "Mirefen · Ironreach · Underveil",            :gyms => [6, 8, 16] },
      { :name => "Ashkaar",    :desc => "Cindervault · Wyrmrest",                     :gyms => [7, 18] },
      { :name => "Antumbra",   :desc => "Lucent · Gravenmoor",                        :gyms => [12, 14] },
      { :name => "Crownhaven", :desc => "The Capital · Outer Shatter Horizon",        :gyms => [] }
    ].freeze

    module_function

    def province_progress(prov, player = nil)
      p = player || $player
      gyms = prov[:gyms] || []
      return [0, 0] if gyms.empty?
      cleared = 0
      if p && p.respond_to?(:badges) && p.badges
        cleared = gyms.count { |g| p.badges[g - 1] }
      end
      return [cleared, gyms.length]
    end

    def ring_audit(bag = nil, party = nil)
      b = bag || $bag
      p_list = party || ($player ? $player.party : [])
      mega_count = 0
      z_count    = 0
      if b && defined?(GameData::Item)
        b.pockets.each_with_index do |pocket, idx|
          next if idx == 0 || !pocket
          pocket.each do |slot|
            next if !slot
            d = GameData::Item.try_get(slot[0])
            next if !d
            mega_count += 1 if d.respond_to?(:is_mega_stone?) && d.is_mega_stone?
            z_count    += 1 if d.respond_to?(:is_z_crystal?) && d.is_z_crystal?
          end
        end
      end
      held_resonators = []
      (p_list || []).each do |pkmn|
        next if !pkmn || pkmn.egg? || !pkmn.hasItem?
        d = pkmn.item
        next if !d
        if (d.respond_to?(:is_mega_stone?) && d.is_mega_stone?) ||
           (d.respond_to?(:is_z_crystal?) && d.is_z_crystal?)
          held_resonators.push("#{pkmn.name} (#{d.name})")
        end
      end
      return { :mega_stones => mega_count, :z_crystals => z_count, :held => held_resonators }
    rescue StandardError
      return { :mega_stones => 0, :z_crystals => 0, :held => [] }
    end

    def inspect_ring_text(item_id)
      audit = ring_audit
      if item_id == :SPLITRING
        return _INTL("Brann's old Keystone band, split cleanly across the setting. It still answers with a faint chime, waiting for Cindervault's forge to make it whole.")
      end
      label = (item_id == :ZPOWERRING) ? _INTL("Z-Power Ring") : _INTL("Brann's Forged Ring")
      base = _INTL("{1} hums warmly. Bag carries {2} Mega Stone(s) and {3} Z-Crystal(s).",
                   label, audit[:mega_stones], audit[:z_crystals])
      if !audit[:held].empty?
        base += " " + _INTL("Resonating with: {1}.", audit[:held].join(", "))
      else
        base += " " + _INTL("Give a compatible Mega Stone or Z-Crystal to a party Pokémon to trigger it in battle.")
      end
      return base
    end

    def inspect_harbour_key_text
      tide_note = if defined?(Prismfall::Tide) && Prismfall::Tide.open?
        Prismfall::Tide.low? ?
          _INTL("Low tide is out right now—Saltmere's sea cave and the Grey Saltings flats are exposed.") :
          _INTL("The tide is high; rest at Saltmere's breakwater bench to wait for low water.")
      else
        _INTL("The key fits an old iron padlock somewhere out along the Grey Saltings.")
      end
      return _INTL("Saltmere Harbour Office's spare dockmaster key, stamped for the Tide Stone survey. {1}", tide_note)
    end
  end

  #=============================================================================
  # Interactive Living Atlas Viewer (:LIVINGATLAS)
  #=============================================================================
  class LivingAtlasScene
    def self.open
      pbFadeOutIn do
        sc = new
        sc.pbStartScene
        sc.pbMain
        sc.pbEndScene
      end
    end

    def pbStartScene
      @ui = Prismfall::InternalUI
      @page = 0
      @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @viewport.z = 99999
      @sprites = {}
      @sprites["bg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
      @sprites["fg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
      @sprites["fg"].z = 10
      draw_page
      pbFadeInAndShow(@sprites) { pbUpdate }
    end

    def draw_page
      ui = @ui
      bg = @sprites["bg"].bitmap
      bg.clear
      ui.draw_backdrop(bg)
      ui.draw_header(bg, _INTL("THE LIVING ATLAS OF VELMORA"), _INTL("Page {1}/2", @page + 1))
      ui.draw_footer(bg, _INTL("[Left / Right] Turn Page   [X] Close Atlas"))

      fg = @sprites["fg"].bitmap
      fg.clear
      pbSetSmallFont(fg)

      if @page == 0
        # Page 1: Eight Provinces of Velmora (2x4 grid)
        card_w = 240; card_h = 66; gx = 12; gy = 8; sx = 10; sy = 44
        Prismfall::KeyItems::PROVINCES.each_with_index do |prov, i|
          col = i % 2; row = i / 2
          cx = sx + (col * (card_w + gx))
          cy = sy + (row * (card_h + gy))
          done_n, tot_n = Prismfall::KeyItems.province_progress(prov)
          complete = (tot_n > 0 && done_n >= tot_n) || (tot_n == 0 && ($game_switches && $game_switches[160]))
          ui.draw_box(fg, cx, cy, card_w, card_h, complete ? Color.new(20, 42, 42, 240) : ui::CARD_BG,
                      complete ? ui::GOLD : ui::BORDER_SUB)
          fg.fill_rect(cx + 2, cy + 2, 4, card_h - 4, complete ? ui::GREEN : ui::GOLD_DIM)
          fg.font.size = 18 if fg.font.size > 18
          pbDrawTextPositions(fg, [[prov[:name], cx + 14, cy + 7, :left, complete ? ui::GOLD : ui::TEXT_WHITE, ui::SHADOW]])
          if tot_n > 0
            pill_txt = "#{done_n}/#{tot_n}"
            ui.draw_pill(fg, cx + card_w - 56, cy + 7, 46, 18, pill_txt,
                         complete ? ui::GREEN_BG : ui::CARD_DIM, complete ? ui::GREEN : ui::BORDER_SUB,
                         complete ? ui::TEXT_WHITE : ui::TEXT_MUTED, 13)
          else
            pill_txt = ($game_switches && $game_switches[160]) ? _INTL("OPEN") : _INTL("ACCORD")
            ui.draw_pill(fg, cx + card_w - 64, cy + 7, 54, 18, pill_txt, ui::GOLD_PILL_BG, ui::GOLD_DIM, ui::GOLD, 13)
          end
          fg.font.size = 14 if fg.font.size > 14
          pbDrawTextPositions(fg, [[prov[:desc], cx + 14, cy + 32, :left, ui::TEXT_MUTED, ui::SHADOW]])
          if tot_n > 0
            ui.draw_bar(fg, cx + 14, cy + 52, card_w - 26, 5, done_n.to_f / tot_n, complete ? ui::GREEN : ui::GOLD)
          end
        end
      else
        # Page 2: Larch's Dedication & World Chronicle
        ui.draw_box(fg, 14, 46, Graphics.width - 28, 92, ui::PANEL_BG, ui::GOLD)
        fg.fill_rect(16, 48, 4, 88, ui::GOLD)
        pname = ($player && $player.name) ? $player.name : "Traveler"
        fg.font.size = 18 if fg.font.size > 18
        pbDrawTextPositions(fg, [[_INTL("DEDICATION — {1}", pname.upcase), 28, 54, :left, ui::GOLD, ui::SHADOW]])
        fg.font.size = 15 if fg.font.size > 15
        ded = _INTL("\"Every province of Velmora and the Outer Shatter charted by foot, wing, and tide. Your name stands on the first page—Prof. Larch.\"")
        ui.wrap_lines(fg, ded, Graphics.width - 60, 3).each_with_index do |ln, k|
          pbDrawTextPositions(fg, [[ln, 28, 78 + (k * 18), :left, ui::TEXT_WHITE, ui::SHADOW]])
        end

        # Chronicle metrics
        ui.draw_box(fg, 14, 148, Graphics.width - 28, 198, ui::PANEL_BG, ui::BORDER_SUB)
        badges  = ($player && $player.respond_to?(:badge_count)) ? $player.badge_count.to_i : 0
        seen_n  = ($player && $player.pokedex) ? $player.pokedex.seen_count.to_i : 0
        owned_n = ($player && $player.pokedex) ? $player.pokedex.owned_count.to_i : 0
        fields_n = (defined?(FieldEffects::FieldNotes)) ? FieldEffects::FieldNotes.seen_count.to_i : 0
        guilds_n = (defined?(Prismfall::FieldHelp)) ?
                   Prismfall::FieldHelp::PARTNERS.keys.count { |m| Prismfall::FieldHelp.can_call?(m) } : 0
        hub_rk   = (defined?(Prismfall::Hub) && $PokemonGlobal) ? Prismfall::Hub.rank_name : "Unranked"
        postgame = ($game_switches && $game_switches[160]) ? _INTL("Charted (Outer Shatter Open)") : _INTL("In Progress")

        rows = [
          [_INTL("Accord Warden Seals:"),    _INTL("{1} / 18", badges),                  ui::GOLD],
          [_INTL("Velmora Pokédex:"),        _INTL("{1} Caught  ·  {2} Seen", owned_n, seen_n), ui::CYAN],
          [_INTL("Field Notes Cataloged:"),  _INTL("{1} Battle Fields", fields_n),       ui::TEXT_WHITE],
          [_INTL("Active Guild Licences:"),  _INTL("{1} / 9 Working Guilds", guilds_n),  ui::GREEN],
          [_INTL("Fernveil Guild Rank:"),    hub_rk.to_s,                                ui::GOLD],
          [_INTL("Glass Horizon Survey:"),   postgame,                                   ui::CYAN]
        ]
        fg.font.size = 17 if fg.font.size > 17
        rows.each_with_index do |(lbl, val, col), idx|
          y = 162 + (idx * 29)
          pbDrawTextPositions(fg, [
            [lbl, 28, y, :left, ui::TEXT_MUTED, ui::SHADOW],
            [val, Graphics.width - 28, y, :right, col, ui::SHADOW]
          ])
          fg.fill_rect(28, y + 23, Graphics.width - 56, 1, Color.new(50, 66, 88, 110)) if idx < rows.length - 1
        end
      end
    end

    def pbUpdate
      pbUpdateSpriteHash(@sprites)
    end

    def pbMain
      loop do
        Graphics.update
        Input.update
        pbUpdate
        if Input.trigger?(Input::BACK) || Input.trigger?(Input::USE)
          pbPlayCloseMenuSE
          break
        elsif Input.trigger?(Input::LEFT) || Input.trigger?(Input::RIGHT)
          pbPlayCursorSE
          @page = (@page == 0) ? 1 : 0
          draw_page
        end
      end
    end

    def pbEndScene
      pbFadeOutAndHide(@sprites) { pbUpdate }
      pbDisposeSpriteHash(@sprites)
      @viewport.dispose
    end
  end

  #=============================================================================
  # Controls & Shortcuts Reference Screen (Options & PrismNav [Q])
  #=============================================================================
  class ControlsScene
    PAGES = [
      {
        :title => "OVERWORLD & EXPLORATION",
        :rows  => [
          ["W (AUX2)",        "Speed-Up Toggle",       "Run at x2 / x3 / x4 (configure rate in Options)."],
          ["Q (AUX1)",        "Quick Save",            "Save instantly on the map (toggle in Options)."],
          ["D (Special)",     "Ready Menu / Pin",      "Use registered Key Items · Pin Quest in Pause Menu."],
          ["C / X",           "Use / Back, Run",       "C or Enter: use, talk · X or Esc: back · Hold X: run or walk."],
          ["PrismNav",        "Velmora Hub",           "Map/Fly, Species Radar, 9 Guilds, Field Monitor, OST & Comms."],
          ["Field Help",      "Guild HM Support",      "Licensed Guilds clear HMs without using a move slot."]
        ]
      },
      {
        :title => "BATTLE, BAG, SUMMARY & PC BOXES",
        :rows  => [
          ["Battle [Q]",      "Battle Field Info",     "Inspect active Field rules, stat stages, weather & hazards."],
          ["Party [Q] / [D]", "Summary / Held Item",   "[Q] jumps to Summary · [D] opens Held Item menu."],
          ["Bag [Q] / [D]",   "Sort / Star Favorite",  "[Q] cycles A-Z / Qty / Type / Value · [D] stars to top."],
          ["Bag TMs/Stones",  "Party Compat Strip",    "Shows ABLE / KNOWN / EVO! & Move Power/Acc/PP live."],
          ["Summary [Q]",     "IV/EV & Relearner",     "Stats page: IV/EV/Hidden Power · Moves page: Free Relearner."],
          ["PC Box [Q]",      "Velmora PC Search",     "Search all boxes by Species, Type, Move, Ability, Shiny or 31-IV."]
        ]
      }
    ].freeze

    def self.open
      pbFadeOutIn do
        sc = new
        sc.pbStartScene
        sc.pbMain
        sc.pbEndScene
      end
    end

    def pbStartScene
      @ui = Prismfall::InternalUI
      @page = 0
      @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @viewport.z = 99999
      @sprites = {}
      @sprites["bg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
      @sprites["fg"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
      @sprites["fg"].z = 10
      draw_page
      pbFadeInAndShow(@sprites) { pbUpdate }
    end

    def draw_page
      ui = @ui
      p  = PAGES[@page]
      bg = @sprites["bg"].bitmap
      bg.clear
      ui.draw_backdrop(bg)
      ui.draw_header(bg, _INTL("CONTROLS & SHORTCUTS"), _INTL("Page {1}/{2}", @page + 1, PAGES.length))
      ui.draw_footer(bg, _INTL("[Left / Right] Switch Page   [X] Close"))

      fg = @sprites["fg"].bitmap
      fg.clear
      pbSetSmallFont(fg)

      # Section banner
      ui.draw_box(fg, 10, 42, Graphics.width - 20, 26, ui::GOLD_PILL_BG, ui::GOLD_DIM)
      fg.font.size = 16 if fg.font.size > 16
      pbDrawTextPositions(fg, [[p[:title], 22, 46, :left, ui::GOLD, ui::SHADOW]])

      # 6 clean shortcut rows
      y = 74
      p[:rows].each do |key_lbl, action_lbl, desc|
        ui.draw_box(fg, 10, y, Graphics.width - 20, 44, ui::CARD_BG, ui::BORDER_SUB)
        ui.draw_pill(fg, 18, y + 10, 108, 24, key_lbl, ui::HEADER_BG, ui::GOLD_DIM, ui::GOLD, 14)
        fg.font.size = 16 if fg.font.size > 16
        pbDrawTextPositions(fg, [[action_lbl, 136, y + 4, :left, ui::CYAN, ui::SHADOW]])
        fg.font.size = 14 if fg.font.size > 14
        pbDrawTextPositions(fg, [[desc, 136, y + 23, :left, ui::TEXT_WHITE, ui::SHADOW]])
        y += 46
      end
    end

    def pbUpdate
      pbUpdateSpriteHash(@sprites)
    end

    def pbMain
      loop do
        Graphics.update
        Input.update
        pbUpdate
        if Input.trigger?(Input::BACK) || Input.trigger?(Input::USE)
          pbPlayCloseMenuSE
          break
        elsif Input.trigger?(Input::LEFT) || Input.trigger?(Input::RIGHT)
          pbPlayCursorSE
          @page = (@page + 1) % PAGES.length
          draw_page
        end
      end
    end

    def pbEndScene
      pbFadeOutAndHide(@sprites) { pbUpdate }
      pbDisposeSpriteHash(@sprites)
      @viewport.dispose
    end
  end

  # Clickable ActionOption for Essentials Options menu (opens sub-screen on USE)
  class ActionOption
    include PropertyMixin if defined?(PropertyMixin)
    attr_reader :name, :values

    def initialize(name, parameters, get_proc, set_proc)
      @name     = name
      @values   = [parameters.is_a?(String) ? _INTL(parameters) : _INTL("View ->")]
      @get_proc = get_proc
      @set_proc = set_proc
    end

    def get; return 0; end
    def set(_val, _scene); end
    def next(cur); return cur; end
    def prev(cur); return cur; end

    def activate(scene)
      @set_proc&.call(0, scene)
    end
  end
end

#===============================================================================
# Register Interactive Key Item Handlers (Bag Use / Inspect)
#===============================================================================
if defined?(ItemHandlers)
  ItemHandlers::UseText.add(:LIVINGATLAS, proc { |_item| next _INTL("Read") })
  ItemHandlers::UseFromBag.add(:LIVINGATLAS, proc { |_item|
    Prismfall::LivingAtlasScene.open
    next 1
  })

  ItemHandlers::UseText.add(:SALTMEREHARBOURKEY, proc { |_item| next _INTL("Inspect") })
  ItemHandlers::UseFromBag.add(:SALTMEREHARBOURKEY, proc { |_item|
    pbMessage(Prismfall::KeyItems.inspect_harbour_key_text)
    next 1
  })

  ItemHandlers::UseText.add(:SMUGGLERSPASS, proc { |_item| next _INTL("Inspect") })
  ItemHandlers::UseFromBag.add(:SMUGGLERSPASS, proc { |_item|
    pbMessage(_INTL("A tide-marked chalk token from Maren's scout in Gullcry Caves. Backroom lookouts across Nadir recognize the mark on sight."))
    next 1
  })

  [:SPLITRING, :MEGARING, :ZPOWERRING].each do |ring_id|
    ItemHandlers::UseText.add(ring_id, proc { |_item| next _INTL("Inspect") })
    ItemHandlers::UseFromBag.add(ring_id, proc { |item|
      pbMessage(Prismfall::KeyItems.inspect_ring_text(item))
      next 1
    })
  end
end

#===============================================================================
# Hook PokemonOption_Scene so clicking USE on an ActionOption opens ControlsScene
#===============================================================================
if defined?(PokemonOption_Scene)
  class PokemonOption_Scene
    alias __pf_ctrl_pbOptions pbOptions unless method_defined?(:__pf_ctrl_pbOptions)
    def pbOptions
      pbActivateWindow(@sprites, "option") do
        index = -1
        loop do
          Graphics.update
          Input.update
          pbUpdate
          if @sprites["option"].index != index
            pbChangeSelection
            index = @sprites["option"].index
          end
          @options[index].set(@sprites["option"][index], self) if @sprites["option"].value_changed
          if Input.trigger?(Input::BACK)
            break
          elsif Input.trigger?(Input::USE)
            break if @sprites["option"].index == @options.length
            opt = @options[@sprites["option"].index]
            if opt.is_a?(Prismfall::ActionOption)
              pbPlayDecisionSE
              opt.activate(self)
            end
          end
        end
      end
    end
  end
end

if defined?(MenuHandlers)
  MenuHandlers.add(:options_menu, :pf_controls_guide, {
    "name"        => _INTL("Controls & Keys"),
    "order"       => 89,
    "type"        => Prismfall::ActionOption,
    "parameters"  => _INTL("Press C to View"),
    "description" => _INTL("View all Prismfall shortcuts: Speed-Up (W), Quick Save (Q), Battle Info, Bag Sort/Fav, Summary IV/EV & PC Search."),
    "get_proc"    => proc { next 0 },
    "set_proc"    => proc { |_val, _scene| Prismfall::ControlsScene.open }
  })
end
