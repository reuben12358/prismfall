#===============================================================================
# Prismfall Core - 038 Ruin Route Gauntlet Engine (P3 "Seven Crowns, Zero Light")
#-------------------------------------------------------------------------------
# Runs the seven multi-battle Ruin Gauntlets across Altered Act IV ("The Hollow
# Mask", S194) and Full Act V Ruin Route ("Seven Crowns, Zero Light", S193):
#   Act IV: :RG1_CRAGHOLM, :RG2_GRAVENMOOR, :RG3_CROSSFIRE
#   Act V:  :RG4_GLOAMWOOD, :RG5_GLASS_DUNES, :RG6_EIGHTEEN_GATES, :RG7_FINAL_CROWN
#
# Supports per-bout fields/stages, Inverse overlay, noBagItems lock, double
# trainer alliances, multi-bar legendary bosses, partial-heal (50% HP+PP) or
# full-heal checkpoints, Kestrel high-bond heartbreak dialogue, and clean wipe
# recovery without soft-locking.
#===============================================================================
module Prismfall
  module RuinGauntlets
    GAUNTLETS = {
      #-------------------------------------------------------------------------
      # ALTERED ACT IV ("The Hollow Mask", S194) — 3 Gauntlets
      #-------------------------------------------------------------------------
      :RG1_CRAGHOLM => {
        :name  => "Cragholm Deep-Seam Collapse",
        :act   => 4,
        :intro => "The lift chains snap. Cragholm's miners form a barricade across the Deep Seams!",
        :clear => "Cragholm's seams fracture. Beneath Duneholt, Primordial Groudon wakes unchecked.",
        :bouts => [
          { :label => "Bout 1/4: Miners' Vanguard",
            :trainer => [:FOREMAN, "Garrett", 96], :field => :CRYSTAL_CAVERN, :no_bag => true },
          { :label => "Bout 2/4: Deep-Seam Foremen",
            :trainer => [:FOREMAN, "Maren", 96], :field => :CRYSTAL_CAVERN, :no_bag => true },
          { :label => "Bout 3/4: Warden Bastian Ore (Last Stand)",
            :pre   => "\\pf[BASTIAN,angry,,Bastian Ore]Bastian: You cut a deal with Kassan and locked my miners down here?! Over my dead steel!",
            :trainer => [:LEADER_BASTIAN, "Bastian", 96], :field => :DARK_CRYSTAL, :no_bag => true },
          { :label => "Bout 4/4: Unleashed Primordial Groudon",
            :heal  => :half,
            :pre   => "The Undersands split open in blinding magma! Primordial Groudon rises with no seal to hold it!",
            :boss  => :GROUDON_UNDERSANDS, :field => :DESERT, :no_bag => true }
        ]
      },

      :RG2_GRAVENMOOR => {
        :name  => "Gravenmoor Requiem Choir",
        :act   => 4,
        :intro => "The Requiem Bells crack! Antumbra's Synod rushes the nave to stop the Dead Phase breach!",
        :clear => "The last bell falls silent. Through the torn Veil, Distortion spills across Gravenmoor.",
        :bouts => [
          { :label => "Bout 1/3: Synod Bell-Ringers",
            :trainer => [:CANTOR, "Sera", 96], :field => :HOLLOW_CATHEDRAL, :no_bag => true },
          { :label => "Bout 2/3: Mourner's Choir",
            :trainer => [:EMBALMER, "Vane", 96], :field => :HOLLOW_CATHEDRAL, :no_bag => true },
          { :label => "Bout 3/3: Warden Ysolde (Broken Vow)",
            :pre   => "\\pf[YSOLDE,angry,,Ysolde Vance]Ysolde: I swore to keep the dead quiet. You just woke every ghost in Antumbra!",
            :trainer => [:LEADER_YSOLDE, "Ysolde", 96], :field => :HOLLOW_CATHEDRAL, :inverse => true, :no_bag => true }
        ]
      },

      :RG3_CROSSFIRE => {
        :name  => "Zenith-Nadir Crossfire",
        :act   => 4,
        :intro => "With both sides' codes leaked, Meridian drones and Nadir Sump Barons collide — and both turn on you!",
        :clear => "Cogsworth's grid bleeds black smoke into Underveil. Ahead lies Drowned Aurelia's Sun Court.",
        :bouts => [
          { :label => "Bout 1/4: Meridian Directorate Strike Squad",
            :trainer => [:MERIDIAN_DIRECTORATE, "Drax", 96], :field => :FACTORY, :no_bag => true },
          { :label => "Bout 2/4: Sump Baron Enforcers (Double)",
            :trainer => [:SUMP_BARON, "Mirella", 96], :field => :CORROSIVE_MIRE, :double => true, :no_bag => true },
          { :label => "Bout 3/4: Warden Magnus (Grid Lock)",
            :heal  => :half,
            :pre   => "\\pf[MAGNUS,angry,,Magnus Volkov]Magnus: You fed my telemetry straight to the Sump! You won't leave Cogsworth standing!",
            :trainer => [:LEADER_MAGNUS, "Magnus", 1], :field => :FACTORY, :no_bag => true },
          { :label => "Bout 4/4: Warden Nyx (Inverse Assassination)",
            :pre   => "\\pf[NYX,angry,,Nyx Veyra]Nyx: Two cities burning, and you haven't even broken a sweat. Let's invert the dark!",
            :trainer => [:LEADER_NYX, "Nyx", 1], :field => :NEW_MOON, :inverse => true, :no_bag => true }
        ]
      },

      #-------------------------------------------------------------------------
      # FULL ACT V RUIN ROUTE ("Seven Crowns, Zero Light", S193) — 4 Gauntlets
      #-------------------------------------------------------------------------
      :RG4_GLOAMWOOD => {
        :name  => "The Dying Fairy Tale",
        :act   => 5,
        :intro => "Elowen's borders seal behind you. Every Warden left standing in Gloamwood blocks the Bride Grove!",
        :clear => "The lantern-moths scatter into gray ash. Elowen's Evergreen Crown falls.",
        :bouts => [
          { :label => "Bout 1/4: Thornguard Phalanx (Double)",
            :trainer => [:THORNGUARD, "Rowe", 96], :field => :SILKWOOD, :double => true, :no_bag => true },
          { :label => "Bout 2/4: Warden Tamsin (Last Silk)",
            :pre   => "\\pf[TAMSIN,angry,,Tamsin Loom]Tamsin: You knew about my debt from Briarwick, and you used it to strangle the whole forest!",
            :trainer => [:LEADER_TAMSIN, "Tamsin", 96], :field => :SILKWOOD, :no_bag => true },
          { :label => "Bout 3/4: Juno & Ogerpon (Heartbreak Ambush)",
            :heal  => :half,
            :pre   => "\\pf[JUNO,crying,,Juno Hale]Juno: We walked out of Ferrow's Landing together! Look at me and tell me none of it was real!",
            :trainer => [:RIVAL_JUNO, "Juno", 96], :field => :FLOWER_GARDEN, :no_bag => true },
          { :label => "Bout 4/4: Warden Celestine (Inverted Fairy Tale)",
            :pre   => "\\pf[CELESTINE,sad,,Celestine Aubade]Celestine: I cannot tell a lie, traveler. I will lose today — and I will still stand between you and the forest.",
            :trainer => [:LEADER_CELESTINE, "Celestine", 1], :field => :FAIRY_TALE, :inverse => true, :no_bag => true }
        ]
      },

      :RG5_GLASS_DUNES => {
        :name  => "Dry Tide Collision",
        :act   => 5,
        :intro => "No armistice. Ashkaar and Isenmar collide across the Glass Dunes — until their Wardens unite to stop YOU!",
        :clear => "The Glass Dunes shatter into permanent Bleed. Both Ashkaar and Isenmar break on the sand.",
        :bouts => [
          { :label => "Bout 1/4: Ashkaar Pyre Vanguard",
            :trainer => [:ASHKAAR_OFFICER, "Bram", 96], :field => :VOLCANIC, :no_bag => true },
          { :label => "Bout 2/4: Isenmar Frost Wall",
            :trainer => [:ISENMAR_OFFICER, "Soren", 96], :field => :FROZEN_LAKE, :no_bag => true },
          { :label => "Bout 3/4: Sigrun & Marisol Emergency Alliance (Double)",
            :heal  => :half,
            :pre   => "\\pf[SIGRUN,angry,,Sigrun Ashfall]Sigrun: Put down the frost, Marisol — the real arsonist is right in front of us! Together!",
            :double_trainers => [[:LEADER_SIGRUN, "Sigrun", 1], [:LEADER_MARISOL, "Marisol", 96]],
            :field => :GLASS_DUNES, :no_bag => true },
          { :label => "Bout 4/4: Dual-Legend Bleed Clash",
            :heal  => :half,
            :pre   => "Fire and sea detonate over the Dunes! Primal Kyogre surges out of the fractured Bleed!",
            :boss  => :KYOGRE_GLASS_DUNES, :field => :BLEED, :no_bag => true }
        ]
      },

      :RG6_EIGHTEEN_GATES => {
        :name  => "The Gate of Heroes",
        :act   => 5,
        :intro => "The Festival is cancelled. Martial horns sound across Crownhaven as the last heroes bar the Eighteen Gates!",
        :clear => "The Eighteen Gates stand open in silence. Only the Temple-Arena remains.",
        :bouts => [
          { :label => "Bout 1/4: Crownhaven Wardguard Line (Double)",
            :trainer => [:WARDGUARD, "Vanguard", 96], :field => :COLOSSEUM, :double => true, :no_bag => true },
          { :label => "Bout 2/4: Pageant Master Dorian (Defiant Encore)",
            :pre   => "\\pf[DORIAN,angry,,Dorian Pell]Dorian: No curtain falls on my city while I still have a voice, darling! Standing ovation — fight!",
            :trainer => [:LEADER_DORIAN, "Dorian", 96], :field => [:GRAND_STAGE, 3], :no_bag => true },
          { :label => "Bout 3/4: Veteran Kaito (No Mercy — Mega Lucario)",
            :heal  => :half,
            :pre   => "\\pf[KAITO,angry,,Kaito]Kaito: I put my veterans away for you in Ferrow's Landing. Never again. Face my real team!",
            :trainer => [:LEADER_KAITO, "Kaito", 96], :field => :COLOSSEUM, :no_bag => true },
          { :label => "Bout 4/4: Kestrel Vane — Hero's Last Stand",
            :heal  => :half,
            :pre_proc => proc {
              if Prismfall::Bonds.get(:KESTREL) >= 6
                pbMessage(_INTL("\\pf[KESTREL,crying,,Kestrel Vane]Kestrel: You were the one person who pulled me out of the dark... and now I have to stop you from burning the whole sky!"))
              else
                pbMessage(_INTL("\\pf[KESTREL,angry,,Kestrel Vane]Kestrel: Every crown you broke leads right here. If nobody else can stop you, I will!"))
              end
            },
            :kestrel_secret_ruin => true,
            :trainer => [:RIVAL_KESTREL, "Kestrel", 96], :field => :PRISM_ARENA, :no_bag => true }
        ]
      },

      :RG7_FINAL_CROWN => {
        :name  => "Throne of Zero Light",
        :act   => 5,
        :intro => "Inside the Temple-Arena, Sovereign Valen stands alone beneath eighteen cracked Plates.",
        :clear => "All eighteen Plates shatter into colorless light. Velmora's fate is decided.",
        :bouts => [
          { :label => "Stage 1/3: Broken Sovereign Valen",
            :pre   => "\\pf[VALEN,sad,,Sovereign Valen]Valen: Seven kingdoms in ashes... and you still walk onto my Ring. Then take the Crown from my hands!",
            :trainer => [:CHAMPION_VALEN, "Valen", 1], :field => :PRISM_ARENA, :no_bag => true },
          { :label => "Stage 2/3: Gilded King Aurelius",
            :heal  => :full,
            :skip_if => proc { Prismfall::Choices.get(:ruin_walk) == :reflection },
            :pre   => "\\pf[AURELIUS,smug,,Gilded King Aurelius]Aurelius: Refusing even my throne? Magnificent! Three hundred years, and at last a challenger worth standing up for!",
            :trainer => [:GILDED_AURELIUS, "Aurelius", 0], :field => :PRISM_ARENA, :inverse => true, :no_bag => true },
          { :label => "Stage 3/3: Judgment Arceus (7-Bar Finale)",
            :heal  => :half,
            :pre   => "The Ring breaks! Judgment Arceus descends into the inverted sky!",
            :arceus_judgment => true, :no_bag => true }
        ]
      }
    }

    def self.partial_heal_party(fraction = 0.5)
      return if !$player || !$player.party
      $player.party.each do |pkmn|
        next if !pkmn || pkmn.egg?
        pkmn.status = :NONE
        pkmn.statusCount = 0
        if pkmn.hp <= 0
          pkmn.hp = [(pkmn.totalhp * fraction).round, 1].max
        else
          pkmn.hp = [pkmn.hp + (pkmn.totalhp * fraction).round, pkmn.totalhp].min
        end
        pkmn.moves.each do |m|
          next if !m
          m.pp = [m.pp + (m.total_pp * fraction).ceil, m.total_pp].min
        end
      end
    end

    def self.apply_bout_rules(bout)
      setBattleRule("canLose")
      setBattleRule("noBagItems") if bout[:no_bag]
      setBattleRule("double") if bout[:double]
      setBattleRule("inverse") if bout[:inverse]
      if bout[:field] && defined?(FieldEffects)
        if bout[:field].is_a?(Array)
          setBattleRule("field", bout[:field][0])
          setBattleRule("fieldStage", bout[:field][1]) if bout[:field][1]
        else
          setBattleRule("field", bout[:field])
        end
      end
    end

    def self.run_bout(bout)
      return true if bout[:skip_if] && bout[:skip_if].call
      if bout[:heal] == :full && $player
        $player.heal_party
        pbMessage(_INTL("Your team catches its breath before the next clash!"))
      elsif bout[:heal] == :half
        partial_heal_party(0.5)
        pbMessage(_INTL("Half-time lull in the storm — your team recovers half its strength!"))
      end
      pbMessage(_INTL("{1}", bout[:label])) if bout[:label]
      if bout[:pre_proc]
        bout[:pre_proc].call
      elsif bout[:pre]
        pbMessage(_INTL("{1}", bout[:pre]))
      end
      if bout[:kestrel_secret_ruin] && defined?(Prismfall::KestrelMemoryGauntlet) &&
         Prismfall::KestrelMemoryGauntlet.eligible_for_secret_fight?(route: :ruin)
        return Prismfall::KestrelMemoryGauntlet.run(route: :ruin) ? true : false
      end
      apply_bout_rules(bout)
      if bout[:arceus_judgment]
        if defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:arceus_battle)
          res = Prismfall::Bosses.arceus_battle
          return (res == 1 || res == 4 || res == true)
        end
        return true
      elsif bout[:boss]
        res = Prismfall::Bosses.wild_battle(bout[:boss])
        return (res == 1 || res == 4 || res == true)
      elsif bout[:double_trainers]
        t1, t2 = bout[:double_trainers]
        return TrainerBattle.start(t1, t2) ? true : false
      elsif bout[:trainer]
        t = bout[:trainer]
        return TrainerBattle.start(t[0], t[1], t[2] || 0) ? true : false
      end
      return true
    end

    def self.run(id, heal_after: true)
      id = id.to_sym
      g = for_story(id)                                   # Core 078: the new story leaves the old cast out
      return false if !g
      pbMessage(_INTL("{1}", g[:intro])) if g[:intro]
      g[:bouts].each do |bout|
        won = run_bout(bout)
        if !won
          $player.heal_party if $player
          pbMessage(_INTL("The {1} gauntlet broke your advance. Regroup and try again.", g[:name]))
          return false
        end
      end
      $player.heal_party if heal_after && $player
      Prismfall.mark_ruin_gauntlet_done!(id)
      pbMessage(_INTL("{1}", g[:clear])) if g[:clear]
      return true
    end

    def self.act4_all_done?
      return [:RG1_CRAGHOLM, :RG2_GRAVENMOOR, :RG3_CROSSFIRE].all? { |id| Prismfall.ruin_gauntlet_done?(id) }
    end

    def self.act5_all_done?
      return [:RG4_GLOAMWOOD, :RG5_GLASS_DUNES, :RG6_EIGHTEEN_GATES, :RG7_FINAL_CROWN].all? { |id| Prismfall.ruin_gauntlet_done?(id) }
    end
  end
end

def pf_ruin_gauntlet(id)
  return Prismfall::RuinGauntlets.run(id)
end
