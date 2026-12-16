# Rev 2, chapter by chapter (Claude, 2026-12-15, late night)

> **Done:** Reuben said "fix everything u talked about". Every point below is now in `PROPOSAL.md` as **Rev 2.1**
> (its §0a lists them, §10 has the confirmed map ids, §12 the definitions). Over to Gemini for the five maps.

Reuben asked me to go through every chapter after Chapter 2 once Rev 2 landed. This covers:
- the Act I lock check;
- Chapters 3–20;
- your five questions;
- the map ids.

Every route was checked on the **built** maps' own warps and edges (`maps_out`), not only `ROUTES.yaml`. Every team,
floor and level was checked against `pbs/`, `design/line_floors.json`, `design/maps.json` and the plugins.

**The short version.**
- Rev 2 is buildable. Every road in all 20 chapters is built and connects, every gym team matches the live one, and
  most set-pieces already exist as built maps under other names (section 4 gives the ids).
- **One map id clashes:** 148 is the built Saltmere Lantern House. Use **149** (and 155 for a second floor).
- **One route gap:** Cindervault → Ironreach runs ten maps back through Act II. The Ore-Bridge (635) should be the
  missing link from the Ironway to Candle Down.
- **One map is missing:** the mid-air airship deck (Ch11).
- **Six set-pieces open only after their chapter's gym** but Rev 2 stages them before it: the Ossuary, Darkglass Mine,
  Giratina's depths, the Spire, and others. Move those beats after the badge, or say why not.
- **Four playable/roster fixes:**
  - Mila's Talonflame isn't allowed in Act III;
  - Reid's first battle can't be three Pokémon against your one;
  - Gardevoirite is already in the Looking-Glass Wood;
  - the Lanturn in #16 must be uncatchable.
- **Balance, fixed in the live game today:** many Act IV–V trainers were 10–30 levels under their map's cap, and the
  Blind Road and Dry Tide ones were over it. Every route and gym-floor trainer is now in band (section 3).
