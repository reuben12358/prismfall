#===============================================================================
# Prismfall Bosses - 128 Boss Wave & Story Ace Voice Layer (Gemini, 2026-12-21)
#-------------------------------------------------------------------------------
# Loaded after 126_Boss_StoryAces.rb and 127_Boss_Wave.rb.
# Uses Prismfall::Bosses.dress (text-only API) so regenerating 127 never loses
# our nicknames, intros, or shield-break lines.
#
# Harness contract preserved:
#   - Every WAVE_C* :break_message retains "shrugs off the blow" (run_boss_wave.rb)
#   - Every STORY_ACE_* :break_message retains "shield shattered" (run_warden_sigils.rb)
#   - Clean commas/colons/periods (no em-dashes; RMXP bitmap font renders '--')
#===============================================================================

return unless defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:dress)

WAVE_TEXT = {
  # ---- Act I (Chapters 1-4) --------------------------------------------------
  :WAVE_C01_SQUAWKABILLY => {
    :nickname      => "Cliff-Crest Squawkabilly",
    :intro         => ["The Cliff-Crest Squawkabilly drops from a chalk ledge, screaming to claim the whole rootway!"],
    :break_message => "{1} shrugs off the blow! Its crest flares wide and its shriek rattles the limestone!"
  },
  :WAVE_C01_KRICKETUNE => {
    :nickname      => "Velmoran Kricketune",
    :intro         => ["The Velmoran Kricketune draws its forelegs across its brass carapace, filling the burrow with a razor-sharp chord!"],
    :break_message => "{1} shrugs off the blow! A defiant, metallic trill echoes off every damp wall!"
  },
  :WAVE_C01_FIDOUGH => {
    :nickname      => "Hearth-Root Fidough",
    :intro         => ["A stout, golden-crusted Fidough plants its paws across the tunnel mouth, guarding a hidden cache of berries!"],
    :break_message => "{1} shrugs off the blow! Warm, yeast-sweet mist puffs from its cheeks and steadies its stance!"
  },
  :WAVE_C01_SKWOVET => {
    :nickname      => "Hoard-Lord Skwovet",
    :intro         => ["The Hoard-Lord Skwovet tumbles off its mountain of cracked acorns, cheeks bulging and tail bristling!"],
    :break_message => "{1} shrugs off the blow! It crams another pawful of wild berries into its jaw and lunges back!"
  },
  :WAVE_C02_VOLCARONA => {
    :nickname      => "Sun-Loom Volcarona",
    :intro         => ["Burning scales drift through the silk canopy! The Sun-Loom Volcarona unfurls six blazing wings!"],
    :break_message => "{1} shrugs off the blow! Heat-haze ripples across the gossamer boughs as its embers flare white-hot!"
  },
  :WAVE_C02_DACHSBUN => {
    :nickname      => "Fernhole Dachsbun",
    :intro         => ["A scent of warm spice cuts through the wet ferns as the Fernhole Dachsbun bounds forward to defend its den!"],
    :break_message => "{1} shrugs off the blow! Its crusted hide hardens under a sudden veil of fragrant mist!"
  },
  :WAVE_C02_GREEDENT => {
    :nickname      => "Grotto-King Greedent",
    :intro         => ["A fat, battle-scarred Greedent thumps its belly atop a mossy boulder, daring you to step closer!"],
    :break_message => "{1} shrugs off the blow! It shakes off the grit with a stubborn bark and braces its weight!"
  },
  :WAVE_C03_FLOATZEL => {
    :nickname      => "Riptide Floatzel",
    :intro         => ["Foam explodes from the tide-pool! The Riptide Floatzel coils its flotation sac and bars the grotto!"],
    :break_message => "{1} shrugs off the blow! Salt spray whips off its twin tails as it snaps into a lower crouch!"
  },
  :WAVE_C04_EELEKTROSS => {
    :nickname      => "Sluice-Coil Eelektross",
    :intro         => ["Arcing sparks crawl down the wet copper pipes! The Sluice-Coil Eelektross lunges from the dark sluice!"],
    :break_message => "{1} shrugs off the blow! Blue voltage crackles along its fins and jolts the iron grate beneath you!"
  },

  # ---- Act II (Chapters 5-8) -------------------------------------------------
  :WAVE_C05_SANDACONDA => {
    :nickname      => "Brass-Coil Sandaconda",
    :intro         => ["Sand cascades from the sandstone ceiling as the Brass-Coil Sandaconda unspools across the rootway!"],
    :break_message => "{1} shrugs off the blow! Pressurized grit erupts from its nostrils, hiding its coiled flanks!"
  },
  :WAVE_C06_COALOSSAL => {
    :nickname      => "Ossuary Coalossal",
    :intro         => ["Ancient kiln-embers roar back to life! The Ossuary Coalossal rises from a bed of blackened bone-ash!"],
    :break_message => "{1} shrugs off the blow! Its furnace-back flares crimson, showering hot cinders across the vault!"
  },
  :WAVE_C07_TOEDSCRUEL => {
    :nickname      => "Sump-Stalker Toedscruel",
    :intro         => ["Dozens of pale mycelial tendrils whip out of the sump! The Sump-Stalker Toedscruel charges upright!"],
    :break_message => "{1} shrugs off the blow! Spores burst from its pleated cap as its tendrils dig into the mire!"
  },
  :WAVE_C08_CENTISKORCH => {
    :nickname      => "Kiln-Back Centiskorch",
    :intro         => ["The basalt floor shimmers with heat! The Kiln-Back Centiskorch rears up, its belly-coils glowing like forge bars!"],
    :break_message => "{1} shrugs off the blow! Superheated steam hisses from its vents as it coils tighter!"
  },

  # ---- Act III (Chapters 9-12) -----------------------------------------------
  :WAVE_C09_GOGOAT => {
    :nickname      => "Briar-Horn Gogoat",
    :intro         => ["Hooves strike stone like drumbeats! The Briar-Horn Gogoat lowers its mossy antlers across the rootway!"],
    :break_message => "{1} shrugs off the blow! Its leafy mane bristles with fresh sap and stubborn mountain grit!"
  },
  :WAVE_C10_ARBOLIVA => {
    :nickname      => "Heartwood Arboliva",
    :intro         => ["Silver leaves whisper without a breeze. The Heartwood Arboliva spreads its boughs to test an intruder!"],
    :break_message => "{1} shrugs off the blow! Warm golden oil gleams across its branches as roots knit around its feet!"
  },
  :WAVE_C11_LAPRAS => {
    :nickname      => "Tide-Psalm Lapras",
    :intro         => ["A low, resonant note rolls through the sea grotto. The Tide-Psalm Lapras glides out of the frost-rimmed swell!"],
    :break_message => "{1} shrugs off the blow! Its glacier-scarred shell catches the cave light and rings like a hull bell!"
  },
  :WAVE_C12_FLORGES => {
    :nickname      => "Wire-Bloom Florges",
    :intro         => ["Petals drift past humming relay conduits! The Wire-Bloom Florges rises from its hidden hollow in luminous fury!"],
    :break_message => "{1} shrugs off the blow! Moonlit pollen swirls around its collar, mending its footing!"
  },

  # ---- Act IV (Chapters 13-16) -----------------------------------------------
  :WAVE_C13_TYRANITAR => {
    :nickname      => "Geode-Crusher Tyranitar",
    :intro         => ["Crystal pillars groan and split! The Geode-Crusher Tyranitar stomps into the chamber, rattling dust from the vault!"],
    :break_message => "{1} shrugs off the blow! Cracked quartz plates grind shut across its hide with a thunderous roar!"
  },
  :WAVE_C14_KOMMOO => {
    :nickname      => "Jawbone Kommo-o",
    :intro         => ["Scales clash like ceremonial bronze! The Jawbone Kommo-o steps forward, demanding a clean trial of strength!"],
    :break_message => "{1} shrugs off the blow! Its resonant war-cry shakes loose sand from the rib-stone walls!"
  },
  :WAVE_C14_RHYPERIOR => {
    :nickname      => "Tomb-Breaker Rhyperior",
    :intro         => ["The Tomb-Breaker Rhyperior slams its gauntlets together, sparks bursting off its scarred iron-ore plates!"],
    :break_message => "{1} shrugs off the blow! It plants its heel deep into the tomb floor, immovable as bedrock!"
  },
  :WAVE_C15_DUSKNOIR => {
    :nickname      => "Mirror-Warden Dusknoir",
    :intro         => ["Your reflection lags a half-second behind in the glass! The Mirror-Warden Dusknoir drifts out of the silvered dark!"],
    :break_message => "{1} shrugs off the blow! Its antenna hums with cold static as spectral bands tighten around its waist!"
  },
  :WAVE_C15_CHANDELURE => {
    :nickname      => "Noonless Chandelure",
    :intro         => ["Violet flames gutter and leap twice as tall! The Noonless Chandelure swoops down from the cavern rafters!"],
    :break_message => "{1} shrugs off the blow! Its glass arms chime sharply as pale ghost-fire flares to a searing blue!"
  },
  :WAVE_C15_MANDIBUZZ => {
    :nickname      => "Wraith-Wing Mandibuzz",
    :intro         => ["Bone charms clatter overhead! The Wraith-Wing Mandibuzz drops from a crag, wings spread across the den!"],
    :break_message => "{1} shrugs off the blow! It beats a fierce downdraft that scatters ash and steadies its glide!"
  },
  :WAVE_C15_MAGNEZONE => {
    :nickname      => "Slag-Core Magnezone",
    :intro         => ["Loose ore snaps toward the ceiling! The Slag-Core Magnezone locks its crimson eye onto you!"],
    :break_message => "{1} shrugs off the blow! Its twin side-units spin up to a whine, charging the cavern air!"
  },
  :WAVE_C15_HIPPOWDON => {
    :nickname      => "Cinder-Maw Hippowdon",
    :intro         => ["Black slag-dust geysers out of the trench! The Cinder-Maw Hippowdon erupts from beneath the grotto floor!"],
    :break_message => "{1} shrugs off the blow! Its jaws snap shut with a muffled boom, pouring thick grit from its vents!"
  },
  :WAVE_C15_KLINKLANG => {
    :nickname      => "Foundry-Gear Klinklang",
    :intro         => ["A runaway flywheel screams through the dark! The Foundry-Gear Klinklang locks its red core into overdrive!"],
    :break_message => "{1} shrugs off the blow! Its outer ring reverses with a metallic shriek and spins faster than the eye can track!"
  },
  :WAVE_C15_KROOKODILE => {
    :nickname      => "Slag-Jaw Krookodile",
    :intro         => ["Gravel crunches under heavy claws! The Slag-Jaw Krookodile lunges out of the shadows, eyes glinting crimson!"],
    :break_message => "{1} shrugs off the blow! It drags its tail across the stone and bares a jagged, unyielding grin!"
  },
  :WAVE_C15_CROBAT => {
    :nickname      => "Barrow-Shade Crobat",
    :intro         => ["Four silent wings slice the lantern-light! The Barrow-Shade Crobat circles the ancient cairns and dives!"],
    :break_message => "{1} shrugs off the blow! It banks effortlessly off the crypt arch, faster than before!"
  },
  :WAVE_C16_KINGDRA => {
    :nickname      => "Abyss-Current Kingdra",
    :intro         => ["A cold undertow drags at your boots! The Abyss-Current Kingdra coils out of the sunken thoroughfare!"],
    :break_message => "{1} shrugs off the blow! Pressurized water spirals around its snout, whipping the deep into a vortex!"
  },
  :WAVE_C16_DHELMISE => {
    :nickname      => "Spire-Anchor Dhelmise",
    :intro         => ["Rusted chain links groan in the silt! The Spire-Anchor Dhelmise heaves its brass wheel upright from the wreckage!"],
    :break_message => "{1} shrugs off the blow! Emerald kelp lashes taut around the iron fluke, refusing to yield an inch!"
  },
  :WAVE_C16_SEISMITOAD => {
    :nickname      => "Air-Hall Seismitoad",
    :intro         => ["Sub-bass ripples shudder through the standing water! The Air-Hall Seismitoad slams both fists into the stone!"],
    :break_message => "{1} shrugs off the blow! Every node along its shoulders vibrates at a bone-rattling pitch!"
  },
  :WAVE_C16_METAGROSS => {
    :nickname      => "Gilded-Vault Metagross",
    :intro         => ["Four steel legs lock down with hydraulic precision! The Gilded-Vault Metagross awakens to guard the sunken throne!"],
    :break_message => "{1} shrugs off the blow! Its cross-plated brow gleams gold as its calculations snap into focus!"
  },
  :WAVE_C16_DURALUDON => {
    :nickname      => "Ironbloom Duraludon",
    :intro         => ["Warped glass-bleed hums off alloy ribs! The Ironbloom Duraludon steps out of the metallic scrub!"],
    :break_message => "{1} shrugs off the blow! Prismatic light glints down its polished frame as it braces to counter!"
  },

  # ---- Act V (Chapters 17-20) ------------------------------------------------
  :WAVE_C17_TOGEKISS => {
    :nickname      => "Gloam-Plume Togekiss",
    :intro         => ["Soft silver down falls through the dusk-roots! The Gloam-Plume Togekiss descends to test your resolve!"],
    :break_message => "{1} shrugs off the blow! Its wide wings sweep clean air across the glade, scattering the gloom!"
  },
  :WAVE_C17_GARDEVOIR => {
    :nickname      => "Verge-Seer Gardevoir",
    :intro         => ["The air bends like heat over quiet water. The Verge-Seer Gardevoir raises one hand, reading your every step!"],
    :break_message => "{1} shrugs off the blow! A crystalline psychic hum steadies its poise and sharpens its gaze!"
  },
  :WAVE_C17_HATTERENE => {
    :nickname      => "Silence-Witch Hatterene",
    :intro         => ["Every cricket in the den stops at once. The Silence-Witch Hatterene turns slowly, furious at the noise!"],
    :break_message => "{1} shrugs off the blow! Its towering braid crackles with cold magenta pressure!"
  },
  :WAVE_C17_HYDREIGON => {
    :nickname      => "Lightless Hydreigon",
    :intro         => ["Three pairs of eyes ignite in the black crystal dark! The Lightless Hydreigon tears through the cavern silence!"],
    :break_message => "{1} shrugs off the blow! All three heads roar in ragged unison, rattling the dark crystal ceiling!"
  },
  :WAVE_C17_OBSTAGOON => {
    :nickname      => "Blindwater Obstagoon",
    :intro         => ["The Blindwater Obstagoon crosses its scarred arms over the narrow ford and lets out a ragged challenge!"],
    :break_message => "{1} shrugs off the blow! It plants its boots wide, laughing through its teeth as it guards the crossing!"
  },
  :WAVE_C18_GARCHOMP => {
    :nickname      => "Wyrmscar Garchomp",
    :intro         => ["Stone shatters under scythe-like fins! The Wyrmscar Garchomp slices through the rift dust at blinding speed!"],
    :break_message => "{1} shrugs off the blow! Its dorsal fin hums like a drawn blade as it surges back into the fray!"
  },
  :WAVE_C18_SALAMENCE => {
    :nickname      => "Ash-Hollow Salamence",
    :intro         => ["Crimson wings blot out the volcanic vent! The Ash-Hollow Salamence swoops low, rattling the cinder ledge!"],
    :break_message => "{1} shrugs off the blow! Embers scatter from its wings as it banks hard for another pass!"
  },
  :WAVE_C19_NOIVERN => {
    :nickname      => "Ascent-Echo Noivern",
    :intro         => ["A pressure wave hits before the sound arrives! The Ascent-Echo Noivern drops from the high vault ribs!"],
    :break_message => "{1} shrugs off the blow! Its acoustic crests flare wide, turning the whole cavern into an amplifier!"
  },
  :WAVE_C19_DRAGONITE => {
    :nickname      => "Sovereign-Guard Dragonite",
    :intro         => ["A warm gale sweeps down the stair! The Sovereign-Guard Dragonite lands squarely across the upper landing!"],
    :break_message => "{1} shrugs off the blow! Its golden eyes narrow with ancient, patient fury as it holds the step!"
  },
  :WAVE_C19_AERODACTYL => {
    :nickname      => "Summit-Fang Aerodactyl",
    :intro         => ["A primordial screech splits the high-altitude wind! The Summit-Fang Aerodactyl dives from the clouds!"],
    :break_message => "{1} shrugs off the blow! Jagged jaws snap shut as it climbs the updraft to strike again!"
  },
  :WAVE_C19_MILOTIC => {
    :nickname      => "Glassfall Milotic",
    :intro         => ["Iridescent scales ripple beneath the scarred pool! The Glassfall Milotic rises, refracting every shaft of light!"],
    :break_message => "{1} shrugs off the blow! Prism-bright mist coils around its length, soothing its wounds!"
  },
  :WAVE_C20_MAMOSWINE => {
    :nickname      => "Pilgrim-Tusk Mamoswine",
    :intro         => ["Frost cracks across the high pass! The Pilgrim-Tusk Mamoswine lowers its ivory tusks and shakes the mountain!"],
    :break_message => "{1} shrugs off the blow! Thick winter coat bristling with rime, it paws the stone for another charge!"
  },
  :WAVE_C20_AGGRON => {
    :nickname      => "Toll-Bastion Aggron",
    :intro         => ["Iron plates ring like a war-bell! The Toll-Bastion Aggron steps across Dominar's Toll, daring any challenger to pass!"],
    :break_message => "{1} shrugs off the blow! Sparks fly off its dented steel horns as it locks its stance like a fortress gate!"
  }
}.freeze

