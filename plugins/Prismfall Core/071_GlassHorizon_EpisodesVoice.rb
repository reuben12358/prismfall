#===============================================================================
# Prismfall Core - 071 Glass Horizon Post-Game Story & Quorum Voice Pack
# (Gemini, 2026-12-22; Rev 2.1 Canon Voice & <=95c Natural-Flow Pass, 2027-01-02)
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
#   - 100% Story Reboot Rev 2.1 canon & true character voices (zero pre-reboot leaks)
#   - Natural flowing speech (no turn-taking jabs/punchlines), <= 95 spoken chars
#   - Zero em-dashes or stage directions inside dialogue strings
#   - Clean \pf[ID,expr] tags matching 014_Portraits.rb + Quorum cast IDs
#   - Exact :climax split parity with 147_GlassHorizon.rb; zero duplicate EPISODES lines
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
              "\\pf[DORIAN,happy]Dorian: Not one Accord censor in the boxes tonight, darling. Every chandelier is ours.",
              "\\pf[DORIAN,surprised]Dorian: Hold on... hear that bright chord off the balcony brass? Nobody tuned that note."
            ],
            :climax => [
              "\\pf[DORIAN,happy]Dorian: Meloetta! It answered the first free overture Velmora has sung in forty years.",
              "\\pf[DORIAN,neutral]Dorian: Step onto the stage, \\PN. Answer its measure before the glass balconies crack!"
            ],
            :aftermath => [
              "\\pf[DORIAN,happy]Dorian: Splendid! Even the stony critics in the back row forgot their notebooks.",
              "\\pf[REID,neutral]Reid: Sorry to cut the curtain call short, \\PN. Juno sent word from Elowen's borders."
            ]
          },
          2 => {
            :title => "The Three Border Stones", :map => 520,
            :opening => [
              "\\pf[JUNO,surprised]Juno: Look at the mossy markers along the lane. Every boundary stone has hummed since dawn.",
              "\\pf[JUNO,neutral]Juno: Three fierce figures broke out of the cairns ten minutes ago, testing every patrol."
            ],
            :climax => [
              "\\pf[TESSA,angry]Tessa: Okidogi, Munkidori, and Fezandipiti all awake at once? Someone rattled these cairns.",
              "\\pf[JUNO,neutral]Juno: Hold the trail with me, \\PN. Show them Elowen belongs to the living now."
            ],
            :aftermath => [
              "\\pf[JUNO,happy]Juno: They backed down once your team matched their pace. Whatever woke them wasn't natural.",
              "\\pf[TESSA,neutral]Tessa: Fresh brass shavings by the cairn base. Whoever drilled this headed for Bride Grove."
            ]
          },
          3 => {
            :title => "The Bride Tree", :map => 708,
            :opening => [
              "\\pf[CALISTA,neutral]Calista: Mind the copper needles, Champion. One careless boot ruins three hours of tuning.",
              "\\pf[TESSA,angry]Tessa: Who are you, and why are you pinning brass coils into the Bride Tree?"
            ],
            :climax => [
              "\\pf[CALISTA,neutral]Calista: Envoy Calista, Unseen Quorum. Ogerpon's masks can wait while I settle you.",
              "\\pf[JUNO,surprised]Juno: Her clamp snapped! Ogerpon's masks are flaring wild, \\PN! Steady it before it burns!"
            ],
            :aftermath => [
              "\\pf[JUNO,happy]Juno: Look at that... Ogerpon dipped its mask toward you. It knows who broke the clamps.",
              "\\pf[REID,neutral]Reid: 'Unseen Quorum'... never heard of them. Corvin also sent word from Underveil.",
              "\\pf[REID,serious]Reid: Says black glaze is seeping up beneath the Moon Market stones."
            ]
          },
          4 => {
            :title => "The Bitter Mochi Seal", :map => 423,
            :opening => [
              "\\pf[CORVIN,neutral]Corvin: Keep your soles off the black glaze, \\PN. Three lamps went out the minute it rose.",
              "\\pf[NYX,neutral]Nyx: Pecharunt's shell cracked when the sky opened, love. Worse, someone tried bottling it."
            ],
            :climax => [
              "\\pf[CORVIN,angry]Corvin: There it is, perched over the cistern grate! Keep its sweet smoke off the stalls!",
              "\\pf[NYX,neutral]Nyx: Break its chain, sweetheart. Night markets have enough trouble without a waking hex."
            ],
            :aftermath => [
              "\\pf[NYX,happy]Nyx: The glaze is drying to plain ash. Good work keeping the Moon Market upright.",
              "\\pf[CORVIN,neutral]Corvin: Pulled a manifest off an abandoned crate: 'Outer Shatter, Breakwater Reach.'",
              "\\pf[CORVIN,neutral]Corvin: Captain Astrid already has her ice-cutter fueled down at Ferrow's pier."
            ]
          },
          5 => {
            :title => "Crossing to Breakwater Reach", :map => 970,
            :opening => [
              "\\pf[ASTRID,neutral]Captain Astrid: Keep your footing on the spray, \\PN. Past Hallow Strait lies the Outer Shatter.",
              "\\pf[MAREN,neutral]Maren: Look at that iron skiff wedged across the harbor mouth. That's Directorate steel."
            ],
            :climax => [
              "\\pf[SOREN,neutral]Kellen: Hold your lines, Astrid. Breakwater Reach is under Unseen Quorum quarantine.",
              "\\pf[ASTRID,serious]Captain Astrid: We answer to no sealed writ out here. Clear his crew off the pier, \\PN."
            ],
            :aftermath => [
              "\\pf[SOREN,neutral]Kellen: You fight as if the sea owes you calm weather. Wait till the deep storms wake.",
              "\\pf[ASTRID,neutral]Captain Astrid: He pulled out past the reefs. Professor Larch is already up on the terrace."
            ]
          },
          6 => {
            :title => "Larch's Registry Annex", :map => 970,
            :opening => [
              "\\pf[LARCH,happy]Professor Larch: Salt air and fresh ink! Welcome to the Outer Shatter Registry Annex, \\PN!",
              "\\pf[LARCH,neutral]Professor Larch: Dozens of ancient spikes woke across the islands. This Quorum means to drain them."
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Mina and I tracked a familiar green pulse down the cliff road. Zygarde's stirring.",
              "\\pf[MINA,happy]Mina: Then we've got two jobs, \\PN: fill Larch's Atlas and stay ahead of the Quorum!"
            ],
            :aftermath => [
              "\\pf[LARCH,happy]Professor Larch: Your Living Atlas ledger is open! Check back here as your pages grow.",
              "\\pf[MAREN,neutral]Maren: First lead just came from Mila at Stonesleep. Old Braille vaults are warming up."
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
              "\\pf[MILA,neutral]Mila: Feel the floor hum, \\PN? Stonesleep's Braille wall isn't cold. Every dot is warm.",
              "\\pf[SAHAR,neutral]Sahar: Old builders sealed titans with patient locks. Only someone rushing forces these doors."
            ],
            :climax => [
              "\\pf[MILA,surprised]Mila: The inner monolith shifted! Seven bright points just lit up down the sandstone nave!",
              "\\pf[SAHAR,neutral]Sahar: Regirock keeps this vault's balance. Stand steady, \\PN, and earn its quiet."
            ],
            :aftermath => [
              "\\pf[SAHAR,happy]Sahar: Clean footing, steady nerve. Regirock respects stone that holds under weight.",
              "\\pf[MILA,angry]Mila: Look down the side passage. Fresh copper wire trailing north. Calista moved on."
            ]
          },
          2 => {
            :title => "Calista in the Vaults", :map => 308,
            :opening => [
              "\\pf[CALISTA,neutral]Calista: You are worse than a leaking barometer. Must you trail me into every vault?",
              "\\pf[MILA,angry]Mila: You tapped Whalebone Vault and Cogsworth! Those seals keep half the coast steady!"
            ],
            :climax => [
              "\\pf[CALISTA,neutral]Calista: Keep it steady? They're cracks waiting to sink us! Try your ideals in Trick Room!",
              "\\pf[SAHAR,neutral]Sahar: Her siphons are down, \\PN! Steady Regice and Registeel before the vaults tear loose!"
            ],
            :aftermath => [
              "\\pf[MILA,happy]Mila: Both chambers settled down. Calista dropped half her harmonic charts on the way out.",
              "\\pf[TOVE,neutral]Mentor Tove: Sharp eye, Mila. Those notes point to two younger vaults: thunder and fang."
            ]
          },
          3 => {
            :title => "Lightning & Fang", :map => 788,
            :opening => [
              "\\pf[TOVE,neutral]Mentor Tove: Static Tunnels and Wyrmscar both hold twin Braille alcoves built centuries later.",
              "\\pf[MILA,neutral]Mila: Regieleki and Regidrago echo across Velmora. Wake both, and the deep Stonesleep seal opens."
            ],
            :climax => [
              "\\pf[TOVE,neutral]Mentor Tove: There goes the final lock. Regigigas is standing upright for the first time in ages.",
              "\\pf[MILA,surprised]Mila: Even the dust stopped falling! Show the colossus you came to steady the ground, \\PN!"
            ],
            :aftermath => [
              "\\pf[TOVE,neutral]Mentor Tove: Six titans answered, and not a single arch cracked. Well held, Champion.",
              "\\pf[ILSA,neutral]Ilsa: Forgive the rush, \\PN. Our three mirror lakes just stopped reflecting the sky."
            ]
          },
          4 => {
            :title => "The Three Mirror Lakes", :map => 742,
            :opening => [
              "\\pf[ILSA,neutral]Ilsa: Look across the water. No wind, no ripple, just three pale shapes hovering over the reeds.",
              "\\pf[ILSA,neutral]Ilsa: Uxie, Mesprit, and Azelf stir when human minds pull too hard in opposite directions."
            ],
            :climax => [
              "\\pf[ILSA,surprised]Ilsa: Quorum relay buoys are humming off the far bank, feeding panic straight into the lake.",
              "\\pf[ILSA,neutral]Ilsa: Meet the guardians honestly, \\PN. Thought and will do not fit on anyone's ledger."
            ],
            :aftermath => [
              "\\pf[ILSA,happy]Ilsa: The surface cleared. You can watch the clouds drift across the water again.",
              "\\pf[MAREN,neutral]Maren: Time to push north from Breakwater Reach. Shatterglass Causeway is clear to cross."
            ]
          },
          5 => {
            :title => "Shatterglass Causeway", :map => 971,
            :opening => [
              "\\pf[MAREN,neutral]Maren: Watch the sea-glass ridges along the causeway. Pretty in sun, sharp as tin in wind.",
              "\\pf[MILA,happy]Mila: Half the trainers out here are heading for Mentor Tove's Prism Pavilion in Driftwood!"
            ],
            :climax => [
              "\\pf[MAREN,neutral]Maren: Mind the timber spans. My scouts also spotted Quorum caches under Lumen's Lowlight.",
              "\\pf[MILA,neutral]Mila: Hold on, look by the north arch. Someone in a dark cloak is waiting on the planks."
            ],
            :aftermath => [
              "\\pf[MILA,neutral]Mila: The whole causeway went dead quiet the moment she stepped onto the bridge.",
              "\\pf[MAREN,neutral]Maren: Envoy Mireya. Falk's vanguard. Keep your hand close to your belt, Champion."
            ]
          },
          6 => {
            :title => "The Glass Duel", :map => 971,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: Turn back to Ferrow's Landing. You broke a ceiling you do not know how to hold up.",
              "\\pf[LYRA,neutral]Mireya: Arch-Auditor Falk remembers famine. You know applause. Prove me wrong on this bridge."
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: ...Your team did not hesitate when the glass shifted beneath them. Interesting.",
              "\\pf[TOVE,neutral]Mentor Tove: Welcome to Driftwood, \\PN. The Prism Pavilion doors are open whenever you like."
            ],
            :aftermath => [
              "\\pf[TOVE,neutral]Mentor Tove: Thirty-five ranked challengers and Wardens stand on my roster. I hold seat thirty-six.",
              "\\pf[ROMAN,serious]Roman: Exhibition matches can wait, \\PN. Someone blew the bulkhead at the old Black Site."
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
              "\\pf[ROMAN,neutral]Roman: Swore I'd never walk back into this concrete bunker, yet here we are. Stay close, \\PN.",
              "\\pf[MAREN,neutral]Maren: Old security rigs are still firing on stale Directorate codes. Clear 'em for the inner door."
            ],
            :climax => [
              "\\pf[ROMAN,surprised]Roman: Look behind the containment glass. A Type: Null, left behind when they cleared out.",
              "\\pf[MAREN,neutral]Maren: Mask's cracked right down the seam, and it didn't flinch once taking your hand."
            ],
            :aftermath => [
              "\\pf[ROMAN,neutral]Roman: Safer on your belt than rotting in Orin's basement. Wait. Did the ceiling just shift?",
              "\\pf[DAX,neutral]Dax: Clear the bulkhead, folks! Quorum demolition coming right through!"
            ]
          },
          2 => {
            :title => "Prototype Bay Breach", :map => 699,
            :opening => [
              "\\pf[DAX,neutral]Dax: Name's Dax. Cracked basalt for Strade Works till Falk offered hazard pay that clears.",
              "\\pf[ROMAN,angry]Roman: You just blew the fossil-drive archive. Do you even know what's sealed behind that wall?"
            ],
            :climax => [
              "\\pf[DAX,neutral]Dax: An ancient walking cannon, and Falk paid for its drive core. Show me what you've got!",
              "\\pf[ROMAN,surprised]Roman: Dax is down, but the shockwave woke Genesect! Brace for Techno Blast, \\PN!"
            ],
            :aftermath => [
              "\\pf[DAX,neutral]Dax: Alright, Champion, you've got real grit. Keep my face in mind. We'll cross again.",
              "\\pf[KAITO,neutral]Kaito: Good timing, \\PN. If breachers are hunting relics, I'm opening the Iron Pit right now."
            ]
          },
          3 => {
            :title => "The Five-Round Iron Pit", :map => 263,
            :opening => [
              "\\pf[KAITO,happy]Kaito: Five challengers, zero shortcuts, no resting on old wins. That is Iron Pit law.",
              "\\pf[KAITO,neutral]Kaito: A young Kubfu has watched the ring from the rafters since dawn. Earn its nod."
            ],
            :climax => [
              "\\pf[KAITO,happy]Kaito: Five straight rounds without giving an inch! Come down, little bear. You found your partner.",
              "\\pf[KAITO,neutral]Kaito: Both Scroll Towers are open to you now, \\PN. Water or Darkness, pick your stance."
            ],
            :aftermath => [
              "\\pf[ROMAN,neutral]Roman: Clean pacing, \\PN. Even Kaito looks tempted to wrap his wrists again.",
              "\\pf[KAITO,neutral]Kaito: Save it, Roman. Juno just spotted three horned shapes racing down the old mine shafts."
            ]
          },
          4 => {
            :title => "The Three Swords of Justice", :map => 263,
            :opening => [
              "\\pf[KAITO,neutral]Kaito: Cobalion, Terrakion, and Virizion only step out when steel threatens the defenseless.",
              "\\pf[JUNO,neutral]Juno: Quorum scouts tried netting wild herds near the Long Drop. The three Swords drove them off."
            ],
            :climax => [
              "\\pf[KAITO,neutral]Kaito: They don't know if you stand with Directorate ghosts or against them. Answer clean!",
              "\\pf[JUNO,happy]Juno: Look at Cobalion watching from the ridge. No malice there, just weighing an equal."
            ],
            :aftermath => [
              "\\pf[KAITO,happy]Kaito: Three blades tested, three blades sheathed. That is how Velmora answers fear.",
              "\\pf[ROMAN,serious]Roman: Heads up. Charges just went off on the archive wing. Dax brought a full crew."
            ]
          },
          5 => {
            :title => "Iron Pit Archive Defence", :map => 263,
            :opening => [
              "\\pf[DAX,neutral]Dax: Second shift, Champion! Brought my Strade breachers to crack the archive floor!",
              "\\pf[ROMAN,serious]Roman: Tight quarters, two against two. Keep your switches clean and let's close this, \\PN."
            ],
            :climax => [
              "\\pf[DAX,neutral]Dax: Tch! Your partner reads every gap before the dust drops! Keep your dusty blueprints!",
              "\\pf[DAX,neutral]Dax: Won't matter once Falk finishes the Null-Crown. Every loud titan goes quiet for good."
            ],
            :aftermath => [
              "\\pf[ROMAN,neutral]Roman: 'The Null-Crown.' First time any of them named Falk's machine out loud.",
              "\\pf[MAREN,neutral]Maren: Meet me at Driftwood Bastion, \\PN. Astrid spotted a Quorum barge in Hallow Strait."
            ]
          },
          6 => {
            :title => "Bastion Recon", :map => 973,
            :opening => [
              "\\pf[MAREN,neutral]Maren: Put all three pieces on the table: Calista's needles, Dax's keys, and 'the Null-Crown.'",
              "\\pf[LARCH,surprised]Professor Larch: Goodness... a synthetic Nineteenth Plate! Falk even counted the bare eighteenth shrine!",
              "\\pf[LARCH,neutral]Professor Larch: He built a crown to cancel every living Plate resonance across Velmora."
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Seventeen Plates and one clear seat. Clamp them silent, and tides and seasons go numb.",
              "\\pf[ASTRID,serious]Captain Astrid: Then we don't wait. Kellen's barges are dropping siphon buoys in Hallow Strait now."
            ],
            :aftermath => [
              "\\pf[LARCH,neutral]Professor Larch: Keep logging your Living Atlas and Harlan's Vigil trail whenever you pass port.",
              "\\pf[ASTRID,neutral]Captain Astrid: Pack a heavy coat, \\PN. Odessa reports three winged gales breaking over the peaks."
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
              "\\pf[ODESSA,neutral]Odessa: Barometers snapped in three kingdoms before dawn: Hoarwood, Stormfront, and Cinderhorn.",
              "\\pf[ODESSA,neutral]Odessa: Articuno, Zapdos, and Moltres are riding the shear. Quorum kites are herding them south."
            ],
            :climax => [
              "\\pf[ODESSA,angry]Odessa: Cut those brass tethers and face all three head-on, \\PN! No sky belongs in a net!",
              "\\pf[ODESSA,happy]Odessa: Feel that shear drop back to clean wind? All three wings are flying free again."
            ],
            :aftermath => [
              "\\pf[ODESSA,happy]Odessa: Upper lanes are clear. Get to Hallow Strait before Astrid tackles Kellen's barge alone.",
              "\\pf[ASTRID,serious]Captain Astrid: Lines are already cast, \\PN. Fall in on my starboard."
            ]
          },
          2 => {
            :title => "Boarding the Siphon Barge", :map => 900,
            :opening => [
              "\\pf[ASTRID,serious]Captain Astrid: Bring the bow flush against their barge before they haul that siphon winch.",
              "\\pf[ASTRID,neutral]Captain Astrid: Auditor deck squad dead ahead. Hold the right flank with me, \\PN."
            ],
            :climax => [
              "\\pf[ASTRID,serious]Captain Astrid: Dual screens in open spray? Lock your line, \\PN, and break their formation.",
              "\\pf[ASTRID,neutral]Captain Astrid: Winch is dead, though Kellen's cutter slipped east toward Tide-Vault Shoals."
            ],
            :aftermath => [
              "\\pf[ASTRID,neutral]Captain Astrid: Pulled a chart off their helm. He's hunting the Dive trenches for the Eon pair.",
              "\\pf[MARISOL,neutral]Marisol: I know those coral arches by heart, kid. Follow the east boardwalk out of Breakwater."
            ]
          },
          3 => {
            :title => "Tide-Vault Shoals", :map => 972,
            :opening => [
              "\\pf[MARISOL,happy]Marisol: Hear that surf rolling under the coral? Tide-Vault Shoals only opens at spring ebb.",
              "\\pf[MARISOL,neutral]Marisol: Two Dive trenches drop straight to the seabed. Latias, Latios, and Manaphy shelter there."
            ],
            :climax => [
              "\\pf[MARISOL,surprised]Marisol: Watch the rings over those trenches! Quorum scouts are dropping sonar nets on the coral!",
              "\\pf[MARISOL,happy]Marisol: All three steadied! Look at Latias and Latios banking overhead in a twin silver arc!"
            ],
            :aftermath => [
              "\\pf[MARISOL,neutral]Marisol: Hold on... the water between the north reef bridges just churned white.",
              "\\pf[SOREN,neutral]Kellen: Spare me speeches about open seas, Champion. Dive down and meet me on my water."
            ]
          },
          4 => {
            :title => "Reef Ambush", :map => 972,
            :opening => [
              "\\pf[SOREN,neutral]Kellen: My brother sailed a merchant sloop across this strait twelve winters ago. One storm took all.",
              "\\pf[SOREN,neutral]Kellen: Falk's Null-Crown ends rogue squalls forever. Stand aside before I drag this reef under."
            ],
            :climax => [
              "\\pf[SOREN,neutral]Kellen: ...Even underwater, your Pokémon never lose sight of your hand. Not once.",
              "\\pf[MARISOL,sad]Marisol: I'm sorry about your brother, Kellen. Truly. Killing the tide won't bring a ship home."
            ],
            :aftermath => [
              "\\pf[SOREN,neutral]Kellen: Keep your pity, Warden. My crews already ringed Shardfall Isles' four altars.",
              "\\pf[MARISOL,angry]Marisol: The Island Guardians! Back to Hallow Strait, \\PN. We cross to Shardfall right now!"
            ]
          },
          5 => {
            :title => "The Four Island Guardians", :map => 905,
            :opening => [
              "\\pf[MARISOL,neutral]Marisol: Four corner shrines, four island spirits: Tapu Koko, Tapu Lele, Tapu Bulu, and Tapu Fini.",
              "\\pf[MARISOL,neutral]Marisol: They never lend their strength to anyone who hasn't earned their respect in battle."
            ],
            :climax => [
              "\\pf[MARISOL,happy]Marisol: Every terrain shifting underfoot, and your team kept its balance through all four!",
              "\\pf[MARISOL,surprised]Marisol: Look at the squall rolling off the north bluff. Kellen's flagship just dropped anchor."
            ],
            :aftermath => [
              "\\pf[MARISOL,neutral]Marisol: The Guardians answered and cleared the beachhead. Just Kellen and his crews left.",
              "\\pf[MARISOL,angry]Marisol: Stand beside me, \\PN. Let's end his blockade over Shardfall for good."
            ]
          },
          6 => {
            :title => "Storm Over Shardfall", :map => 905,
            :opening => [
              "\\pf[SOREN,neutral]Kellen: All hands to storm stations! If the Guardians refuse us, we take their pull in the squall.",
              "\\pf[MARISOL,happy]Marisol: Two against a gale, kid? I've sailed through worse before breakfast."
            ],
            :climax => [
              "\\pf[SOREN,neutral]Kellen: ...Every acoustic buoy shattered. Keep your sea, Champion. Keep your thunder.",
              "\\pf[SOREN,neutral]Kellen: Just hope you're still upright when Calista cracks open the Dreaming Quarter."
            ],
            :aftermath => [
              "\\pf[MARISOL,happy]Marisol: Kellen's ships are pulling past the horizon. Hallow Strait and Shardfall can breathe.",
              "\\pf[YSOLDE,neutral]Ysolde: Come quickly to the Dreaming Quarter, \\PN. Half the block hasn't woken since dusk."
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
              "\\pf[YSOLDE,sad]Ysolde: Every lantern burns violet tonight, \\PN. Folks are wandering inside old bad dreams.",
              "\\pf[YSOLDE,neutral]Ysolde: Darkrai stirred inside Vane Hall, and Cresselia is straining to hold the mist back."
            ],
            :climax => [
              "\\pf[YSOLDE,surprised]Ysolde: Darkrai isn't striking out of malice. Its shadow is caught inside a harmonic snare.",
              "\\pf[YSOLDE,happy]Ysolde: Both Darkrai and Cresselia steadied. Look, the violet haze is lifting off the eaves."
            ],
            :aftermath => [
              "\\pf[YSOLDE,angry]Ysolde: Wait... that cold laugh crossing the square is no dream.",
              "\\pf[CALISTA,neutral]Calista: Well timed, Champion. You steadied my subjects right before peak harvest."
            ]
          },
          2 => {
            :title => "Calista's Nightmare Trap", :map => 768,
            :opening => [
              "\\pf[CALISTA,neutral]Calista: Dr. Solis threw away ten years of research to play nursemaid to your open sky.",
              "\\pf[CALISTA,neutral]Calista: Inside my Mindscape prism, every doubt since Ferrow's Landing hits twice as hard."
            ],
            :climax => [
              "\\pf[CALISTA,neutral]Calista: No... my resonance flask! That glass isn't rated to crack on this pitch!",
              "\\pf[YSOLDE,happy]Ysolde: Her prism anchor broke. The whole Dreaming Quarter just drew a clean breath."
            ],
            :aftermath => [
              "\\pf[CALISTA,neutral]Calista: Enjoy the quiet, Champion. Falk only needed seventy percent, and Mireya's in Gloamwood.",
              "\\pf[CELESTINE,neutral]Celestine: Gloamwood's glade is trembling, \\PN. Come beneath the boughs before the fae flee."
            ]
          },
          3 => {
            :title => "The Gloamwood Clearing", :map => 860,
            :opening => [
              "\\pf[CELESTINE,neutral]Celestine: Few footsteps reach Gloamwood's heart. Tonight, three old guests answered its bloom.",
              "\\pf[CELESTINE,happy]Celestine: Diancie, Shaymin, and Celebi are mending roots burned by Calista's spillover."
            ],
            :climax => [
              "\\pf[CELESTINE,neutral]Celestine: Meet them without haste or pride, little walker. The wood remembers gentle hands.",
              "\\pf[CELESTINE,happy]Celestine: Petals are drifting over the moss again. Every root down to the creek turned green."
            ],
            :aftermath => [
              "\\pf[CELESTINE,neutral]Celestine: The glade is calm, yet Nyx sent word of crooked shadows slipping out of Underveil.",
              "\\pf[NYX,neutral]Nyx: Contraband rings opening out of thin air, \\PN. Come see what dropped into my lanes."
            ]
          },
          4 => {
            :title => "Moon Market & Quiet Ward", :map => 423,
            :opening => [
              "\\pf[NYX,neutral]Nyx: Three crates of Quorum gear vanished through a gold hoop right in the Moon Market.",
              "\\pf[CORVIN,neutral]Corvin: Hoopa's lifting Falk's hardware, and Marshadow slipped out of the Quiet Ward behind it."
            ],
            :climax => [
              "\\pf[NYX,neutral]Nyx: Catch Hoopa before it drops a live siphon in an alley, then meet Marshadow square.",
              "\\pf[CORVIN,happy]Corvin: Marshadow dipped its cowl before fading back into dusk. Rare salute to earn, \\PN."
            ],
            :aftermath => [
              "\\pf[NYX,happy]Nyx: And Hoopa left a whole satchel of Quorum cipher cards right at our boots, sweetheart.",
              "\\pf[CELESTINE,neutral]Celestine: Hurry back to Gloamwood, \\PN. Envoy Mireya walked into the clearing alone."
            ]
          },
          5 => {
            :title => "Mireya Under the New Moon", :map => 860,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: Calista failed to bring back her Mindscape log. Falk sent me to salvage what's left.",
              "\\pf[LYRA,neutral]Mireya: ...Wait. The dead silver-bark trees are blooming again. Celebi healed this without cages?"
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: Enough talk. My orders are plain, Champion. Meet me under the New Moon.",
              "\\pf[LYRA,neutral]Mireya: ...Twice now you have beaten me without breaking a single living thing here. Why?"
            ],
            :aftermath => [
              "\\pf[LYRA,neutral]Mireya: Keep that cracked keycard on the moss. Tell nobody where you picked it up.",
              "\\pf[HARU,neutral]Chief Haru: Quiet steps on the frost, \\PN. Mina and I found an old harvest crown stirring."
            ]
          },
          6 => {
            :title => "The Harvest Crown", :map => 701,
            :opening => [
              "\\pf[HARU,happy]Chief Haru: Fernveil's elders still tell of a crowned king riding Hoarwood's snows to keep winter fair.",
              "\\pf[MINA,surprised]Mina: Look past the snow-pines! Glastrier, Spectrier, and Calyrex are all by the sunken shrine!"
            ],
            :climax => [
              "\\pf[HARU,neutral]Chief Haru: Meet the harvest sovereign with open hands, \\PN. Show it winter isn't bought or sold.",
              "\\pf[MINA,happy]Mina: Calyrex nodded! Warm silver light just settled across every frosted branch in Hoarwood!"
            ],
            :aftermath => [
              "\\pf[HARU,happy]Chief Haru: Fernveil keeps another lantern lit at the hearth for you, Champion.",
              "\\pf[ROOK,serious]Rook: Sorry to rush, \\PN. Three elemental beasts tore across the tunnels, dunes, and lake!"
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
              "\\pf[ROOK,surprised]Rook: Spikes across Static Tunnels, heat off the dunes, and clean north spray on Lake Rime!",
              "\\pf[ANJA,neutral]Anja: Raikou, Entei, and Suicune are running the old circuit. Reach them before Quorum spotters do."
            ],
            :climax => [
              "\\pf[SAHAR,neutral]Sahar: Three fast shadows, three tests on home ground. Answer each with steady nerves, \\PN.",
              "\\pf[ROOK,happy]Rook: All three answered your pace! Look at Suicune skimming clear across the glassy water!"
            ],
            :aftermath => [
              "\\pf[ANJA,angry]Anja: Keep your coat on, \\PN. Quorum ice-breakers just rammed Whalebone Vault's outer shelf.",
              "\\pf[ANJA,neutral]Anja: Kellen is heading straight for the deep trench."
            ]
          },
          2 => {
            :title => "Whalebone Vault Siege", :map => 308,
            :opening => [
              "\\pf[SOREN,neutral]Kellen: One last harvest, Champion. Kyogre's oceanic pull fills half the Null-Crown alone.",
              "\\pf[ANJA,angry]Anja: Not on my ice, Kellen. Push him off the trench rim, \\PN."
            ],
            :climax => [
              "\\pf[SOREN,neutral]Kellen: ...Finished. My cutter is spent, and my crew has nothing left. Take the deep.",
              "\\pf[ANJA,surprised]Anja: The glacial pool just flashed cobalt. Kyogre is rising to test who guarded its vault."
            ],
            :aftermath => [
              "\\pf[ANJA,happy]Anja: The swell dropped to a quiet lap against the bone pillars. Cleanly tallied, \\PN.",
              "\\pf[BRANN,angry]Brann: Grab heat-gloves, \\PN. Quorum drills just broke through Cinderhorn's vent wall."
            ]
          },
          3 => {
            :title => "Cinderhorn & Scaldwater", :map => 664,
            :opening => [
              "\\pf[BRANN,angry]Brann: Fools drilled a live magma seam. Heatran's roaring up-pipe, and Volcanion's boiling the vents.",
              "\\pf[SIGRUN,neutral]Sigrun: Keep low against those steam jets, \\PN. Calm both before the caldera blows its cap."
            ],
            :climax => [
              "\\pf[BRANN,happy]Brann: Clean temper, true steel. Both Heatran and Volcanion settled right back into rock.",
              "\\pf[SIGRUN,neutral]Sigrun: Look south across the ash ridge. Dust plumes are rising out of Duneholt Undersands."
            ],
            :aftermath => [
              "\\pf[SIGRUN,neutral]Sigrun: Dax didn't visit Ashkaar to sightsee. He's trying to wake Groudon under Sahar's dunes.",
              "\\pf[BRANN,neutral]Brann: Go. I'll cap these vents while you shut his drills down."
            ]
          },
          4 => {
            :title => "Undersands Breach", :map => 783,
            :opening => [
              "\\pf[DAX,neutral]Dax: Gotta give it to you, Champion. Everywhere I plant a charge, you beat the dust landing.",
              "\\pf[SAHAR,angry]Sahar: Stop that hydraulic hammer, Dax! One more strike splits the Undersands aquifer!"
            ],
            :climax => [
              "\\pf[DAX,neutral]Dax: Too late, Warden! Hear bedrock groaning? Drop me fast if you want to face Groudon upright!",
              "\\pf[SAHAR,neutral]Sahar: Dax is beaten! Stand beside me against the glare, \\PN, and calm the continent's wrath!"
            ],
            :aftermath => [
              "\\pf[SAHAR,happy]Sahar: Crimson glare faded back to warm desert gold. The Undersands still hold.",
              "\\pf[SIGRUN,neutral]Sigrun: Sea and earth woke on one day, \\PN. Only one dragon answers that call: climb Skyreach."
            ]
          },
          5 => {
            :title => "Skyreach Summit", :map => 746,
            :opening => [
              "\\pf[SIGRUN,neutral]Sigrun: Look straight up past the storm-clouds. Emerald lightning is coiling above the summit.",
              "\\pf[SIGRUN,happy]Sigrun: Rayquaza dropped from the ozone to weigh the trainer who quieted Kyogre and Groudon."
            ],
            :climax => [
              "\\pf[SIGRUN,neutral]Sigrun: No siphon, no Quorum games here. Just open wind and an ancient dragon asking your best.",
              "\\pf[SIGRUN,happy]Sigrun: That roar swept the clouds horizon to horizon! Not one elder Warden ever saw that."
            ],
            :aftermath => [
              "\\pf[TOVE,neutral]Mentor Tove: Take ten seconds to breathe, \\PN, then head west out of Driftwood to Ashen Atoll.",
              "\\pf[TOVE,neutral]Mentor Tove: Arch-Auditor Valerius Falk is waiting on the obsidian bridge. He asked for you."
            ]
          },
          6 => {
            :title => "Ashen Atoll & Falk's Gambit", :map => 974,
            :opening => [
              "\\pf[ROWE,neutral]Falk: Good afternoon, Champion. Forgive the sulfur; magma vents make untidy meeting rooms.",
              "\\pf[ROWE,neutral]Falk: You calmed dozens of ancient forces by grit. Who calms them ten years from now?"
            ],
            :climax => [
              "\\pf[ROWE,neutral]Falk: One careless winter, and seven kingdoms starve. My Null-Crown writes safety into law.",
              "\\pf[ROWE,neutral]Falk: Remarkable poise. Still, this duel bought my caldera siphon the exact charge it needed."
            ],
            :aftermath => [
              "\\pf[ROWE,neutral]Falk: Close the vent doors behind me if you wish. My vault waits north of the ridge.",
              "\\pf[TOVE,angry]Mentor Tove: His siphon shock cracked four disaster seals across the kingdoms! Steady them fast!"
            ]
          },
          7 => {
            :title => "The Ruin Shrines", :map => 974,
            :opening => [
              "\\pf[LARCH,surprised]Professor Larch: Four cursed vessels broke loose: Wo-Chien, Chien-Pao, Ting-Lu, and Chi-Yu!",
              "\\pf[LARCH,neutral]Professor Larch: Falk's caldera shock rattled their stakes clean out. Every kingdom needs help."
            ],
            :climax => [
              "\\pf[SAHAR,neutral]Sahar: Grudge, hatred, fear, and envy given shape. Face all four without letting malice rattle you.",
              "\\pf[LARCH,happy]Professor Larch: All four Ruin shrines are quiet again! You kept Falk's shock from scarring home."
            ],
            :aftermath => [
              "\\pf[MAREN,neutral]Maren: We're closing in on Falk's relays too. Keep working the Ledger and Hearths when you can.",
              "\\pf[ROOK,surprised]Rook: \\PN, look north of Driftwood! The sky over Starfall split open in broad daylight!"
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
              "\\pf[TAMSIN,happy]Tamsin: Before you climb to Starfall, five quiet Warden pins lit up across the mainland!",
              "\\pf[BASTIAN,neutral]Bastian: Victini, Jirachi, Zeraora, Mew, and a Deoxys signal. Better settle 'em before rifts widen."
            ],
            :climax => [
              "\\pf[DORIAN,happy]Dorian: Five mythic guests, and not one left caged! Velmora is singing louder than ever.",
              "\\pf[MAGNUS,neutral]Magnus: Adequate warm-up, \\PN. The thunder over Stormwatch Roof is not ordinary weather."
            ],
            :aftermath => [
              "\\pf[ILSA,neutral]Ilsa: Every psychic gauge in Lucent pegged to maximum. Truth and Ideals are waking together.",
              "\\pf[ROOK,neutral]Rook: Sigrun and I are already on Stormwatch Roof. Get up here fast, \\PN!"
            ]
          },
          2 => {
            :title => "The Tao Trio Awakening", :map => 746,
            :opening => [
              "\\pf[ROOK,surprised]Rook: Falk rigged a sky-array on the spire to pull black lightning and white fire into one relay!",
              "\\pf[SIGRUN,neutral]Sigrun: Zekrom above Stormwatch, Reshiram in Wyrmscar, Kyurem in Frostfang. Face all three!"
            ],
            :climax => [
              "\\pf[ROOK,happy]Rook: Ideals met Truth, and the frozen shell between them yielded to your pace!",
              "\\pf[SIGRUN,angry]Sigrun: Wait! The north parapet relay is still hot, and Dax is standing beside the breaker!"
            ],
            :aftermath => [
              "\\pf[ROOK,neutral]Rook: One last Quorum officer holding the roof. Let's cut that line cleanly.",
              "\\pf[DAX,neutral]Dax: Come on up, Champion! No traps, no tricks, just heavy steel under open thunder!"
            ]
          },
          3 => {
            :title => "Dax's Last Stand", :map => 746,
            :opening => [
              "\\pf[DAX,neutral]Dax: Falk pays on time, and I don't walk off a job halfway. That's the whole speech.",
              "\\pf[DAX,neutral]Dax: Want the transit cipher for the Unfiled Vault? Earn it out of my hands!"
            ],
            :climax => [
              "\\pf[DAX,neutral]Dax: ...Ha. Clean win on a storm-lit roof. Catch, Champion. That's the Vault transit cipher.",
              "\\pf[DAX,neutral]Dax: Tell Roman his ledger math's got competition. Watch your step at Starfall; Mireya waits."
            ],
            :aftermath => [
              "\\pf[SIGRUN,happy]Sigrun: Even Falk's own breacher knows which way the wind turned.",
              "\\pf[DARO,neutral]Daro: Starfall's three lenses are locked off, \\PN. Climb north and align the mirrors!"
            ]
          },
          4 => {
            :title => "Starfall Observatory Ascent", :map => 975,
            :opening => [
              "\\pf[DARO,neutral]Daro: Look down past the cliff wings. Nothing but cloud-sea between us and the ocean floor!",
              "\\pf[DARO,neutral]Daro: Six Ace trainers and three celestial lenses sit between this terrace and the astrolabe."
            ],
            :climax => [
              "\\pf[DARO,neutral]Daro: Celestial, Zenith, and Astrolabe lenses... all three beams locked into one silver ring!",
              "\\pf[DARO,neutral]Daro: Hold on! It didn't just open the Sky-Bridge. It steadied cosmic tears across the plaza!"
            ],
            :aftermath => [
              "\\pf[LARCH,surprised]Professor Larch: Dialga, Palkia, Necrozma, Ultra Beasts, and Paradox echoes hovering in balance!",
              "\\pf[LARCH,neutral]Professor Larch: Steady them one by one, \\PN! If those rifts collapse, the Observatory goes!"
            ]
          },
          5 => {
            :title => "Rifts of Space, Time & Paradox", :map => 975,
            :opening => [
              "\\pf[LARCH,neutral]Professor Larch: Nihilego and Poipole from Ultra Space; Walking Wake and Iron Leaves from afar!",
              "\\pf[LARCH,surprised]Professor Larch: And behind them... Dialga, Palkia, and the blinding prism of Necrozma itself!"
            ],
            :climax => [
              "\\pf[LARCH,happy]Professor Larch: Every single rift closed without cracking a tile off the marble!",
              "\\pf[LYRA,neutral]Mireya: ...You walked into tears of space and time and calmed all seven without a clamp."
            ],
            :aftermath => [
              "\\pf[LARCH,neutral]Professor Larch: Envoy Mireya! Wait, \\PN, she's carrying no siphon, only her Poké Balls.",
              "\\pf[LYRA,neutral]Mireya: Step onto the astrolabe ring, \\PN. I need to know whether Falk was wrong."
            ]
          },
          6 => {
            :title => "Mireya Under Starlight", :map => 975,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: I grew up inside an Unfiled Vault. Falk told me open air would swallow us whole.",
              "\\pf[LYRA,neutral]Mireya: Show me the truth beneath these stars, Champion. Hold nothing back."
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: ...The stars aren't falling. They never were. Falk mistook his own fear for law.",
              "\\pf[LYRA,neutral]Mireya: Take my clearance pass. The Vault sits under Ashen Atoll, and I'm walking in with you."
            ],
            :aftermath => [
              "\\pf[LARCH,happy]Professor Larch: Welcome to the open sky, Mireya. We need every steady pair of hands.",
              "\\pf[HARLAN,neutral]Harlan: One stop before the Vault, \\PN. Meet me at Crownhaven. Orin requested a hearing."
            ]
          },
          7 => {
            :title => "Atlas Complete", :map => 970,
            :opening => [
              "\\pf[LARCH,happy]Professor Larch: Every reef, ridge, and valley! Our Living Atlas of Velmora is finally whole!",
              "\\pf[LARCH,happy]Professor Larch: Not a ledger of cages, Champion, but a census of free neighbors."
            ],
            :climax => [
              "\\pf[LARCH,happy]Professor Larch: Take the Atlas Diploma and Shiny Charm! Whenever you're ready, I owe you a match!",
              "\\pf[REID,happy]Reid: Now that the Atlas is stamped, let's hear what Orin Vey says about his actuary."
            ],
            :aftermath => [
              "\\pf[TESSA,neutral]Tessa: Harlan and Dr. Solis are waiting at Crownhaven. Everyone's ready to move on the Vault.",
              "\\pf[REID,neutral]Reid: Time to crack The Unfiled Vault open and shut Falk's Null-Crown down for good."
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
              "\\pf[ORIN,neutral]Orin: Valerius Falk sat quietly in the third row of my budget hearings. I thought him thorough.",
              "\\pf[ORIN,sad]Orin: I tried to keep seven kingdoms warm. Falk would freeze them so the numbers stop moving."
            ],
            :climax => [
              "\\pf[SOLIS,neutral]Dr. Solis: Take this override cipher, \\PN. Orin signed it to break the outer Vault lock.",
              "\\pf[HARLAN,neutral]Harlan: Vent Ashen Atoll's three valves and breach the north door. Reid, Mireya, and Solis go in."
            ],
            :aftermath => [
              "\\pf[ORIN,neutral]Orin: Show my former actuary what you showed me on the Prism Arena, Champion.",
              "\\pf[REID,happy]Reid: Blast-door's open! Stay sharp, \\PN, the Vault's rail-guards are already scrambling!"
            ]
          },
          2 => {
            :title => "Chamber 1: Resonance Switch-Rails", :map => 976,
            :opening => [
              "\\pf[REID,neutral]Reid: Iron grates, blue rail barriers, paired switches on both wings. Classic paranoid bunker.",
              "\\pf[REID,surprised]Reid: Hit either side switch to drop the gate! Wait, Kellen and Calista hold the conduit bridge!"
            ],
            :climax => [
              "\\pf[CALISTA,neutral]Calista: Two on two, Champion? How tidy! Kellen, flood the rails while I invert the floor!",
              "\\pf[REID,happy]Reid: Both Envoys down! Catch your breath, you two, this conduit bridge is ours!"
            ],
            :aftermath => [
              "\\pf[SOREN,neutral]Kellen: ...Go on, then. Finish what you started. Just make sure Velmora survives your win.",
              "\\pf[LYRA,neutral]Mireya: Chamber 2's mirror interlock is ahead. Let Reid hold the rear; this hall is mine."
            ]
          },
          3 => {
            :title => "Chamber 2: Null-Shield Mirrors", :map => 976,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: Three linked mirror consoles lock the north stair. Align them until every lens shines gold.",
              "\\pf[DAX,neutral]Dax: Look who switched coats! Mireya, you sure you want the Vault Chief Guard and me?"
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: I spent eighteen years obeying locks, Dax. Today I open them. Stand with me, \\PN!",
              "\\pf[DAX,neutral]Dax: ...Ha! You grew a spine outside the concrete, kid. Tell Falk his guard chief tapped out."
            ],
            :aftermath => [
              "\\pf[LYRA,neutral]Mireya: Mirror gate's open, and Chamber 3 is up those stairs. Wait... feel that cold pull west?",
              "\\pf[SOLIS,surprised]Dr. Solis: Falk's Core is overloading! It tore a Distortion Rift straight into Antumbra!"
            ]
          },
          4 => {
            :title => "The Distortion Tear", :map => 910,
            :opening => [
              "\\pf[SOLIS,surprised]Dr. Solis: Step onto that west mirror pad, \\PN! Gravity's flipping, and Giratina is staring back!",
              "\\pf[LYRA,neutral]Mireya: If Giratina breaks through the Vault floor, Ashen Atoll drops into the sea. Meet it!"
            ],
            :climax => [
              "\\pf[SOLIS,neutral]Dr. Solis: The inverted field is steadying! Giratina sees you didn't tear its doorway open.",
              "\\pf[SOLIS,happy]Dr. Solis: The tear sealed to a quiet hum! Back to the Core before Falk seals the Null-Crown!"
            ],
            :aftermath => [
              "\\pf[LYRA,neutral]Mireya: Falk's standing right beside the central console. Didn't even flinch when the floor shook.",
              "\\pf[ROWE,neutral]Falk: Punctual as ever, Champion. And Mireya... sad to find you on the debit side."
            ]
          },
          5 => {
            :title => "Chamber 3: Glitch-Phase Core", :map => 976,
            :opening => [
              "\\pf[ROWE,neutral]Falk: Here stands the prototype Null-Crown. One synthetic Plate to quiet every wild miracle.",
              "\\pf[ROWE,neutral]Falk: The floor around this console is glitching fast. Let us test courage against math."
            ],
            :climax => [
              "\\pf[ROWE,neutral]Falk: You broke my prototype ring on my own floor. Yet the Plate is ninety-nine percent tuned.",
              "\\pf[ROWE,neutral]Falk: One chord remains: open air above The Nineteenth Dais. Follow me north from Starfall."
            ],
            :aftermath => [
              "\\pf[SOLIS,angry]Dr. Solis: He warped to the summit ring! Maren's relay run can still strip a shield off his Crown.",
              "\\pf[HARLAN,neutral]Harlan: Stop at Crownhaven first, \\PN. All four Zygarde Cores are singing in unison.",
              "\\pf[HARLAN,neutral]Harlan: Velmora's guardian wants to meet you before the final climb."
            ]
          },
          6 => {
            :title => "The Quiet Vigil Complete", :map => 491,
            :opening => [
              "\\pf[HARLAN,happy]Harlan: Four cores across four horizons, gathered right here on Crownhaven's open terrace.",
              "\\pf[MINA,happy]Mina: Look at that emerald gleam rising into the twilight! Zygarde Complete is answering!"
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Test yourself against Velmora's guardian, \\PN. Show it what we're climbing to protect.",
              "\\pf[MINA,happy]Mina: Zygarde stands with you! Every trail we walked just came together on this terrace!"
            ],
            :aftermath => [
              "\\pf[HARLAN,neutral]Harlan: Before we cross to The Nineteenth Dais, the Prism Arena keeps one proud tradition.",
              "\\pf[REID,happy]Reid: Remember our promise on Ferrow's pier, \\PN? Five-round Champion Defence, right now!"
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
              "\\pf[REID,happy]Reid: No Directorate, no crisis, no strings! Just five challengers claiming a shot at the title!",
              "\\pf[ROMAN,neutral]Roman: Reid goes first, then Tessa, Mila, me, and Harlan. Pace your roster, \\PN."
            ],
            :climax => [
              "\\pf[HARLAN,happy]Harlan: Five bouts, healed between rounds. Step onto the marble, \\PN, and defend your crown.",
              "\\pf[HARLAN,happy]Harlan: Five for five without giving an inch. That title is yours without question, \\PN."
            ],
            :aftermath => [
              "\\pf[TESSA,happy]Tessa: Okay, fine. The Champion's title actually fits you. Don't let it dull your reads.",
              "\\pf[ASTRID,neutral]Captain Astrid: Every vessel and air-skiff is ready. All eighteen Wardens are bound for the Dais."
            ]
          },
          2 => {
            :title => "The Outer Honor Guard", :map => 975,
            :opening => [
              "\\pf[LYRA,neutral]Mireya: Three elite Quorum holdouts locked the Starfall Sky-Bridge leading north to the Dais.",
              "\\pf[LYRA,neutral]Mireya: Falk's sharpest auditors. Clear the bridge so Astrid's fleet can hold the outer ring."
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Sky-bridge clear! Eighteen obelisks over the sea: seventeen lit, the eighteenth bare.",
              "\\pf[HARLAN,neutral]Harlan: And dead-center under a fractured black spire stands Arch-Auditor Valerius Falk."
            ],
            :aftermath => [
              "\\pf[HARLAN,neutral]Harlan: I'll hold the bridgehead so nobody interferes. Walk up those marble steps, \\PN.",
              "\\pf[ASTRID,happy]Captain Astrid: Eighteen Wardens just landed on the outer ring! All of Velmora's behind you, \\PN!"
            ]
          },
          3 => {
            :title => "The Eighteen Obelisks", :map => 977,
            :opening => [
              "\\pf[DORIAN,happy]Dorian: Eighteen Wardens, seventeen Plates answering the bare stone, and the sea below! What a stage!",
              "\\pf[MAREN,happy]Maren: Hey, Falk! Remember those off-books relays you hid? Astrid and I traced every last one!"
            ],
            :climax => [
              "\\pf[ROWE,neutral]Falk: Thorough work, Quartermaster Maren. Still, my Null-Crown holds more than enough charge.",
              "\\pf[ROWE,neutral]Falk: Step onto the golden sunburst, Champion. Let the final audit begin."
            ],
            :aftermath => [
              "\\pf[HARLAN,neutral]Harlan: Whatever happens on that ring, Velmora stands free beside you, \\PN.",
              "\\pf[ROWE,neutral]Falk: Draw your team. Show me whether a free world can balance its own accounts."
            ]
          },
          4 => {
            :title => "Final Post-Game Boss: Arch-Auditor Valerius Falk", :map => 977,
            :opening => [
              "\\pf[ROWE,neutral]Falk: Seventeen Plates brought storms and miracles alike; even your bare stone bred myth and war.",
              "\\pf[ROWE,neutral]Falk: My Nineteenth Plate closes that ledger with stillness, safety, and certainty.",
              "\\pf[ROWE,neutral]Falk: You chose uncertainty for a million souls. Defend that choice before the Null-Crown!"
            ],
            :climax => [
              "\\pf[ROWE,neutral]Falk: ...The brass clasp snapped. Every bar of the Null-Crown just crumbled into twilight dust.",
              "\\pf[ROWE,neutral]Falk: Thirty years of clean ledgers, yet I failed to measure what stands behind you here."
            ],
            :aftermath => [
              "\\pf[ROWE,neutral]Falk: Here is my ledger, Harlan. No tricks, no escape warp. Velmora belongs to its people.",
              "\\pf[HARLAN,surprised]Harlan: Wait... look above the sunburst! The black spire is fading, and pure light is descending!"
            ]
          },
          5 => {
            :title => "The Convergence: Arceus", :map => 977,
            :opening => [
              "\\pf[HARLAN,surprised]Harlan: Not chained by a Crucible or summoned by ink... Arceus came down of its own free will!",
              "\\pf[LARCH,happy]Professor Larch: Seventeen free Plates humming around the clear eighteenth stone! Step forward, \\PN.",
              "\\pf[LARCH,happy]Professor Larch: It is calling only for you."
            ],
            :climax => [
              "\\pf[HARLAN,neutral]Harlan: Every color of the sky met on one ring. Give the Creator the proudest bout of your road!",
              "\\pf[LARCH,happy]Professor Larch: It met you freely, without a single chain! Velmora's horizon is open forever!"
            ],
            :aftermath => [
              "\\pf[ASTRID,happy]Captain Astrid: Set course for Ferrow's Landing and Driftwood! The sunset harbor feast starts soon.",
              "\\pf[REID,happy]Reid: Come on, \\PN! Last one down to the pier buys supper for all eighteen Wardens!"
            ]
          },
          6 => {
            :title => "Grand Epilogue", :map => 100,
            :opening => [
              "\\pf[JUNO,happy]Juno: Look out over Ferrow's Bay, \\PN. Clear sky, and Lapras singing past the breakwater.",
              "\\pf[TESSA,happy]Tessa: My brother's already training for the Prism Pavilion. Half the region's eyeing your belt."
            ],
            :climax => [
              "\\pf[LYRA,neutral]Mireya: Tove offered me a scout post at Driftwood. Strange how wide a world looks unlocked.",
              "\\pf[TOVE,happy]Mentor Tove: Sovereign Rush and Champion Defence stay open whenever you want a real match!"
            ],
            :aftermath => [
              "\\pf[MILA,happy]Mila: Seven hearths burning warm, twelve outer islands charted, and a whole road still ahead.",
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
              "\\pf[LARCH,happy]Professor Larch: Help me build Velmora's first free Living Atlas! Reach 150 species and check in here."
            ],
            :progress => [
              "\\pf[LARCH,neutral]Professor Larch: Keep exploring mainland and outer reefs! Bring 150 entries for our first volume."
            ],
            :complete => [
              "\\pf[LARCH,happy]Professor Larch: One hundred fifty logged in fresh ink! Take this Exp. Charm and 30 Ultra Balls."
            ]
          },
          2 => {
            :map => 970, :title => "300 Registered Species",
            :offer => [
              "\\pf[LARCH,neutral]Professor Larch: Our shelves are filling fast! Push your Living Atlas to 300 species across the islands."
            ],
            :progress => [
              "\\pf[LARCH,neutral]Professor Larch: Nearly halfway through our regional census! Check back once you pass 300 entries."
            ],
            :complete => [
              "\\pf[LARCH,happy]Professor Larch: Three hundred verified! Please take two Ability Patches and five Rare Candies."
            ]
          },
          3 => {
            :map => 970, :title => "500 Registered Species",
            :offer => [
              "\\pf[LARCH,neutral]Professor Larch: Five hundred species is a naturalist's dream. Show me what your Pokédex can hold!"
            ],
            :progress => [
              "\\pf[LARCH,neutral]Professor Larch: Check Tide-Vault's Dive trenches and Ashen Atoll's vents! 500 entries is close."
            ],
            :complete => [
              "\\pf[LARCH,happy]Professor Larch: Five hundred! By the stars, \\PN, take this Master Ball and two Gold Bottle Caps!"
            ]
          },
          4 => {
            :map => 970, :title => "Complete Velmora & Outer Shatter Registry",
            :offer => [
              "\\pf[LARCH,happy]Professor Larch: One final chapter: finish the full Registry, and I will challenge you myself!"
            ],
            :progress => [
              "\\pf[LARCH,neutral]Professor Larch: Only a few rare silhouettes left on the wall chart. Bring the full Atlas home!"
            ],
            :complete => [
              "\\pf[LARCH,happy]Professor Larch: Every single page complete! Accept the Atlas Diploma and this Shiny Charm, \\PN!",
              "\\pf[LARCH,happy]Professor Larch: Now step outside onto the terrace. I owe you one honest exhibition match!"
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
              "\\pf[MAREN,neutral]Maren: Falk hid four off-books siphon caches feeding his Crown. First hums under Lumen's Lowlight."
            ],
            :progress => [
              "\\pf[MAREN,neutral]Maren: Clear the Quorum auditors out of Lumen's Lowlight and crack Siphon Cache #1."
            ],
            :complete => [
              "\\pf[MAREN,happy]Maren: Cache #1 gutted! Fifty thousand Pokédollars off Falk's payroll, plus a Choice Scarf."
            ]
          },
          2 => {
            :map => 972, :title => "Sink Siphon Cache #2 (Tide-Vault Reef)",
            :offer => [
              "\\pf[ASTRID,neutral]Captain Astrid: My sonar tagged Falk's second cache under Tide-Vault's coral arches. Let's sink it."
            ],
            :progress => [
              "\\pf[ASTRID,neutral]Captain Astrid: Sweep Tide-Vault's east Dive reef and cut the line on Siphon Cache #2."
            ],
            :complete => [
              "\\pf[ASTRID,happy]Captain Astrid: Straight to the seabed. Pulled a Choice Specs and Ability Capsule from their lockbox."
            ]
          },
          3 => {
            :map => 249, :title => "Dismantle Cache #3 (Slag-Vault)",
            :offer => [
              "\\pf[MAREN,neutral]Maren: Third relay taps right into Ashkaar's Slag-Vault furnaces. Shut it before Falk draws more."
            ],
            :progress => [
              "\\pf[MAREN,neutral]Maren: Head back to Ashkaar's Slag-Vault and break Siphon Cache #3."
            ],
            :complete => [
              "\\pf[MAREN,happy]Maren: Three down, one left. Take this Life Orb and Assault Vest off their supply pallet."
            ]
          },
          4 => {
            :map => 974, :title => "Destroy Master Relay #4 (Ashen Atoll Bunker)",
            :offer => [
              "\\pf[ASTRID,neutral]Captain Astrid: Falk's Master Relay sits on Ashen Atoll's west thermal shelf.",
              "\\pf[ASTRID,serious]Captain Astrid: Break that unit, and his Null-Crown loses a full shield bar on the Dais."
            ],
            :progress => [
              "\\pf[MAREN,neutral]Maren: Crack Master Relay #4 on Ashen Atoll before facing Falk atop The Nineteenth Dais."
            ],
            :complete => [
              "\\pf[MAREN,happy]Maren: Master Relay #4 is scrap! When you meet Falk on the Dais, his Crown starts one bar down."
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
              "\\pf[MARISOL,happy]Marisol: Saltmere's fishers are finally rebuilding the outer wall! Help us haul fresh timber."
            ],
            :progress => [
              "\\pf[MARISOL,neutral]Marisol: Drop salvaged harbor timber by Saltmere's breakwater crew whenever you pass."
            ],
            :complete => [
              "\\pf[MARISOL,happy]Marisol: Look at that seawall gleam! The guild opened a full Nature Mint stall on the pier!"
            ]
          },
          2 => {
            :map => 220, :title => "Mirefen Clinic Wing",
            :offer => [
              "\\pf[CORVIN,neutral]Corvin: Mirefen's old apothecary is finally turning into a free clinic. Bring us clean bog-herbs."
            ],
            :progress => [
              "\\pf[CORVIN,neutral]Corvin: Bring fresh bog-herb bundles to Mirefen's clinic porch when you have a free minute."
            ],
            :complete => [
              "\\pf[CORVIN,happy]Corvin: Every cot stocked and lamp lit. Our Bottle Cap Exchange is open to you any day, \\PN."
            ]
          },
          3 => {
            :map => 200, :title => "Duneholt Oasis Well",
            :offer => [
              "\\pf[SAHAR,neutral]Sahar: Directorate valves choked Duneholt's east well for twenty years. Help me clear the silt."
            ],
            :progress => [
              "\\pf[SAHAR,neutral]Sahar: Meet me by Duneholt's east wellhead and help free the jammed limestone valves."
            ],
            :complete => [
              "\\pf[SAHAR,happy]Sahar: Hear cold water running through the square! Our elders now teach Egg Moves free for you."
            ]
          },
          4 => {
            :map => 491, :title => "Crownhaven Open Opera Gala",
            :offer => [
              "\\pf[DORIAN,happy]Dorian: One last hearth to light: a free Crownhaven Opera gala open to all seven kingdoms!"
            ],
            :progress => [
              "\\pf[DORIAN,neutral]Dorian: Hand the last invitations to the opera ushers so our curtains can rise tonight."
            ],
            :complete => [
              "\\pf[DORIAN,happy]Dorian: Standing ovation from floor to rafters! Wear this Prism Ribbon proudly, darling.",
              "\\pf[DORIAN,happy]Dorian: Every restored hearth across Velmora will raise a glass to you at the harbor feast!"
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
              "\\pf[HARLAN,neutral]Harlan: Four Zygarde Cores woke against Falk's siphons. Mina traced Core #1 to Breakwater's cliffs."
            ],
            :progress => [
              "\\pf[MINA,neutral]Mina: Watch for an emerald shimmer along the limestone cliffs by Breakwater Reach."
            ],
            :complete => [
              "\\pf[MINA,happy]Mina: Core #1 synced! Twenty percent of the cell network just lit up green on Harlan's dial."
            ]
          },
          2 => {
            :map => 661, :title => "Zygarde Core #2 (Ironway Basalt)",
            :offer => [
              "\\pf[HARLAN,neutral]Harlan: Core #2 is humming beneath the Ironway's basalt arches. Reach it before the Quorum does."
            ],
            :progress => [
              "\\pf[HARLAN,neutral]Harlan: Search the Ironway canyon for the second emerald core."
            ],
            :complete => [
              "\\pf[HARLAN,happy]Harlan: Half the cell network in sync. Keep this Zygarde Cell Cube safe on your belt, \\PN."
            ]
          },
          3 => {
            :map => 860, :title => "Zygarde Core #3 (Gloamwood Roots)",
            :offer => [
              "\\pf[MINA,neutral]Mina: The third Core answered right when Celebi healed Gloamwood! Let's link it under the boughs."
            ],
            :progress => [
              "\\pf[MINA,neutral]Mina: Check the moss terrace deep in Gloamwood for Core #3."
            ],
            :complete => [
              "\\pf[MINA,happy]Mina: Three cores singing in chorus! Harlan's friend on the terrace can teach Core Enforcer now!"
            ]
          },
          4 => {
            :map => 491, :title => "Zygarde Core #4 (Crownhaven Terrace)",
            :offer => [
              "\\pf[HARLAN,neutral]Harlan: The fourth Core waits on Crownhaven's open terrace. Bring the Cube to meet Zygarde."
            ],
            :progress => [
              "\\pf[HARLAN,neutral]Harlan: Meet Mina and me on Crownhaven Terrace whenever you're ready for Velmora's guardian."
            ],
            :complete => [
              "\\pf[HARLAN,happy]Harlan: Four cores, one guardian of balance. You earned the right to stand beside Zygarde."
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
        :pre_battle   => "\\pf[CALISTA,neutral]Calista: Touch one copper needle on this tree, and I test my freshest venom on your team.",
        :shield_break => ["\\pf[CALISTA,neutral]Calista: Keep swinging through those petals. Glimmora loves scattering toxic crystal."],
        :defeat       => "\\pf[CALISTA,neutral]Calista: You shattered my tuning fork! Fine, let the masked brat keep its little grove!",
        :post_battle  => "\\pf[CALISTA,neutral]Calista: Remember the Unseen Quorum, Champion. Next time I bring a real laboratory."
      },
      2 => {
        :who => :QUORUM_SOREN, :ep => "1.5", :map => 970, :field => :BEACH, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: Breakwater Reach is sealed by Continuity Order. Step back aboard or face the tide.",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Clean strike. Now watch what happens when the undertow catches your heels."],
        :defeat       => "\\pf[SOREN,neutral]Kellen: ...My harbor line broke. Pull the skiff clear of the pilings.",
        :post_battle  => "\\pf[SOREN,neutral]Kellen: Sail into the Outer Shatter if you insist. Dozens of storms wait past that reef."
      },
      3 => {
        :who => :QUORUM_CALISTA, :ep => "2.2", :map => 788, :field => :CAVE, :bars => 2,
        :pre_battle   => "\\pf[CALISTA,neutral]Calista: Welcome to my distorted stone parlor. Let's test your speed inside Trick Room.",
        :shield_break => ["\\pf[CALISTA,neutral]Calista: Crack one barrier and the echo only rings louder off these Braille walls!"],
        :defeat       => "\\pf[CALISTA,neutral]Calista: Impossible! My inverted tempo was mathematically airtight!",
        :post_battle  => "\\pf[CALISTA,neutral]Calista: Keep your noisy titans. The Quorum already logged half their resonance curve."
      },
      4 => {
        :who => :QUORUM_LYRA, :ep => "2.6", :map => 971, :field => :GLASS_DUNES, :bars => 2,
        :pre_battle   => "\\pf[LYRA,neutral]Mireya: Every step north leads into waters you cannot govern. Prove your footing here.",
        :shield_break => ["\\pf[LYRA,neutral]Mireya: You did not blink when the sea-glass sheared. Faster, then."],
        :defeat       => "\\pf[LYRA,neutral]Mireya: ...Cleanly won. Pass into Driftwood Bastion.",
        :post_battle  => "\\pf[LYRA,neutral]Mireya: Do not mistake one victory for safety. Falk has already mapped your route."
      },
      5 => {
        :who => :QUORUM_DAX, :ep => "3.2", :map => 699, :field => :GLITCH, :bars => 2,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Glitching concrete, live voltage, and a Champion at my door? Best shift all month!",
        :shield_break => ["\\pf[DAX,neutral]Dax: Felt that right through my gauntlets! Crank the magnets to redline!"],
        :defeat       => "\\pf[DAX,neutral]Dax: Alright, alright, you hit harder than a foundry press!",
        :post_battle  => "\\pf[DAX,neutral]Dax: Better step back, kid. All that noise just woke the cannon in the prototype bay."
      },
      6 => {
        :who => :QUORUM_DAX, :ep => "3.5", :map => 263, :field => :FACTORY, :bars => 2,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Champion and your cool-headed partner Roman? Let's shake the Pit bolts loose!",
        :shield_break => ["\\pf[DAX,neutral]Dax: Sharp follow-up! Brace both boots before Excadrill tears this grating up!"],
        :defeat       => "\\pf[DAX,neutral]Dax: Ngh! Two against my breacher rig and neither of you budged!",
        :post_battle  => "\\pf[DAX,neutral]Dax: Keep the blueprints. Falk's Null-Crown doesn't care who holds the Iron Pit."
      },
      7 => {
        :who => :QUORUM_SOREN, :ep => "4.2", :map => 900, :field => :WATER_SURFACE, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: Auditor Deck Squad, lock shields! Keep Astrid and the Champion off that winch!",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Hold formation! Rain and steel do not yield to harbor cutters!"],
        :defeat       => "\\pf[SOREN,neutral]Kellen: The winch cables snapped! Fall back to the cutter!",
        :post_battle  => "\\pf[ASTRID,happy]Captain Astrid: Clean sweep. That's one Quorum siphon barge out of action."
      },
      8 => {
        :who => :QUORUM_SOREN, :ep => "4.4", :map => 972, :field => :UNDERWATER, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: Down here the current answers no slogans. Let the pressure prove Falk right.",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Palafin! Drive through their guard and show them the weight of the trench!"],
        :defeat       => "\\pf[SOREN,neutral]Kellen: ...Even fathoms down, you never broke formation.",
        :post_battle  => "\\pf[SOREN,neutral]Kellen: My brother's sloop had no Champion to steady it. That is why I cannot stop."
      },
      9 => {
        :who => :QUORUM_SOREN, :ep => "4.6", :map => 905, :field => :STORMFRONT, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: Shardfall's four altars power the maritime ring. Stand back or sink together!",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Lightning across the water! Push every buoy to full output!"],
        :defeat       => "\\pf[SOREN,neutral]Kellen: ...No buoys left. No wind left. Withdraw the fleet.",
        :post_battle  => "\\pf[SOREN,neutral]Kellen: You won the strait. Let's see if you hold the mainland when Calista strikes."
      },
      10 => {
        :who => :QUORUM_CALISTA, :ep => "5.2", :map => 768, :field => :MINDSCAPE, :bars => 2,
        :pre_battle   => "\\pf[CALISTA,neutral]Calista: Inside a waking Mindscape, my Mega Gardevoir reads every move before you blink.",
        :shield_break => ["\\pf[CALISTA,neutral]Calista: Stop breaking my focus! The harmonic pitch is ringing inside my skull!"],
        :defeat       => "\\pf[CALISTA,neutral]Calista: No! The prism cracked! My readings, my whole night's harvest!",
        :post_battle  => "\\pf[CALISTA,neutral]Calista: Tell Dr. Solis I need none of her pity! Falk sees my work clearly!"
      },
      11 => {
        :who => :QUORUM_LYRA, :ep => "5.5", :map => 860, :field => :NEW_MOON, :bars => 2,
        :pre_battle   => "\\pf[LYRA,neutral]Mireya: Celebi healed these trees without force. Tell me how while I test your answer.",
        :shield_break => ["\\pf[LYRA,neutral]Mireya: ...Not a trace of cruelty in your commands. Even under a New Moon."],
        :defeat       => "\\pf[LYRA,neutral]Mireya: My Kingambit bowed first. I have my answer.",
        :post_battle  => "\\pf[LYRA,neutral]Mireya: Do not chase me tonight. Look down by the moss once I am gone."
      },
      12 => {
        :who => :QUORUM_SOREN, :ep => "6.2", :map => 308, :field => :FROZEN_LAKE, :bars => 2,
        :pre_battle   => "\\pf[SOREN,neutral]Kellen: If Kyogre wakes unchecked, half the coast drowns. I won't watch that again.",
        :shield_break => ["\\pf[SOREN,neutral]Kellen: Aurora Veil up! Baxcalibur, lock this entire ice shelf solid!"],
        :defeat       => "\\pf[SOREN,neutral]Kellen: ...My hands are empty. Face Kyogre, Champion. Keep my brother's sea safe.",
        :post_battle  => "\\pf[SOREN,neutral]Kellen: If you truly calm the sea without chains... maybe Falk's way wasn't the only one."
      },
      13 => {
        :who => :QUORUM_DAX, :ep => "6.4", :map => 783, :field => :DESERT, :bars => 2,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Sandstorm's up, bedrock's cracking, and Mega Tyranitar wants a rumble. Step in!",
        :shield_break => ["\\pf[DAX,neutral]Dax: Cracked Tyranitar's armor clean! Now handle full sun and blowing sand!"],
        :defeat       => "\\pf[DAX,neutral]Dax: Flat on my back in the dunes. Man, you never run out of steam, do you?",
        :post_battle  => "\\pf[DAX,neutral]Dax: Groudon's awake behind me. Good luck, kid. You'll need every badge you earned."
      },
      14 => {
        :who => :QUORUM_ROWE, :ep => "6.6", :map => 974, :field => :VOLCANIC, :bars => 3,
        :pre_battle   => "\\pf[ROWE,neutral]Falk: Let us inspect your credentials directly. No Envoys. Just ledger against idealism.",
        :shield_break => [
          "\\pf[ROWE,neutral]Falk: Clean cadence. Adjusting the column weights accordingly.",
          "\\pf[ROWE,neutral]Falk: Mega Metagross calculates three turns ahead. Let us test its fourth."
        ],
        :defeat       => "\\pf[ROWE,neutral]Falk: A clean tactical defeat. I record it without resentment.",
        :post_battle  => "\\pf[ROWE,neutral]Falk: Yet my caldera siphon finished forty seconds ago. We meet again in the Vault."
      },
      15 => {
        :who => :QUORUM_DAX, :ep => "7.3", :map => 746, :field => :STORMFRONT, :bars => 2,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Last contract on my clipboard! Hold Stormwatch's rods till Falk's signal clears!",
        :shield_break => ["\\pf[DAX,neutral]Dax: Mega Aggron's still upright! Bring every volt of thunder you've got!"],
        :defeat       => "\\pf[DAX,neutral]Dax: ...Ha. Contract's void. You beat me fair and square, kid.",
        :post_battle  => "\\pf[DAX,neutral]Dax: Take the Vault cipher. Go knock that tidy brass notebook out of Falk's hands."
      },
      16 => {
        :who => :QUORUM_LYRA, :ep => "7.6", :map => 975, :field => :STARLIGHT, :bars => 3,
        :pre_battle   => "\\pf[LYRA,neutral]Mireya: If I break my oath to Falk tonight, it is because you proved a free sky holds.",
        :shield_break => [
          "\\pf[LYRA,neutral]Mireya: Starlight answers conviction, not obedience. Keep pressing, Champion!",
          "\\pf[LYRA,neutral]Mireya: Mega Salamence, soar over the astrolabe! Give \\PN everything we have!"
        ],
        :defeat       => "\\pf[LYRA,neutral]Mireya: ...I see it now. Clear as starlight over open water.",
        :post_battle  => "\\pf[LYRA,neutral]Mireya: The Vault waits under Ashen Atoll. When you open its gate, I walk beside you."
      },
      17 => {
        :who => :QUORUM_CALISTA, :ep => "8.2", :map => 976, :field => :FACTORY, :bars => 3,
        :pre_battle   => "\\pf[CALISTA,neutral]Calista: Two Ferrow rookies against the Quorum's sharpest mind and captain? Kellen, left rail!",
        :shield_break => [
          "\\pf[SOREN,neutral]Kellen: Their timing is tighter than I expected. Cover my flank, Calista!",
          "\\pf[CALISTA,neutral]Calista: Don't tell me how to conduct a piece, Kellen! Maximum resonance!"
        ],
        :defeat       => "\\pf[CALISTA,neutral]Calista: My glassware, my equations, all overturned by two stubborn road-kids!",
        :post_battle  => "\\pf[SOREN,neutral]Kellen: Set the flasks down, Calista. It is over. Let them climb to Falk."
      },
      18 => {
        :who => :QUORUM_DAX, :ep => "8.3", :map => 976, :field => :NEON_GRID, :bars => 3,
        :pre_battle   => "\\pf[DAX,neutral]Dax: Vault Chief Guard on my right, rebel Mireya on your left! Light up the grid!",
        :shield_break => [
          "\\pf[DAX,neutral]Dax: Clean follow-up, Mireya! Never saw you fight with your own mind before!",
          "\\pf[DAX,neutral]Dax: Last charge in the capacitors! Let's see if you two crack Chamber 2!"
        ],
        :defeat       => "\\pf[DAX,neutral]Dax: Lights out! Chief Guard's down and my gauntlets are smoking!",
        :post_battle  => "\\pf[LYRA,neutral]Mireya: Stay put when Harlan's wardens reach the lift, Dax. Chamber 3 is ahead, \\PN."
      },
      19 => {
        :who => :QUORUM_ROWE, :ep => "8.5", :map => 976, :field => :GLITCH, :bars => 3,
        :pre_battle   => "\\pf[ROWE,neutral]Falk: You reached my Core with Orin's cipher and my own Vanguard. A striking anomaly.",
        :shield_break => [
          "\\pf[ROWE,neutral]Falk: First damping ring breached. Recalibrating the Null-Crown frequency.",
          "\\pf[ROWE,neutral]Falk: Second ring gone. Even in fractured space, your partners refuse to yield."
        ],
        :defeat       => "\\pf[ROWE,neutral]Falk: The Vault floor is yours. Yet my Crown needs only open air for its final chord.",
        :post_battle  => "\\pf[ROWE,neutral]Falk: Meet me atop The Nineteenth Dais. Let Velmora's highest stone judge us."
      },
      20 => {
        :who => :QUORUM_ROWE, :ep => "9.4", :map => 977, :field => :PRISM_ARENA, :bars => 4,
        :pre_battle   => "\\pf[ROWE,neutral]Falk: Eighteen obelisks below, eighteen Wardens watching, one Crown to end all storms.",
        :pre_battle_ledger => "\\pf[ROWE,neutral]Falk: Quartermaster Maren stripped one barrier. Let us see if three still outweigh faith.",
        :shield_break => [
          "\\pf[ROWE,neutral]Falk: Barrier one gone. Every miracle you guard carries a bill you haven't paid.",
          "\\pf[ROWE,neutral]Falk: Barrier two gone. Do you truly trust ordinary hands with seven kingdoms?",
          "\\pf[ROWE,neutral]Falk: Final ring engaged! Eclipse Finalis! Answer the stillness of the Null-Crown!"
        ],
        :shield_break_ledger => [
          "\\pf[ROWE,neutral]Falk: Barrier two gone. Do you truly trust ordinary hands with seven kingdoms?",
          "\\pf[ROWE,neutral]Falk: Final ring engaged! Eclipse Finalis! Answer the stillness of the Null-Crown!"
        ],
        :defeat       => "\\pf[ROWE,neutral]Falk: ...The Nineteenth Plate is silent. Not by my hand, but because Velmora answered.",
        :post_battle  => "\\pf[ROWE,neutral]Falk: Close the book, Champion. For once in thirty years, I am glad my forecast missed."
      }
    }.freeze

    #===========================================================================
    # 4. FIVE-ROUND CHAMPION DEFENCE (Ep 9.1 + Repeatable Post-Epilogue Defence)
    #===========================================================================
    CHAMPION_DEFENCE = {
      1 => {
        :who => :RIVAL_REID, :name => "Reid",
        :intro       => "\\pf[REID,happy]Reid: First shot at the title, just like I promised on Ferrow's pier! Ready, \\PN?",
        :mid_battle  => "\\pf[REID,happy]Reid: Knew you wouldn't hand this over cheap! Full pace, partner!",
        :player_win  => "\\pf[REID,happy]Reid: Still half a step ahead of me. Gives me plenty to drill before next week!",
        :player_lose => "\\pf[REID,happy]Reid: Wait, I actually took a round off the Champion?! Mina's framing that scoreboard!"
      },
      2 => {
        :who => :RIVAL_TESSA, :name => "Tessa",
        :intro       => "\\pf[TESSA,smug]Tessa: My turn. Don't expect any mercy on your field setup just because we know each other.",
        :mid_battle  => "\\pf[TESSA,happy]Tessa: Clean read on that switch. Let's see how you handle plan B.",
        :player_win  => "\\pf[TESSA,happy]Tessa: Fine, fair win. You still owe me lunch at Saltmere. Keep the chair warm.",
        :player_lose => "\\pf[TESSA,smug]Tessa: Told you my field control was sharper. Tighten up before Mila walks on."
      },
      3 => {
        :who => :RIVAL_MILA, :name => "Mila",
        :intro       => "\\pf[MILA,happy]Mila: I've watched your road from Frostwick to here, \\PN. Now I want a turn on the floor!",
        :mid_battle  => "\\pf[MILA,surprised]Mila: Whoa, slipped right past my trap! Good thing Frostwick's listening live!",
        :player_win  => "\\pf[MILA,happy]Mila: Clean win! No wonder half the coast tuned in just to watch you battle.",
        :player_lose => "\\pf[MILA,happy]Mila: Wait, I actually held the ring?! Hot cider's on me, then we run it back!"
      },
      4 => {
        :who => :RIVAL_ROMAN, :name => "Roman",
        :intro       => "\\pf[ROMAN,neutral]Roman: Three rivals cleared, zero politics, level floor. Let's check your math, \\PN.",
        :mid_battle  => "\\pf[ROMAN,serious]Roman: Clean pivot. Now answer the second line before my Steel core locks in.",
        :player_win  => "\\pf[ROMAN,serious]Roman: ...Clean win. You read the endgame two turns early. Go face Harlan.",
        :player_lose => "\\pf[ROMAN,smug]Roman: My line held from turn one. Tighten those switches and bring another set."
      },
      5 => {
        :who => :CHAMPION_HARLAN, :name => "Champion Harlan",
        :intro       => "\\pf[HARLAN,happy]Harlan: Four friends gave their best, now the old guard tests the new. Step up, \\PN.",
        :mid_battle  => "\\pf[HARLAN,neutral]Harlan: Steady eyes, clean switches... you wear this title better than I ever did.",
        :player_win  => "\\pf[HARLAN,happy]Harlan: Five rounds defended without a crack. The Prism Arena is yours, Champion.",
        :player_lose => "\\pf[HARLAN,happy]Harlan: Old guard still kept one lesson in its sleeve. Rest up and step right back."
      },
      :WILDCARD => {
        :intro       => "Announcer: A surprise challenger enters the Prism Arena to test the reigning Champion!",
        :player_win  => "Announcer: Another flawless defence! The Prism Arena rises for \\PN!",
        :player_lose => "Announcer: What an upset under the open sky! Regroup and reclaim the floor!"
      }
    }.freeze

    #===========================================================================
    # 5. GRAND EPILOGUE VIGNETTES (Sunset Harbor - Map 100 & Map 973)
    #===========================================================================
    EPILOGUE = {
      :REID => [
        "\\pf[REID,happy]Reid: Strange, isn't it? We walked off Ferrow's pier chasing one badge and freed the sky.",
        "\\pf[REID,happy]Reid: Don't vanish on us now, \\PN. I've still got a rematch booked at Driftwood Bastion!"
      ],
      :TESSA => [
        "\\pf[TESSA,happy]Tessa: My brother beat three locals at Breakwater this morning. Already eyeing the Pavilion.",
        "\\pf[TESSA,neutral]Tessa: Hey... thanks for not letting Velmora go quiet, \\PN. Even if lunch is on me now."
      ],
      :MILA => [
        "\\pf[MILA,happy]Mila: Look up the harbor hills. Every chimney's burning pinewood, with zero quota clerks.",
        "\\pf[MILA,happy]Mila: Professor Larch asked me to help chart the outer reefs. Come visit our annex anytime!"
      ],
      :ROMAN => [
        "\\pf[ROMAN,neutral]Roman: Kaito asked me to overhaul the Iron Pit's drills. Rookies learn faster without speeches.",
        "\\pf[ROMAN,happy]Roman: Stay sharp, \\PN. Next time we meet at the Pavilion, I'm bringing a tighter core."
      ],
      :MINA => [
        "\\pf[MINA,happy]Mina: Zygarde's cells went completely still at sunset... resting easy now the balance holds.",
        "\\pf[MINA,happy]Mina: Whenever you glance toward Crownhaven's peaks, know we're keeping the watch lit."
      ],
      :HARLAN => [
        "\\pf[HARLAN,happy]Harlan: Falk signed his deposition without one excuse, just sat quietly watching the tide.",
        "\\pf[HARLAN,happy]Harlan: You didn't just beat the Accord and Quorum, \\PN. You taught Velmora to trust tomorrow."
      ],
      :TOVE => [
        "\\pf[TOVE,happy]Mentor Tove: Thirty-six bosses on the Pavilion board, and trainers ferrying out to Driftwood daily!",
        "\\pf[TOVE,happy]Mentor Tove: Whenever your team gets restless, step to my desk. Sovereign Rush is waiting."
      ],
      :LARCH => [
        "\\pf[LARCH,happy]Professor Larch: Twelve outer islands, ancient records, and a Champion who met every creature fairly.",
        "\\pf[LARCH,happy]Professor Larch: Best field season of my entire career, \\PN!"
      ],
      :ASTRID => [
        "\\pf[ASTRID,happy]Captain Astrid: Open straits, busy piers at Breakwater, and no black-budget blockades on our sea.",
        "\\pf[ASTRID,happy]Captain Astrid: You've got a berth on my cutter anytime, \\PN. Name the island and we sail."
      ],
      :MAREN => [
        "\\pf[MAREN,happy]Maren: Turned Falk's seized Continuity vaults into public harbor grants. Cleanest books we've seen.",
        "\\pf[MAREN,happy]Maren: Glad to back a Champion who never once went up for sale."
      ],
      :LYRA => [
        "\\pf[LYRA,neutral]Mireya: First sunset I've ever watched with no concrete ceiling overhead. The sea really turns gold.",
        "\\pf[LYRA,neutral]Mireya: Thank you for not giving up on me at Starfall, \\PN. Come spar at Driftwood anytime."
      ],
      :HEARTHS_BONUS => [
        "\\pf[DORIAN,happy]Dorian: Hear the bells over the water? Saltmere's seawall, Mirefen's clinic, Duneholt's well!",
        "\\pf[DORIAN,happy]Dorian: And Crownhaven's open opera! Every restored hearth raises a glass to you tonight!"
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
