#===============================================================================
# Prismfall Core - 071 Glass Horizon Post-Game Story & Quorum Voice Pack
# (Gemini, 2026-12-22 — Rev 2.1 Canon ONLY)
#-------------------------------------------------------------------------------
# Complete, build-ready dialogue & boss-battle voice layer for "The Glass
# Horizon" post-game arc (gemini_recommends/2026-12-22_reborn_caliber_postgame_outline/):
#   - EPISODES[1..9]:        All 9 episodes / 56 concrete sections (1.1..9.6)
#   - CHAINS[4 symbols]:     All 4 cross-episode chains / 16 steps (Parts 1-4)
#   - QUORUM_BATTLES[1..20]: All 20 Unseen Quorum villain battles (intro, breaks,
#                            defeat, aftermath, plus Falk #20 Ledger variant)
#   - CHAMPION_DEFENCE[1..5]: 5-round Champion Defence (Reid, Tessa, Mila, Roman,
#                            Harlan) + repeatable :WILDCARD Warden defence
#   - EPILOGUE[12 symbols]:  Sunset harbor vignettes (100 & 973)
#
# Strict craft contract:
#   - 100% Story Reboot Rev 2.1 canon (zero pre-reboot names or leaks)
#   - Zero em-dashes inside dialogue (RMXP bitmap font renders '--')
#   - Zero stage directions inside dialogue strings
#   - Clean \pf[ID,expr] tags matching 014_Portraits.rb + Quorum cast IDs
#   - Zero hard dependency on unbuilt quest tables (safe load at boot)
#===============================================================================

