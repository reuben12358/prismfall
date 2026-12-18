# Mega Evolution - headless test (tools/harness/run_mega.rb)

Real Essentials v21.1 battle code with Prismfall Core, Field Effects, Z-Power, Bosses, Trials and Mega; AI on both
sides unless noted. Logic only: the EBDX animation is checked in the real engine (design/MEGA_EVOLUTION.md section 8).

**92/93 checks passed.**

| | Check | Detail |
|---|---|---|
| PASS | Gen 6/7 Mega forms: 47 with a stone + Rayquaza's Dragon Ascent (the data holds 98 Mega forms) | VENUSAUR_1,CHARIZARD_1,CHARIZARD_2,BLASTOISE_1,BEEDRILL_1,PIDGEOT_1 |
| PASS | 47 Mega Stone items, each the stone of a form | 47 |
| PASS | the Mega Ring is a key item with the MegaRing flag |  |
| PASS | every one of the 47 stones is placed (44) or listed as unplaced (3) | unknown [] |
| PASS | the base's other Mega Stones (45 on option A (Generation 9 Pack 3.3.8): Legends Z-A) are in nobody's hands: no trainer holds one, no quest gives one | [] |
| PASS | every STONES row has a badge gate, a known map and a known method | [] |
| PASS | the Ring comes at the end of Act IV (Reuben, 2026-12-14): Bastian's Ring-Day (13) gives the split ring, Brann's Blacksmith's Pride forges a new band and The Forge Remembers hands the Ring over at 15 |  |
| PASS | R4 with the Ring: no stone powers up an answer to the next 1 Warden(s) when it becomes usable |  |
| PASS | the S-rated Megas (10, peak Smogon tier since Gen 4) wait for Act V (16 badges) | [] |
| PASS | stones before the Ring 'hum and wait' (12): Manectite, Glalitite, Ampharosite, Sceptilite, Venusaurite, Slowbronite, Aerodactylite, Aggronite, Abomasite, Absolite, Banettite, Pidgeotite |  |
| PASS | the strongest stones come late (Reborn 12-17, Rejuvenation 11-15): none before 10 badges | [] |
| PASS | legendary stones are post-game |  |
| PASS | quests, story scenes, bosses and rank rewards hand out their stones at or after the gate |  |
| PASS | rank-reward stones are reachable before the Ring (so the R4 check holds for them) |  |
| PASS | design/TRIAL_EVENTS.yaml places all 25 world stones (pf_mega_stone, badge-gated) and every Mega talk key |  |
| PASS | Prismfall Z-Power is one Z per side too (owner key = side) |  |
| PASS | the player's Camerupt Mega Evolved on turn 1 (ring in the Bag, Cameruptite held) | {:side=>0, :idx=>0, :species=>:CAMERUPT, :form=>1, :ability=>:SHEERFORCE, :old_ability=>:MAGMAARMOR, :turn=>1, :field=>: |
| PASS | the Mega messages and both EBDX-named animations ran |  |
| PASS | the Mega's ability is Sheer Force (form data), and the field saw the change |  |
| PASS | Volcanic showpiece: a Fire-type Mega primes the volcano, which erupts at the end of the round |  |
| PASS | the Mega happens before any move that turn | 17 < 21 |
| PASS | only one Mega in the whole battle (1 turns) |  |
| PASS | Anja's Glalie Mega Evolved on Standard (AI, MEGARING in her items) | {:side=>1, :idx=>1, :species=>:GLALIE, :form=>1, :ability=>:REFRIGERATE, :old_ability=>:INNERFOCUS, :turn=>11, :field=>:WATER_SURFACE, :stage=>1, :primed=>nil, :kos=>nil, :hue=>nil, :crack=>nil, :stag |
| PASS | the AI Mega Evolves the first turn its Glalie can act | 1 turn headers in between |
| PASS | Brann's Camerupt Mega Evolves on Standard at Gym 7 (a designed weak Mega below Lv 50) | {:side=>1, :idx=>1, :species=>:CAMERUPT, :form=>1, :ability=>:SHEERFORCE, :old_ability=>:MAGMAARMOR, |
| PASS | ...on Volcanic, and its Mega primes the eruption as designed (Brann's fight is kept as is, per the user) |  |
| **FAIL** | trainers.txt: every important fight from ace 63 Megas in all modes (73 Std / 73 Hard / 73 Casual) or uses a designed Z (4 / 4 / 4); below it only designed weak Megas; one stone, a ring, no Z-crystal beside it | RIVAL_JUNO,Juno,7: ace 80, no Mega; RIVAL_JUNO,Juno,107: ace 80, no Mega; RIVAL_JUNO,Juno,207: ace 80, no Mega; RIVAL_ROMAN,Roman,3: ace 84, no Mega; RIVAL_ROMAN,Roman,103: ace 84, no Mega (+40 more:  |
| PASS | K8 without Morwen's Ring: no ring, no stone (Kestrel has no ring of his own) |  |
| PASS | K8 with Morwen's Ring (:ch18_kestrel_ring = :give_now): the ring, and his Scizor holds the Scizorite | SCIZOR Lv96 @SCIZORITE |
| PASS | the foe used one Mega (Lucario) and one Z-move (Hydro Vortex) in the same battle | megas 1, z [:HYDROVORTEX] |
| PASS | both on turn 1 (the Mega first, before moves; the Z-move in the move phase) |  |
| PASS | the one ring: with only the Mega Ring the player's side used one Mega and one Z-move in one battle | megas [:LUCARIO], z [:HYDROVORTEX] |
| PASS | save compatibility: an old save's Z-Power Ring alone still wakes crystals (not stones) |  |
| PASS | no ring at all: no Z-Power |  |
| PASS | Z-crystals: all 18 type crystals + 2 species crystals placed once, R4 with the Ring, sources and gates (9 ring and wait before 15) |  |
| PASS | a species crystal: Snorlax's Giga Impact becomes Pulverizing Pancake (its own power) | {:side=>0, :idx=>0, :z=>:PULVERIZINGPANCAKE, :turn=>1, :owner=>0} |
| PASS | the shipped rule is one Mega per trainer (PrismfallMega::LIMIT == :trainer) |  |
| PASS | LIMIT :trainer - both foe trainers of a pair Mega Evolve, once each | ["METAGROSS@owner1", "LUCARIO@owner0"] |
| PASS | control: with LIMIT :side only one of the two foe trainers Mega Evolves in the whole battle | ["LUCARIO@owner0"] |
| PASS | tag battle: all four trainers Mega Evolve, once each (the player, the partner, both foes) | [[0, 0, :LUCARIO], [0, 1, :SCIZOR], [1, 0, :SHARPEDO], [1, 1, :METAGROSS]] |
| PASS | tag battle: a partner without a ring doesn't Mega; the other three do | [[0, 0, :LUCARIO], [1, 0, :SHARPEDO], [1, 1, :METAGROSS]] |
| PASS | pbRegisterPartner keeps the partner's Mega Ring and nothing else (no medicine) | [:MEGARING] |
| PASS | a ring-less partner (Juno's Ch21 team) registers with no ring | [] |
| PASS | Z_LIMIT :side - one Z-move for the whole foe side | ["HYDROVORTEX@owner0"] |
| PASS | control: with Z-Power's own per-trainer rule each trainer unleashes one | [:GIGAVOLTHAVOC, :HYDROVORTEX] |
| PASS | a side gets one Mega AND one Z-move (different trainers) |  |
| PASS | without the Mega Ring the player's side never Mega Evolves |  |
| PASS | wild Pokemon never Mega Evolve |  |
| PASS | a Pokemon holding a Z-crystal can't Mega Evolve (Rayquaza) |  |
| PASS | control: Rayquaza with Dragon Ascent and no crystal Mega Evolves |  |
| PASS | Grand Stage: the applause rises a stage (1 -> 2) on the Mega | 2 |
| PASS | Frozen Lake: an Ice-type Mega seals every crack (crack meter 2 -> 0) | [0, 3] |
| PASS | Crystal Cavern: the crystals take a Grass Mega's colour (hue Fire -> Grass) | 2 |
| PASS | Hollow Cathedral: a Ghost-type Mega re-haunts a consecrated nave (stage 2 -> 1) | 1 |
| PASS | Factory: a Steel-type Mega's plating is hammered home (+1 Defense) |  |
| PASS | Bleed: the Mega makes the Bleed lurch to new borrowed effects at once | 3 overlay changes |
| PASS | Colosseum: the Mega's new No Guard triggers the field's entry rule (+1 Attack), and the crowd roars |  |
| PASS | Inverse: the Mega's new Magic Bounce triggers the field's entry rule (+1 Sp. Def) |  |
| PASS | ...but not twice: an Absol that already had Magic Bounce got the rule on entry only | {:ATTACK=>0, :DEFENSE=>0, :SPECIAL_ATTACK=>0, :SPECIAL_DEFENSE=>1, :SPEED=>0, :ACCURACY=>0, :EVASION=>0} |
| PASS | Field Notes show the Mega line for all 8 showpiece fields | [] |
| PASS | Field Notes add the new-ability line where a Mega ability has an entry rule (Inverse, Colosseum, Frozen Lake...) |  |
| PASS | The Humming Lamp is locked at 2 badges |  |
| PASS | at 3 badges Hesper gives the Ampharosite, and it hums (no ring yet) |  |
| PASS | a world stone (pf_mega_stone) is received once; a second call gives nothing |  |
| PASS | a world Z-crystal (pf_z_crystal) before the Ring: received once, with its own teaser |  |
| PASS | the Ring-Day is locked before Gym 13 |  |
| PASS | after Gym 13 the Ring-Day is available in Bastian's lamp-room |  |
| PASS | Brann has nothing for you before the Ring-Day |  |
| PASS | Bastian gives the split ring and the Aggronite, not the Mega Ring; the quest finishes quietly |  |
| PASS | the ring sings, Pip hears it, and it sings its band in half |  |
| PASS | no early reveal: Bastian never says 'reset' or names the Legend Plate |  |
| PASS | the Ring-Day's scene still splits into the four parts story_ch14.py plays |  |
| PASS | Brann's Blacksmith's Pride opens after the Ring-Day; the Ring (The Forge Remembers) waits for 15 badges |  |
| PASS | Brann: his band split, he cuts a new one, his tongs shake on the chip, and he sends you to Wenlow |  |
| PASS | while Wenlow is on his rounds, Brann only points you to Mirefen |  |
| PASS | Wenlow (Mirefen Infirmary) has the Blacksmith's Pride row before the Sump Purge |  |
| PASS | Wenlow sets the chip ('It didn't even wobble'), still no ring |  |
| PASS | back at the anvil Brann admires the setting and sends you to beat Magnus first (pride); still no ring at 13 |  |
| PASS | ...nor at 14 |  |
| PASS | at 15 badges Brann hands over the Ring and the Cameruptite, takes the split ring, is hurt about the Light Stone, and the stones in the Bag wake |  |
| PASS | after the Sump Purge Wenlow's row is gone |  |
| PASS | ...and Brann sets the chip himself, for the lad |  |
| PASS | the Old Pincer (a 2-bar wild boss on Silkwood) guards the Pinsirite; beating it pays out | status :won |
| PASS | the player's Charizard Mega Evolved in the boss fight |  |
| PASS | the Brazier Writ (Salamencite) waits for Act V |  |
| PASS | The Brazier Writ: a lie at the brazier burns the writ (no stone, quest still open) |  |
| PASS | ...the truth earns the Salamencite |  |
| PASS | Celestine's Mimikyu unleashed Let's Snuggle Forever | [{:side=>1, :idx=>1, :z=>:LETSSNUGGLEFOREVER, :turn=>1, :owner=>0}] |
| PASS | the Z-Power surge plays between the two lines (common animation "ZPower" on the user), once | surrounded at 912, surge at 952, unleashed at 990 |
| PASS | ...and Celestine said her Z-move line once, right after the unleash (before the move hits) | speech [["Celestine", :zmove]], unleash at 990, line at 1036 |
| PASS | ...in the battle transcript as "Celestine: This is the part where it hugs you. Hold still. It's worse if you don't." |  |
| PASS | a trainer with no lines says nothing on her Mega or her Z-move | speech [] |
| PASS | Celestine has no Mega line (her one power play is the Z-move, SPINE Rev 23) |  |

Megas logged: 28; Z-moves logged: 9. Battle transcripts: `transcript.txt`.
