#===============================================================================
# STARLIGHT - the Starlight Arena: the summits above the weather on a clear
# night (the top of the Cloudstair, the Sovereign's Ascent, the roof of
# Stormwatch Spire, the Observers' Mesa). After Reborn's Starlight Arena, with
# the moves Rejuvenation added to it later.
#
# Stargazers read their strikes in the sky and creatures of the night strike
# out of it; light and moonlight carry further; the moves that pull on stars
# and on space itself hit hardest of all. Wishes come truer, rooms hold longer.
#
# It needs a CLEAR SKY. Any weather clouds the stars over, and every damage
# boost here stops until it passes (the heals, the rooms and the rest go on).
# Swallow the light (Black Hole Eclipse, Dark Void) and what is left is the
# NEW_MOON.
# Family: Magical.
#===============================================================================
FieldEffects.register(:STARLIGHT, (lambda do
  clear  = [:None]
  lights = [:AURORABEAM, :DAZZLINGGLEAM, :FLASHCANNON, :LUSTERPURGE, :LUMINACRASH, :MIRRORSHOT, :PHOTONGEYSER,
            :PRISMATICLASER, :SIGNALBEAM, :TECHNOBLAST, :SOLARBEAM]
  lunar  = [:MOONBLAST, :NIGHTDAZE, :NIGHTSLASH, :BLOODMOON]
  astral = [:SWIFT, :COMETPUNCH, :METEORMASH, :METEORBEAM, :METEORASSAULT, :DRACOMETEOR, :SPACIALREND,
            :HYPERSPACEHOLE, :HYPERSPACEFURY, :MOONGEISTBEAM, :SUNSTEELSTRIKE, :TACHYONCUTTER, :TERASTARSTORM,
            :BLACKHOLEECLIPSE]
  named  = lights + lunar + astral + [:DOOMDESIRE]
  # A boost that needs the stars: it applies under a clear sky only.
  sky = lambda { |rule| rule.merge(:in_weather => clear) }
  {
    :name          => "Starlight Arena",
    :backdrop      => "field_starlight",
    :family        => :magical,
    :intro_message => "Starlight fills the battlefield.",
    :description   => "A summit above the weather on a clear night. Stargazers and creatures of the night draw on the sky, light and moonlight carry further, and the moves that pull on the stars themselves hit hardest. Any weather clouds it over.",
    :notes         => ["It needs a clear sky: while any weather is up the stars are hidden and none of the damage boosts below apply.",
                       "Psychic x1.5, Dark x1.5, Fairy x1.3. A move named below takes its own boost instead of its type's.",
                       "Stars and space x2: Swift, Comet Punch, Meteor Mash, Meteor Beam, Meteor Assault, Draco Meteor, Spacial Rend, Hyperspace Hole, Hyperspace Fury, Moongeist Beam, Sunsteel Strike, Tachyon Cutter, Tera Starstorm, Black Hole Eclipse. Doom Desire x2 (a star falls).",
                       "Light x1.5: Aurora Beam, Dazzling Gleam, Flash Cannon, Luster Purge, Lumina Crash, Mirror Shot, Photon Geyser, Prismatic Laser, Signal Beam, Techno Blast, Solar Beam. Moonlight x1.5: Moonblast, Night Daze, Night Slash, Blood Moon.",
                       "Solar Beam and Solar Blade gather starlight in place of sunlight: they are also Fairy type.",
                       "Wish heals 3/4 HP. Moonlight heals 3/4 HP under a clear sky. Lunar Blessing heals 1/2 HP. Healing Wish and Lunar Dance also give the Pokemon that comes in +1 Attack and +1 Sp. Atk.",
                       "Cosmic Power raises both defenses two stages. Flash drops accuracy one stage more. Under a clear sky Geomancy needs no charge turn.",
                       "Trick Room, Magic Room and Wonder Room last 3 turns longer. Aurora Veil works without hail.",
                       "Marvel Scale is always active. Illuminate +1 Sp. Atk on entry. Victory Star: all its attacks x1.5 under a clear sky. Shadow Shield takes 25% less from super-effective hits.",
                       "Black Hole Eclipse or Dark Void swallows the light -> New Moon.",
                       "Magical Seed: +1 Sp. Atk and a Wish."],
    :nature_power  => :MOONBLAST,
    :camouflage    => :DARK,
    :secret_power  => 3,
    :activate_abilities => [:MARVELSCALE],
    :damage_mods   => [
      sky.call(:moves => astral, :mult => 2.0, :message => "{1} pulled its {2} down out of the stars!"),
      sky.call(:moves => [:DOOMDESIRE], :mult => 2.0, :message => "A star fell where {1} had wished it!"),
      sky.call(:moves => lights, :mult => 1.5, :message => "{2} shone like one more star in the sky!"),
      sky.call(:moves => lunar, :mult => 1.5, :message => "{1} called the moonlight down!"),
      sky.call(:types => [:PSYCHIC], :not_moves => named, :category => :damaging, :mult => 1.5,
               :message => "{1} read its strike in the stars!"),
      sky.call(:types => [:DARK], :not_moves => named, :category => :damaging, :mult => 1.5,
               :message => "{1} struck out of the night sky!"),
      sky.call(:types => [:FAIRY], :not_moves => named, :category => :damaging, :mult => 1.3,
               :message => "{1} gathered the starlight into its attack!"),
      sky.call(:category => :damaging, :user => { :abilities => [:VICTORYSTAR] }, :mult => 1.5),
      { :category => :damaging, :target => { :abilities => [:SHADOWSHIELD] }, :mult => 0.75,
        :condition => proc { |battle, user, target, move, type|
          target && target.damageState && Effectiveness.super_effective?(target.damageState.typeMod)
        } }
    ],
    :extra_types   => [
      { :moves => [:SOLARBEAM, :SOLARBLADE], :add => :FAIRY, :message => "{1} gathered starlight in place of the sun!" }
    ],
    :move_stat_boosts => [
      { :moves => [:COSMICPOWER], :user_stats => { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 },
        :message => "{1} drew on the whole of the night sky!" },
      { :moves => [:FLASH], :target_stats => { :ACCURACY => -1 }, :message => "{1} flashed like a star gone nova!" }
    ],
    :effect_durations => { :TRICKROOM  => [3, "The turning sky will hold the room for longer!"],
                           :MAGICROOM  => [3, "The turning sky will hold the room for longer!"],
                           :WONDERROOM => [3, "The turning sky will hold the room for longer!"] },
    :weather_as    => [{ :moves => [:AURORAVEIL], :as => :Hail }],
    :on_entry      => [
      { :battlers => { :abilities => [:ILLUMINATE] }, :stats => { :SPECIAL_ATTACK => 1 },
        :message => "{1} shone back at the stars!" },
      # The Pokemon that comes in on a Healing Wish or a Lunar Dance (marked in :after_move below).
      { :proc => proc { |battle, battler; marks|
          marks = FieldEffects.state(battle)[:star_wish]
          next false if !marks || !marks.delete(battler.index)
          battle.pbDisplay(FieldEffects.format("{1} arrived on the wish of a falling star!", battler.pbThis))
          FieldEffects.apply_stat_changes(battler, { :ATTACK => 1, :SPECIAL_ATTACK => 1 }, battler)
          true
        } }
    ],
    :hooks         => {
      :after_move => proc { |battle, user, targets, move, _num_hits; pos, healed|
        next if !user || !move || user.lastMoveFailed
        case move.id
        when :WISH
          pos = battle.positions[user.index]
          if pos && pos.effects[PBEffects::Wish] == 2          # made this turn
            pos.effects[PBEffects::WishAmount] = (user.totalhp * 3 / 4.0).round
            battle.pbDisplay(FieldEffects.format("{1} wished on the brightest star in the sky!", user.pbThis))
          end
        when :MOONLIGHT
          if clear.include?(battle.pbWeather) && !user.fainted? && user.canHeal?
            user.pbRecoverHP([(user.totalhp / 4.0).round, 1].max)
            battle.pbDisplay(FieldEffects.format("{1} bathed in the light of the whole sky!", user.pbThis))
          end
        when :LUNARBLESSING
          healed = battle.allSameSideBattlers(user.index).select { |b| !b.fainted? && b.canHeal? }
          if !healed.empty?
            healed.each { |b| b.pbRecoverHP([(b.totalhp / 4.0).round, 1].max) }
            battle.pbDisplay(FieldEffects.format("The moon's blessing fell twice as bright!"))
          end
        when :HEALINGWISH, :LUNARDANCE
          (FieldEffects.state(battle)[:star_wish] ||= {})[user.index] = true if user.fainted?
        end
      },
      # Say so once when weather hides the stars, and once when the sky clears again.
      :end_of_round => proc { |battle; st, clouded|
        st = FieldEffects.state(battle)
        clouded = !clear.include?(battle.pbWeather)
        next if clouded == (st[:star_clouded] ? true : false)
        st[:star_clouded] = clouded
        if clouded
          battle.pbDisplay(FieldEffects.format("The weather has hidden the stars! Their light can't reach the battle."))
        else
          battle.pbDisplay(FieldEffects.format("The sky cleared! Starlight fills the battlefield again."))
        end
      }
    },
    :transitions   => [
      { :moves => [:BLACKHOLEECLIPSE], :to => :NEW_MOON,
        :message => "The light of every star was swallowed! Only a new moon is left." },
      { :moves => [:DARKVOID], :even_if_failed => true, :to => :NEW_MOON,
        :message => "The void drank the stars one by one! Only a new moon is left." }
    ],
    :seed => { :item => :MAGICALSEED, :stats => { :SPECIAL_ATTACK => 1 }, :effects => [:wish],
               :message => "{1}'s {2} opened under the stars!" }
  }
end).call)