module Prismfall
  module GlassHorizonVoice
    #===========================================================================
    # 1. ALL 9 POST-GAME EPISODES / 56 SECTIONS (1.1 .. 9.6)
    #===========================================================================
    EPISODES = {
      1 => {
        :title => "The Open Harbor",
        :sections => {
          1 => {
            :title => "Opening Night at Crownhaven Opera", :map => 491,
            :opening => [
              "\\pf[DORIAN,happy]Dorian: Not a single Accord censor in the box seats tonight, Champion! The chandeliers are all ours.",
              "\\pf[DORIAN,surprised]Dorian: Wait... hear that harmonic ringing off the balcony brass? No orchestra tuned that chord!"
            ],
            :climax => [
              "\\pf[DORIAN,happy]Dorian: Meloetta! It answered the first uncensored overture Velmora has sung in forty years!",
              "\\pf[DORIAN,neutral]Dorian: Step onto the stage, \\PN. Answer its measure before the glass balconies crack!"
            ],
            :aftermath => [
              "\\pf[DORIAN,happy]Dorian: Magnificent! Even the critics in the back row forgot to take notes.",
              "\\pf[REID,neutral]Reid: Hate to interrupt the curtain call, \\PN, but Juno just sent a runner from Elowen's border stones."
            ]
          },
          2 => {
            :title => "The Three Border Stones", :map => 520,
            :opening => [
              "\\pf[JUNO,surprised]Juno: Look at the mossy markers along the Elowen lane. Every boundary stone has been humming since dawn.",
              "\\pf[JUNO,neutral]Juno: Three fierce silhouettes broke out of the cairns ten minutes ago. They are testing every Warden patrol on sight."
            ],
            :climax => [
              "\\pf[TESSA,angry]Tessa: Okidogi, Munkidori, and Fezandipiti, all three awake at once? Somebody shook this woodland like a bell!",
              "\\pf[JUNO,neutral]Juno: Hold the line with me, \\PN. Show them Elowen's trails belong to the living, not old grudges."
            ],
            :aftermath => [
              "\\pf[JUNO,happy]Juno: They backed down the second your team matched their rhythm. Whatever woke them wasn't natural.",
              "\\pf[TESSA,neutral]Tessa: Found brass shavings by the cairn base. Freshly drilled. Whoever tapped these stones headed straight for Bride Grove."
            ]
          },
          3 => {
            :title => "The Bride Tree", :map => 708,
            :opening => [
              "\\pf[CALISTA,neutral]Calista: Please, Champion, mind the copper needles. One clumsy boot and you ruin three hours of harmonic calibration.",
              "\\pf[TESSA,angry]Tessa: Who the heck are you, and why are you pinning brass coils onto the Bride Tree?"
            ],
            :climax => [
              "\\pf[CALISTA,neutral]Calista: Envoy Calista, Unseen Quorum. If you insist on waving medals at an alchemist, Ogerpon's masks can wait five minutes.",
              "\\pf[JUNO,surprised]Juno: The siphon snapped! Ogerpon's masks are flaring wild, \\PN! Calm it before the whole grove catches fire!"
            ],
            :aftermath => [
              "\\pf[JUNO,happy]Juno: Look at that... Ogerpon bowed its mask right toward you. It knows who broke the clamps.",
              "\\pf[REID,neutral]Reid: Calista mentioned an 'Unseen Quorum' before she vanished. Corvin just radioed from Underveil about black mochi leaking beneath the market."
            ]
          },
          4 => {
            :title => "The Bitter Mochi Seal", :map => 423,
            :opening => [
              "\\pf[CORVIN,neutral]Corvin: Keep your boots off the black glaze on the cobblestones, \\PN. Three lanterns went out the minute it seeped up.",
              "\\pf[NYX,neutral]Nyx: Pecharunt's shell cracked when the Jewel opened the sky. Worse, someone tried to bottle the vapor."
            ],
            :climax => [
              "\\pf[CORVIN,angry]Corvin: There it is, coiled over the cistern grating! Don't let its sweet smoke reach the upper stalls!",
              "\\pf[NYX,neutral]Nyx: Cut through its chain, Champion. Night markets have enough trouble without a waking hex."
            ],
            :aftermath => [
              "\\pf[NYX,happy]Nyx: The glaze is drying to harmless ash. Nice work keeping the Moon Market upright.",
              "\\pf[CORVIN,neutral]Corvin: We pulled a shipping manifest off an abandoned crate. Stamped 'Outer Shatter, Breakwater Reach'. Captain Astrid is already warming her hull."
            ]
          },
          5 => {
            :title => "Crossing to Breakwater Reach", :map => 970,
            :opening => [
              "\\pf[ASTRID,neutral]Captain Astrid: Eyes sharp on the spray, Champion! Beyond Hallow Strait lies the Outer Shatter, uncharted since before the Accord.",
              "\\pf[MAREN,neutral]Broker Maren: Look at that iron skiff wedged across the harbor mouth. That's no salvage crew. That's Directorate black-budget steel."
            ],
            :climax => [
              "\\pf[SOREN,neutral]Kellen: Hold your mooring lines, Astrid. Breakwater Reach is under Continuity Quarantine by order of the Unseen Quorum.",
              "\\pf[ASTRID,neutral]Captain Astrid: Quarantine my anchor! Clear his deckhands off the pier, \\PN, and show this desk-admiral how Velmora sails!"
            ],
            :aftermath => [
              "\\pf[SOREN,neutral]Kellen: ...You fight like the sea owes you calm weather, Champion. Let us see how long that faith holds when sixty-nine titans wake.",
              "\\pf[ASTRID,neutral]Captain Astrid: He pulled out past the reefs, leaving Breakwater Reach wide open. Professor Larch is already unpacking crates up on the terrace."
            ]
          },
          6 => {
            :title => "Larch's Registry Annex", :map => 970,
            :opening => [
              "\\pf[LARCH,happy]Professor Larch: Champion! Smell that salt air and fresh ink! Welcome to the Outer Shatter Registry Annex.",
              "\\pf[LARCH,neutral]Professor Larch: Sixty-nine ancient resonance spikes have woken across Velmora and these islands. The Unseen Quorum aims to drain them dry."
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Mina and I tracked a familiar emerald pulse down the cliff road this morning. Zygarde's cells are stirring across the archipelago.",
              "\\pf[MINA,happy]Mina: That means we have two jobs, \\PN: chart the Living Atlas for Professor Larch, and stay two steps ahead of the Quorum!"
            ],
            :aftermath => [
              "\\pf[LARCH,happy]Professor Larch: Your Living Atlas ledger is live! Bring every milestone back here as you explore.",
              "\\pf[MAREN,neutral]Broker Maren: First real lead came in from Mila at Stonesleep. Ancient Braille vaults are lighting up across Ossaria and Isenmar."
            ]
          }
        }
      },

      2 => {
        :title => "Braille & Mirrors",
        :sections => {
          1 => {
            :title => "Stonesleep Awakening", :map => 788,
            :opening => [
              "\\pf[MILA,neutral]Mila: Feel the floor vibrating, \\PN? The Braille frieze at Stonesleep isn't ornamental anymore. Every dot is warm to the touch.",
              "\\pf[SAHAR,neutral]Sahar: Old desert builders sealed the titans behind patient locks, not chains. Only someone rushing a harvest would force these doors."
            ],
            :climax => [
              "\\pf[MILA,surprised]Mila: The inner monolith shifted! Seven glowing eyes just lit up in the sandstone nave!",
              "\\pf[SAHAR,neutral]Sahar: Regirock guards this chamber's balance. Stand firm, Champion, and earn its quiet."
            ],
            :aftermath => [
              "\\pf[SAHAR,happy]Sahar: Clean footing, steady nerve. Regirock respects stone that does not crack under weight.",
              "\\pf[MILA,angry]Mila: Look at the side tunnel. Fresh copper wire trailing north. Calista didn't stop at Stonesleep."
            ]
          },
          2 => {
            :title => "Calista in the Vaults", :map => 308,
            :opening => [
              "\\pf[CALISTA,neutral]Calista: Honestly, Champion, you are worse than a faulty barometer. Must you follow me into every single vault?",
              "\\pf[MILA,angry]Mila: You tried to siphon Regice in Whalebone Vault and Registeel under Cogsworth! Those seals hold up half the coast!"
            ],
            :climax => [
              "\\pf[CALISTA,neutral]Calista: Hold up the coast? They are ticking faults waiting to sink it! Let us see how your idealism handles Trick Room!",
              "\\pf[SAHAR,neutral]Sahar: Her siphons are broken, \\PN! Now steady Regice and Registeel before the cold and iron tear loose!"
            ],
            :aftermath => [
              "\\pf[MILA,happy]Mila: Both vaults are breathing evenly again. Calista dropped half her harmonic notes on the way out.",
              "\\pf[TOVE,neutral]Mentor Tove: Good reading on those notes, Mila. They point straight toward two younger titan chambers, one thunder, one fang."
            ]
          },
          3 => {
            :title => "Lightning & Fang", :map => 788,
            :opening => [
              "\\pf[TOVE,neutral]Mentor Tove: Static Tunnels and Wyrmscar both carry twin Braille alcoves built centuries after the first three.",
              "\\pf[MILA,neutral]Mila: Regieleki and Regidrago answer each other across the continent. Wake both, and the Aurelia vault beneath us opens."
            ],
            :climax => [
              "\\pf[TOVE,neutral]Mentor Tove: There goes the final seal! Regigigas is standing upright for the first time in an age!",
              "\\pf[MILA,surprised]Mila: Even the air feels heavier! Show the colossus you came to steady the earth, \\PN!"
            ],
            :aftermath => [
              "\\pf[TOVE,neutral]Mentor Tove: Six titans answered, and not a single ceiling fell. You have earned your keep twice over, Champion.",
              "\\pf[ILSA,neutral]Ilsa: Sorry to steal you from the ruins, \\PN. The mirror lakes at Lucent, Lake Rime, and Mirefen just stopped reflecting the sky."
            ]
          },
          4 => {
            :title => "The Three Mirror Lakes", :map => 742,
            :opening => [
              "\\pf[ILSA,neutral]Ilsa: Look across the water. No ripples, no wind, just three pale reflections hovering above the reeds.",
              "\\pf[ILSA,neutral]Ilsa: Uxie, Mesprit, and Azelf wake when human minds pull too hard in opposite directions."
            ],
            :climax => [
              "\\pf[ILSA,surprised]Ilsa: Quorum relay buoys are humming along the far shore, feeding fear straight into the water!",
              "\\pf[ILSA,neutral]Ilsa: Meet the lake guardians honestly, \\PN. Knowledge, emotion, and will cannot be audited on a ledger."
            ],
            :aftermath => [
              "\\pf[ILSA,happy]Ilsa: The reflections cleared! Look, you can see the clouds moving in the water again.",
              "\\pf[MAREN,neutral]Broker Maren: Time to push north out of Breakwater Reach, Champion. Shatterglass Causeway is clear enough to cross."
            ]
          },
          5 => {
            :title => "Shatterglass Causeway", :map => 971,
            :opening => [
              "\\pf[MAREN,neutral]Broker Maren: Mind the sea-glass ridges along Shatterglass Causeway. Pretty in the sun, sharp as razors in a crosswind.",
              "\\pf[MILA,happy]Mila: And half the trainers out here are Ace scouts chasing the new Prism Pavilion opening in Driftwood Bastion!"
            ],
            :climax => [
              "\\pf[MAREN,neutral]Broker Maren: Keep an eye on the timber bridges. My runners spotted Quorum siphon caches hidden back in Lumen's Under-Grid too.",
              "\\pf[MILA,neutral]Mila: Look ahead by the sea-glass arch! Someone in an obsidian cloak is waiting right across the north bridge."
            ],
            :aftermath => [
              "\\pf[MILA,neutral]Mila: The whole causeway went dead quiet the moment she stepped onto the planks.",
              "\\pf[MAREN,neutral]Broker Maren: That's Envoy Mireya. Falk's shadow vanguard. Keep your hand near your belt, Champion."
            ]
          },
          6 => {
            :title => "The Glass Duel", :map => 971,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: Turn back to Ferrow's Landing, Champion. You won a tournament and broke a ceiling you do not know how to hold up.",
              "\\pf[LYRA,neutral]Mireya: Arch-Auditor Falk remembers famine. You only remember applause. Prove me wrong on this bridge."
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: ...Your team does not hesitate when the glass shifts beneath them. Interesting.",
              "\\pf[TOVE,neutral]Mentor Tove: Welcome to Driftwood Bastion, \\PN! The Prism Pavilion doors are unbolted and waiting whenever you want a real test."
            ],
            :aftermath => [
              "\\pf[TOVE,neutral]Mentor Tove: Thirty-five ranked challengers and Wardens stand on my roster, and I hold the thirty-sixth seat myself.",
              "\\pf[ROMAN,angry]Roman: Save the exhibition matches for later, \\PN! Someone just blew the outer bulkhead at the old Directorate Black Site!"
            ]
          }
        }
      },

      3 => {
        :title => "Null & Iron Scrolls",
        :sections => {
          1 => {
            :title => "The Black Site Cradle", :map => 699,
            :opening => [
              "\\pf[ROMAN,neutral]Roman: I swore I'd never set foot back in this concrete bunker, yet here we are. Keep close, \\PN.",
              "\\pf[MAREN,neutral]Broker Maren: The residual security turrets are still firing on stale Directorate codes. Sweep them so we can open the inner cradle."
            ],
            :climax => [
              "\\pf[ROMAN,surprised]Roman: Look inside the containment glass... a Type: Null, left behind when they evacuated the lab.",
              "\\pf[MAREN,neutral]Broker Maren: Its heavy mask is cracked down the seam, and it's watching you without flinching. Take it with you, Champion."
            ],
            :aftermath => [
              "\\pf[ROMAN,happy]Roman: Better on your belt than rotting in Orin's basement. Wait... did the ceiling just shake?",
              "\\pf[DAX,neutral]Dax: Clear the bulkhead, kids! Quorum demolition coming through!"
            ]
          },
          2 => {
            :title => "Prototype Bay Breach", :map => 699,
            :opening => [
              "\\pf[DAX,neutral]Dax: Name's Dax. Used to crack basalt for Strade Works until Falk offered hazard pay that actually clears.",
              "\\pf[ROMAN,angry]Roman: You just blasted the fossil-drive archive! Do you have any idea what's armored up behind that door?!"
            ],
            :climax => [
              "\\pf[DAX,neutral]Dax: A walking cannon from three hundred million years ago, and Falk wants its drive core! Show me what a Champion hits like!",
              "\\pf[ROMAN,surprised]Roman: Dax is down, but the shockwave woke Genesect! Brace for its Techno Blast, \\PN!"
            ],
            :aftermath => [
              "\\pf[DAX,neutral]Dax: Ha! Alright, Champion, you've got iron in your wrists. Remember my face. We aren't done.",
              "\\pf[KAITO,neutral]Kaito: Good timing, \\PN. If Quorum breachers are hunting martial relics, I'm opening the five-round Iron Pit right now."
            ]
          },
          3 => {
            :title => "The Five-Round Iron Pit", :map => 263,
            :opening => [
              "\\pf[KAITO,happy]Kaito: Five challengers, zero shortcuts, no resting on yesterday's laurels! That is the Iron Pit law.",
              "\\pf[KAITO,neutral]Kaito: A young Kubfu has been watching the sparring ring from the rafters since dawn. Earn its nod in front of the whole dojo."
            ],
            :climax => [
              "\\pf[KAITO,happy]Kaito: Five straight rounds without yielding an inch of stone! Come down here, little bear. You found your partner.",
              "\\pf[KAITO,neutral]Kaito: Both Scroll Towers are open to you now, Champion. Water or Darkness, choose the stance that fits your soul."
            ],
            :aftermath => [
              "\\pf[ROMAN,happy]Roman: Not bad, \\PN. Even Kaito looks half tempted to put his sparring wraps back on.",
              "\\pf[KAITO,neutral]Kaito: Save your breath, Roman. Juno just spotted three horned silhouettes racing down the old mine shafts."
            ]
          },
          4 => {
            :title => "The Three Swords of Justice", :map => 263,
            :opening => [
              "\\pf[KAITO,neutral]Kaito: Cobalion, Terrakion, and Virizion only step out of legend when steel is raised against the defenseless.",
              "\\pf[JUNO,neutral]Juno: Quorum scouts tried netting wild herds near the Long Drop and Royal Chase. The three Swords drove them straight off the road."
            ],
            :climax => [
              "\\pf[KAITO,neutral]Kaito: They don't know whether you stand with the Directorate's ghosts or against them. Answer with clean steel, Champion!",
              "\\pf[JUNO,happy]Juno: Look at Cobalion's eyes. No malice, just a clean salute to an equal."
            ],
            :aftermath => [
              "\\pf[KAITO,happy]Kaito: Three blades tested, three blades sheathed. That is how Velmora answers fear.",
              "\\pf[ROMAN,angry]Roman: Heads up! Breacher charges just went off outside the Iron Pit archive wing! Dax brought backup!"
            ]
          },
          5 => {
            :title => "Iron Pit Archive Defence", :map => 263,
            :opening => [
              "\\pf[DAX,neutral]Dax: Back for round two, Champion! And this time I brought my Strade breacher crew to crack the archive floor!",
              "\\pf[ROMAN,happy]Roman: Perfect! Stand shoulder to shoulder with me, \\PN. Let's show him what Doubles looks like in the Iron Pit!"
            ],
            :climax => [
              "\\pf[DAX,neutral]Dax: Tch! Your partner hits like a slag-hammer! Fine, take your dusty blueprints!",
              "\\pf[DAX,neutral]Dax: Doesn't matter anyway. Once Arch-Auditor Falk finishes the Null-Crown, every loud titan on these islands goes quiet for good."
            ],
            :aftermath => [
              "\\pf[ROMAN,neutral]Roman: 'The Null-Crown'... That's the first time any of them named Falk's machine out loud.",
              "\\pf[MAREN,neutral]Broker Maren: Meet me back at Driftwood Bastion, Champion. Astrid's scouts just spotted a Quorum siphon barge anchored in Hallow Strait."
            ]
          },
          6 => {
            :title => "Bastion Recon", :map => 973,
            :opening => [
              "\\pf[MAREN,neutral]Broker Maren: Put all three clues together: Calista's resonance needles, Dax's vault keys, and 'the Null-Crown'.",
              "\\pf[LARCH,surprised]Professor Larch: Good heavens... a synthetic Nineteenth Plate! Falk even counted the empty eighteenth shrine, and built a crown to cancel every resonance in Velmora!"
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Seventeen living Plates and one empty seat. If Falk clamps them all into silence, Velmora's tides, seasons, and living bonds go numb with them.",
              "\\pf[ASTRID,neutral]Captain Astrid: Then we don't wait for him to finish soldering it. Kellen's barges are dropping siphon buoys across Hallow Strait right now!"
            ],
            :aftermath => [
              "\\pf[LARCH,neutral]Professor Larch: Keep updating the Living Atlas and Harlan's Vigil trail whenever you pass through port.",
              "\\pf[ASTRID,neutral]Captain Astrid: Grab your sea-coat, Champion. Odessa says three winged gales just broke out over the peaks."
            ]
          }
        }
      },

      4 => {
        :title => "Wings Over Hallow Strait",
        :sections => {
          1 => {
            :title => "The Three Winged Gales", :map => 900,
            :opening => [
              "\\pf[ODESSA,neutral]Odessa: Barometers snapped in three kingdoms before breakfast: Hoarwood frost, Stormfront lightning, and Cinderhorn ash.",
              "\\pf[ODESSA,neutral]Odessa: Articuno, Zapdos, and Moltres are riding the thermal shear. Quorum weather-kites are trying to herd them south."
            ],
            :climax => [
              "\\pf[ODESSA,angry]Odessa: Cut those brass tether-lines and meet the three birds head-on, Champion! No sky belongs in a net!",
              "\\pf[ODESSA,happy]Odessa: Feel that wind drop back to a clean breeze? All three wings are flying free again."
            ],
            :aftermath => [
              "\\pf[ODESSA,happy]Odessa: That clears the upper airlanes. Now get down to Hallow Strait before Astrid boards Kellen's barge without you!",
              "\\pf[ASTRID,neutral]Captain Astrid: Too late for polite knocking, \\PN! Grab a boarding hook!"
            ]
          },
          2 => {
            :title => "Boarding the Siphon Barge", :map => 900,
            :opening => [
              "\\pf[ASTRID,neutral]Captain Astrid: Hard to port! Tie us flush against that Quorum barge's gunwale before they haul their net!",
              "\\pf[ASTRID,neutral]Captain Astrid: Auditor deck squad dead ahead! Take the starboard flank with me, Champion!"
            ],
            :climax => [
              "\\pf[ASTRID,neutral]Captain Astrid: Double-screen stormwall? Ha! Watch how fast salt spray cracks their fancy brass shields!",
              "\\pf[ASTRID,neutral]Captain Astrid: Their siphon winch is dead! Wait... Kellen's cutter already slipped east toward Tide-Vault Shoals!"
            ],
            :aftermath => [
              "\\pf[ASTRID,neutral]Captain Astrid: Pulled a chart right off their helm. Kellen's hunting deep Dive trenches for the Eon pair and Manaphy.",
              "\\pf[MARISOL,neutral]Marisol: I know those coral arches like my own heartbeat, \\PN. Follow the east boardwalk out of Breakwater Reach."
            ]
          },
          3 => {
            :title => "Tide-Vault Shoals", :map => 972,
            :opening => [
              "\\pf[MARISOL,happy]Marisol: Listen to the surf rolling through the coral arches! Tide-Vault Shoals only opens at spring ebb.",
              "\\pf[MARISOL,neutral]Marisol: Two deep Dive trenches drop straight to Hallow Strait's seabed. Latias, Latios, and Manaphy are sheltering down there."
            ],
            :climax => [
              "\\pf[MARISOL,surprised]Marisol: Watch the cresting wave rings over the trenches! Quorum hydro-scouts are dropping sonar nets across the coral!",
              "\\pf[MARISOL,happy]Marisol: You calmed all three! Look at Latias and Latios banking overhead in a twin silver arc!"
            ],
            :aftermath => [
              "\\pf[MARISOL,neutral]Marisol: Wait... the water between the north reef bridges just churned white!",
              "\\pf[SOREN,neutral]Kellen: You are too late to preach about open seas, Champion. Dive down and face me on my water!"
            ]
          },
          4 => {
            :title => "Reef Ambush", :map => 972,
            :opening => [
              "\\pf[SOREN,neutral]Kellen: My brother sailed a merchant sloop across Hallow Strait twelve winters ago. One unpredicted storm took the whole crew.",
              "\\pf[SOREN,neutral]Kellen: Falk's Null-Crown would end rogue squalls forever. Now stand aside before I drag this reef under!"
            ],
            :climax => [
              "\\pf[SOREN,neutral]Kellen: ...Even underwater, your Pokémon never lose sight of your hand. Not once.",
              "\\pf[MARISOL,sad]Marisol: I am sorry about your brother, Kellen. Truly. But killing the tide doesn't bring back the ships we lost."
            ],
            :aftermath => [
              "\\pf[SOREN,neutral]Kellen: Save your sympathy, Warden. My hydro-corps already has rings around Shardfall Isles' four altars.",
              "\\pf[MARISOL,angry]Marisol: The Island Guardians! Hurry back to Hallow Strait, \\PN! We cross to Shardfall right now!"
            ]
          },
          5 => {
            :title => "The Four Island Guardians", :map => 905,
            :opening => [
              "\\pf[MARISOL,neutral]Marisol: Four corner shrines, four living spirits of land and sea: Tapu Koko, Tapu Lele, Tapu Bulu, and Tapu Fini.",
              "\\pf[MARISOL,neutral]Marisol: They won't lend their strength to anyone who hasn't proved their respect in battle first."
            ],
            :climax => [
              "\\pf[MARISOL,happy]Marisol: Every terrain shifting underfoot, electric, psychic, grassy, misty... and your team danced through all four!",
              "\\pf[MARISOL,surprised]Marisol: Watch the stormcloud rolling in from the north bluff! Kellen's flagship just dropped anchor!"
            ],
            :aftermath => [
              "\\pf[MARISOL,neutral]Marisol: The four Guardians answered our call and cleared the beachhead. Now it's just Kellen and his hydro-corps.",
              "\\pf[MARISOL,angry]Marisol: Stand beside me, \\PN. Let's end his blockade over Shardfall for good!"
            ]
          },
          6 => {
            :title => "Storm Over Shardfall", :map => 905,
            :opening => [
              "\\pf[SOREN,neutral]Kellen: All hands to storm stations! If the Guardians won't yield their resonance peacefully, we take it in the squall!",
              "\\pf[MARISOL,happy]Marisol: Two against the storm, Champion? Best odds I've had all week!"
            ],
            :climax => [
              "\\pf[SOREN,neutral]Kellen: ...My acoustic buoys are shattered. Take your sea, Champion. Take your thunder.",
              "\\pf[SOREN,neutral]Kellen: Just pray you are still standing when Calista cracks open the Dreaming Quarter."
            ],
            :aftermath => [
              "\\pf[MARISOL,happy]Marisol: Kellen's fleet is pulling back past the horizon! Hallow Strait and Shardfall are safe.",
              "\\pf[YSOLDE,neutral]Ysolde: Champion, come quickly to the Dreaming Quarter. Half the neighborhood hasn't woken since midnight."
            ]
          }
        }
      },

      5 => {
        :title => "Canopy & Moon",
        :sections => {
          1 => {
            :title => "Vane Hall & The Dreaming Quarter", :map => 768,
            :opening => [
              "\\pf[YSOLDE,sad]Ysolde: Every lantern in the Dreaming Quarter burns violet tonight, \\PN. People are walking in circles inside their own bad memories.",
              "\\pf[YSOLDE,neutral]Ysolde: Darkrai stirred inside Vane Hall, and Cresselia is straining to hold the crescent mist back."
            ],
            :climax => [
              "\\pf[YSOLDE,surprised]Ysolde: Darkrai isn't attacking out of cruelty. Its shadow is trapped inside a harmonic snare!",
              "\\pf[YSOLDE,happy]Ysolde: Both Darkrai and Cresselia steadied! Look, the violet fog is lifting off the eaves."
            ],
            :aftermath => [
              "\\pf[YSOLDE,angry]Ysolde: Wait... that cold laugh echoing off the square isn't a dream.",
              "\\pf[CALISTA,neutral]Calista: Bravo, Champion! You calmed my test subjects right before I harvested the peak wavelength!"
            ]
          },
          2 => {
            :title => "Calista's Nightmare Trap", :map => 768,
            :opening => [
              "\\pf[CALISTA,neutral]Calista: Dr. Solis threw away ten years of brilliance just to play nursemaid to your little open sky!",
              "\\pf[CALISTA,neutral]Calista: Inside my Mindscape prism, every doubt you buried since Ferrow's Landing will hit twice as hard!"
            ],
            :climax => [
              "\\pf[CALISTA,neutral]Calista: No... my resonance flask! The glass isn't supposed to crack on this frequency!",
              "\\pf[YSOLDE,happy]Ysolde: Her prism anchor shattered! The whole Dreaming Quarter just took its first clean breath since dusk."
            ],
            :aftermath => [
              "\\pf[CALISTA,neutral]Calista: Laugh while you can, Champion. Falk only needed seventy percent yield, and Mireya is already inside Gloamwood.",
              "\\pf[CELESTINE,neutral]Celestine: Gloamwood's clearing is trembling, \\PN. Meet me beneath the silver canopy before the fairies flee."
            ]
          },
          3 => {
            :title => "The Gloamwood Clearing", :map => 860,
            :opening => [
              "\\pf[CELESTINE,neutral]Celestine: Few footsteps ever find the true heart of Gloamwood. Tonight, three ancient guests answered its bloom.",
              "\\pf[CELESTINE,happy]Celestine: Diancie, Shaymin, and Celebi are mending the blighted roots left by Calista's siphon spillover."
            ],
            :climax => [
              "\\pf[CELESTINE,neutral]Celestine: Greet them without haste or pride, Champion. The forest remembers every hand that heals it.",
              "\\pf[CELESTINE,happy]Celestine: Petals are drifting back over the moss! Every root down to the creek just turned emerald green."
            ],
            :aftermath => [
              "\\pf[CELESTINE,neutral]Celestine: The clearing is safe, yet Nyx sent word of crooked shadows slipping out of the Moon Market.",
              "\\pf[NYX,neutral]Nyx: Contraband rings opening out of thin air, \\PN. Come see what slipped through the dark."
            ]
          },
          4 => {
            :title => "Moon Market & Quiet Ward", :map => 423,
            :opening => [
              "\\pf[NYX,neutral]Nyx: Three crates of Quorum gear vanished through a golden hoop in the middle of the Moon Market.",
              "\\pf[CORVIN,neutral]Corvin: Hoopa is playing thief with Falk's hardware, and Marshadow slipped out of the Quiet Ward shadows right behind it."
            ],
            :climax => [
              "\\pf[NYX,neutral]Nyx: Catch Hoopa before it drops another stolen siphon in an alley, then meet Marshadow in honest combat!",
              "\\pf[CORVIN,happy]Corvin: Marshadow dipped its cowl in respect before fading back into the dusk. Not many trainers ever earn that."
            ],
            :aftermath => [
              "\\pf[NYX,happy]Nyx: And Hoopa dropped a whole satchel of Quorum cipher cards right at our feet.",
              "\\pf[CELESTINE,neutral]Celestine: Hurry back to Gloamwood, \\PN! Envoy Mireya stepped into the clearing alone."
            ]
          },
          5 => {
            :title => "Mireya Under the New Moon", :map => 860,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: Calista failed to bring back the Mindscape log. Arch-Auditor Falk sent me to collect what remains.",
              "\\pf[LYRA,neutral]Mireya: ...Wait. Why are the dead silver-bark trees blooming again? Celebi healed this glade without a single cage or ledger?"
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: Enough talk. My orders are plain, Champion. Draw your Poké Balls under the New Moon.",
              "\\pf[LYRA,neutral]Mireya: ...Twice now you have beaten me without breaking a single living thing around us. Why?"
            ],
            :aftermath => [
              "\\pf[LYRA,neutral]Mireya: Keep that broken keycard on the moss. Tell nobody where you found it.",
              "\\pf[HARU,neutral]Chief Haru: Quiet footsteps on the frost, Champion. Mina and I found an old harvest crown stirring up in Hoarwood."
            ]
          },
          6 => {
            :title => "The Harvest Crown", :map => 701,
            :opening => [
              "\\pf[HARU,happy]Chief Haru: Fernveil's elders still tell stories of a crowned king who rode Hoarwood's blizzards to keep winter fair.",
              "\\pf[MINA,surprised]Mina: Look past the snow-pines! Glastrier, Spectrier, and Calyrex are all gathered by the sunken shrine!"
            ],
            :climax => [
              "\\pf[HARU,neutral]Chief Haru: Meet the sovereign of the harvest with an open heart, \\PN. Show it Velmora's winter is no longer bought or sold.",
              "\\pf[MINA,happy]Mina: Calyrex nodded! Warm silver light just settled over every frosted branch in Hoarwood!"
            ],
            :aftermath => [
              "\\pf[HARU,happy]Chief Haru: Fernveil owes you another lantern at the hearth, Champion.",
              "\\pf[ROOK,neutral]Rook: Hate to cut the snow-watch short, \\PN, but three elemental beasts just tore across Static Tunnels, Duneholt, and Lake Rime!"
            ]
          }
        }
      },

      6 => {
        :title => "Tempest & Ember",
        :sections => {
          1 => {
            :title => "The Three Beasts of Velmora", :map => 742,
            :opening => [
              "\\pf[ROOK,surprised]Rook: Lightning across the tunnels, volcanic heat off the dunes, and clean north-wind spray on Lake Rime!",
              "\\pf[ANJA,neutral]Anja: Raikou, Entei, and Suicune are running the old circuit. Follow their tracks before Quorum spotters corner them."
            ],
            :climax => [
              "\\pf[SAHAR,neutral]Sahar: Three streaking shadows, three tests of speed and resolve. Answer each on its home ground, Champion!",
              "\\pf[ROOK,happy]Rook: All three answered your pace! Look at Suicune skimming clear across the glassy water!"
            ],
            :aftermath => [
              "\\pf[ANJA,angry]Anja: Don't put your coat away yet, \\PN. Quorum ice-breakers just rammed the outer shelf at Whalebone Vault!",
              "\\pf[ANJA,neutral]Anja: Kellen is going straight for the deep sea trench."
            ]
          },
          2 => {
            :title => "Whalebone Vault Siege", :map => 308,
            :opening => [
              "\\pf[SOREN,neutral]Kellen: One final harvest, Champion. Kyogre's oceanic resonance alone fills half the Null-Crown's gauge.",
              "\\pf[ANJA,angry]Anja: Not on my ice, Kellen! Back him off the trench rim, \\PN!"
            ],
            :climax => [
              "\\pf[SOREN,neutral]Kellen: ...Finished. My cutter is spent, and my crew is out of sails. Do what you will with the deep.",
              "\\pf[ANJA,surprised]Anja: The glacial pool just lit up bright cobalt! Kyogre is rising to test the Champion who defended its vault!"
            ],
            :aftermath => [
              "\\pf[ANJA,happy]Anja: The sea-swell calmed right down to a gentle lap against the bone pillars. Well fought, \\PN.",
              "\\pf[BRANN,angry]Brann: Hope you packed heat-gloves, Champion! Quorum drills just punched through Cinderhorn's vent wall!"
            ]
          },
          3 => {
            :title => "Cinderhorn & Scaldwater", :map => 664,
            :opening => [
              "\\pf[BRANN,angry]Brann: Fools drilled straight into a live magma seam! Heatran is roaring in the upper pipe, and Volcanion's boiling the vents!",
              "\\pf[SIGRUN,neutral]Sigrun: Keep your stance low against the steam jets, \\PN. Calm both titans before the caldera blows its cap."
            ],
            :climax => [
              "\\pf[BRANN,happy]Brann: Now THAT is forge-grade steel! Both Heatran and Volcanion settled right back into the rock!",
              "\\pf[SIGRUN,neutral]Sigrun: Look south across the ash ridge. Dust plumes are climbing out of Duneholt Undersands."
            ],
            :aftermath => [
              "\\pf[SIGRUN,neutral]Sigrun: Dax didn't come to Ashkaar for a souvenir. He is trying to wake Groudon beneath Sahar's dunes.",
              "\\pf[BRANN,neutral]Brann: Go! I'll cap these vents while you shut Dax's drills down!"
            ]
          },
          4 => {
            :title => "Undersands Breach", :map => 783,
            :opening => [
              "\\pf[DAX,neutral]Dax: Gotta hand it to you, Champion. Everywhere I plant a charge, you show up before the dust even lands!",
              "\\pf[SAHAR,angry]Sahar: Stop that hydraulic hammer, Dax! One more strike splits the Undersands aquifer!"
            ],
            :climax => [
              "\\pf[DAX,neutral]Dax: Too late, Warden! Hear the bedrock groaning? Beat me fast if you want to greet Groudon standing up!",
              "\\pf[SAHAR,neutral]Sahar: Dax is beaten! Now stand beside me against the blazing sun, \\PN, and calm the continent's wrath!"
            ],
            :aftermath => [
              "\\pf[SAHAR,happy]Sahar: The crimson glare faded back to warm desert gold. The Undersands still stand.",
              "\\pf[SIGRUN,neutral]Sigrun: Sea and earth both woke on the same day, Champion. Only one sovereign answers that call: ascend Skyreach."
            ]
          },
          5 => {
            :title => "Skyreach Summit", :map => 746,
            :opening => [
              "\\pf[SIGRUN,neutral]Sigrun: Look straight up past the storm-clouds. A ribbon of emerald lightning is coiling above Skyreach Summit.",
              "\\pf[SIGRUN,happy]Sigrun: Rayquaza came down from the ozone layer to weigh the trainer who quieted both Kyogre and Groudon."
            ],
            :climax => [
              "\\pf[SIGRUN,neutral]Sigrun: No siphon, no Quorum interference here. Just open wind and an ancient dragon demanding your very best!",
              "\\pf[SIGRUN,happy]Sigrun: Rayquaza's roar cleared the clouds from horizon to horizon! Even the oldest Wardens never saw a sight like that."
            ],
            :aftermath => [
              "\\pf[TOVE,neutral]Mentor Tove: Celebrate for ten seconds, \\PN, then head west out of Driftwood Bastion to Ashen Atoll.",
              "\\pf[TOVE,neutral]Mentor Tove: Arch-Auditor Valerius Falk stepped onto the obsidian bridge in person. He is asking for you by name."
            ]
          },
          6 => {
            :title => "Ashen Atoll & Falk's Gambit", :map => 974,
            :opening => [
              "\\pf[ROWE,neutral]Falk: Good afternoon, Champion. Forgive the sulfur breeze. Geothermal vents make untidy meeting rooms, though dependable power sources.",
              "\\pf[ROWE,neutral]Falk: You have calmed forty ancient forces by sheer grit. Tell me honestly: who calms them ten years from now, when you are gone?"
            ],
            :climax => [
              "\\pf[ROWE,neutral]Falk: One careless winter, one rogue legend, and seven kingdoms starve. My Null-Crown writes permanence into Velmora's ledger.",
              "\\pf[ROWE,neutral]Falk: Remarkable. Even on volcanic rock, your balance holds. Still, this duel bought my caldera siphon the exact charge it needed."
            ],
            :aftermath => [
              "\\pf[ROWE,neutral]Falk: Close the blast-door vents behind me if you wish, Champion. You will find my vault waiting north of the ridge.",
              "\\pf[TOVE,angry]Mentor Tove: Falk's siphon shock just cracked four ancient disaster seals across the four kingdoms! Stabilize them before they spread!"
            ]
          },
          7 => {
            :title => "The Ruin Shrines", :map => 974,
            :opening => [
              "\\pf[LARCH,surprised]Professor Larch: Four cursed vessels from the oldest chronicles just broke loose: Wo-Chien, Chien-Pao, Ting-Lu, and Chi-Yu!",
              "\\pf[LARCH,neutral]Professor Larch: Falk's geothermal siphon rattled their stakes clean out of the ground. Every kingdom needs your help at once."
            ],
            :climax => [
              "\\pf[SAHAR,neutral]Sahar: Grudge, hatred, fear, and envy made flesh. Meet all four without letting their malice shake your team!",
              "\\pf[LARCH,happy]Professor Larch: All four Ruin shrines are quiet again! You kept Falk's recklessness from scarring the mainland."
            ],
            :aftermath => [
              "\\pf[MAREN,neutral]Broker Maren: We're closing in on Falk's final caches too. Keep pushing the Ledger and Hearth chains whenever you can.",
              "\\pf[ROOK,surprised]Rook: Champion! Look north of Driftwood Bastion! The sky above Starfall Observatory just split open in broad daylight!"
            ]
          }
        }
      },

      7 => {
        :title => "Truth, Ideals & Starfall",
        :sections => {
          1 => {
            :title => "Wishes, Sparks & Thoughts", :map => 973,
            :opening => [
              "\\pf[TAMSIN,happy]Tamsin: Before you climb to Starfall, five quiet Warden pins lit up across the mainland all at once!",
              "\\pf[BASTIAN,neutral]Bastian: Victini, Jirachi, Zeraora, Mew, and a crystalline Deoxys signal. Better to answer them cleanly before the sky tears wider."
            ],
            :climax => [
              "\\pf[DORIAN,happy]Dorian: Five mythic encounters, and not a single one left in a cage! Velmora is singing louder than ever.",
              "\\pf[MAGNUS,neutral]Magnus: Good warm-up, Champion. Because the thunder building over Stormwatch Roof isn't ordinary weather."
            ],
            :aftermath => [
              "\\pf[ILSA,neutral]Ilsa: Every psychic instrument in Lucent just pegged to maximum. Truth and Ideals are waking together.",
              "\\pf[ROOK,neutral]Rook: Sigrun and I are already at Stormwatch. Get up here fast, \\PN!"
            ]
          },
          2 => {
            :title => "The Tao Trio Awakening", :map => 746,
            :opening => [
              "\\pf[ROOK,surprised]Rook: Falk built a sky-array on Stormwatch's spire to yank black lightning and white flame into the same relay!",
              "\\pf[SIGRUN,neutral]Sigrun: Zekrom above Stormwatch, Reshiram in Wyrmscar, and Kyurem freezing Frostfang's heart. Answer all three dragons, Champion!"
            ],
            :climax => [
              "\\pf[ROOK,happy]Rook: Ideals met Truth, and the frozen husk between them bowed to your strength!",
              "\\pf[SIGRUN,angry]Sigrun: Wait! The lightning relay on the north parapet is still armed, and Dax is standing right beside the breaker!"
            ],
            :aftermath => [
              "\\pf[ROOK,neutral]Rook: One last Quorum officer holding the roof. Let's finish this cleanly.",
              "\\pf[DAX,neutral]Dax: Come on up, Champion! No traps, no tricks, just heavy steel under open thunder!"
            ]
          },
          3 => {
            :title => "Dax's Last Stand", :map => 746,
            :opening => [
              "\\pf[DAX,neutral]Dax: Falk pays on time, and I don't walk off a job halfway through. That's the whole speech.",
              "\\pf[DAX,neutral]Dax: You want the transit cipher for the Unfiled Vault? Pry it out of my gauntlets!"
            ],
            :climax => [
              "\\pf[DAX,neutral]Dax: ...Ha. Clean knockout on a storm-charged roof. Catch, Champion. That's the Vault transit cipher.",
              "\\pf[DAX,neutral]Dax: Tell Roman his right hook's got competition. And watch your step up at Starfall... Mireya's waiting."
            ],
            :aftermath => [
              "\\pf[SIGRUN,happy]Sigrun: Even Falk's own breacher knows which way the wind is turning now.",
              "\\pf[DARO,neutral]Daro: Starfall Observatory's three starlight lenses are locked off, \\PN. Climb north out of Driftwood Bastion and align the mirrors!"
            ]
          },
          4 => {
            :title => "Starfall Observatory Ascent", :map => 975,
            :opening => [
              "\\pf[DARO,neutral]Daro: Look down past the cliff wings. Nothing but cloud-sea between us and the ocean floor!",
              "\\pf[DARO,neutral]Daro: Six Ace trainers and three celestial lenses stand between this terrace and the astrolabe summit."
            ],
            :climax => [
              "\\pf[DARO,neutral]Daro: West Celestial Lens, East Zenith Lens, and Apex Astrolabe Lens... all three beams just locked into a single silver ring!",
              "\\pf[DARO,neutral]Daro: Whoa! The astrolabe isn't just opening the Sky-Bridge. It's stabilizing cosmic tears right across the plaza!"
            ],
            :aftermath => [
              "\\pf[LARCH,surprised]Professor Larch: Dialga, Palkia, Necrozma, Ultra Beasts, and Paradox echoes... all hovering in equilibrium above the lenses!",
              "\\pf[LARCH,neutral]Professor Larch: Steady them one by one, Champion! If those rifts collapse unchecked, the Observatory goes with them!"
            ]
          },
          5 => {
            :title => "Rifts of Space, Time & Paradox", :map => 975,
            :opening => [
              "\\pf[LARCH,neutral]Professor Larch: Nihilego and Poipole from Ultra Space; Walking Wake and Iron Leaves from distant eras!",
              "\\pf[LARCH,surprised]Professor Larch: And behind them... Dialga, Palkia, and the blinding prism of Necrozma itself!"
            ],
            :climax => [
              "\\pf[LARCH,happy]Professor Larch: Incredible! Every single rift closed without tearing a single tile off the marble!",
              "\\pf[LYRA,neutral]Mireya: ...You walked into tears of time and space and steadied all seven of them without a single Null-clamp."
            ],
            :aftermath => [
              "\\pf[LARCH,neutral]Professor Larch: Envoy Mireya! Wait, Champion, she isn't holding a siphon. She's holding her own Poké Balls.",
              "\\pf[LYRA,neutral]Mireya: Step onto the astrolabe ring, \\PN. I need to know once and for all whether Arch-Auditor Falk was wrong about the world."
            ]
          },
          6 => {
            :title => "Mireya Under Starlight", :map => 975,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: I grew up inside an Unfiled Vault. Falk told me the sky outside was chaos waiting to swallow us whole.",
              "\\pf[LYRA,neutral]Mireya: Show me the truth beneath these stars, Champion. Hold nothing back."
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: ...The stars aren't falling. They never were. Falk mistook his own fear for law.",
              "\\pf[LYRA,neutral]Mireya: Take my clearance crest. The Unfiled Vault lies beneath Ashen Atoll's north blast-door. When you breach it, I am fighting at your side."
            ],
            :aftermath => [
              "\\pf[LARCH,happy]Professor Larch: Welcome to the open sky, Mireya. We can use every honest pair of hands we have.",
              "\\pf[HARLAN,neutral]Harlan: One stop before we storm the Vault, \\PN. Meet me at Crownhaven. Director Orin Vey requested a parole hearing."
            ]
          },
          7 => {
            :title => "Atlas Complete", :map => 970,
            :opening => [
              "\\pf[LARCH,happy]Professor Larch: Every region, every reef, every cloud-piercing ridge! Our Living Atlas of Velmora and the Outer Shatter is whole!",
              "\\pf[LARCH,happy]Professor Larch: Not a ledger of cages, Champion, but a census of free neighbors."
            ],
            :climax => [
              "\\pf[LARCH,happy]Professor Larch: Accept the Living Atlas Diploma and this Shiny Charm! And whenever you are ready, I owe you one honest exhibition bout!",
              "\\pf[REID,happy]Reid: Now that the Atlas is stamped, let's go hear what Orin Vey has to say about his former Chief Actuary."
            ],
            :aftermath => [
              "\\pf[TESSA,neutral]Tessa: Harlan's waiting at Crownhaven with Dr. Solis. Everybody's in position for Episode 8.",
              "\\pf[REID,neutral]Reid: Time to crack open The Unfiled Vault and shut Falk's Null-Crown down for good."
            ]
          }
        }
      },

      8 => {
        :title => "The Unfiled Vault",
        :sections => {
          1 => {
            :title => "Parole Testimony & Vault Entry", :map => 491,
            :opening => [
              "\\pf[ORIN,neutral]Orin: Valerius Falk always sat quietly in the third row of my budget hearings. I thought him merely thorough.",
              "\\pf[ORIN,sad]Orin: I wanted to keep seven kingdoms warm. Falk would freeze them into glass so the numbers never change again."
            ],
            :climax => [
              "\\pf[SOLIS,neutral]Dr. Solis: Take this override cipher, \\PN. Orin signed the release himself. It breaks the outer lock of the Unfiled Vault.",
              "\\pf[HARLAN,neutral]Harlan: Vent the three geothermal valves on Ashen Atoll and breach the north blast-door. Reid, Mireya, and Solis will back you inside."
            ],
            :aftermath => [
              "\\pf[ORIN,neutral]Orin: Show my former actuary what you showed me atop the Prism Arena, Champion.",
              "\\pf[REID,happy]Reid: Blast-door's open! Stay sharp, \\PN, the Vault's outer rail-guards are already scrambling!"
            ]
          },
          2 => {
            :title => "Chamber 1: Resonance Switch-Rails", :map => 976,
            :opening => [
              "\\pf[REID,neutral]Reid: Heavy iron grates, blue resonance barriers, and paired pressure switches on both wings. Classic black-budget paranoid design.",
              "\\pf[REID,happy]Reid: Hit either side switch to drop the blue rail gate! Wait... Kellen and Calista are holding the conduit bridge together!"
            ],
            :climax => [
              "\\pf[CALISTA,neutral]Calista: Two against two, Champion? How delightfully messy! Kellen, flood the rails while I invert the room!",
              "\\pf[REID,happy]Reid: Boom! Both Envoys down! Take a breather, Kellen and Calista. Your audit just got closed!"
            ],
            :aftermath => [
              "\\pf[SOREN,neutral]Kellen: ...Go on, then. Finish what you started. Just make sure Velmora survives your victory.",
              "\\pf[LYRA,neutral]Mireya: Chamber 2's mirror interlock is straight ahead. Let Reid guard the rear; this next hall is mine to walk with you."
            ]
          },
          3 => {
            :title => "Chamber 2: Null-Shield Mirrors", :map => 976,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: Three linked mirror consoles lock the northern stairwell. Toggle them cleanly until every lens shines gold.",
              "\\pf[DAX,neutral]Dax: Well, look who switched coats! Mireya, you sure you want to trade punches with the Vault Chief Guard and me?"
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: I spent eighteen years obeying locks, Dax. Today I open them. Stand with me, Champion!",
              "\\pf[DAX,neutral]Dax: ...Ha! Alright, kid, you grew a spine outside the concrete. Go tell Falk his security chief tapped out."
            ],
            :aftermath => [
              "\\pf[LYRA,neutral]Mireya: The mirror gate is open, and Chamber 3 lies just up the stairs. Wait... feel that freezing pull to the west?",
              "\\pf[SOLIS,surprised]Dr. Solis: Falk's Containment Core is overloading! It ripped a glowing Distortion Tear straight into Antumbra's Distortion Core!"
            ]
          },
          4 => {
            :title => "The Distortion Tear", :map => 910,
            :opening => [
              "\\pf[SOLIS,surprised]Dr. Solis: Step through that west mirror pad, \\PN! Gravity is inverting inside the tear, and Giratina is staring right back at us!",
              "\\pf[LYRA,neutral]Mireya: If Giratina tears loose through the Vault floor, Ashen Atoll collapses into the sea. Meet it in the Inverse realm!"
            ],
            :climax => [
              "\\pf[SOLIS,neutral]Dr. Solis: The inverted field is steadying! Giratina sees you aren't the one who tore its doorway open!",
              "\\pf[SOLIS,happy]Dr. Solis: The tear sealed down to a safe hum! Now climb back to the Containment Core before Falk finishes the Null-Crown!"
            ],
            :aftermath => [
              "\\pf[LYRA,neutral]Mireya: Falk is standing right beside the central console. He didn't even flinch when the room shook.",
              "\\pf[ROWE,neutral]Falk: Punctual as always, Champion. And Mireya... how disappointing to find you standing on the debit side of the ledger."
            ]
          },
          5 => {
            :title => "Chamber 3: Glitch-Phase Core", :map => 976,
            :opening => [
              "\\pf[ROWE,neutral]Falk: Behold the prototype Null-Crown. One synthetic Nineteenth Plate calibrated to mute every erratic miracle on this planet.",
              "\\pf[ROWE,neutral]Falk: The field around this console is glitching at maximum frequency. Let us see whether courage survives arithmetic."
            ],
            :climax => [
              "\\pf[ROWE,neutral]Falk: ...Extraordinary. You broke my prototype ring on my own ground. Yet the Nineteenth Plate is already ninety-nine percent tuned.",
              "\\pf[ROWE,neutral]Falk: One final harmonic remains: the open sky above The Nineteenth Dais. Follow me north from Starfall Observatory, if you dare."
            ],
            :aftermath => [
              "\\pf[SOLIS,angry]Dr. Solis: He warped straight to the summit ring above Starfall! We can still strip a layer off his Null-Crown if Maren's relay run is finished!",
              "\\pf[HARLAN,neutral]Harlan: First return to Crownhaven, \\PN. All four Zygarde Cores are singing in unison. Velmora's guardian wants to answer before the final climb."
            ]
          },
          6 => {
            :title => "The Quiet Vigil Complete", :map => 491,
            :opening => [
              "\\pf[HARLAN,happy]Harlan: Four cores across four horizons, gathered right here on Crownhaven's open terrace.",
              "\\pf[MINA,happy]Mina: Look at that emerald crest rising into the twilight! Zygarde Complete is answering Velmora's call!"
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Test yourself against the guardian of balance, Champion. Show it what we are climbing to protect!",
              "\\pf[MINA,happy]Mina: Zygarde stands with you! Every chain we walked, Atlas, Ledger, Hearths, and Vigil, just came together."
            ],
            :aftermath => [
              "\\pf[HARLAN,neutral]Harlan: Before we cross to The Nineteenth Dais, the Prism Arena has one proud tradition left for a reigning Champion.",
              "\\pf[REID,happy]Reid: Remember our promise on Ferrow's pier, \\PN? Five-round Champion Defence, starting right now!"
            ]
          }
        }
      },

      9 => {
        :title => "The Nineteenth Dais",
        :sections => {
          1 => {
            :title => "The Five-Round Champion Defence", :map => 491,
            :opening => [
              "\\pf[REID,happy]Reid: No Directorate, no emergency, no strings attached! Just five challengers claiming their shot at the Champion's throne!",
              "\\pf[ROMAN,happy]Roman: Step aside, orange jacket. You get round one, then Tessa, Mila, me, and the big man Harlan himself!"
            ],
            :climax => [
              "\\pf[HARLAN,happy]Harlan: Four rivals down and you haven't lost a step! Come on, Champion, show your predecessor how bright the new crown shines!",
              "\\pf[HARLAN,happy]Harlan: Five for five! The throne is yours without a shadow of a doubt, \\PN."
            ],
            :aftermath => [
              "\\pf[TESSA,happy]Tessa: Okay, okay, I admit it... maybe the Champion's title actually suits you. Don't let it go to your head.",
              "\\pf[ASTRID,neutral]Captain Astrid: All ships and air-skiffs are fueled! Every Warden in Velmora is inbound for The Nineteenth Dais!"
            ]
          },
          2 => {
            :title => "The Outer Honor Guard", :map => 975,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: Three elite Quorum holdouts have locked the Starfall Sky-Bridge leading north to The Nineteenth Dais.",
              "\\pf[LYRA,neutral]Mireya: They are Falk's finest auditors. Clear the sky-bridge so Astrid's fleet can anchor around the outer ring!"
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Sky-bridge clear! Look ahead past the twin pylons... eighteen obelisks suspended above the twilight sea: seventeen glowing for the Plates, and the eighteenth stone standing bare.",
              "\\pf[HARLAN,neutral]Harlan: And standing dead-center beneath a fractured black spire is Arch-Auditor Valerius Falk."
            ],
            :aftermath => [
              "\\pf[HARLAN,neutral]Harlan: I'll hold the bridgehead right here so nobody disturbs your ring. Walk up those marble steps, Champion.",
              "\\pf[ASTRID,neutral]Captain Astrid: Eighteen Wardens just touched down along the outer obelisks! You've got the entire region behind you, \\PN!"
            ]
          },
          3 => {
            :title => "The Eighteen Obelisks", :map => 977,
            :opening => [
              "\\pf[DORIAN,happy]Dorian: Eighteen Wardens, seventeen living Plates answering the uncarved stone, and the whole sea gleaming below! Quite a stage for an encore!",
              "\\pf[MAREN,happy]Broker Maren: Hey, Falk! Remember those four black-budget siphon caches you hid across Velmora? Astrid and I just blew the master relay!"
            ],
            :climax => [
              "\\pf[ROWE,neutral]Falk: ...A measurable loss of one full containment barrier. Thorough work, Broker Maren. Yet three barriers remain more than sufficient.",
              "\\pf[ROWE,neutral]Falk: Step onto the golden sunburst, Champion. Let the final audit begin."
            ],
            :aftermath => [
              "\\pf[HARLAN,neutral]Harlan: Whatever happens on that altar, Velmora stands free with you, \\PN!",
              "\\pf[ROWE,neutral]Falk: Draw your team. Show me whether a free world can balance its own accounts."
            ]
          },
          4 => {
            :title => "Final Post-Game Boss: Arch-Auditor Valerius Falk", :map => 977,
            :opening => [
              "\\pf[ROWE,neutral]Falk: Seventeen Plates brought storms, droughts, and miracles alike, and even your empty eighteenth shrine bred myth and war. My Nineteenth Plate closes the ledger with silence, safety, and certainty.",
              "\\pf[ROWE,neutral]Falk: You chose uncertainty for a million souls. Defend that choice before the Null-Crown!"
            ],
            :climax => [
              "\\pf[ROWE,neutral]Falk: ...The brass clasp snapped. Every bar of the Null-Crown just shattered into harmless twilight dust.",
              "\\pf[ROWE,neutral]Falk: I kept a clean ledger for thirty years, Champion, and still failed to measure what stands behind you on this ring."
            ],
            :aftermath => [
              "\\pf[ROWE,neutral]Falk: Here is my ledger, Harlan. No tricks, no escape warp. Velmora's future clearly belongs to its own people.",
              "\\pf[HARLAN,neutral]Harlan: Wait... look above the golden sunburst! The fractured Nineteenth Obelisk is fading, and pure light is descending!"
            ]
          },
          5 => {
            :title => "The Convergence: Arceus", :map => 977,
            :opening => [
              "\\pf[HARLAN,surprised]Harlan: Not chained by a Crucible, not summoned by a ledger... Arceus descended to The Nineteenth Dais of its own free will!",
              "\\pf[LARCH,happy]Professor Larch: Seventeen unchained Plates humming around the clear eighteenth stone, in harmony with the open sea! Step onto the sunburst, \\PN. It is calling only for you."
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Every color of Velmora's sky just met on one ring. Give the Creator the proudest battle of your journey!",
              "\\pf[LARCH,happy]Professor Larch: It answered your Poké Ball freely! The Glass Horizon is open forever!"
            ],
            :aftermath => [
              "\\pf[ASTRID,happy]Captain Astrid: All hands, weigh anchor for Ferrow's Landing and Driftwood Bastion! Sunset harbor feast starts in an hour!",
              "\\pf[REID,happy]Reid: Come on, Champion! Last one down to the pier buys dinner for all eighteen Wardens!"
            ]
          },
          6 => {
            :title => "Grand Epilogue", :map => 100,
            :opening => [
              "\\pf[JUNO,happy]Juno: Look out across Ferrow's Bay, \\PN. Not a single cloud trapped by glass, and Lapras is singing past the breakwater.",
              "\\pf[TESSA,happy]Tessa: My brother's already packing his team for the Prism Pavilion! Careful, Champion, half of Velmora is training to take your belt."
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: Mentor Tove offered me a scout's post at Driftwood Bastion. Strange how big the horizon looks when nobody locks the doors.",
              "\\pf[TOVE,happy]Mentor Tove: And the Prism Pavilion Sovereign Rush and Crownhaven Champion Defence stay open whenever you itch for a fight!"
            ],
            :aftermath => [
              "\\pf[MILA,happy]Mila: Seven hearths burning warm, twelve outer islands charted, and a whole road still ahead of us.",
              "\\pf[REID,happy]Reid: What do you say, \\PN? Ready to see what tomorrow brings under Velmora's open sky?"
            ]
          }
        }
      }
    }.freeze

    #===========================================================================
    # 2. ALL 4 CROSS-EPISODE QUEST CHAINS / 16 STEPS (Parts 1-4 Each)
    #===========================================================================
    CHAINS = {
      :PG_CHAIN_ATLAS => {
        :title => "Larch's Living Atlas",
        :parts => {
          1 => {
            :map => 970, :title => "150 Registered Species",
            :offer => [
              "\\pf[LARCH,happy]Professor Larch: Help me build Velmora's first free Living Atlas! Reach 150 caught species and check in right here at Breakwater Reach."
            ],
            :progress => [
              "\\pf[LARCH,neutral]Professor Larch: Keep exploring both the mainland and the Outer Shatter reefs! Bring me 150 registered entries for Part 1."
            ],
            :complete => [
              "\\pf[LARCH,happy]Professor Larch: One hundred and fifty species logged in fresh ink! Take this Exp. Charm upgrade and 30 Ultra Balls for the road."
            ]
          },
          2 => {
            :map => 970, :title => "300 Registered Species",
            :offer => [
              "\\pf[LARCH,neutral]Professor Larch: Our shelves are filling fast! Push your Living Atlas to 300 caught species as you chart the outer islands."
            ],
            :progress => [
              "\\pf[LARCH,neutral]Professor Larch: Almost halfway through the regional census! Return once you pass 300 entries."
            ],
            :complete => [
              "\\pf[LARCH,happy]Professor Larch: Three hundred entries verified! Please take these two Ability Patches and five Rare Candies with my thanks."
            ]
          },
          3 => {
            :map => 970, :title => "500 Registered Species",
            :offer => [
              "\\pf[LARCH,neutral]Professor Larch: Five hundred species is a lifetime's dream for a field naturalist. Show me what a Champion's Pokédex can hold!"
            ],
            :progress => [
              "\\pf[LARCH,neutral]Professor Larch: Check the Dive trenches of Tide-Vault Shoals and the vents of Ashen Atoll! 500 entries is within reach."
            ],
            :complete => [
              "\\pf[LARCH,happy]Professor Larch: Five hundred! By the stars, \\PN, accept this Master Ball and two Gold Bottle Caps from the Registry!"
            ]
          },
          4 => {
            :map => 970, :title => "Complete Velmora & Outer Shatter Registry",
            :offer => [
              "\\pf[LARCH,happy]Professor Larch: One final chapter remains: complete the full Velmora and Outer Shatter Registry, and I will challenge you myself!"
            ],
            :progress => [
              "\\pf[LARCH,neutral]Professor Larch: Just a handful of rare silhouettes left on the wall chart. Bring the completed Atlas home when you are ready."
            ],
            :complete => [
              "\\pf[LARCH,happy]Professor Larch: Every single page complete! Accept the Living Atlas Diploma and this Shiny Charm, and step outside for our exhibition bout!"
            ]
          }
        }
      },

      :PG_CHAIN_LEDGER => {
        :title => "The Unfiled Ledger",
        :parts => {
          1 => {
            :map => 181, :title => "Raid Siphon Cache #1 (Lumen Under-Grid)",
            :offer => [
              "\\pf[MAREN,neutral]Broker Maren: Falk hid four off-books siphon caches feeding power to his Null-Crown. First one's humming right beneath Lumen's Under-Grid."
            ],
            :progress => [
              "\\pf[MAREN,neutral]Broker Maren: Clear the Quorum auditors out of Lumen Under-Grid and crack Siphon Cache #1."
            ],
            :complete => [
              "\\pf[MAREN,happy]Broker Maren: Cache #1 gutted! Fifty thousand pokedollars off Falk's own payroll plus a crisp Choice Scarf for your trouble."
            ]
          },
          2 => {
            :map => 972, :title => "Sink Siphon Cache #2 (Tide-Vault Reef)",
            :offer => [
              "\\pf[ASTRID,neutral]Captain Astrid: My sonar picked up Falk's second cache anchored under the coral arches of Tide-Vault Shoals. Let's sink it."
            ],
            :progress => [
              "\\pf[ASTRID,neutral]Captain Astrid: Sweep the eastern Dive reef at Tide-Vault Shoals and pull the plug on Cache #2."
            ],
            :complete => [
              "\\pf[ASTRID,happy]Captain Astrid: Down to the seabed it goes! Salvaged a Choice Specs and an Ability Capsule straight from their lockbox."
            ]
          },
          3 => {
            :map => 249, :title => "Dismantle Cache #3 (Slag-Vault)",
            :offer => [
              "\\pf[MAREN,neutral]Broker Maren: Third relay is tapped straight into the old Ashkaar Slag-Vault furnaces. Shut it down before Falk draws another watt."
            ],
            :progress => [
              "\\pf[MAREN,neutral]Broker Maren: Head back to the Slag-Vault and break Siphon Cache #3."
            ],
            :complete => [
              "\\pf[MAREN,happy]Broker Maren: Three down, one left! Take this Life Orb and Assault Vest off their supply pallet."
            ]
          },
          4 => {
            :map => 974, :title => "Destroy Master Relay #4 (Ashen Atoll Bunker)",
            :offer => [
              "\\pf[ASTRID,neutral]Captain Astrid: Last piece of the puzzle is Falk's Master Relay tucked on Ashen Atoll's west thermal shelf. Blow it, and his Null-Crown loses a whole shield bar!"
            ],
            :progress => [
              "\\pf[MAREN,neutral]Broker Maren: Crack Master Relay #4 on Ashen Atoll before you face Falk atop The Nineteenth Dais."
            ],
            :complete => [
              "\\pf[MAREN,happy]Broker Maren: Boom! Master Relay #4 is scrap! When you meet Falk on The Nineteenth Dais, his Null-Crown starts one full shield bar down!"
            ]
          }
        }
      },

      :PG_CHAIN_HEARTHS => {
        :title => "Rebuilding the Seven Hearths",
        :parts => {
          1 => {
            :map => 140, :title => "Saltmere Breakwater Restoration",
            :offer => [
              "\\pf[MARISOL,happy]Marisol: With the Accord gone, Saltmere's fishers are finally rebuilding the outer breakwater! Help us clear tide-debris and haul fresh timber."
            ],
            :progress => [
              "\\pf[MARISOL,neutral]Marisol: Bring the salvaged harbor timber to the Saltmere breakwater crew whenever you pass by."
            ],
            :complete => [
              "\\pf[MARISOL,happy]Marisol: Look at that seawall gleam! The guild opened a full Nature Mint stall right here on the pier to celebrate."
            ]
          },
          2 => {
            :map => 220, :title => "Mirefen Clinic Wing",
            :offer => [
              "\\pf[CORVIN,neutral]Corvin: Mirefen's old apothecary wing is finally expanding into a real free clinic. Deliver these clean bog-herbs and glass vials for us."
            ],
            :progress => [
              "\\pf[CORVIN,neutral]Corvin: Bring the fresh herb bundles to Mirefen's clinic porch when you have a free minute."
            ],
            :complete => [
              "\\pf[CORVIN,happy]Corvin: Every cot stocked and every lamp lit. Our new Bottle Cap Exchange is open to you any day of the week, Champion."
            ]
          },
          3 => {
            :map => 200, :title => "Duneholt Oasis Well",
            :offer => [
              "\\pf[SAHAR,neutral]Sahar: Old Directorate valves choked Duneholt's east aquifer for twenty years. Help me clear the silt stone so the oasis runs clear."
            ],
            :progress => [
              "\\pf[SAHAR,neutral]Sahar: Meet me by Duneholt's east wellhead and help clear the limestone plug."
            ],
            :complete => [
              "\\pf[SAHAR,happy]Sahar: Listen to clear cold water singing through the square! Our elders opened a free Move Relearner pavilion in your honor."
            ]
          },
          4 => {
            :map => 491, :title => "Crownhaven Open Opera Gala",
            :offer => [
              "\\pf[DORIAN,happy]Dorian: One final hearth to kindle: a free gala at Crownhaven Opera open to every farmer, fisher, and child from all seven kingdoms!"
            ],
            :progress => [
              "\\pf[DORIAN,neutral]Dorian: Deliver the final invitations to the opera ushers so the curtains can rise tonight."
            ],
            :complete => [
              "\\pf[DORIAN,happy]Dorian: Standing ovation from floor to rafters! Wear this Prism Ribbon proudly, Champion. Every restored hearth will toast you at the Epilogue."
            ]
          }
        }
      },

      :PG_CHAIN_VIGIL => {
        :title => "The Quiet Vigil",
        :parts => {
          1 => {
            :map => 970, :title => "Zygarde Core #1 (Breakwater Cliffs)",
            :offer => [
              "\\pf[HARLAN,neutral]Harlan: Four dormant Zygarde Cores are waking in response to Falk's siphons. Mina traced Core #1 to the cliff road by Breakwater Reach."
            ],
            :progress => [
              "\\pf[MINA,neutral]Mina: Look for an emerald shimmer along the limestone rim near Breakwater Reach and Lacecliff Walk."
            ],
            :complete => [
              "\\pf[MINA,happy]Mina: Core #1 synced! Twenty percent of the cell network just lit up green on Harlan's compass."
            ]
          },
          2 => {
            :map => 661, :title => "Zygarde Core #2 (Ironway Basalt)",
            :offer => [
              "\\pf[HARLAN,neutral]Harlan: Core #2 is humming beneath the basalt arches of the Ironway. Reach it before Quorum prospectors disturb the seam."
            ],
            :progress => [
              "\\pf[HARLAN,neutral]Harlan: Sweep the Ironway canyon for the second emerald core."
            ],
            :complete => [
              "\\pf[HARLAN,happy]Harlan: Half the cell network harmonized! Keep this Zygarde Cell Cube safe, Champion."
            ]
          },
          3 => {
            :map => 860, :title => "Zygarde Core #3 (Gloamwood Roots)",
            :offer => [
              "\\pf[MINA,neutral]Mina: The third Core answered right when Celebi healed Gloamwood! Let's link it beneath the ancient canopy."
            ],
            :progress => [
              "\\pf[MINA,neutral]Mina: Check the moss terrace inside Gloamwood for Core #3."
            ],
            :complete => [
              "\\pf[MINA,happy]Mina: Three cores singing in chorus! Harlan says his friend at the terrace can now teach Core Enforcer too!"
            ]
          },
          4 => {
            :map => 491, :title => "Zygarde Core #4 (Crownhaven Terrace)",
            :offer => [
              "\\pf[HARLAN,neutral]Harlan: The fourth and final Core waits atop Crownhaven's open terrace. Bring the Cell Cube up to meet Zygarde Complete."
            ],
            :progress => [
              "\\pf[HARLAN,neutral]Harlan: Meet Mina and me on Crownhaven Terrace whenever your team is ready for a Lv. 98 guardian trial."
            ],
            :complete => [
              "\\pf[HARLAN,happy]Harlan: Four cores, one guardian of Velmora's balance. You have earned the right to stand beside Zygarde on The Nineteenth Dais."
            ]
          }
        }
      }
    }.freeze

    #===========================================================================
    # 3. ALL 20 UNSEEN QUORUM VILLAIN BATTLES (Intro / Shield-Break / Defeat / Post)
    #===========================================================================
    QUORUM_BATTLES = {
      1 => {
        :who => :QUORUM_CALISTA, :ep => "1.3", :map => 708, :field => :FLOWER_GARDEN, :bars => 2,
        :pre_battle   => "\\pf[CALISTA,neutral]Calista: Touch one copper needle on this tree, Champion, and I will test my latest venom on your team!",
        :shield_break => ["\\pf[CALISTA,neutral]Calista: Oh, splendid! Keep swinging through the petals, let my Glimmora scatter its toxic crystal dust!"],
        :defeat       => "\\pf[CALISTA,neutral]Calista: Tch! You shattered my tuning fork! Fine, let the masked brat keep its little grove!",
        :post_battle  => "\\pf[CALISTA,neutral]Calista: Remember the Unseen Quorum, Champion. Next time I bring a proper laboratory!"
      },
      2 => {
        :who => :QUORUM_SOREN, :ep => "1.5", :map => 970, :field => :BEACH, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: Breakwater Reach is sealed by Continuity Order. Step back aboard Astrid's boat or face the tide.",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Clean strike. Now watch what happens when the undertow catches your heels!"],
        :defeat       => "\\pf[SOREN,neutral]Kellen: ...My harbor line broke. Pull the skiff clear of the pilings.",
        :post_battle  => "\\pf[SOREN,neutral]Kellen: Sail into the Outer Shatter if you must, Champion. Sixty-nine waking storms wait past that reef."
      },
      3 => {
        :who => :QUORUM_CALISTA, :ep => "2.2", :map => 788, :field => :CAVE, :bars => 2,
        :pre_battle   => "\\pf[CALISTA,neutral]Calista: Welcome to my distorted stone parlor! Let us see how your precious speed holds up inside Trick Room!",
        :shield_break => ["\\pf[CALISTA,neutral]Calista: Hahaha! Crack one barrier and the echo only rings louder off the Braille walls!"],
        :defeat       => "\\pf[CALISTA,neutral]Calista: Impossible! My inverted tempo was mathematically airtight!",
        :post_battle  => "\\pf[CALISTA,neutral]Calista: Keep your noisy golems, then. The Quorum already logged half their resonance curve."
      },
      4 => {
        :who => :QUORUM_LYRA, :ep => "2.6", :map => 971, :field => :GLASS_DUNES, :bars => 2,
        :pre_battle   => "\\pf[LYRA,neutral]Mireya: Every step north leads deeper into waters you cannot govern. Prove your footing on Shatterglass Causeway.",
        :shield_break => ["\\pf[LYRA,neutral]Mireya: You did not blink when the sea-glass sheared. Faster, then."],
        :defeat       => "\\pf[LYRA,neutral]Mireya: ...Cleanly won. Pass into Driftwood Bastion.",
        :post_battle  => "\\pf[LYRA,neutral]Mireya: Do not mistake a single victory for safety, Champion. Falk has already calculated your route."
      },
      5 => {
        :who => :QUORUM_DAX, :ep => "3.2", :map => 699, :field => :GLITCH, :bars => 2,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Glitching concrete, live voltage, and a Champion knocking on my blast door? Best shift I've worked all month!",
        :shield_break => ["\\pf[DAX,neutral]Dax: Ha! Felt that right through my gauntlets! Crank the magnets up to redline!"],
        :defeat       => "\\pf[DAX,neutral]Dax: Whoa! Alright, alright, you hit harder than a foundry press!",
        :post_battle  => "\\pf[DAX,neutral]Dax: Better duck, kid. All that noise just woke the cannon in the prototype bay!"
      },
      6 => {
        :who => :QUORUM_DAX, :ep => "3.5", :map => 263, :field => :FACTORY, :bars => 2,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Champion and your heavy-hitting pal Roman? Perfect! Let's shake the Iron Pit floor right off its bolts!",
        :shield_break => ["\\pf[DAX,neutral]Dax: Good combo! Now brace both boots before Excadrill tears this grating apart!"],
        :defeat       => "\\pf[DAX,neutral]Dax: Ngh! Two against my breacher rig and you didn't even budge!",
        :post_battle  => "\\pf[DAX,neutral]Dax: Enjoy the dust, kids. Falk's Null-Crown doesn't care who holds the Iron Pit."
      },
      7 => {
        :who => :QUORUM_SOREN, :ep => "4.2", :map => 900, :field => :WATER_SURFACE, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: Auditor Deck Squad, lock shields! Keep Astrid and the Champion off the siphon winch!",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Hold formation! Rain and steel do not yield to a boarding hook!"],
        :defeat       => "\\pf[SOREN,neutral]Kellen: The winch cables snapped! Fall back to the cutter!",
        :post_battle  => "\\pf[ASTRID,happy]Captain Astrid: Ha! That's one Quorum siphon barge out of commission!"
      },
      8 => {
        :who => :QUORUM_SOREN, :ep => "4.4", :map => 972, :field => :UNDERWATER, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: Down here the current answers nobody's slogans, Champion. Let the pressure teach you why Falk is right.",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Palafin! Dive straight through their guard and show them the weight of the trench!"],
        :defeat       => "\\pf[SOREN,neutral]Kellen: ...Even fathoms down, you never broke formation.",
        :post_battle  => "\\pf[SOREN,neutral]Kellen: My brother's sloop had no Champion to steady its sails. That is why I cannot stop."
      },
      9 => {
        :who => :QUORUM_SOREN, :ep => "4.6", :map => 905, :field => :STORMFRONT, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: Shardfall's four altars will power the maritime ring! Stand back, Marisol, or sink with the Champion!",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Lightning across the water! Push every buoy to full output!"],
        :defeat       => "\\pf[SOREN,neutral]Kellen: ...No buoys left. No wind left. Withdraw the fleet.",
        :post_battle  => "\\pf[SOREN,neutral]Kellen: You won the strait, Champion. Let us see whether you can hold the mainland when Calista strikes."
      },
      10 => {
        :who => :QUORUM_CALISTA, :ep => "5.2", :map => 768, :field => :MINDSCAPE, :bars => 2,
        :pre_battle   => "\\pf[CALISTA,neutral]Calista: Sweet dreams, Champion! Inside a waking Mindscape, my Mega Gardevoir reads every move before you blink!",
        :shield_break => ["\\pf[CALISTA,neutral]Calista: Stop breaking my focus! The harmonic pitch is singing right inside my skull!"],
        :defeat       => "\\pf[CALISTA,neutral]Calista: No! The prism cracked! My readings, my whole night's harvest!",
        :post_battle  => "\\pf[CALISTA,neutral]Calista: Tell Dr. Solis I do not need her approval! Falk sees my genius clearly!"
      },
      11 => {
        :who => :QUORUM_LYRA, :ep => "5.5", :map => 860, :field => :NEW_MOON, :bars => 2,
        :pre_battle   => "\\pf[LYRA,neutral]Mireya: Celebi restored these trees without force. Tell me how, Champion, while my blade tests your answer.",
        :shield_break => ["\\pf[LYRA,neutral]Mireya: ...Not a trace of cruelty in your commands. Even under a New Moon."],
        :defeat       => "\\pf[LYRA,neutral]Mireya: My Kingambit bowed first. I have my answer.",
        :post_battle  => "\\pf[LYRA,neutral]Mireya: Do not chase me tonight. Look down by the moss once I am gone."
      },
      12 => {
        :who => :QUORUM_SOREN, :ep => "6.2", :map => 308, :field => :FROZEN_LAKE, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: One last trench, one last stand. If Kyogre wakes unchecked, half the coast drowns. I will not watch that happen again!",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Aurora Veil up! Baxcalibur, freeze the entire ice shelf solid!"],
        :defeat       => "\\pf[SOREN,neutral]Kellen: ...My hands are empty. Go face Kyogre, Champion. Keep my brother's sea safe." ,
        :post_battle  => "\\pf[SOREN,neutral]Kellen: If you truly tame the sea without chains... maybe Falk's ledger wasn't the only way."
      },
      13 => {
        :who => :QUORUM_DAX, :ep => "6.4", :map => 783, :field => :DESERT, :bars => 2,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Sandstorm's howling, bedrock's cracking, and Mega Tyranitar's itching for a rumble! Come get it, Champion!",
        :shield_break => ["\\pf[DAX,neutral]Dax: Oho! Cracked Tyranitar's armor clean! Now let's see how you handle full sun and sand!"],
        :defeat       => "\\pf[DAX,neutral]Dax: Flat on my back in the dunes! Man, you never get tired, do you?",
        :post_battle  => "\\pf[DAX,neutral]Dax: Groudon's awake behind me. Good luck, kid. You're gonna need every badge you've got."
      },
      14 => {
        :who => :QUORUM_ROWE, :ep => "6.6", :map => 974, :field => :VOLCANIC, :bars => 3,
        :pre_battle   => "\\pf[ROWE,neutral]Falk: Let us inspect your credentials directly, Champion. No Envoys, no proxies. Just ledger against idealism.",
        :shield_break => [
          "\\pf[ROWE,neutral]Falk: Impressive cadence. Let us adjust the column weights accordingly.",
          "\\pf[ROWE,neutral]Falk: My Mega Metagross calculates three turns ahead of a standard arena. Let us test its fourth."
        ],
        :defeat       => "\\pf[ROWE,neutral]Falk: A clean tactical defeat. I record it without resentment.",
        :post_battle  => "\\pf[ROWE,neutral]Falk: Yet my caldera siphon completed its cycle forty seconds ago. We shall meet again inside the Vault."
      },
      15 => {
        :who => :QUORUM_DAX, :ep => "7.3", :map => 746, :field => :STORMFRONT, :bars => 2,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Last contract on my clipboard, Champion! Hold the Stormwatch lightning rods until Falk's signal clears!",
        :shield_break => ["\\pf[DAX,neutral]Dax: Mega Aggron's still standing! Bring every ounce of thunder you've got!"],
        :defeat       => "\\pf[DAX,neutral]Dax: ...Ha. Contract's void. You beat me fair and square, kid.",
        :post_battle  => "\\pf[DAX,neutral]Dax: Take the Vault cipher. Go knock that smug brass notebook right out of Falk's hands."
      },
      16 => {
        :who => :QUORUM_LYRA, :ep => "7.6", :map => 975, :field => :STARLIGHT, :bars => 3,
        :pre_battle   => "\\pf[LYRA,neutral]Mireya: If I break my oath to Valerius Falk tonight, I do it because you proved a free sky can stand. Show me!",
        :shield_break => [
          "\\pf[LYRA,neutral]Mireya: Starlight answers conviction, not obedience. Keep pressing, Champion!",
          "\\pf[LYRA,neutral]Mireya: Mega Salamence, soar above the astrolabe! Give \\PN everything we have!"
        ],
        :defeat       => "\\pf[LYRA,neutral]Mireya: ...I see it now. Clear as starlight over open water.",
        :post_battle  => "\\pf[LYRA,neutral]Mireya: The Unfiled Vault waits beneath Ashen Atoll. When you open its iron gate, I walk beside you."
      },
      17 => {
        :who => :QUORUM_CALISTA, :ep => "8.2", :map => 976, :field => :FACTORY, :bars => 3,
        :pre_battle   => "\\pf[CALISTA,neutral]Calista: Two champions-in-training against the Quorum's finest mind and finest captain? Delightful! Kellen, take the left rail!",
        :shield_break => [
          "\\pf[SOREN,neutral]Kellen: Their tag rhythm is tighter than I expected. Cover my flank, Calista!",
          "\\pf[CALISTA,neutral]Calista: Don't tell me how to conduct a symphony, Kellen! Maximum resonance!"
        ],
        :defeat       => "\\pf[CALISTA,neutral]Calista: No... my glassware, my equations, all overturned by two stubborn road-kids!",
        :post_battle  => "\\pf[SOREN,neutral]Kellen: Drop the flasks, Calista. It is over. Let them climb to Falk."
      },
      18 => {
        :who => :QUORUM_DAX, :ep => "8.3", :map => 976, :field => :NEON_GRID, :bars => 3,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Vault Chief Guard on my right, rebel Envoy Mireya on your left! Light up the Neon Grid and let's go!",
        :shield_break => [
          "\\pf[DAX,neutral]Dax: Nice follow-up, Mireya! Never saw you smile in a fight before today!",
          "\\pf[DAX,neutral]Dax: Last charge in the capacitors! Show me if the pair of you can crack Chamber 2!"
        ],
        :defeat       => "\\pf[DAX,neutral]Dax: Lights out! Chief Guard's down and my gauntlets are smoking!",
        :post_battle  => "\\pf[LYRA,neutral]Mireya: Stay out of trouble when Harlan's wardens come down the lift, Dax. Chamber 3 is straight ahead, \\PN."
      },
      19 => {
        :who => :QUORUM_ROWE, :ep => "8.5", :map => 976, :field => :GLITCH, :bars => 3,
        :pre_battle   => "\\pf[ROWE,neutral]Falk: You reached my Containment Core with Orin's cipher and my own Vanguard at your side. A fascinating anomaly.",
        :shield_break => [
          "\\pf[ROWE,neutral]Falk: First damping ring breached. Recalibrating the Null-Crown phase frequency.",
          "\\pf[ROWE,neutral]Falk: Second ring gone. Even amidst corrupted space, your partners refuse to falter."
        ],
        :defeat       => "\\pf[ROWE,neutral]Falk: The Vault floor is yours. Yet the Null-Crown needs only one open sky to seal its nineteenth chord.",
        :post_battle  => "\\pf[ROWE,neutral]Falk: Meet me atop The Nineteenth Dais, Champion. Let Velmora's highest stone decide who is right."
      },
      20 => {
        :who => :QUORUM_ROWE, :ep => "9.4", :map => 977, :field => :PRISM_ARENA, :bars => 4,
        :pre_battle   => "\\pf[ROWE,neutral]Falk: Eighteen obelisks below, eighteen Wardens watching, and one synthetic Crown to silence every storm forever. Begin.",
        :pre_battle_ledger => "\\pf[ROWE,neutral]Falk: Broker Maren stripped one full barrier from my Crown. Clever. Let us see whether three barriers still outweigh your faith.",
        :shield_break => [
          "\\pf[ROWE,neutral]Falk: Barrier one fractured. Every miracle you defend carries a cost you have not yet paid!",
          "\\pf[ROWE,neutral]Falk: Barrier two gone. Do you truly believe ordinary hands can keep seven kingdoms standing?",
          "\\pf[ROWE,neutral]Falk: Final ring engaged! Look up as the Prism Arena darkens into Eclipse Finalis! Answer the silence of the Null-Crown!"
        ],
        :shield_break_ledger => [
          "\\pf[ROWE,neutral]Falk: Barrier two gone. Do you truly believe ordinary hands can keep seven kingdoms standing?",
          "\\pf[ROWE,neutral]Falk: Final ring engaged! Look up as the Prism Arena darkens into Eclipse Finalis! Answer the silence of the Null-Crown!"
        ],
        :defeat       => "\\pf[ROWE,neutral]Falk: ...The Nineteenth Plate is silent. Not by my design, but because Velmora answered louder.",
        :post_battle  => "\\pf[ROWE,neutral]Falk: Close the book, Champion. For the first time in thirty years, I am glad my forecast was wrong."
      }
    }.freeze

    #===========================================================================
    # 4. FIVE-ROUND CHAMPION DEFENCE (Ep 9.1 + Repeatable Post-Epilogue Defence)
    #===========================================================================
    CHAMPION_DEFENCE = {
      1 => {
        :who => :RIVAL_REID, :name => "Reid",
        :intro      => "\\pf[REID,happy]Reid: First crack at the Champion's throne, just like I promised on Ferrow's pier! Ready to run, \\PN?",
        :mid_battle => "\\pf[REID,happy]Reid: Haha, knew you wouldn't make this easy! Full throttle, partner!",
        :player_win => "\\pf[REID,happy]Reid: Still one stride ahead of me! Good. Gives me a reason to train twice as hard for next week!",
        :player_lose => "\\pf[REID,happy]Reid: Wait... did I actually take a round off the Champion?! Frame that scoreboard!"
      },
      2 => {
        :who => :RIVAL_TESSA, :name => "Tessa",
        :intro      => "\\pf[TESSA,smug]Tessa: My turn! Don't think just because we beat the Accord together I'm going easy on your field setup.",
        :mid_battle => "\\pf[TESSA,happy]Tessa: Read that switch cleanly, didn't you? Let's see how you handle plan B!",
        :player_win => "\\pf[TESSA,happy]Tessa: Ugh, fine! You still owe me lunch at Saltmere, Champion. Keep the seat warm!",
        :player_lose => "\\pf[TESSA,smug]Tessa: Told you my field control was sharper! Better brush up before Roman steps in!"
      },
      3 => {
        :who => :RIVAL_MILA, :name => "Mila",
        :intro      => "\\pf[MILA,happy]Mila: I have been taking notes on every battle you fought since Chapter 1, \\PN. Let's test my notebook!",
        :mid_battle => "\\pf[MILA,surprised]Mila: Wait, you improvised right past page forty-two! I love it!",
        :player_win => "\\pf[MILA,happy]Mila: Well, that proves it: no blueprint beats a Champion who listens to their team in real time.",
        :player_lose => "\\pf[MILA,happy]Mila: Every single line in my notes paid off! Rematch anytime you want, Champion!"
      },
      4 => {
        :who => :RIVAL_ROMAN, :name => "Roman",
        :intro      => "\\pf[ROMAN,happy]Roman: Three rivals down, and now comes the heavy iron! Plant your boots, \\PN, I'm swinging for the rafters!",
        :mid_battle => "\\pf[ROMAN,angry]Roman: That's the spirit! Hit back harder or my steel squad will walk right through!",
        :player_win => "\\pf[ROMAN,happy]Roman: Ha! Knocked clean out of the ring! Go show Harlan you still have fuel in the tank!",
        :player_lose => "\\pf[ROMAN,happy]Roman: Boom! Called first crack at the title and took it home! Come back when your knuckles stop ringing!"
      },
      5 => {
        :who => :CHAMPION_HARLAN, :name => "Champion Harlan",
        :intro      => "\\pf[HARLAN,happy]Harlan: Four friends gave you their best, and now the old guard steps up to test the new. Show me Velmora's future, \\PN!",
        :mid_battle => "\\pf[HARLAN,neutral]Harlan: Steady eyes, clean switches... you carry this coat better than I ever did!",
        :player_win => "\\pf[HARLAN,happy]Harlan: Five rounds defended without a crack. The Prism Arena is yours, Champion, heart and soul.",
        :player_lose => "\\pf[HARLAN,happy]Harlan: Looks like the old guard still has one lesson left up its sleeve. Rest up and step right back onto the marble."
      },
      :WILDCARD => {
        :intro      => "Announcer: A surprise challenger steps through the Prism Arena doors to test the reigning Champion!",
        :player_win => "Announcer: Another flawless Champion Defence! The Prism Arena erupts for \\PN!",
        :player_lose => "Announcer: What an upset under the open sky! Regroup and reclaim the Champion's floor!"
      }
    }.freeze

    #===========================================================================
    # 5. GRAND EPILOGUE VIGNETTES (Sunset Harbor — Map 100 & Map 973)
    #===========================================================================
    EPILOGUE = {
      :REID => [
        "\\pf[REID,happy]Reid: Funny, isn't it? We walked out of Ferrow's Landing hoping to earn a single badge, and ended up unchaining the whole sky.",
        "\\pf[REID,happy]Reid: Don't disappear on us now, \\PN. I've still got a rematch lined up at Driftwood Bastion!"
      ],
      :TESSA => [
        "\\pf[TESSA,happy]Tessa: My brother already beat three locals at Breakwater Reach this morning. Claims he's gunning for the Prism Pavilion next.",
        "\\pf[TESSA,neutral]Tessa: Hey... thanks for not letting Velmora go quiet, \\PN. Even if it means I have to buy my own lunch now."
      ],
      :MILA => [
        "\\pf[MILA,happy]Mila: Look along the hills behind the harbor. Every single chimney is burning sweet pinewood, and not a single quota clerk in sight.",
        "\\pf[MILA,happy]Mila: Professor Larch asked me to help catalog the outer reefs. Come visit our annex whenever you miss a good puzzle!"
      ],
      :ROMAN => [
        "\\pf[ROMAN,happy]Roman: Kaito invited me to co-coach the Iron Pit winter clinic! Imagine me teaching rookies footwork!",
        "\\pf[ROMAN,happy]Roman: Stay sharp, Champion. Next time we meet in the Prism Pavilion, I'm bringing a brand-new steel core."
      ],
      :MINA => [
        "\\pf[MINA,happy]Mina: Zygarde's cells went completely still at sunset... not sleeping, just resting easy because the balance is finally whole.",
        "\\pf[MINA,happy]Mina: Whenever you look up at Crownhaven's peaks, know we're keeping the lantern lit."
      ],
      :HARLAN => [
        "\\pf[HARLAN,happy]Harlan: Falk signed his deposition without a single excuse. Even he sat quietly by the window watching the tide roll in.",
        "\\pf[HARLAN,happy]Harlan: You didn't just defeat the Accord and the Quorum, \\PN. You taught a frightened region how to trust tomorrow."
      ],
      :TOVE => [
        "\\pf[TOVE,happy]Mentor Tove: Thirty-six bosses on the Prism Pavilion roster, and half the trainers in Velmora are ferrying out to Driftwood Bastion to test their mettle!",
        "\\pf[TOVE,happy]Mentor Tove: Whenever your team gets restless, step up to my Pavilion desk. Sovereign Rush is waiting."
      ],
      :LARCH => [
        "\\pf[LARCH,happy]Professor Larch: Seventy-one legendary records, twelve outer islands, and one Champion who treated every living creature as a neighbor.",
        "\\pf[LARCH,happy]Professor Larch: Best field season of my entire career, \\PN!"
      ],
      :ASTRID => [
        "\\pf[ASTRID,happy]Captain Astrid: Free winds, open straits, and Breakwater Reach thriving like a proper port! No more black-budget blockades on my sea!",
        "\\pf[ASTRID,happy]Captain Astrid: My gangplank stays down for you forever, Champion. Name the island and we sail."
      ],
      :MAREN => [
        "\\pf[MAREN,happy]Broker Maren: Turned Falk's seized Continuity vaults into public harbor grants. First honest audit the Directorate's money ever saw!",
        "\\pf[MAREN,happy]Broker Maren: Pleasure doing business with a Champion who can't be bought."
      ],
      :LYRA => [
        "\\pf[LYRA,neutral]Mireya: First sunset I have ever watched without a concrete ceiling over my head. The sea really does turn gold right before dark.",
        "\\pf[LYRA,neutral]Mireya: Thank you for not giving up on me at Starfall, \\PN. Find me at Driftwood Bastion whenever you want a sparring partner."
      ],
      :HEARTHS_BONUS => [
        "\\pf[DORIAN,happy]Dorian: Hear the bells carrying across the water? Saltmere's seawall, Mirefen's clinic, Duneholt's well, and Crownhaven's open opera!",
        "\\pf[DORIAN,happy]Dorian: Every restored hearth in Velmora is raising a glass to you tonight, Champion!"
      ]
    }.freeze

    #---------------------------------------------------------------------------
    # Clean Lookup Helpers (zero side effects; ready for Claude's quest wiring)
    #---------------------------------------------------------------------------
    module_function

    def episode_section(ep, sec)
      e = EPISODES[ep.to_i]
      return nil unless e
      e[:sections][sec.to_i]
    end

    def chain_step(chain_id, part)
      c = CHAINS[chain_id.to_sym]
      return nil unless c
      c[:parts][part.to_i]
    end

    def quorum_battle(num)
      QUORUM_BATTLES[num.to_i]
    end

    def defence_round(round_key)
      CHAMPION_DEFENCE[round_key.is_a?(Integer) ? round_key : round_key.to_sym]
    end

    def epilogue(who)
      EPILOGUE[who.to_sym]
    end
  end
end
