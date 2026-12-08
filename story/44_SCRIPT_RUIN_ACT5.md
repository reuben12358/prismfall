# Script: Ruin Route Act V — "Seven Crowns, Zero Light" (Chapters 18–21 & Ruin Post-Game, `S193 RUIN_ROUTE_ACTIVE`)

> **Production script** for **Full Act V Ruin Route ("Seven Crowns, Zero Light")**, Phase 2 of the P3 Ruin Route (`story/12_RUIN_ROUTE.md`).
> **World State:** The Festival of Champions is **CANCELLED**. Martial law locks Crownhaven; standard Accord Poké Marts double their prices (`2x` hostile markup) while Black-Market Fences open (`pf_ruin_fence(:CROWNHAVEN)`). Dynamic Ruin screen tones darken every kingdom as its crown falls.
> **Four Climax Gauntlets:** `:RG4_GLOAMWOOD` (Ch18), `:RG5_GLASS_DUNES` (Ch19), `:RG6_EIGHTEEN_GATES` (Ch20), `:RG7_FINAL_CROWN` (Ch21) + Ruin Post-Game Superboss `:RUIN_CT_VEIL_REMNANT`.

---

## Chapter 18 (Ruin) — Elowen: The Dying Fairy Tale (`Map 440` & `Map 443`)