module FieldEffects
  # True under the Starlight Arena's stars: the field is :STARLIGHT (or is being borrowed) and no weather hides them.
  def self.starlit?(battle)
    return false if !battle || !self.active?(battle)
    return false if self.current(battle) != :STARLIGHT && !Array(self.borrowed_fields(battle)).include?(:STARLIGHT)
    return battle.pbWeather == :None
  end
end

#===============================================================================
# Geomancy under the stars: it charges and releases in the same turn, as with a
# Power Herb (which it keeps).
#===============================================================================
if defined?(Battle::Move::TwoTurnAttackRaiseUserSpAtkSpDefSpd2)   # not in the pure-data loaders (tools/gen_fields_md.rb)
  class Battle::Move::TwoTurnAttackRaiseUserSpAtkSpDefSpd2
    alias prismfall_starlight_pbIsChargingTurn? pbIsChargingTurn?
    def pbIsChargingTurn?(user)
      ret = prismfall_starlight_pbIsChargingTurn?(user)
      @fe_starlit = false
      if ret && @chargingTurn && !@powerHerb && FieldEffects.starlit?(@battle)
        @damagingTurn = true
        @fe_starlit   = true
        ret = false
      end
      return ret
    end

    alias prismfall_starlight_pbQuickChargingMove pbQuickChargingMove
    def pbQuickChargingMove(user, targets)
      prismfall_starlight_pbQuickChargingMove(user, targets)
      return if !@fe_starlit
      @battle.pbDisplay(FieldEffects.format("The stars poured their power straight into {1}!", user.pbThis))
    end
  end
end
