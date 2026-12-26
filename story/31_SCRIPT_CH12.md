# Script: Chapter 12 — "Nothing Above the Clouds" (Tetherline, Cloudstair, Skyreach & Gale Post, Gym 11 Odessa Gale, The Larch Papers, Marchetti's Raid, K5 & Interlude III)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **In the game:** Voss's live hijack is staged in "The Broadcast" on 746, between the Larch Papers and Section Two (`design/REBOOT_PORT.md`).
> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 12 (**Act III — Fault Lines**, 2026-12-07 Story Reboot).
> **Scope:** Gale Post Mail-Ship arrival & **The Tetherline** (`732`), **The Cloudstair** (`724–726`, HM Rock Climb), **Skyreach** (`320–326` Mast Ward, PC/Mart, Lower Gantries, Skybridge Ward, Gale Post Hall, Smugglers' Gantry), **Gale Post Gym** (`330–334` — **Gym 11 Odessa Gale**, `:STORMFRONT` Double Battle), **Stormwatch Spire** (`744–746` — The Larch Papers broadcast & Plate Splitter false flag), **Dead-Letter Archive** (`334` — **Kestrel `K5`**), **Interlude III** (Playable as Kestrel in Voss's Meridian Spire Office), and **Conductors' Causeway** (`740` — late reflection).
> **Player Level Cap:** **`68`** (unlocks **`72`** upon earning **Badge 11 — Gale Seal**). **Standard Story Mode ONLY.** Every major trainer fields **6 Pokémon**.
> **Past-Cap Law (Act III):** **Commander Marchetti** (`Lv 69–71` vs. Cap `68`! First Meridian artificial-keystone Mega!) and **Kestrel Vane `K5`** (`Lv 70–72` vs. Cap `68`! Wearing Meridian's Resonance Gauntlet while his **Doublade's sash recoils from his hand**!).
> **100% Pokémon-World Soul:** Pure Pokémon-native stakes — Odessa refuses to airlift Meridian **Synchro-Collars & Lattice Field-Amplifiers**; Stormwatch Spire's relay mast is shattered by **Kroll's hidden Plate Splitter core** firing a jagged violet Bleed arc!
> **Traveling Crew:** **PC + Professor Larch** (in hiding!) + irreverent courier-Warden **Odessa Gale**.
> **Sources:** `03_ACT_III_FAULT_LINES.md`, `06_ACT_III.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch12_letter`, `GO_FINE_PRINT`), `14_WAR_AND_BLESSING.md`, `15_COMEDY.md` (Ch12 `"Flight Safety"`, first mirror gag, Wardens' Circular, No-Jokes Zone during Stormwatch raid & Interlude III), `16_SIDEQUESTS_AND_BONDS.md` (`ZE_COURIER`, `CB_ODESSA_NYX_1`, `PD_NOIVERN_STORM`, `SQ_DEAD_LETTERS_3`, `SQ_LARCH_ARCHIVE`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Larch, Odessa, Kestrel, Marchetti, Voss, Calla. Juno & Anja appear via Wardens' Circular. Sabine Kroll is NOT named on screen yet (unmasked in Ch13!).
- **Plain `[name: X]`:** Kit (Gale Post courier boy), Captain's Mate, Mail Loader, Sky-River Guides, Directorate Officers & Clerks, Mart Clerk, Newsreader, Meridian Spokesman, route/town NPCs.
- **Gym Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_ODESSA), double: true)` (Double Battle, `:STORMFRONT`, Cap `68`).
- **Counter:** `V133` (`CH12_STEP`): `0` mail-ship arrival · `1` Tetherline mooring · `2` Cloudstair into Skyreach curfew · `3` Gale Post Hall (Larch & Odessa) · `4` "Flight Safety" drill · `5` Gym 11 won (`Gale Seal`, Cap `72`) · `6` Larch Papers broadcast (`S131`) · `7` Plate Splitter false flag, Marchetti Raid, Larch evacuated, Fellowship `SUSPENDED` (`S132`) · `8` `K5` & `:ch12_letter` (`S133`, `V114 = 2`) · `9` Interlude III done (`V119 3 → 0`) · `10` Conductors' Causeway late reflection (`V102 = 13`).

---

# CHAPTER 12 — "Nothing Above the Clouds"

**Chapter start:** `V101 = 3`, `V102 = 12`, `V133 = 0`.
`CHAPTER CARD: Chapter 12, "Nothing Above the Clouds".`

## Mail-Ship Deck → Map 732 The Tetherline → Maps 724–726 Cloudstair (`V133 == 0 → 2`)
```
(Late afternoon aboard the Gale Post mail-ship. Ahead rises Skyreach — a mile-tall needle of iron masts piercing a permanent thunderhead veined with purple lightning: the Sky Plate's Stormfront.)
[name: Captain's Mate] Directorate's searching every upper dock sack since the Thaw.
[name: Captain's Mate] Captain Gale ordered a low Tetherline drop — you climb the Cloudstair.
(High inside the thunderheads shifts an immense, winged black dragon silhouette along a lightning vein — then vanishes!)
[name: Captain's Mate] *(refusing to look up)* The Stormfront Wyrm.
[name: Captain's Mate] Rule one: never say you saw it. Rule two: buy the next round.
V133 = 1.
```
*(Map `732` Tetherline iron walkways → Maps `724–726` Cloudstair using **HM Rock Climb** from Ch11, dodging sweeping Directorate curfew searchlights at the summit ledge!)*

## Skyreach (`320–326`, `:STORMFRONT`) — Under Curfew (`V133 == 1 → 3`)
```
(Map 320 — Mast Ward. Nine bell strokes ring at dusk; sweeping searchlights rake the skybridges.)
SCREEN: ◆ MANDATE CURFEW 21:00–06:00 ◆ Remain indoors. Directorate patrols active.
(Two Directorate Officers stride past wearing steel wrist-bands set with cloudy Lattice-glass beads.)
[name: Dock-Hand] Gale Post flies soldiers' letters for both sides — Isenmar and Ashkaar, same sack.
[name: Directorate Clerk] Captain Gale refused to airlift Synchro-Collars and Field-Amplifiers!
[name: Directorate Clerk] Refused a Mandate freight order! We'll see how long her Post stays open.
V133 = 2.
```
*(Map `321` Wardens' Circular: Juno — `"THORNGUARD COUNTED 4,012 REFUGEES. MADE THEM COUNT THE BABIES TWICE. — J.H."` · Dorian: `"*(Applause.)*"` · If `:anja_exposed == :let_confess`, Anja replies: `"Twice is right. They're heavy."`)*

### Map 325 — Gale Post Hall: **"Guest of the Post"** (`V133 == 2 → 3`)
```
(Hangar-sized sorting hall buzzing with fearless Corviknight couriers landing straight out of violent gales and Noivern sweeping zero-visibility cloud chutes via crisp echolocation. At a sorting desk stands Professor Larch in a rolled-sleeve courier coat, mis-sorting mail furiously.)
[portrait: LARCH, happy] \PN! You climbed the Cloudstair, didn't you? You've got that rock-dust look!
(A scarf-wrapped woman with aviator goggles drops twenty feet down a rope straight onto the desk!)
[portrait: ODESSA, happy] So you're the scanner-ghost! Odessa Gale — I run the Post.
[portrait: ODESSA, smug] Walls only look permanent to folks who've never seen them from four thousand feet.
[portrait: LARCH, neutral] Odessa's hiding me in plain sight. Nobody watches a mail-sorter.
[portrait: ODESSA, deadpan] Especially one sorting Lumen bills straight into the Isenmar sack.
[portrait: LARCH, sad] *(lowering her voice)* Saw the Directorate wrist-bands outside?
[name: Larch] Lattice-glass. Meridian can't buy Hearthguild rings, so they grow their own keystones.
[name: Larch] A Warden's ring asks a heartstone to open. Meridian's bands pry it open.
[name: Larch] If Marchetti's Houndoom or Manectric changes shape tonight, don't stand gawping!
[portrait: LARCH, shocked] *(glancing at a courier's chalk sketch of the Stormfront Wyrm)*
[name: Larch] ...Wait. That silhouette in the clouds is the exact shape of Meridian Spire's core!
[portrait: LARCH, neutral] Tonight at midnight I'm broadcasting my buried AF 292 proof across Velmora.
[name: Larch] Every Mandate screen Meridian installed just built me a continent-wide audience!
[name: Larch] Plus a Rimeholt technician named Tage sent me Tower Three's final hour!
[portrait: ODESSA, neutral] Earn your eleventh badge first — by tomorrow there may not be a gym left.
V133 = 3.
```

### Map 326 — Smugglers' Gantry: Comedy Scene Ch12 **"Flight Safety"** (`V133 == 3 → 4`)
```
(A narrow gantry jutting into open wind. A Corviknight skiff bobs on a single line while Larch white-knuckles the mooring rope.)
[portrait: ODESSA, happy] Emergency drill! Safety briefing: there's one rope. Hold it.
[portrait: LARCH, panic] [emote: question] Where is the rest of the briefing?!
[portrait: ODESSA, smug] That was the long version.
[portrait: LARCH, angry] [emote: anger] I hold a DOCTORATE in things that shouldn't fly and this skiff is ALL of them!
[portrait: ODESSA, happy] Professor, you built the machine eating the continent. Fear not the kite.
> (Let go of the rope)
[bubble: LARCH, crying, shock] LECTURE FOURTEEN STARTS RIGHT NOW—!
(The skiff bounces six feet on its tether and springs back up; Odessa doubles over laughing!)
[portrait: ODESSA, happy] Six feet! She survived six feet! Don't let me forget Lecture Fourteen!
(First Mirror Gag: passing a rainwater puddle back inside, your reflection gets caught mid-yawn and snaps awkwardly straight! Courier boy Kit cackles: "Hey, do that again!" — it won't.)
V133 = 4.
```

---

## Map 325 — Gale Post Hall, the Sorting Room: **Letters from Below** *(Voice-Polished — story weak-spot fix #4 & #8, design/STORY_WEAK_SPOTS.md)*
```
[Late night in the sorting room. Canvas mail-sacks sway from the rafters like roosting Swablu. ODESSA GALE empties the Nadir freight pouch under a brass hood-lamp and stops dead on one envelope: soot-grey rag paper, sealed with a thin crescent moon in black wax.]
[She doesn't slit it open. She pulls out the deep cedar drawer beneath the counter. Inside lie dozens of identical grey envelopes, stacked tight by date — every black crescent unbroken.]
[portrait: ODESSA, neutral] Someone down under the grates writes every change of season. Always the same ink. Always that moon.
> "You've never opened one?"
  \pf[PLAYER, neutral] You've never opened one?
  [portrait: ODESSA, sad] Open one and I'd owe an answer. Answer it and I'd have to climb back down those stairs.
  [name: Odessa] Gale Post delivers everybody's bad news except its own.
[She eases the drawer shut with two fingers, soft as closing a door on someone asleep.]
```
- **Noticeboard, same room** *(Voice-Polished — story weak-spot fix #8)*: pinned fresh beneath the gale-warnings is a hand-inked playbill:
  `THE GILDED KING — Act II, reopening at Saltmere Playhouse. Banned twice by people who sat in the front row. Come see why. — D. Pell.`
- **Payoff (`36_SCRIPT_CH17.md`):** Ch17's Moon Market (`Nyx, Odessa & Nadir Independence`) now lands as a sharp reunion where Nyx nods directly to the unbroken seals.

## Maps 330–334 — Gale Post Gym (**Gym 11 — Warden Odessa Gale**, `:STORMFRONT` Doubles, Cap `68`)
*(Coupled wind-vane & mail-chute puzzle; Kit offers hints. Map `334` Dead-Letter Archive holds ten years of quarantine mail — including a dusty black-ribbon bundle addressed to `"I."`)*
```
[name: Kit] Don't touch the black-ribbon bundle! Captain says those are the saddest letters on earth.
[name: Kit] Ten years undeliverable — addressed to "I." Nobody knows who "I." is.
```
### Map 333 — Captain's Deck: **Warden Odessa Gale** (`V133 == 4 → 5`)
```
(An open platform jutting straight into howling wind beneath the glowing Stormfront.)
[portrait: ODESSA, happy] If you're flying with me against Meridian, hold your footing in a gale!
[portrait: ODESSA, neutral] People trust me with letters they'd never dare say aloud.
[name: Odessa] I carry them. I don't read them, and I don't hand them over to clerks in neat coats.
[portrait: ODESSA, smug] Two Pokémon each — show me you don't blow off my deck!
```
```
BATTLE: LEADER_ODESSA "Warden Odessa" (Double Battle — Cap 68 — LOCKED 6-MON SKY-COURIER TEAM)
  Pelipper (65) + Kilowattrel (65) · Swanna (66) + Skarmory (66) · Noivern (67) + Ace: Corviknight (68)
Field: :STORMFRONT (Double Battle — Tailwind, Hurricane, Thunder boosted!).
Noivern Line (Pokédex echolocation lore!):
  [portrait: ODESSA, smug] Zero visibility? Noivern sees sound — try hiding from that!
Ace Line (sending out Corviknight "Taxi"):
  [portrait: ODESSA, happy] Taxi! Nothing rules Skyreach's gales like Corviknight — take us home!
LoseText: "Hah! You kept your feet! Nobody keeps their feet up here!"
```
```
(WIN:)
[portrait: ODESSA, happy] Clean flight! Take the Gale Seal — every courier in Velmora honors it!
(Received: GALE SEAL — Badge 11! Player Level Cap raised to 72!)
(Received: TM51 Roost! HM Waterfall unlocks from Sky-River Guides on 323 after midnight!)
[portrait: ODESSA, neutral] Catch a nap, kid. Midnight sharp — we climb Stormwatch Spire.
V133 = 5.
```

---

## Maps 744–746 — Stormwatch Spire: **The Larch Papers & False Flag** *(STRICT NO-JOKES ZONE! `V133 == 5 → 7`)*
*(Zero comic bubbles or emotes until Larch's skiff clears the storm wall! 100% Pokémon-Native Plate Splitter sabotage!)*
```
(Midnight. Odessa taps your Center window hanging upside down from the rain-gutter; you slip across curfew roofs into Stormwatch Spire's maintenance stair. Script: Prismfall.checkpoint.)
(Passing Map 745's riveted Spire Core cylinder, your chest scar pulses warm — and something colossal shifts heavily inside the steel casing like a sleeping dragon turning in its chains! [Zekrom — Ch16!])
```
### Map 746 — Relay Crown: **The Broadcast & Voss's Live Hijack Duel** (`V133 == 5 → 6`)
```
[Atop the spire beneath crackling purple stormheads, Larch steps to the live mic holding her stamped SUPPRESSED AF 292 dossier while Odessa throws every brass relay switch open!]
[portrait: ODESSA, neutral] Every Center, every plaza, every Mandate screen in Velmora — live in three!
[SCREEN: quick cuts across Ebbmouth's quay, Rimeholt's Keep, Ironreach's Pit, Verdance's Heartgarden where Juno jolts awake on a bench, and Cindervault's forge.]
[portrait: LARCH, neutral] Good evening. My name is Imelda Larch. Twenty-one years ago I designed the Lattice.
[name: Larch] Page four of my buried AF 292 report: Lattice extraction accelerates the Bleed.
[portrait: LARCH, sad] Ebbmouth's tide. Lumen's Plate. Cindervault's caldera. Rimeholt's lake. In order.
[name: Larch] I predicted every disaster — and took Meridian's grant to bury my own proof.
[portrait: LARCH, neutral] Here is Tower Three's last hour from Rimeholt — overridden straight from Lumen!
[name: Larch] And here are Isenmar's and Ashkaar's twin heat contracts — sold off the exact same siphon!
[portrait: LARCH, sad] I designed the Lattice. I was wrong. I'm telling you because nobody else will.
Switch S131 CH12_LARCH_PAPERS = ON. V133 = 6.

[NEW — VOSS PATCHES LIVE INTO LARCH'S CONTINENT-WIDE SIGNAL!]
SE: carrier_override_chime
[Odessa's relay console flashes sudden, blinding gold! Split-screen snaps across every terminal in Velmora—beside rain-lashed Larch appears AURELIAN VOSS standing calm in shirtsleeves inside Lumen Spire, chipped tin mug in hand.]
[portrait: ODESSA, shocked] What the—?! He rode our own carrier wave straight back up the Spire! I can't cut his feed!
[portrait: VOSS, happy] Good evening, Velmora. Good evening, Imelda—still wearing that old salt-stiff oilskin in a gale, I see.
[portrait: LARCH, angry] Stay off my signal, Aurelian! Tell every family watching why Tower Three read 155% at midnight!
[name: Larch] Tell them why Lumen raised the tolerance line on paper instead of throttling the draw down!
[portrait: VOSS, neutral] Because throttling Tower Three at midnight meant choosing which four hundred roofs in Rimeholt froze before dawn, Imelda.
[name: Voss] You wrote your safety margin in a warm coastal lighthouse with kelp tea at your elbow.
[name: Voss] I had to keep seven kingdoms breathing with the copper we actually had—not the miracle we wished existed!
[portrait: LARCH, angry] You didn't keep them breathing—you bolted a meter onto their lungs and called the invoice mercy!
[name: Larch] Look at Lake Rime! Look at Lowlight! Every "acceptable margin" you signed ended in glass and funerals!
[portrait: VOSS, sad] And every year before the Lattice ended in frostbite and hunger, Imelda. Tell the mothers in Isenmar how many winters your clean conscience heated.
[portrait: LARCH, neutral] [voice going icy, razor-sharp, lifting the final stamped folio straight up to the lens] You want to talk about mercy, Aurelian?
[name: Larch] Fine! Then let's open Section Two live for the whole continent!
[portrait: LARCH, angry] Tell every screen watching what young Meridian engineers were measuring behind the Choir curtain in Crownhaven Basilica in AF 290—the night Valen's Crown cracked and the Unimprinted—!
[On the split-screen, Aurelian Voss's warm smile vanishes for ONE single, unmistakable fraction of a second—his fingers brushing one hidden brass key beside his desk.]
```
### **Kroll's Hidden Plate Splitter Detonation & Marchetti's Raid** (`V133 == 6 → 7`)
```
[A piercing violet resonance shriek erupts straight inside the relay mast ten feet below the booth!]
SE: Shattering crystal harmonic + blinding violet Bleed arc tearing every north sky-dish cleanly off its mounts!
SCREEN: ◆ SIGNAL LOST ◆
[portrait: ODESSA, angry] Move! That wasn't lightning — somebody clamped a Splitter right inside the mast!
[On landing 745 amidst jagged violet scorch marks, you scoop up a smoking curved fragment!]
[Received: SPLITTER CASING — identical housing to the Plate Splitter that cracked Lumen's Zap Plate!]
[portrait: LARCH, shocked] That's Sable's Splitter make! He let me talk about Rimeholt—and blew the whole spire the second I said AF 290!
```
```
[Map 325 — Gale Post Hall. Spilled mail sacks, frantic Pelipper, couriers held back by iron Bastiodon shields. Commander Helene Marchetti descends the catwalk, cloudy Lattice-glass band pulsing on her wrist!]
[portrait: MARCHETTI, neutral] Professor Larch. Warden Gale. And our Fellowship guest.
[name: Marchetti] A Hollow Plate Splitter just wrecked Skyreach's relay. You are under "protection."
[portrait: LARCH, angry] Protection?! Your own chairman blew the mast live on air!
[portrait: ODESSA, neutral] [barely moving her lips] Skiff gantry. Two minutes. Hold her off!
[portrait: MARCHETTI, neutral] Step aside — or learn what Directorate protection looks like.
```
```
WARNING: PAST-CAP BOSS! Commander Marchetti fields Lv 69–71 Pokémon (Player Cap: 68)!
BATTLE: MERIDIAN_MARCHETTI "Commander Marchetti" (Full 6-Mon Directorate Unit — Past-Cap Lv 69–71!)
  Bastiodon (69) · Magnezone (69) · Krookodile (70) · Staraptor (70) · Houndoom (70) · Ace: Mega Manectric (71)
Field: :STORMFRONT.
Artificial Keystone Mega Cue:
  [Marchetti's steel wrist-band flares harsh, ugly white — prying her Manectric's Mega Evolution open with a shrill metallic shriek instead of a crystal chime!]
LoseText: "Tch. Logged as resisting Directorate protection."
```
```
[WIN: Through the round hangar doors, Odessa's Corviknight skiff plunges off the Smugglers' Gantry straight into the lightning wall carrying Larch safely toward Cragholm!]
[name: Larch] [fading on the gale] —LECTURE FOURTEEN—!
[portrait: MARCHETTI, angry] Scramble an airship! NOW!
[name: Directorate Officer] Commander, nothing survives the Stormfront except Gale Post!
Switch S132 CH12_GALE_RAID = ON. V133 = 7.
[Every Skyreach terminal flips crimson: ◆ FELLOWSHIP STATUS: SUSPENDED ◆ — Dawn news brands Imelda Larch a "Hollow Splitter saboteur"!]
```

---

## Map 334 — Dead-Letter Archive: **The Betrayal — Kestrel (`K5`, Past-Cap `Lv 70–72`!)** (`V133 == 7 → 8`)
```
[Dawn. Mail sacks lie torn ankle-deep across the Dead-Letter Archive. By the ABROAD — QUARANTINE pigeonhole stands Kestrel in a crisp cream-and-gold Meridian sponsor coat, clutching Morwen's black-ribbon bundle — a humming brass Meridian Resonance Gauntlet locked tight over his left wrist!]
[portrait: KESTREL, neutral] Of course it's you. Save the disappointed stare — these letters are HERS.
[portrait: KESTREL, angry] You watched Rowan's mask break in Ironreach! Six years I chased a ghost while Valen sat up in Crownhaven hiding the truth!
[name: Kestrel] Voss has the entire AF 290 inquest file! Everything Valen buried about my mother!
[name: Kestrel] All he asked was bringing these dead letters back before Larch or anybody else dug them up!
[name: Kestrel] [raising his blazing brass Resonance Gauntlet] And he gave me this so nobody stands between me and her name again!
```
```
WARNING: PAST-CAP RIVAL CLASH! Meridian-Sponsored Kestrel (K5) fields Lv 70–72 Pokémon (Player Cap: 68)!
BATTLE: RIVAL_KESTREL "Kestrel" (K5 — Full 6-Mon Team — Past-Cap Lv 70–72!)
  Staraptor (70) · Scizor (70) · Weavile (70) · Zweilous (71) · Counter-Starter (71) · Ace: Doublade (72)
Field: :STORMFRONT (Resonance Gauntlet makes artificial field surges flare unnaturally!).
Ace Line (sending out Doublade "Morwen"):
  [The brass Resonance Gauntlet blazes harsh violet-gold — yet per Pokédex hilt-judgment lore, Doublade's twin blades clash violently out of sync and its blue cloth sash VISIBLY RECOILS BACKWARD away from Voss's armored gauntlet with a shrill metallic cry!]
  SE: steel_recoil_chime
  [portrait: KESTREL, angry] Stop pulling back from me, Doublade! I'm wearing this for HER—now STRIKE!
LoseText: "No — the Gauntlet's supposed to hold the field—!"
```
```
[WIN: The Resonance Gauntlet sparks wildly in ugly violet static; Doublade hovers half a yard off Kestrel's bruised left arm, refusing to touch the brass casing. Kestrel snaps the Poké Ball shut, scrambles up the archive roof ladder clutching the black-ribbon bundle, and leaps cleanly onto a waiting Meridian airship — tearing the Act I trio cleanly in half.]
[One single envelope slips from the ribbon and drifts down to your boots: Crownhaven postmark AF 290, addressed to "I."]
LETTER: "I. — Never let the child come back. If Valen learns what lodged in that little chest, he will put a crown on it."
LETTER: "Keep wilting, love. Keep them small and safe. I'll carry the name. — M."
[Beneath "M." sits a tiny ink sketch of three leaves.]
Switch S133 CH12_K5_DONE = ON. Variable V114 KESTREL_STAGE = 2.
```
*(Canon Placement Note: The optional Dual-Timeline Kestrel Superboss Gauntlet takes place in **Act V Chapter 20 — Hidden Basilica Crypts (`Map 485 [18, 32]`, switches `S970`/`S971`)**, strictly before Festival Day 1!)*

**CHOICE `:ch12_letter`**
```
> Keep Morwen's letter safe. (keep)
  Script: pf_choose(:ch12_letter, :keep)
  [Received: MORWEN'S LETTER — your badge case hums softly as you tuck it beside the seals.]
> Send it straight to Kestrel via Gale Post! (send)
  Script: pf_choose(:ch12_letter, :send)
  [name: Kit] "Kestrel Vane, Meridian Spire, Lumen." That's a real address! Delivered today!
  [+3 Kestrel Bond — transforms K6 in Ch15!]
> Burn it over the desk lamp. (burn)
  > It's the last thing someone wrote. Burn it?
    > Burn it.
      Script: pf_choose(:ch12_letter, :burn)
      [Behind you stands soaked Odessa, returned from the Stormfront, watching the three-leaf sketch curl to ash.]
      [portrait: ODESSA, sad] Dead letters are the last words some people ever spoke.
      [Ruin -2; costs Odessa's Act V Plate Consent!]
    > No.
```
```
[if choice(:ch12_letter) != :burn]
  [Soaked Odessa climbs back down from the roof grinning through the rain.]
  [portrait: ODESSA, happy] Larch is safe under Cragholm's mountain! Lectured me over the whole glacier!
  [portrait: ODESSA, smug] Let Meridian try closing the Post. The wind doesn't care.
V133 = 8.
```
*(Post-raid sidequests & tools open `V133 >= 8`: **HM Waterfall** from Sky-River Guides on `323`, `ZE_COURIER`, **`CB_ODESSA_NYX_1`** [Odessa smuggling coded mail straight toward her sharp ex Nyx in Underveil!], **`PD_NOIVERN_STORM`** [guiding a storm-blinded Noivern brood back onto safe echolocation currents!], `SQ_DEAD_LETTERS_3`, and `SQ_LARCH_ARCHIVE`!)*

---

## INTERLUDE III — "Dead Letters" *(Playable as Kestrel · Meridian Spire, Voss's Office · `V133 == 8 → 9`)*
*(Rest at `321` PC triggers party swap `V119 = 3`; control Kestrel in Meridian sponsor coat. STRICT NO-JOKES ZONE after Voss steps out!)*
```
(2:00 a.m. Rain streaks floor-to-ceiling glass overlooking Lumen's eleven million lights. Aurelian Voss brews tea in his shirtsleeves, handing Kestrel his chipped linesman's mug while Calla Wren stands silent by the door.)
[portrait: VOSS, happy] Milk, still? You stole every sugar cube at the Gala when you were five.
(Walkable office clues: AF 281 Ferrow's Landing linesman photo; a glass model of Crownhaven's Prism Arena — Kestrel: "Looks like a lock"; Voss's uneven gold sunburst pin — "Like a key"; and an unlocked left desk drawer.)
[portrait: VOSS, neutral] *(handing Kestrel a thick string-tied AF 290 dossier)* As promised. Every page.
(Inside: Valen's order striking Morwen's name — drafted BEFORE the Festival! Zero mention of Meridian's array.)
[portrait: KESTREL, shocked] He wrote the sentence... BEFORE the Crown cracked?!
[portrait: VOSS, sad] Your mother was ruined by a man pretending to hold up the sky.
[portrait: VOSS, neutral] Let Meridian sponsor you at Crownhaven. Five minutes — read every line of the contract.
(Voss steps out. Calla flicks one rapid, tense glance toward the left desk drawer — then straight at Kestrel.)
> Sign Meridian's Festival sponsorship contract.
  (Eleven clean, generous pages. Kestrel signs; Voss beams like a proud father: "Welcome to the family." Behind Voss's back, Calla slashes a note off her clipboard so hard her pen tears the page.)
> Open Voss's unlocked left desk drawer.
  > Calla warned you with her eyes. Open it anyway?
    > Open it.
      (One thin folder: UNIMPRINTED-01: KEYSTONE — clipped with a Dovetail deck photo of \PN!)
      [portrait: VOSS, neutral] *(from the doorway, quietly disappointed)* Ah.
      (He eases the office door softly shut.)
      Script: Prismfall.game_over(:GO_FINE_PRINT)
      # Epitaph: "Kestrel Vane was reported missing the next morning. Meridian offered a reward."
    > No.
[if choice(:ch12_letter) == :send]
  (Outside the door, Calla silently slips Morwen's postmarked letter into Kestrel's hand; he reads it motionless for forty silent elevator floors.)
V119 = 0 (PC party restored). V133 = 9.
```

## Map 740 — Conductors' Causeway: Chapter 12 Close, **"Half a Second"** (`V133 == 9 → 10`, `V102 = 13`)
```
(Morning rain puddles line the pylon causeway north toward Antumbra. You pause beside one.)
(You turn your head. Your reflection turns its head — half a second LATE.)
(A breeze ripples the puddle, and it is ordinary water again.)
V133 = 10. V102 STORY_CHAPTER = 13.
QUEST LOG: "Eighteen Roads" — Cross Mirror Mere into Antumbra to reach Lucent Athenaeum (Gym 12 Ilsa Marr, Cap 72) and Rowan's Tribunal!
```