*(Gray ash drifts through Gloaming's canopy. After snuffing the perimeter dusk-lanterns — Contract `:RUIN_CT_MOTH_ASH` — you step beneath the Great Tree Roots. The surviving defenders of Elowen stand shoulder to shoulder across the moss.)*

```
[portrait: TAMSIN, angry] You knew about my debt from Briarwick, and you used it to strangle the whole forest!
[portrait: JUNO, crying] We walked out of Ferrow's Landing together!
[name: Juno Hale] Look at me — look at Ogerpon — and tell me none of it was real!
[portrait: CELESTINE, sad] Hush, Juno. Do not ask a question whose answer will break you.
[name: Celestine Aubade] I cannot tell a lie, traveler. I know we will lose today.
[portrait: CELESTINE, neutral] And we will still stand between you and the roots until our last Pokémon falls.

>>> GAUNTLET 4 — THE DYING FAIRY TALE (:RG4_GLOAMWOOD, 4 bouts, noBagItems)
    Bout 1/4: Thornguard Phalanx [THORNGUARD, Rowe, 96] (Double, :SILKWOOD)
    Bout 2/4: Warden Tamsin [LEADER_TAMSIN, Tamsin, 96] (Mega Scizor, :SILKWOOD)
    --- 50% HP/PP Checkpoint ---
    Bout 3/4: Juno & Ogerpon [RIVAL_JUNO, Juno, 96] (Ogerpon + Mega Venusaur, :FLOWER_GARDEN)
    Bout 4/4: Warden Celestine [LEADER_CELESTINE, Celestine, 1] (Mimikyu Z-Move, :FAIRY_TALE + INVERSE)

(After clearing RG4_GLOAMWOOD:)
[portrait: JUNO, crying] ...I really thought we were going to save this place together.
(The lantern-moths scatter into gray ash. Elowen's Evergreen Crown falls — 5 of 7 crowns broken.)
```

---

## Chapter 19 (Ruin) — Ashkaar & Isenmar: Dry Tide Collision (`Map 460` & `Map 926`)

*(No armistice. After planting the forged Isenmar sea-chart in Wyrmrest — Contract `:RUIN_CT_FORGED_DISPATCH` — Ashkaar and Isenmar collide head-on across the Glass Dunes. Crimson Bleed tears open the sky as Reshiram's flame meets Primal Kyogre's surge. Mid-battle, Sigrun and Marisol spot you calmly harvesting the Plate discharge from the ridge.)*

```
[portrait: MARISOL, shocked] Wait — hold the frost-horns! Look at the ridge!
[portrait: SIGRUN, angry] The Unimprinted! That hydro-chart wasn't Isenmar's — YOU fed both camps forged counts!
[portrait: SIGRUN, angry] Put down the frost, Marisol — the real arsonist is right in front of us!
[portrait: MARISOL, angry] For once in three hundred years, Ashkaar and Isenmar agree! Together!

>>> GAUNTLET 5 — DRY TIDE COLLISION (:RG5_GLASS_DUNES, 4 bouts, noBagItems)
    Bout 1/4: Ashkaar Pyre Vanguard [ASHKAAR_OFFICER, Bram, 96] (:VOLCANIC)
    Bout 2/4: Isenmar Frost Wall [ISENMAR_OFFICER, Soren, 96] (:FROZEN_LAKE)
    --- 50% HP/PP Checkpoint ---
    Bout 3/4: Sigrun & Marisol Emergency Alliance (DOUBLE WARDEN BOSS: [LEADER_SIGRUN, 1] + [LEADER_MARISOL, 96] on :GLASS_DUNES!)
    --- 50% HP/PP Checkpoint ---
    Bout 4/4: Dual-Legend Bleed Clash (:KYOGRE_GLASS_DUNES, 3 Bars, :BLEED)

(After clearing RG5_GLASS_DUNES:)
[portrait: MARISOL, sad] Sigrun... even together we could not hold the tide.
(The Glass Dunes shimmer with permanent crimson Bleed. Both Ashkaar and Isenmar break — 7 of 7 outer crowns fallen.)
```

---

## Chapter 20 (Ruin) — Crownhaven: Siege of the Eighteen Gates (`Map 482` & `Map 483`)

*(No Festival banners. No cheering pavilions. Crownhaven sits under dark martial twilight. At midnight in Basilica Close, Dorian stages one defiant Night of Masques before Aurelius shatters the stage mirror in golden light. At dawn, the surviving heroes bar the Eighteen Gates.)*

```
[portrait: DORIAN, angry] No curtain falls on my city while I still have a voice, darling!
[portrait: KAITO, angry] I put my veterans away for you in Ferrow's Landing. Never again. Face my real team!
(At the inner arch stands Kestrel Vane — calm, steady, wearing the Accord cloak he once mocked.)
(IF bond(:KESTREL) >= 6:)
  [portrait: KESTREL, crying] You were the one person who pulled me out of the dark...
  [name: Kestrel Vane] ...and now I have to stop you from burning the whole sky!
(ELSE:)
  [portrait: KESTREL, angry] Every crown you broke leads right here.
  [name: Kestrel Vane] If nobody else can stop you, I will!

>>> GAUNTLET 6 — THE GATE OF HEROES (:RG6_EIGHTEEN_GATES, 4 bouts, noBagItems)
    Bout 1/4: Crownhaven Wardguard Line [WARDGUARD, Vanguard, 96] (Double, :COLOSSEUM)
    Bout 2/4: Pageant Master Dorian [LEADER_DORIAN, Dorian, 96] (Meloetta + Mega Lopunny, :GRAND_STAGE Stage 3!)
    --- 50% HP/PP Checkpoint ---
    Bout 3/4: Veteran Kaito [LEADER_KAITO, Kaito, 96] (Unrestrained Mega Lucario, :COLOSSEUM)
    --- 50% HP/PP Checkpoint ---
    Bout 4/4: Kestrel Vane — Hero's Last Stand [RIVAL_KESTREL, Kestrel, 96] (Mega Salamence + Dragonium Z, :PRISM_ARENA)

(After clearing RG6_EIGHTEEN_GATES:)
[portrait: KESTREL, sad] ...I swore I would not let you fall alone. Forgive me, Velmora.
(The Eighteen Gates swing wide in absolute silence. Ahead waits the Temple-Arena.)
```

---

## Chapter 21 (Ruin) — Throne of Zero Light (`Map 491`, Temple-Arena Altar Stage)

*(Sovereign Valen stands alone under eighteen cracked, groaning Plates. When you step onto the Ring, he does not offer a speech — only his full Level 100 strength.)*

```
[portrait: VALEN, sad] Seven kingdoms in ashes... and you still walk onto my Ring.
[name: Sovereign Valen] Then take the Crown from my hands!

(When Valen falls, the Sovereign's Crown hits the flagstones. All eighteen Arbiter pylons roar awake in AF 0 gold!
Gilded King Aurelius steps out of the central mirror-pylon, golden chain humming.)

[portrait: AURELIUS, happy] Bravo! You broke their seven little cages for me, hollow one.
[name: Gilded King Aurelius] Now decide: step aside and take my Mirror Pact — or challenge even the original King!

CHOICE:
  > Zero Light: Refuse Even Aurelius & Shatter All 18 Plates.   (pf_choose(:ruin_walk, :me) -> END_UNMAKING)
  > The Gilded Throne: Accept Aurelius's Mirror Pact.           (pf_choose(:ruin_walk, :reflection) -> END_REFLECTION)

>>> GAUNTLET 7 — THRONE OF ZERO LIGHT (:RG7_FINAL_CROWN, 3-Stage Climax, noBagItems)
    Stage 1/3: Broken Sovereign Valen [CHAMPION_VALEN, Valen, 1] (Lv 96-100, :PRISM_ARENA)
    --- Full Heal Checkpoint ---
    Stage 2/3: Gilded King Aurelius [GILDED_AURELIUS, Aurelius, 0] (Lv 97-100, :PRISM_ARENA + INVERSE — skipped if :reflection)
    --- 50% HP/PP Checkpoint ---
    Stage 3/3: Judgment Arceus (:ARCEUS_JUDGMENT, 7-Bar Boss w/ Giratina Origin partner on :INVERSE)
```

---

## The Two Ruin Ending Epilogues

### Ending R-B (`END_UNMAKING`) — *"Zero Light / The Unimprinted World"* (Refuse Even Aurelius)
```
(Judgment Arceus's seventh bar shatters. All eighteen Plates burst into silent, colorless snow.)
(Across Velmora — in Ferrow's Landing, Cragholm, Gloaming, Rimeholt, Crownhaven — every Imprint tint fades from every human chest.)
(No more gold-tinted lords. No more slate-tinted Sump miners. No more chained god above the Ring.)
(At the ruined arena rim, Kestrel helps a bruised Juno to her feet. Neither draws another Poké Ball.)
[portrait: JUNO, sad] ...We're free. Nobody's born colored by a Plate anymore.
[portrait: KESTREL, neutral] Look around you, Juno. Look at what it cost.
(They stare across the ash-covered flagstones at you — unable to deny the freedom you tore out of the sky, and unable to forgive the hands that burned seven kingdoms to buy it.)
(You turn your back on the empty throne and walk down the steps alone. No crown. No Imprint. Zero Light.)
```

### Ending R-A (`END_REFLECTION`) — *"The Gilded Throne"* (Accept Aurelius's Mirror Pact)
```
(Judgment Arceus falls beneath the Inverted sky. Every cracked pylon snaps back together in flawless AF 0 gold.)
(A silent dome of shimmering sea-glass seals Crownhaven's horizon. No armies march on the Dunes. No miners strike in Nadir. No storm breaks over Rimeholt.)
[portrait: AURELIUS, smug] Perfect silence. Not a single mongrel raising a hand against his neighbor.
[portrait: REFLECTION, neutral] (stepping out of your shadow onto the throne) Peace — at last.
(And inside the mirror, looking back out at a frozen golden continent, stands you.)
```

---

## Ruin Post-Game Exclusive (`Map 483`, `S265 RUIN_WORLD`) — `:RUIN_CT_VEIL_REMNANT`

*(Because `PG_ARCEUS` is permanently sealed on Ruin saves, your own Shadow Reflection waits beside Crownhaven's cracked Basilica mirror for one final Level 100 Inverted showdown alongside Distorted Giratina Origin — rewarding a Master Ball and 2 Ability Patches.)*