- **Five things to define before I can script Acts II–V:** four tallies (which Plates are lost per branch, what
  "clean" means for Roman, Astrid's respect, outer autonomy), and the Ruin Route's Chapters 13–15.

---

## 0. Your five questions, answered

1. **The Tide Stone and the Plate table.** Yes: it fixes both the Third Way seed and the one-Plate-per-gym rule. One
   leftover: the built Pilgrim Pass has seventeen Plate shrines, a **"Wayside Shrine 18 (Crown Plate)"** and an
   "Unfinished 19th Shrine". Re-dress shrine 18 as the blank Normal shrine, with no Plate. The 19th can host the
   "Eighteen Shrines Rubbing" epilogue beat or go. Act I's remaining snags are in section 2.
2. **Map/route fit.** Everything connects (section 4), with:
   - one gap to close (the Ore-Bridge, above);
   - one new map (the airship deck);
   - one scripted ride: the Hoarwood has no road to Frostwick, so Ch10's "save Frostwick" is a sled run.
   The Dry Tide (810) runs from Duneholt to **Hindmoor (781)** on the Moor Road, so the Ch13 side trip starts a few
   maps out of Cragholm, on the way to Gravenmoor.
3. **The POV loadouts.** No engine snags. The swap now carries its own Bag and leaves the Pokédex alone. Section 6
   gives each loadout's level, kit and trigger, plus two content fixes:
   - Mila's Talonflame;
   - Reid's rigged loss should be a real fight followed by a cutscene, not a battle he can't win.
4. **Flags and branches.** A single Ruin Route point of no return at Ch12 is clean. The trouble is elsewhere: four
   outcomes in Rev 2 depend on tallies nobody has defined yet. Section 7 proposes each one, built only from choice
   keys, so a chain walk can reproduce any branch from a save.
5. **Map ids.** Section 1.

---

## 1. Map ids

| Map | Rev 2 id | Verdict |
|---|---|---|
| Saltmere Tidal Sea-Cave | 148 / 149 | **148 is taken** (the built Saltmere Lantern House, a Trial interior). Use **149** for 1F and **155** for the deep pool. Both are free in `maps.json`, the specs, the built maps and every warp |
| Tessa's shrine | 529 | Free: confirmed |
| Frostwick storm waystation | 530 | Free, but sits with the Ch1–2 roads. **569** is free next to Frostwick (570/571). Either works; 569 keeps the town's interiors together |
| The Ironway Ore-Bridge | 635 | Free: confirmed. **Make it the link from the Ironway's west end to Candle Down's east junction.** `ROUTES.yaml` says Candle Down's east junction leads to "the Ironway (to Ashkaar)", but the built Candle Down (602) has no east exit, so today Ch8 runs Cindervault → Ashmarch → Ironway → Wormwood Lea → Charwell → Leach Canyons → Rib Road → Highwold → Candle Down → Wallshadow Row → Long Drop → Ironreach. With the bridge as the link, Ch8 is Ironway → bridge → Candle Down → Wallshadow Row → Long Drop. Keep Wormwood Lea's ford as is |
| **New: an airship deck** | — | Ch11's mid-air boarding battle needs one. The only ship deck is the Dovetail's (109), a sea ferry. Pick a free id near Anchorhold (730), e.g. **733–739**. I'll confirm the exact id when you send it |

Add each new map to `design/maps.json` with its `segment`, so `validate_encounters` rates its wilds correctly:
- the cave: 0;
- the shrine: 1;
- the waystation: 2;
- the bridge: 7;
- the deck: 10.

---

## 2. Act I: the lock check

Everything from the audit and the Ch2 analysis is in. What's left:

| Where | Snag | Fix |
|---|---|---|
| Ch1, Reid on the pier | His roster lists three Pokémon for the Lv 5 first battle against your one starter | **One Pokémon (Litleo) at 5.** Shinx and Buizel join him by Ch2 |
| Ch1, #6 Smuggler's Stair | Placed on "520/523" (523 is the Hale Farmhouse interior) | Use the built low-tide cove on **Lacecliff Walk (527)**, "the Lost Thread". It already opens at night when the tide is out |
| Ch3, the dawn ridge battle | Frostwick Pass (577) is **behind** you: the built order is Spinners' Rise → Frostwick Pass → **Frostwick** → Rimewood Path | Put the trapped herd on **Rimewood Path (578)**, the road out of town, so the battle moves you forward |
| Ch3, #16 Harbour Cable | Lanturn's line opens in Act III (floor 8) | The Lanturn and Electrode are fights, not catches (Poké Balls off) |
| Ch4, `:ch4_lumen_split` | Rush the vault, and you're the one facing Ilana there, so how does Reid meet her in the square? | The tag battle is always in the vault (952). **Hold the square:** Reid runs for the vault, Ilana sweeps him there, and you and Rook arrive for the tag. **Rush the vault:** you and Rook fight the tag. Mid-fight Ilana breaks off up the service shaft into the square with the Plate, where Reid (holding your post) blocks her and is swept in front of Mina. Either way he's swept because he took the place you left |
| Ch2 | Gym 2's floor has a Bug Catcher **Hollis** (map 132), and Commander Hollis arrives in Ch8 | I'll rename the bug catcher when I build Ch2 |

Act I's trainers are fixed too: Lacecliff Walk and Marram Down now match their wilds before Dorian (section 3).

---

## 3. Balance: fixed in the live game today

Reuben: "everything related to the games balance is upto u to fix". The new `tools/audit/trainer_bands.py` checks every
route and gym-floor trainer in the built maps against its map's cap and wilds. It found 60 off-band (19 families used on one map, plus 41
appearances of shared families). Now it flags none of 469.
- **Act III teams reused on Act IV–V maps, 10–30 under:**
  - the Cogsworth, Underveil and Gloaming gym floors had 50–69 in front of Wardens at 80–91;
  - the Drowned Road and Mothwell had 66–69 at caps of 85–88.
- **Act V teams on earlier maps:**
  - the Blind Road and Gloamwood Verge had 89–95 at cap 88, above Celestine's ace;
  - the Dry Tide had 93–94 at cap 78. That's where Rev 2 sends you in Ch13, so it mattered.
- **Small ones:** Lacecliff Walk, Marram Down, Brinecut Mine, Frostflat Causeway, Brassfall and three Hoar Road maps
  were 2–6 under their own wilds.

How it was fixed:
- A team used on one map moved in place.
- A team shared with a map it does fit got a **map-specific version** (81/82, Hard +100, Casual +200).
- `mapgen/layouts/story_zzz_trainer_bands.py` points those 20 maps' battle calls at those versions. Your layouts
  aren't touched; the layer re-applies after any regeneration.

Details are in `design/LEVEL_CURVE.md`, "Trainer bands". The war-front maps (920–927) are labelled segment 10, but
their teams (89–90) are built for the Ch18 war, which is where Rev 2 uses them. So they stay.

