#===============================================================================
# Prismfall Core - sounds the maps ask for that the game doesn't have
#
# The map audit (tools/audit/map_faults.py, 2026-12-14) found 39 sound effects
# the events play that aren't in Audio/, so the moment went silent: every
# "Heal party" (99 healers), "Item get" (an ME, played as an SE), "Door open",
# "Buzzer", Anim/ sounds named without their folder, a form's cry, and the
# custom PF_ stings that haven't been made yet. Essentials skips a missing file
# without a word, so nobody heard the gap.
#
# When a sound effect (or a BGS) is missing, this plays the nearest stock sound
# instead: the table first, then the same name in or out of Anim/, then a form
# cry's base cry. A file added later under the asked-for name always wins (the
# fallback is only tried when the file isn't there). Nothing changes for sounds
# that exist.
#===============================================================================
module Prismfall
  module SoundFallbacks
    # asked-for SE name => [folder, stock name]
    SE = {
      "Heal party"        => ["ME", "Pkmn healing"],
      "Item get"          => ["ME", "Item get"],
      "Switch"            => ["SE", "Anim/metal"],
      "Anim/Switch"       => ["SE", "Anim/metal"],
      "Anim/ShiftGear"    => ["SE", "Anim/metal"],
      "Door open"         => ["SE", "Door enter"],
      "Door close"        => ["SE", "Door exit"],
      "Exit"              => ["SE", "Door exit"],
      "Buzzer"            => ["SE", "GUI sel buzzer"],
      "Battle buzzer"     => ["SE", "GUI sel buzzer"],
      "Wind"              => ["SE", "Anim/Wind1"],
      "Bell"              => ["SE", "Anim/HealBell"],
      "Bell1"             => ["SE", "Anim/HealBell"],
      "Anim/Bell"         => ["SE", "Anim/HealBell"],
      "PF_Foundry_Bell"   => ["SE", "Anim/HealBell"],
      "PF_Bell_Break"     => ["SE", "Anim/Ice8"],
      "PF_Mask_Crack"     => ["SE", "Anim/Ice5"],
      "PF_Badge_Chord_18" => ["ME", "Badge get"],
      "Water drop"        => ["SE", "Anim/Water2"],
      "Anim/Dive"         => ["SE", "Anim/Water3"],
      "Anim/Rain"         => ["SE", "Anim/Water5"],
      "Anim/Steam"        => ["SE", "Anim/Smokescreen"],
      "Rock climb"        => ["SE", "Player jump"],
      "Strength"          => ["SE", "Strength push"],
      "Anim/Rock Smash"   => ["SE", "Rock Smash"],
      "Anim/Rock"         => ["SE", "Anim/rock1"],
      "Earthquake"        => ["SE", "Anim/Earth4"],
      "Anim/Scream"       => ["SE", "Anim/Uproar"],
      "Anim/EchoedVoice"  => ["SE", "Anim/Uproar"],
      "Anim/MetalClaw"    => ["SE", "Anim/Slash"],
      "Anim/Hypnosis"     => ["SE", "Anim/Confuse"],
      "Horse"             => ["SE", "Anim/Take Down"],
      # 2026-12-23: the new story asks for these. A phone never rang, and Ilana's and Zekrom's thunder was silent
      "Phone"             => ["SE", "Itemfinder"],
      "Anim/Thunderbolt"  => ["SE", "Anim/Thunder9"],
      "Anim/Thunder Wave" => ["SE", "Anim/Thunder4"],
      "Anim/Psychic"      => ["SE", "Anim/Psych Up"],
      "Anim/Blizzard"     => ["SE", "Anim/Ice8"],
      "Weather/Hail"      => ["SE", "Anim/Ice1"],
      "item_get"          => ["ME", "Item get"],
      "Heal"              => ["ME", "Pkmn healing"],
      "Potion"            => ["SE", "Use item in party"],
      "Anim/Barrier"      => ["SE", "Anim/Defense Curl"],
      "Anim/Bell1"        => ["SE", "Anim/HealBell"],
      "Anim/Darkness4"    => ["SE", "Anim/Darkness6"],
      "Anim/PRSFX- Future Sight2" => ["SE", "Anim/Psych Up"]
    }
    # asked-for BGS name => stock BGS (a loop), else nil to play nothing
    BGS = {
      "Anim/Wind1" => "Wind - Isenmar"
    }

    module_function

    def exists?(folder, name)
      return false if !name || name.empty?
      return FileTest.audio_exist?("Audio/#{folder}/#{name}") rescue false
    end

    # [folder, name] to play for a missing SE, or nil
    def for_se(name)
      return nil if exists?("SE", name)
      pick = SE[name]
      return pick if pick && exists?(pick[0], pick[1])
      alt = name.start_with?("Anim/") ? name.sub("Anim/", "") : "Anim/#{name}"
      return ["SE", alt] if exists?("SE", alt)
      if name =~ /\ACries\/(.+)_\d+\z/ && exists?("SE", "Cries/#{$1}")   # a form's cry: the base cry
        return ["SE", "Cries/#{$1}"]
      end
      return nil
    end

    def for_bgs(name)
      return nil if exists?("BGS", name)
      alt = BGS[name]
      return (alt && exists?("BGS", alt)) ? alt : nil
    end
  end
end

class Game_System
  if method_defined?(:se_play) && !method_defined?(:pf_fallback_se_play)
    alias pf_fallback_se_play se_play
    def se_play(se)
      se = RPG::AudioFile.new(se) if se.is_a?(String)
      if se && se.name && se.name != "" && (pick = Prismfall::SoundFallbacks.for_se(se.name))
        folder, name = pick
        if folder == "ME"
          return me_play(RPG::AudioFile.new(name, se.volume, se.pitch))
        end
        se = RPG::AudioFile.new(name, se.volume, se.pitch)
      end
      return pf_fallback_se_play(se)
    end
  end

  if method_defined?(:bgs_play) && !method_defined?(:pf_fallback_bgs_play)
    alias pf_fallback_bgs_play bgs_play
    def bgs_play(bgs)
      if bgs.is_a?(RPG::AudioFile) && bgs.name && bgs.name != "" && (alt = Prismfall::SoundFallbacks.for_bgs(bgs.name))
        bgs = RPG::AudioFile.new(alt, bgs.volume, bgs.pitch)
      end
      return pf_fallback_bgs_play(bgs)
    end
  end
end
