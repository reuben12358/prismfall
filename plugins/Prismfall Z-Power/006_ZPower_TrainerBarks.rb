#===============================================================================
# Prismfall Z-Power - more trainer barks, through 005's PrismfallSpeech.
#-------------------------------------------------------------------------------
# BARKS keys: [trainer type, name] (every version) or [trainer type, name, version].
#   :sendout => { :SPECIES => line, [:SP1, :SP2] => line }   the first time that
#               species (or any species of the array) enters; an array key
#               speaks once for the whole group
#   :ace_low => line   at the end of a round, when the trainer's last Pokemon is
#               below a third of its HP
#   :round1  => line   at the end of the first round
# A line is a String or an Array of Strings. Each line speaks once per battle.
#===============================================================================
module PrismfallSpeech
  BARKS = {
    # Chapter 6 (story/25_SCRIPT_CH6.md): Gym 5, "(When her ace enters:)" - her Claydol, nicknamed Effigy.
    [:LEADER_SAHAR, "Sahar"] => { :sendout => { :CLAYDOL => "Effigy. We've dug up older things than this one." } },
    # Chapter 4 (story/23_SCRIPT_CH4.md): K2 on Gullcry Cliffs, "(When Honedge enters:)" (versions 20-22, Hard
    # 120-122, Casual 220-222), and Gym 3, "(When her ace enters:)", her Gyarados nicknamed Lucky.
    [:RIVAL_KESTREL, "Kestrel", 20]  => { :sendout => { :HONEDGE => "Go on, Morwen. Show them how she held a line." } },
    [:RIVAL_KESTREL, "Kestrel", 21]  => { :sendout => { :HONEDGE => "Go on, Morwen. Show them how she held a line." } },
    [:RIVAL_KESTREL, "Kestrel", 22]  => { :sendout => { :HONEDGE => "Go on, Morwen. Show them how she held a line." } },
    [:RIVAL_KESTREL, "Kestrel", 120] => { :sendout => { :HONEDGE => "Go on, Morwen. Show them how she held a line." } },
    [:RIVAL_KESTREL, "Kestrel", 121] => { :sendout => { :HONEDGE => "Go on, Morwen. Show them how she held a line." } },
    [:RIVAL_KESTREL, "Kestrel", 122] => { :sendout => { :HONEDGE => "Go on, Morwen. Show them how she held a line." } },
    [:RIVAL_KESTREL, "Kestrel", 220] => { :sendout => { :HONEDGE => "Go on, Morwen. Show them how she held a line." } },
    [:RIVAL_KESTREL, "Kestrel", 221] => { :sendout => { :HONEDGE => "Go on, Morwen. Show them how she held a line." } },
    [:RIVAL_KESTREL, "Kestrel", 222] => { :sendout => { :HONEDGE => "Go on, Morwen. Show them how she held a line." } },
    [:LEADER_MARISOL, "Marisol", 0]   => { :sendout => { :GYARADOS => "Up you come, Lucky! They laughed at you on the docks too!" } },
    [:LEADER_MARISOL, "Marisol", 100] => { :sendout => { :GYARADOS => "Up you come, Lucky! They laughed at you on the docks too!" } },
    [:LEADER_MARISOL, "Marisol", 200] => { :sendout => { :GYARADOS => "Up you come, Lucky! They laughed at you on the docks too!" } },
    # K3 on the Marrow Road: "(When Honedge's line enters, now a Doublade:)". K3 only (versions 30-32, Hard 130-132,
    # Casual 230-232); K4 carries a Doublade too and has its own lines.
    [:RIVAL_KESTREL, "Kestrel", 30]  => { :sendout => { :DOUBLADE => "Both blades, Morwen. Both." } },
    [:RIVAL_KESTREL, "Kestrel", 31]  => { :sendout => { :DOUBLADE => "Both blades, Morwen. Both." } },
    [:RIVAL_KESTREL, "Kestrel", 32]  => { :sendout => { :DOUBLADE => "Both blades, Morwen. Both." } },
    [:RIVAL_KESTREL, "Kestrel", 130] => { :sendout => { :DOUBLADE => "Both blades, Morwen. Both." } },
    [:RIVAL_KESTREL, "Kestrel", 131] => { :sendout => { :DOUBLADE => "Both blades, Morwen. Both." } },
    [:RIVAL_KESTREL, "Kestrel", 132] => { :sendout => { :DOUBLADE => "Both blades, Morwen. Both." } },
    [:RIVAL_KESTREL, "Kestrel", 230] => { :sendout => { :DOUBLADE => "Both blades, Morwen. Both." } },
    [:RIVAL_KESTREL, "Kestrel", 231] => { :sendout => { :DOUBLADE => "Both blades, Morwen. Both." } },
    [:RIVAL_KESTREL, "Kestrel", 232] => { :sendout => { :DOUBLADE => "Both blades, Morwen. Both." } },
    # Chapter 9 (story/27_SCRIPT_CH9.md): K4, the Ironreach Open final, "(When Scizor enters:)" and "(When his ace,
    # Doublade, enters:)" (versions 40-42, Hard 140-142, Casual 240-242); Gym 8, Kaito's ace Lucario "Memory".
    [:RIVAL_KESTREL, "Kestrel", 40]   => { :sendout => { :SCIZOR => "Cracked blade. Still cuts.", :DOUBLADE => "Both blades, Morwen. She's watching. I don't know who. Somebody." } },
    [:RIVAL_KESTREL, "Kestrel", 41]   => { :sendout => { :SCIZOR => "Cracked blade. Still cuts.", :DOUBLADE => "Both blades, Morwen. She's watching. I don't know who. Somebody." } },
    [:RIVAL_KESTREL, "Kestrel", 42]   => { :sendout => { :SCIZOR => "Cracked blade. Still cuts.", :DOUBLADE => "Both blades, Morwen. She's watching. I don't know who. Somebody." } },
    [:RIVAL_KESTREL, "Kestrel", 140]  => { :sendout => { :SCIZOR => "Cracked blade. Still cuts.", :DOUBLADE => "Both blades, Morwen. She's watching. I don't know who. Somebody." } },
    [:RIVAL_KESTREL, "Kestrel", 141]  => { :sendout => { :SCIZOR => "Cracked blade. Still cuts.", :DOUBLADE => "Both blades, Morwen. She's watching. I don't know who. Somebody." } },
    [:RIVAL_KESTREL, "Kestrel", 142]  => { :sendout => { :SCIZOR => "Cracked blade. Still cuts.", :DOUBLADE => "Both blades, Morwen. She's watching. I don't know who. Somebody." } },
    [:RIVAL_KESTREL, "Kestrel", 240]  => { :sendout => { :SCIZOR => "Cracked blade. Still cuts.", :DOUBLADE => "Both blades, Morwen. She's watching. I don't know who. Somebody." } },
    [:RIVAL_KESTREL, "Kestrel", 241]  => { :sendout => { :SCIZOR => "Cracked blade. Still cuts.", :DOUBLADE => "Both blades, Morwen. She's watching. I don't know who. Somebody." } },
    [:RIVAL_KESTREL, "Kestrel", 242]  => { :sendout => { :SCIZOR => "Cracked blade. Still cuts.", :DOUBLADE => "Both blades, Morwen. She's watching. I don't know who. Somebody." } },
    [:LEADER_KAITO, "Kaito", 0]    => { :sendout => { :SAWK => "Steady breath. Show me how you answer a fist.", :LUCARIO => "Memory. It remembers for me." } },
    [:LEADER_KAITO, "Kaito", 100]  => { :sendout => { :SAWK => "Steady breath. Show me how you answer a fist.", :LUCARIO => "Memory. It remembers for me." } },
    [:LEADER_KAITO, "Kaito", 200]  => { :sendout => { :SAWK => "Steady breath. Show me how you answer a fist.", :LUCARIO => "Memory. It remembers for me." } },
    [:LEADER_KAITO, "Kaito", 92]   => { :sendout => { :LUCARIO => "Memory. It remembers for me — all the way from Ferrow's Landing." } },
    # Chapter 9/10: Juno J3 mid-battle barks.
    [:RIVAL_JUNO, "Juno", 30]  => { :sendout => { :LILLIGANT => "I kept the petals from the road. Watch them bloom!" }, :ace_low => "Hold on — just one more turn! I'm not done!" },
    [:RIVAL_JUNO, "Juno", 31]  => { :sendout => { :LILLIGANT => "I kept the petals from the road. Watch them bloom!" }, :ace_low => "Hold on — just one more turn! I'm not done!" },
    [:RIVAL_JUNO, "Juno", 32]  => { :sendout => { :LILLIGANT => "I kept the petals from the road. Watch them bloom!" }, :ace_low => "Hold on — just one more turn! I'm not done!" },
    [:RIVAL_JUNO, "Juno", 130] => { :sendout => { :LILLIGANT => "I kept the petals from the road. Watch them bloom!" }, :ace_low => "Hold on — just one more turn! I'm not done!" },
    [:RIVAL_JUNO, "Juno", 131] => { :sendout => { :LILLIGANT => "I kept the petals from the road. Watch them bloom!" }, :ace_low => "Hold on — just one more turn! I'm not done!" },
    [:RIVAL_JUNO, "Juno", 132] => { :sendout => { :LILLIGANT => "I kept the petals from the road. Watch them bloom!" }, :ace_low => "Hold on — just one more turn! I'm not done!" },
    [:RIVAL_JUNO, "Juno", 230] => { :sendout => { :LILLIGANT => "I kept the petals from the road. Watch them bloom!" }, :ace_low => "Hold on — just one more turn! I'm not done!" },
    [:RIVAL_JUNO, "Juno", 231] => { :sendout => { :LILLIGANT => "I kept the petals from the road. Watch them bloom!" }, :ace_low => "Hold on — just one more turn! I'm not done!" },
    [:RIVAL_JUNO, "Juno", 232] => { :sendout => { :LILLIGANT => "I kept the petals from the road. Watch them bloom!" }, :ace_low => "Hold on — just one more turn! I'm not done!" },
    # Chapter 12 (story/31_SCRIPT_CH12.md): Gym 11, "(Her last Pokemon, Corviknight 'Taxi':)", and K5 in the Dead-Letter
    # Archive, "(Mid-battle, Aegislash 'Morwen':)" (versions 50-52, Hard 150-152, Casual 250-252).
    [:LEADER_ODESSA, "Odessa", 0]   => { :sendout => { :CORVIKNIGHT => "Taxi. Take us home." } },
    [:LEADER_ODESSA, "Odessa", 100] => { :sendout => { :CORVIKNIGHT => "Taxi. Take us home." } },
    [:LEADER_ODESSA, "Odessa", 200] => { :sendout => { :CORVIKNIGHT => "Taxi. Take us home." } },
    [:RIVAL_KESTREL, "Kestrel", 50]  => { :sendout => { :AEGISLASH => "I named her after the only person who never lied to me." } },
    [:RIVAL_KESTREL, "Kestrel", 51]  => { :sendout => { :AEGISLASH => "I named her after the only person who never lied to me." } },
    [:RIVAL_KESTREL, "Kestrel", 52]  => { :sendout => { :AEGISLASH => "I named her after the only person who never lied to me." } },
    [:RIVAL_KESTREL, "Kestrel", 150] => { :sendout => { :AEGISLASH => "I named her after the only person who never lied to me." } },
    [:RIVAL_KESTREL, "Kestrel", 151] => { :sendout => { :AEGISLASH => "I named her after the only person who never lied to me." } },
    [:RIVAL_KESTREL, "Kestrel", 152] => { :sendout => { :AEGISLASH => "I named her after the only person who never lied to me." } },
    [:RIVAL_KESTREL, "Kestrel", 250] => { :sendout => { :AEGISLASH => "I named her after the only person who never lied to me." } },
    [:RIVAL_KESTREL, "Kestrel", 251] => { :sendout => { :AEGISLASH => "I named her after the only person who never lied to me." } },
    [:RIVAL_KESTREL, "Kestrel", 252] => { :sendout => { :AEGISLASH => "I named her after the only person who never lied to me." } },
    # Chapter 13 (story/32_SCRIPT_CH13.md): Gym 12, "(Her last Pokemon, Hatterene 'Hush':)" + field-change bark.
    [:LEADER_ILSA, "Ilsa", 0]   => { :sendout => { :HATTERENE => "Hush. They're loud. Quiet them." }, :field_change => "The glass slipped. Good — now I can hear myself think." },
    [:LEADER_ILSA, "Ilsa", 100] => { :sendout => { :HATTERENE => "Hush. They're loud. Quiet them." }, :field_change => "The glass slipped. Good — now I can hear myself think." },
    [:LEADER_ILSA, "Ilsa", 200] => { :sendout => { :HATTERENE => "Hush. They're loud. Quiet them." }, :field_change => "The glass slipped. Good — now I can hear myself think." },
    # Ruin Route R7, the Hijack: Gilded King Aurelius (story/42_SCRIPT_RUIN_KING.md). Gilgamesh's personality only
    # (Reuben 2026-11-24: no portals, no summoned weapons). "Mongrel" turns to delighted respect on Gilt's send-out and
    # is gone for good once Gilt is cornered (:ace_low), in his LoseText and after the battle.
    [:GILDED_AURELIUS, "Aurelius"] => {
      :sendout => {
        :GOLURK    => ["Witness the original, mongrel.",
                       "That corroded toy Voss dredged from the silt was merely dust on my doorstep."],
        :AEGISLASH => ["Every petty king since Aurelia sank has worn tin and called it regalia. Counterfeits, the lot of them.",
                       "Regalia. Remind this mongrel what royal steel looks like."],
        [:KYOGRE, :GROUDON] => ["Before I chained the sky, I collared the sea and the earth merely to tend my gardens!",
                                "Entertain me, mongrel. Let us see if you survive the Year of Two Weathers."],
        :REGIGIGAS => ["Even a sleeping titan rises when I snap my fingers.",
                       "I grant you five heartbeats, mongrel. Amuse me before Colossus wakes."],
        :GHOLDENGO => ["Hahaha! Well played, mongrel! You tore through my court and my titans without lowering your chin!",
                       "Then you have earned the full weight of Aurelia's vault. Gilt, Make It Rain!"]
      },
      :round1  => "Look up, mongrel. Even heaven's own laws bow backward in my court. Try not to trip on your own shadow.",
      :ace_low => ["Hahaha! Yes! That cold, unflinching glare: neither kneeling nor begging!",
                   "Strike harder, challenger! Show me the willpower that dares look a god in the eye!"]
    }
  }

  module_function

  def bark_row(trainer)
    return nil if !trainer
    type = (trainer.trainer_type rescue nil)
    name = (trainer.name rescue nil)
    return nil if !type || !name
    ver = (trainer.respond_to?(:version) ? trainer.version : nil)
    return (ver && BARKS[[type, name, ver]]) || BARKS[[type, name]]
  end

  # Speaks `line` for battler b's owner once per battle (keyed by tag).
  def bark(battle, b, tag, line)
    return false if !line
    t, idx = owner(battle, b)
    return false if !t
    done = (battle.instance_variable_get(:@prismfall_speech) || battle.instance_variable_set(:@prismfall_speech, {}))
    key = [idx, :bark, tag]
    return false if done[key]
    done[key] = true
    lines = (line.is_a?(Array) ? line : [line]).map { |l| _INTL(l) }
    scene = battle.scene
    if scene.respond_to?(:pbTrainerSpeak) && defined?(EliteBattle) && sprite?(t)
      scene.pbTrainerSpeak(lines.map(&:dup), nil, idx)
    else
      lines.each { |l| battle.pbDisplayPaused(_INTL("{1}: {2}", t.name, l)) }
    end
    EventHandlers.trigger(:prismfall_trainer_speech, battle, b, tag, lines)
    return true
  rescue StandardError => e
    PBDebug.log("[Prismfall barks] #{e.class}: #{e.message}") if defined?(PBDebug)
    return false
  end

  def on_sendout(battle, b)
    t, _idx = owner(battle, b)
    row = bark_row(t)
    return if !row || !row[:sendout]
    row[:sendout].each do |key, line|
      next if !Array(key).include?(b.species)
      bark(battle, b, [:sendout, key], line)
    end
  end

  def on_field_change(battle, old_id, new_id)
    return if !battle || !battle.opponent || old_id == new_id || old_id == :NONE
    battle.allOtherSideBattlers(0).each do |b|
      next if !b || b.fainted?
      t, _idx = owner(battle, b)
      row = bark_row(t)
      next if !row || !row[:field_change]
      bark(battle, b, :field_change, row[:field_change])
    end
  end

  def on_round_end(battle)
    return if !battle.opponent
    battle.allOtherSideBattlers(0).each do |b|
      next if !b || b.fainted?
      t, idx = owner(battle, b)
      row = bark_row(t)
      next if !row
      bark(battle, b, :round1, row[:round1]) if row[:round1] && battle.turnCount <= 1
      next if !row[:ace_low] || b.hp * 3 >= b.totalhp
      party = battle.pbParty(b.index).select.with_index { |_p, i| battle.pbGetOwnerIndexFromPartyIndex(b.index, i) == idx }
      next if party.count { |p| p && p.able? } > 1
      bark(battle, b, :ace_low, row[:ace_low])
    end
  end
end

EventHandlers.add(:prismfall_field_changed, :prismfall_barks_field_change,
  proc { |battle, old_id, new_id| PrismfallSpeech.on_field_change(battle, old_id, new_id) }
)

class Battle
  alias prismfall_barks_pbOnBattlerEnteringBattle pbOnBattlerEnteringBattle unless method_defined?(:prismfall_barks_pbOnBattlerEnteringBattle)
  def pbOnBattlerEnteringBattle(battler_index, skip_event_reset = false)
    ret = prismfall_barks_pbOnBattlerEnteringBattle(battler_index, skip_event_reset)
    Array(battler_index).flatten.each do |i|
      b = @battlers[i]
      PrismfallSpeech.on_sendout(self, b) if b && !b.fainted? && b.opposes?
    end
    return ret
  end

  alias prismfall_barks_pbEndOfRoundPhase pbEndOfRoundPhase unless method_defined?(:prismfall_barks_pbEndOfRoundPhase)
  def pbEndOfRoundPhase
    ret = prismfall_barks_pbEndOfRoundPhase
    PrismfallSpeech.on_round_end(self) if !@decision || @decision == 0
    return ret
  end
end