WAVE_TEXT.each do |id, text|
  next unless Prismfall::Bosses.exists?(id)
  Prismfall::Bosses.dress(id, text)
end

# ---- Story Ace Shield-Break Voice Layer (126_Boss_StoryAces.rb) --------------
# Preserves "shield shattered" for run_warden_sigils.rb while giving every rival
# and Directorate commander a sharp, character-specific break beat.
STORY_ACE_BREAKS = {
  :STORY_ACE_RIVAL_ROMAN      => "{1}'s shield shattered! Roman grits his teeth: 'Still standing. Push harder!'",
  :STORY_ACE_RIVAL_JUNO       => "{1}'s shield shattered! Juno steadies her breathing: 'Good hit. Now let's see your answer!'",
  :STORY_ACE_FIXER_VEX        => "{1}'s shield shattered! Vex smirks coldly: 'Cute trick. Now watch the price.'",
  :STORY_ACE_RADICAL_DARO     => "{1}'s shield shattered! Daro laughs fiercely: 'That's the fire! Don't blink now!'",
  :STORY_ACE_COMMANDER_HOLLIS => "{1}'s shield shattered! Hollis barks an order: 'Hold formation! Press the line!'",
  :STORY_ACE_RIVAL_TESSA      => "{1}'s shield shattered! Tessa exhales sharply: 'Not yet. We've come too far to fold!'",
  :STORY_ACE_RIVAL_MILA       => "{1}'s shield shattered! Mila's eyes brighten: 'Okay, now we're really fighting!'",
  :STORY_ACE_RIVAL_REID       => "{1}'s shield shattered! Reid grins through the dust: 'That all? Come on, partner, show them!'",
  :STORY_ACE_DOCTOR_SOLIS     => "{1}'s shield shattered! Dr. Solis adjusts their glasses: 'Fascinating variance. Recalibrating.'",
  :STORY_ACE_FIXER_ILANA      => "{1}'s shield shattered! Ilana's smile never slips: 'Impressive. Let's raise the stakes.'",
  :STORY_ACE_ASHKAAR_OFFICER  => "{1}'s shield shattered! Ember-Marshal Kael roars: 'Ashkaar does not yield an inch!'",
  :STORY_ACE_ISENMAR_OFFICER  => "{1}'s shield shattered! Flood-Marshal Yrsa commands: 'Brace the tide and break them!'",
  :STORY_ACE_CAPTAIN_ASTRID   => "{1}'s shield shattered! Captain Astrid nods once: 'Clean strike. Now earn the rest!'",
  :STORY_ACE_CHAMPION_HARLAN  => "{1}'s shield shattered! Champion Harlan smiles calmly: 'Magnificent. Now meet Velmora's peak!'",
  :STORY_ACE_DIRECTOR_ORIN    => "{1}'s shield shattered! Orin Vey's gaze turns ice-still: 'A fracture is not a defeat.'"
}.freeze

STORY_ACE_BREAKS.each do |id, msg|
  next unless Prismfall::Bosses.exists?(id)
  Prismfall::Bosses.dress(id, :break_message => msg)
end
