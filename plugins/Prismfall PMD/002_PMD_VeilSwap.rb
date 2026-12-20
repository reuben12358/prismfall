#===============================================================================
# Prismfall PMD - 002 Veil-Gate Transformation & S-Rank Rental Graduation
#-------------------------------------------------------------------------------
# Crash-safe Pokémon-only Veil-Gate:
#   * Entering Fernveil (Map 530) NEVER mutates $player.party! The player's
#     human Pokémon stay safely outside the Veil while Scene_PMDDungeon &
#     Fernveil services read PrismfallPMD.rental_party directly.
#   * Swaps the player's overworld sprite to Followers/<HERO_SPECIES> (if
#     present) while inside Maps 530 & 531, and cleanly restores the player's
#     human overworld sprite when stepping back out to Gossamer Wood (524) or
#     teleporting/flying out!
#   * S-Rank Graduation (Act V Start): transfers BOTH the Quiz Hero AND Baby
#     Ninja Partner permanently into $player.party / PC Box with all EVs,
#     levels, and moves intact!
#===============================================================================
module PrismfallPMD
  module_function

  def follower_charset_for(species)
    sp = species.to_s.upcase
    cand = "Followers/#{sp}"
    return cand if defined?(pbResolveBitmap) && pbResolveBitmap("Graphics/Characters/#{cand}")
    return nil
  end

  def apply_veil_sprite!
    return if !$game_player || !has_rentals?
    hero = rental_party[0]
    return if !hero
    charset = follower_charset_for(hero.species)
    return if !charset
    state[:saved_char] ||= $game_player.character_name.to_s
    $game_player.set_character_name(charset) if $game_player.respond_to?(:set_character_name)
    $game_player.character_name = charset if $game_player.respond_to?(:character_name=)
  rescue StandardError
    nil
  end

  def restore_human_sprite!
    return if !$game_player
    saved = state[:saved_char]
    if saved && !saved.empty?
      $game_player.character_name = saved if $game_player.respond_to?(:character_name=)
      state[:saved_char] = nil
    elsif defined?(pbGetPlayerCharset) && $player
      cs = pbGetPlayerCharset(:walk) rescue nil
      $game_player.character_name = cs if cs && $game_player.respond_to?(:character_name=)
    end
  rescue StandardError
    nil
  end

  # Called upon entering Fernveil (Map 530) from Gossamer Wood (524)
  def enter_fernveil!
    if !has_rentals?
      ok = run_onboarding_quiz!
      return false if !ok
    end
    state[:active] = true
    apply_veil_sprite!
    return true
  end

  # Called when exiting Fernveil back to Gossamer Wood (or any non-Fernveil map)
  def exit_fernveil!
    return if !state[:active]
    state[:active] = false
    restore_human_sprite!
  end

  # Permanent Act V S-Rank Reward: Rental Hero & Baby Ninja Partner join the real team!
  def graduate_rentals!
    return false if graduated? || !has_rentals?
    added = []
    rental_party.each do |pkmn|
      next if !pkmn
      copy = pkmn.clone rescue pkmn
      copy.heal if copy.respond_to?(:heal)
      if defined?(pbAddPokemonSilent)
        pbAddPokemonSilent(copy)
      elsif $player && $player.respond_to?(:party) && $player.party.is_a?(Array)
        $player.party << copy
      end
      added << copy.name
    end
    state[:graduated] = true
    state[:rank] = [rank_index, 5].max
    state[:cleared_ranks] |= [:S]
    if defined?(pbMessage) && !added.empty?
      pbMessage(_INTL("The Veil of Leaves parts into a living doorway!"))
      pbMessage(_INTL("{1} and {2} tightened their leaf scarves and permanently joined your team!",
                      added[0], added[1] || "your partner"))
    end
    return true
  end
end

# Automatic safety net: restore human sprite if player flies, teleports, or blacks out off Maps 530/531!
if defined?(EventHandlers)
  EventHandlers.add(:on_enter_map, :prismfall_pmd_veil_guard,
    proc { |_old_map_id|
      next if !$game_map
      if PrismfallPMD::HUB_MAPS.include?($game_map.map_id)
        PrismfallPMD.apply_veil_sprite! if PrismfallPMD.active?
      elsif PrismfallPMD.active?
        PrismfallPMD.exit_fernveil!
      end
    }
  )
end