---

## 4. Chapters 3–20

Notation: ✓ = built and connected; "after the badge" = the map's segment opens with that chapter's gym badge, so its
wild Pokémon and trainers are tuned for the next cap.

### Chapter 3: the Hoar Road and Ebbmouth (cap 35)
- **Route ✓:** Spinners' Rise 566 → Frostwick Pass 577 → Frostwick 570 → Rimewood Path 578 → the Rimewood 562 → Gullcry
  Cliffs 561 → Ebbmouth 160. The Wolfsrime (579) is a side loop, not the main road. Frostflat Causeway (560) is
  Saltmere's back road to Frostwick.
- **Set-pieces:** the waystation (the new map); Gullcry Caves 564/565 ✓ (#17). Ebbmouth's pier is 160/167.
- **Fights:**
  - the multi-battle beside Mila: a wild double at 30–32, with Mila's Snom, Deerling and Mudbray at 30–32 as your
    partner;
  - Marisol's live team.
- **Snag:** the ridge battle's map (section 2).

### Chapter 4: the Lock Road and Lumen (cap 40, Act I climax)
- **Route ✓:** Reedholms 580 → Icecutters' Haul 592 → Brassfall 590 (town) → Icefall Locks 581 → Coppice Ride 595 →
  Wallshadow Row 594 → Arc-Lamp Mile 593 → Lumen West Gate 582 → Lumen 180.
- **Set-pieces:**
  - the Plate Vault 952 ✓ (it already links to Lumen's Pokémon Center, the Lowlight 608 and 951);
  - the Exhibition, where Harlan's cameo goes: the Meridian Spire's Gala Hall (186) is the built hall;
  - the arcade 183/184 ✓.
- **Fights:**
  - the tag: Ilana (4 at 41–43) + Vex (4 at 39–41) against you + Rook (4 at 38–40);
  - Reid's sweep is scripted;
  - no bars before the end of Act I, except on a single boss Pokémon (Reuben's rule).
- **Snag:** the split's logic (section 2).

### Chapter 5: the Brass Road and Duneholt (cap 44)
- **Route ✓:** Meridian Mainline 612 → Candle Down 602 → the Highwold 603 → Brass Dunes 600 → Copperdune 610 → Rib Road
  601 → Sunbleach Flats 613 → Duneholt's Sandgate 203.
- **Set-pieces:**
  - the murals are the built **Elector's Palace Mural Gallery (207)**, which opens before the badge;
  - the **Ossuary of Dunes (624/625)** is off the Marrow Road and opens **after the badge**.
  
  Stage Solis copying the murals in the Mural Gallery before Gym 5, and the Ossuary walk with Sahar and Tessa after it,
  on the way out toward Mirefen.
- **Fights:** Roman's wall, 6 at 45–47 (bars allowed from Act II on); Sahar's live team.
- **Rewards:** Sahar's Dig Lab (209) ✓. Archen (floor 4) and Tirtouga are both Act II-legal.

### Chapter 6: the Leach Road and Mirefen (cap 48)
- **Route ✓:** Marrow Road 620 → Kneeling Stones 632 → Leach Canyons 621 → Charwell 630 → Wormwood Lea 634 → the
  Gutterfall 633 → Mirefen 220.
- **Set-pieces:** the bone-char filter weirs are in the Leach Canyons ✓ (the Third Road's towers). Juno's cameo in
  Wormwood Lea ✓.
- **Fights:**
  - Juno's J1 spar: 5 at 43–45;
  - Vex at Mirefen: 5 at 46–49;
  - Corvin's live team.
- **Choice:** `:ch6_mirefen_strike` has three answers. The third (clear the filter towers) has to stay open until the
  choice resolves. Make it a side quest that, when done, adds a third option to the choice.

### Chapter 7: the Sulfur Road and Cindervault (cap 52)
- **Route ✓:** Leechman's Walk 640 → Lake Sallow 641 → Scaldwater 650 → the Pyre Road 652 → Cindervault's Caldera Gate
  243.
- **Set-pieces:** the foundry gates are the Caldera Gate 243 ✓. The Cinderhorn Caldera 664–666 opens after the badge.
- **Reid's POV (L7):**
  - the Ashmarch (660) opens **after** Gym 7. Either run the POV after the badge, or stage it in the Slag Ward (249),
    which opens before;
  - see section 6 for the loss.
- **Brann's gym fight stays exactly as it is** (it's locked).

### Chapter 8: Ironreach and Reid's Bridge (cap 55, Act II climax)
- **Route:** Ashmarch 660 → Ironway 661 → **Ore-Bridge 635 (new) → Candle Down 602** → Wallshadow Row 594 → Long Drop
  672 → Ironreach 260. This is the fix from section 1; without it the road is ten maps long.
- **Set-pieces:** the Fist Plate's "Deep Quarry Shafts" are the built **Iron Pit (263)**.
- **Order:** Rev 2 has Gym 8 before the night on the bridge. That means walking three maps back from Ironreach to the
  bridge (Long Drop → Wallshadow Row → Candle Down). That's fine, or put the bridge on the way in.
- **Fights:** Hollis's cameo is not a fight. Kaito's live team.

### Chapter 9: the Root Road and the Siege of Verdance (cap 59)
- **Route ✓:** Tailings 692 → the Rootdeep 680 → Lanternroot 690 → Prism Falls 681 → the Briarway 693 → Verdance's
  Kingsgate 284.
- **Set-pieces:** the Rootdeep 680 and Prism Falls 681 ✓; the Cathedral of the Evergreen 295 is in Verdance.
- **Fights:**
  - the siege: Hollis (6 at 57–60) and Roman (6 at 58–60), as separate fights on two fronts;
  - Juno's live gym team (`LEADER_JUNO` v30 is already the Verdance Warden).
- **Rotom's phone call** opens Act III ✓ (its floor is 8).

### Chapter 10: the Hart Road, Rimeholt and Lake Rime (cap 63)
- **Route ✓:** Hart's Run 700 → the Hoarwood 701 → Frostfang Pass 704/705 → the Whalebone Road 712 → Rimeholt's Icewall
  Gate 303. Snowbriar 710 is the town on the way.
- **Set-pieces:**
  - "Lake Rime's Ice Vault" is the built **Whalebone Keep Ice Vault (308)** in Rimeholt. Rimeholt stands on Lake Rime;
  - Tessa's standoff is on the Whalebone Road 712 ✓.
- **Mila's Split Road:** on the world map, Lake Rime (3,2) drains south through the Hoarwood (6,9) to Frostwick (6,12),
  so the blizzard's path is right. On the built maps, though, the Hoarwood doesn't connect to Frostwick: walking takes
  seven maps via Ebbmouth. **"Save Frostwick" is a sled run** (scripted transfer), with the #14 sled-riders if you
  cleared it.
- **Fights:**
  - **Kyogre:** 3 bars at 65, can't be caught;
  - Tessa, if she splits and fights: 6 at 59–61;
  - Anja's live team.

### Chapter 11: the Mast Road and Skyreach (cap 67)
- **Route ✓:** Thane's Sled-Road 720 → Mast Glacier 721 → Anchorhold 730 → the Tetherline 732 → Cloudstair 724 →
  Skyreach's Lower Gantries 323.
- **Set-pieces:**
  - the **airship deck is the missing map** (section 1);
  - **Stormwatch Spire (744–746) ✓** is off Skyreach's Skybridge Ward (324), and its roof is where I staged the old
    broadcast hijack. Mila's broadcast reuses it.
- **Fights:**
  - Solis on the deck: 6 at 65–68;
  - Vex against Mila's POV: 5 at 64–67;
  - Odessa's live team.
- **The flight out:** Odessa smuggles you to Gate A by the Glass Road. It runs through the Crown Road (Verdigris 750 →
  Candle Down 602 → Wallshadow Row 594 → Kingsmead 756) while you're wanted. That's a chance for one League checkpoint
  scene, or a disguise.

### Chapter 12: the Glass Road and Lucent (cap 70, Act III climax)
- **Route ✓:** Conductors' Causeway 740 → the Wired Wood 741 → (the Crown Road) → Kingsmead 756 → the Looking-Glass Wood
  752 → Mirror Mere 742 (Gate A) → the Antumbra Threshold 743 → Widdershins Walk 755 → Lucent 340.
- **Set-pieces:** the Mirror Sanctum is the built **Palace of Glass (347–349, Undercroft 355)**; the Lucent Athenaeum
  (953/954) is beside it.
- **The point of no return** is one key, `:ch12_ruin_ponr`. Show the WARNING box before it. Both exits are built: Gate B
  via Yesterday's Road 772 for canon; the Ruin Route's own maps 960–979.

### Chapter 13: the Grave Road and Cragholm (cap 74)
- **Route ✓:** Yesterday's Road 772 → Vigil 770 (Gate B) → Obsidian Barrows 760 → Spinefall Gorge 761 → the Vertebrae
  773 → Cragholm 360.
- **Set-pieces:** **Darkglass Mine (784/785)** is off Cragholm's Lift Galleries (363) and opens **after the badge**. It
  also leads on to the Jawbone Ridge (780), Ch14's road.
  - Put Ilana's raid after Gym 13: Bastian's scene first, then the raid on your way out. Groudon is then fought at Ch14's
    cap (3 bars at 79), and the mine's trainers and wilds already match.
  - Bastian holding the Lift Galleries (363) works before the badge.
- **The Dry Tide (810)** joins Duneholt (200) to **Hindmoor (781)**, Ch14's road. The White Banner side trip is a
  branch off Hindmoor: say whether it belongs at the end of Ch13 or the start of Ch14. Its trainers are banded to cap
  78 now. The Bone-Carters' Camp (930) ✓.
- **Fights:** Ilana, 6 at 76–79; Bastian's live team.

### Chapter 14: the Moor Road and Gravenmoor (cap 78)
- **Route ✓:** Jawbone Ridge 780 → Vigil 770 (Gate B) → Hindmoor 781 → Downflame Road 790 → Gravenmoor 380.
- **Set-pieces:**
  - **Ysolde's hospice is built:** the **Lantern Hospice (384)**;
  - Giratina's place is also built: **Barrow of the Wardens 804 → Barrow Sanctum 805 → Giratina's Reverse Depths 806**,
    off the Noonless Road (800, Ch15's road) and open **after the badge**. Stage the trial there, after Gym 14, rather
    than a new "Hollow Cathedral" before it.
- **Fights:** Giratina's trial, 3 bars at 80, can't be caught; Ysolde's live team.

### Chapter 15: the Slag Road and Cogsworth (cap 82)
- **Route ✓:** Noonless Road 800 → the Slag Mesa 801 (Gate C) → Smokestack Parade 811 → Cogsworth 400.
- **Set-pieces:** the Crucible is the built **Strade Works (403 Foundry Floor, 404, 405 Drafting Vault)**. The Drafting
  Vault is where Solis's overdrive blueprint goes.
- **Fights:**
  - Roman: 6 at 81–84. "Beat him cleanly" needs a definition (section 7);
  - Hollis: 6 at 80–83;
  - Zekrom: 3 bars at 84, can't be caught;
  - Magnus's live team. If the branch has you fight Magnus "at full strength" outside his gym too, that's an extra team:
    name it and I'll build it at 81–84.

### Chapter 16: the Drowned Road and Underveil (cap 85, Act IV climax)
- **Route ✓:** the Brink 832 → the Hanging Stair 820 → Midstair 830 → the Drownings 821 → Underveil 420.
- **Set-pieces:** the Sunken Sanctuary is the built **Drowned Cathedral of Aurel (429)**. Aurelia's Gilded Throne Vault
  (826) works too.
- **Fights:**
  - Vex's final stand: 6 at 84–87;
  - the Ruin Route's four-rival interception: a multi-battle, two rivals at a time at 84–87;
  - Nyx's live team.
- **The Ring:** today Brann forges the Mega Ring at 15 badges (the `AS_FORGE_REMEMBERS` quest, `story_zzz_ring_gates.py`).
  Rev 2 never mentions it. Keep it as the end-of-Act-IV beat it is, or give it a new giver.

### Chapter 17: the Blind Road and Gloaming (cap 88)
- **Route ✓:** the Throat 852 → the Blindwater 840 → Mothwell 850 → the Gloamwood Verge 841 → Gloaming 440. The
  Blindwater runs under the south coast, east of Lumen; "beneath Lumen" is close enough.
- **Set-pieces:** the Great Tree Roots (443) ✓, before the badge.
- **Fights:**
  - Ilana's ambush: 6 at 87–90, with 2 bars on her ace;
  - Reid as your partner: 6 at 86–88;
  - Celestine's live team.
  
  The Blind Road's trainers were 93–95, above Celestine. Banded to 86 today.

### Chapter 18: the Truce Road, Wyrmrest and the Glass Dunes (cap 90)
- **Route ✓:** the Gloamwood 860 → Thornwar Marches 861 → Thornwatch 870 → the Wyrmspine 872 → Wyrmrest 460.
- **The war is built:** the Glass Dunes 926, the Rimed Sands 920, Skaldfast 921/922, the Ashkaar Siege Camp 924, the
  Steamline 925, the Cinder Cape Warfort 927 and the Bone-Carters' Camp 930. Their soldiers (89–90) are already right
  for this chapter. The flight in is scripted.
- **Fights:** Sigrun's live team; Reshiram is Sigrun's, not a fight; Tessa's POV (L10).

### Chapter 19: the Pilgrim Road and the Festival (cap 95)
- **Route ✓:** Dominar's Toll 892 → the Pilgrim Pass 880 → Pilgrim's Rest 890 → Sovereign's Ascent 884–886 → the
  Coronation Road 893 → Crownhaven 480.
- **Set-pieces:** the shrines (Q1 above); Hollis's last stand at the Ascent.
- **Fights:**
  - Hollis: 6 at 93–96;
  - the Festival bracket at 95 as drafted;
  - Harlan at 100, as the live Champion is.

### Chapter 20: the Crucible climax (cap 100)
- **Set-pieces:** the Prism Arena is the built **Temple-Arena of the Blessing (490, 491, 495)** or the Concordance Spire
  Arena (494). The `:PRISM_ARENA` field exists.
- **Fights:**
  - the tag: Solis + Ilana at 98–100;
  - Orin at 100 (one Mega, as every trainer);
  - Arceus with bars.
  
  Magnus's relay cut lowers Orin's aura only if `:ch15_roman_deal` landed.

---

## 5. Rewards and rosters: what moves

| Item | Snag | Fix |
|---|---|---|
| **Mila's Talonflame** (L8, Ch11) | The Fletchling line opens at 12 seals; her POV is at 8 | **Braviary** (floor 4) or **Altaria** (floor 8). Braviary suits someone who won't leave anyone behind |
| **Roman's Weavile** (L9, Ch15) | Fine as the regular form (floor 12). The **Velmoran** Sneasel line opens at 16 | Use the regular Weavile |
| **Gardevoirite** in the Gloamwood (Act V) | Already placed: the Looking-Glass Wood's mirror maze at 16 badges (`001_Mega_Config.rb`) | Keep that. Give the Gloamwood paths another reward |
| **Darkglass Mine "Mega Stone vault"** (Act IV) | Darkglass B1F already holds the **Fairium Z** at 16 badges | Make that the vault, or name a stone and I'll check its rules (it can't power up an answer to the next Warden) |
| **#16's Lanturn** (Ch3) | Line floor 8 | Fight only |
| **The Octave's numbering** | #1, #3, #4–#5, #6 (the Eevee), #8 are placed; **#2 and #7 aren't** | One per kingdom, in route order: Elowen Leafeon (Ch1), Ossaria Espeon (Ch5), Ashkaar Flareon (Ch7, Lake Sallow ✓), Isenmar Vaporeon (Ch10), Zenith Jolteon (Ch11), Antumbra Glaceon (Ch13–14, **the Eevee here**), Nadir Umbreon (Ch16), Crownhaven Sylveon last (the gauntlet). Your call; just place all eight |

Everything else checks out:
- Tessa's L6 and L10 teams and Reid's L7 team are legal;
- Archen and Tirtouga are legal in Act II, Rotom in Act III, and Heracross, Eevee and Wingull in Act IV;
- every legendary is a boss you can't catch, until the postgame.

---

## 6. The POV loadouts (6–10)

| # | Who, when | Trigger | Level, team | Kit | Notes |
|---|---|---|---|---|---|
| 6 | Tessa, Ch2 | Loomhouse 130, first entry | 27, four (legal) | `{SUPERPOTION 2, POTION 2, REVIVE 1}` | Built as specified in the Ch2 analysis |
| 7 | Reid, Ch7 | After Gym 7 on the Ashmarch, or before it in the Slag Ward | 49, five (legal) | `{SUPERPOTION 3, HYPERPOTION 1, REVIVE 1}` | **His loss should be a cutscene after a real fight.** Daro's radicals are a winnable battle; whatever happens, more of them arrive and Ilana pulls him out. A rigged battle the player can't win reads as a bug |
| 8 | Mila, Ch11 | Skyreach gym, first entry | 64, five (**swap Talonflame**) | `{HYPERPOTION 3, FULLHEAL 1, REVIVE 1}` | The Spire opens after Odessa's badge, so its wilds are tuned to cap 70. Turn wild encounters off for the climb. The Vex fight can be lost without a Game Over |
| 9 | Roman, Ch15 | The foundry, after the Clean Deal fight | 79, six (regular Weavile) | `{HYPERPOTION 3, MAXPOTION 1, REVIVE 2}` | If the POV has no battle, the kit is only for show; say so and I'll leave it empty |
| 10 | Tessa, Ch18 | The evacuation line, before the flight in | 87, six (legal) | `{MAXPOTION 2, FULLRESTORE 1, REVIVE 2}` | Her team differs by branch (with Astrid, or leading the resistance). Same Pokémon, different partners |

Money and badges stay the player's in every section: fine for 10–15 minutes. Name each section's choices
`:reid_*`, `:mila_*`, `:roman_*`, `:tessa_*`.

---

## 7. Flags and branches

**Choice keys Rev 2 defines (eight):**
- `:ch1_tide_stone`
- `:tessa_ch2_ambush` / `:tessa_ch2_ledger`
- `:ch4_lumen_split`
- `:ch6_mirefen_strike`
- `:ch8_reids_bridge`
- `:ch10_mila_split`
- `:ch12_ruin_ponr`
- `:ch15_roman_deal`

All clean, one key each.

**What isn't defined yet.** Four outcomes depend on a tally. I'd build each tally from choice keys only, never from how
a battle went, so any branch can be replayed from a chapter save:

| Outcome | Tally | My proposal (you set the final list) |
|---|---|---|
| **Premature Crucible Ignition** (Game Over) | Plates Orin holds by Ch19 | A table with one row per Plate: always taken, never taken, or taken on key X. By Rev 2's wording: Zap, Insect, Earth, Toxic, Mind and Iron always; Fist on `:let_cross`; Icicle on the Ch10 branch; Meadow and Stone only if those fights are tied to a choice, not to how a battle went. Game Over only at **always + 3**, with a WARNING box at each of those three choices |
| **Roman's Clean Deal** | Did you play "clean"? | Clean = you never lied (`:ch8_reids_bridge` ≠ `:cover`) and never let a Plate go (`≠ :let_cross`), **and** you win the Ch15 fight. One line, no hidden counter |
| **Astrid's respect** (the Ch18 ceasefire) | Respect points | Ch10: you didn't back Hollis at the standoff. Ch13: the White Banner quest done. Both are needed |
| **The Seven Hearths ending** | Outer autonomy | Count `:ch1_tide_stone = :deal`, `:ch6_mirefen_strike = :strike`, Ch10 Tessa kept, Ch10 Frostwick saved. Three or more opens the ending |

**The Ruin Route** has its point of no return (Ch12), its Ch16 interception and its finale. **Chapters 13–15 on the
Ruin Route aren't written.** Do you still take the gyms? Who stands against you at Cragholm, Gravenmoor and Cogsworth? A
line or two each is enough. The built Ruin Route pieces carry over: maps 960–979, `story_ruin.py` and the Ruin
gauntlets (`038_RuinGauntlets.rb`).

**The chain walk:**
- `run_chain.sh` walks canon with fixed choices. Every chapter needs a new walker in the reboot.
- Each big choice gets one extra walk from that chapter's save: Ch8's three ways, Ch10's branch, Ch12's Ruin.
- The saves already make that cheap.

---

## 8. What it costs

| Yours | Mine |
|---|---|
| Five maps: the sea cave (149/155), the shrine (529), the waystation (569 or 530), the Ore-Bridge as the Ironway–Candle Down link (635), the airship deck | Every story event, Ch1–20, through the story layers |
| Art for Orin, Reid, Tessa, Mila, Roman, Juno, Ilana, Vex, Hollis and Solis | The new trainer families and levels (sections 4–6) |
| The re-dressed Pilgrim Pass shrine 18 (yours, as the map owner) | Cap Lock and the Act I boss rules keyed to badges |
| The section 7 tables, the Octave's eight places, the Ruin Route's Ch13–15 lines, and a decision on the Ch5/7/13/14 "after the badge" beats | Interlude loadouts 7–10; the tide switch; the sled run; the tallies; one chain walk per chapter plus the branch walks |

**Order:** I'll take your answers on sections 4 and 7 with the five maps. Then I build Act I (Ch1–4) and walk it from
New Game, then each act after it.
