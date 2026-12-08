#===============================================================================
# Prismfall Core - 039 Ruin Atmosphere, Hostile Economy & Seven Crowns Tracker
#-------------------------------------------------------------------------------
# P3 Sprint 2: Makes Altered Act IV (S194) and Full Act V Ruin Route (S193)
# visibly, audibly, and mechanically feel like a collapsing continent:
#   1. Prismfall::RuinAtmosphere — per-kingdom screen tones as each crown falls
#   2. Prismfall::RuinEconomy    — 2x hostile Accord Mart markup on Ruin Route
#                                  + exclusive Meridian/Sump Black-Market Fences
#                                  (strictly ZERO LIFEORB — Kestrel K5 sole lock!)
#   3. Prismfall::RuinWorld      — "Seven Crowns, Zero Light" collapse tracker
#===============================================================================
module Prismfall
  module RuinAtmosphere
    OSSARIA_MAPS    = (200..219).to_a + (360..379).to_a + (780..789).to_a
    ANTUMBRA_MAPS   = (380..399).to_a + (740..779).to_a
    ZENITH_NADIR    = (180..199).to_a + (220..239).to_a + (400..439).to_a
    ELOWEN_MAPS     = (100..159).to_a + (280..299).to_a + (440..459).to_a + (840..861).to_a
    WAR_FRONT_MAPS  = (240..279).to_a + (300..319).to_a + (460..479).to_a + [864] + (920..935).to_a
    CROWNHAVEN_MAPS = (480..499).to_a + (890..899).to_a

    # Returns [r, g, b, gray] tone array for map_id under current Ruin state, or nil.
    def self.tone_spec_for(map_id)
      return nil if !Prismfall.ruin_act4? && !Prismfall.ruin_route?
      if OSSARIA_MAPS.include?(map_id)
        return [28, -14, -28, 36] if Prismfall.ruin_route? || Prismfall.ruin_gauntlet_done?(:RG1_CRAGHOLM)
        return [12, -4, -10, 18]
      elsif ANTUMBRA_MAPS.include?(map_id)
        return [-22, -34, 18, 48] if Prismfall.ruin_route? || Prismfall.ruin_gauntlet_done?(:RG2_GRAVENMOOR)
        return [-10, -14, 10, 20]
      elsif ZENITH_NADIR.include?(map_id)
        return [-30, -28, -18, 56] if Prismfall.ruin_route? || Prismfall.ruin_gauntlet_done?(:RG3_CROSSFIRE)
        return [-12, -12, -8, 22]
      elsif Prismfall.ruin_route?
        return [-26, -24, -18, 72] if ELOWEN_MAPS.include?(map_id)
        return [34, -22, -16, 44]  if WAR_FRONT_MAPS.include?(map_id)
        return [-24, -24, -10, 52] if CROWNHAVEN_MAPS.include?(map_id)
        return [-16, -16, -12, 36] if map_id == 826
      end
      return nil
    end

    def self.apply!(map_id = nil, duration = 12)
      return false if !defined?($game_screen) || !$game_screen
      map_id ||= ($game_map ? $game_map.map_id : 0)
      spec = tone_spec_for(map_id)
      return false if !spec
      tone = Tone.new(spec[0], spec[1], spec[2], spec[3])
      $game_screen.start_tone_change(tone, duration) if $game_screen.respond_to?(:start_tone_change)
      return true
    end
  end

  module RuinEconomy
    HOSTILE_MARKUP = 2.0
    @in_fence = false

    # Strictly NO :LIFEORB anywhere — LIFEORB remains 100% exclusive to Kestrel K5 Secret Gauntlet!
    FENCE_STOCK = {
      :CRAGHOLM   => [:HYPERPOTION, :FULLHEAL, :REVIVE, :BLACKSLUDGE, :TOXICORB, :FLAMEORB, :EVIOLITE, :FOCUSSASH],
      :UNDERVEIL  => [:MAXPOTION, :FULLRESTORE, :MAXREVIVE, :WEAKNESSPOLICY, :ASSAULTVEST, :CHOICEBAND, :CHOICESPECS, :CHOICESCARF],
      :CROWNHAVEN => [:FULLRESTORE, :MAXREVIVE, :PPMAX, :WEAKNESSPOLICY, :ASSAULTVEST, :CHOICEBAND, :CHOICESPECS, :CHOICESCARF, :FOCUSSASH, :BOOSTERENERGY, :ABILITYPATCH]
    }

    def self.in_fence?
      return @in_fence ? true : false
    end

    def self.hostile_accord_pricing?
      return Prismfall.ruin_route? && !in_fence?
    end

    def self.stock_for(tier)
      return (FENCE_STOCK[tier.to_sym] || FENCE_STOCK[:CRAGHOLM]).dup
    end

    def self.open_fence(tier = :CRAGHOLM, speech = nil)
      items = stock_for(tier)
      @in_fence = true
      begin
        if defined?(pbPokemonMart)
          pbPokemonMart(items, speech || _INTL("Keep your voice down. Accord Marts doubled their prices on you — we take cash, no questions."))
        end
      ensure
        @in_fence = false
      end
      return items
    end
  end

  module RuinWorld
    KINGDOM_GAUNTLETS = [
      ["Ossaria",    :RG1_CRAGHOLM],
      ["Antumbra",   :RG2_GRAVENMOOR],
      ["Zenith",     :RG3_CROSSFIRE],
      ["Nadir",      :RG3_CROSSFIRE],
      ["Elowen",     :RG4_GLOAMWOOD],
      ["Ashkaar",    :RG5_GLASS_DUNES],
      ["Isenmar",    :RG5_GLASS_DUNES],
      ["Crownhaven", :RG6_EIGHTEEN_GATES]
    ]

    def self.fallen_kingdoms
      return KINGDOM_GAUNTLETS.select { |_name, gid| Prismfall.ruin_gauntlet_done?(gid) }.map(&:first)
    end

    def self.quest_header
      return "Seven Crowns, Zero Light" if Prismfall.ruin_route?
      return "The Hollow Mask" if Prismfall.ruin_act4?
      return "Eighteen Roads"
    end

    def self.status_summary
      fallen = fallen_kingdoms
      found, total = Prismfall::Ledger.ruin_progress
      return "#{quest_header} | Fallen: #{fallen.length}/8 (#{fallen.empty? ? 'none' : fallen.join(', ')}) | Ledger Graves: #{found}/#{total}"
    end
  end
end

# Hook map entry for dynamic Ruin tones
if defined?(EventHandlers)
  EventHandlers.add(:on_enter_map, :prismfall_ruin_atmosphere,
    proc { |_old_map_id|
      Prismfall::RuinAtmosphere.apply! rescue nil
    }
  )
end

# Hostile 2x Accord Mart markup during Full Act V Ruin Route (exempting Ruin Black-Market Fences)
if defined?(PokemonMartAdapter)
  class PokemonMartAdapter
    if !method_defined?(:__prismfall_ruin_getPrice)
      alias __prismfall_ruin_getPrice getPrice
      def getPrice(item, selling = false)
        price = __prismfall_ruin_getPrice(item, selling)
        if !selling && defined?(Prismfall::RuinEconomy) && Prismfall::RuinEconomy.hostile_accord_pricing?
          price = (price * Prismfall::RuinEconomy::HOSTILE_MARKUP).round
        end
        return price
      end
    end
  end
end

def pf_ruin_fence(tier = :CRAGHOLM, speech = nil)
  return Prismfall::RuinEconomy.open_fence(tier, speech)
end

def pf_ruin_status
  pbMessage(_INTL("{1}", Prismfall::RuinWorld.status_summary))
end
