# Script: Ruin Route Act IV — "The Hollow Mask" (Chapters 13–17, `S194 RUIN_ACT4_ACTIVE`)

> **Production script** for **Altered Act IV ("The Hollow Mask")**, Phase 1 of the P3 Ruin Route (`story/12_RUIN_ROUTE.md`).
> **Unlock Gate (End of Ch13, Map 743):** Cross-save Ledger `>= 8` canonical Game Overs including `:GO_LOOKING_BACK` **AND** `>= 5/8` silent Act I–III Ruin Seeds (`Prismfall.ruin_seed_count >= 5`) — or full `23/23` Ledger unlock.
> **Core Tone:** You keep your polite, hyper-competent 12-badge prodigy mask in public while systematically compromising Ossaria, Antumbra, Zenith, and Nadir behind closed doors — surviving **3 multi-battle Ruin Gauntlets (`:RG1_CRAGHOLM`, `:RG2_GRAVENMOOR`, `:RG3_CROSSFIRE`)** and 3 Ruin Sabotage Contracts until the mask shatters at Drowned Aurelia (`Map 826`).
> **100% Pokémon-Native:** Strictly Pokémon, Plates, Imprints, Synchro-Collars, Lattice relays, and Legendary awakenings — zero Earth firearms.

---

## Chapter 13 Finale — The Fault's Splinter (`Map 743`, Antumbra Threshold / Glass Fault)

*(The tribunal has ended. Rowan is condemned, Kaito's Marrowgate secret is locked inside your pocket as leverage, and the Mind Plate stabilizer beneath Lucent hums with hairline cracks. Archseer Imre Dask stands beside the colorless fissure, heterochromatic eyes fixed on the star-shaped scar beneath your collar.)*

```
[portrait: DASK, shocked] Wait... stop walking.
[name: Archseer Dask] I can hear the dead timelines rattling inside your scar.
[portrait: DASK, neutral] You remember them, don't you?
[name: Archseer Dask] The ferry home. The orchard. The velvet curtain. The lake ice.
[name: Archseer Dask] Every polite door Velmora opened — and every grave waiting behind it.
(Beneath your collar, the colorless Glassfall scar pulses once — cold, steady, completely clear.)
[portrait: DASK, neutral] The Fault just shed its nineteenth splinter. Colorless Void Glass.
[name: Archseer Dask] No Plate owns it. Seal it back into the stone, and you walk the Accord's road.
[name: Archseer Dask] Keep it... and you can hollow all four northern kingdoms before Crownhaven notices.

CHOICE: "Keep the Fault's Splinter and enter Altered Act IV (The Hollow Mask)?"
  > Keep the Splinter — walk behind the mask.   (pf_choose(:ruin_act4_choice, :widen); Prismfall.start_ruin_act4 -> S194=true)
  > Seal the Fault — stay on the Main Route.    (pf_choose(:ruin_act4_choice, :seal))

(If Keep the Splinter:)
(You close your bare hand around the colorless shard. It does not cut you. It sinks straight into the star on your chest.)
[portrait: PLAYER, neutral] ...
(You smooth your coat, adjust your badge case, and smile — the exact polite smile every Warden trusts.)
[portrait: DASK, sad] May the Glass pity whoever opens their gate to you next.
```

---

## Chapter 14 (Altered) — Ossaria: Cragholm Deep-Seam Collapse (`Map 360` & `Map 783`)

*(In public, you sit calmly at Cragholm's communal meal and accept Bastian Ore's handshake. After midnight, you meet Prince-Elector Kassan's broker on the Deep-Seam gantry — Contract `:RUIN_CT_SEAM_CHARGES` — and slot four Resonant Wedges onto the lift winches while passing Marchetti's squad the side-tunnel passcodes.)*

```
(Cragholm's lift chains snap in a shower of sparks. Emergency lamps bleed amber across the cavern.)
[portrait: BASTIAN, shocked] Who dropped the lower winches?! Half the night shift is still down in Seam Four!
[portrait: MARCHETTI, smug] Don't look at me, Ore. Your own guest handed us the bypass codes an hour ago.
(Bastian turns slowly toward you. Your hand is already resting on your lead Poké Ball.)
[portrait: BASTIAN, angry] ...You ate at my table. You shook my miners' hands.
[name: Bastian Ore] You cut a deal with Kassan and locked my people in the dark?!
[name: Bastian Ore] Foremen! Form a wall on the catwalk! Over my dead steel!

>>> GAUNTLET 1 — CRAGHOLM DEEP-SEAM COLLAPSE (:RG1_CRAGHOLM, 4 bouts, noBagItems)
    Bout 1/4: Miners' Vanguard [FOREMAN, Garrett, 96] (:CRYSTAL_CAVERN)
    Bout 2/4: Deep-Seam Foremen [FOREMAN, Maren, 96] (:CRYSTAL_CAVERN)
    Bout 3/4: Warden Bastian Ore [LEADER_BASTIAN, Bastian, 96] (Mega Aggron, :DARK_CRYSTAL)
    --- 50% HP/PP Checkpoint ---
    (Far beneath Duneholt, the Undersands Plate-lock shears clean through. Magma surges upward!)
    Bout 4/4: Unleashed Primordial Groudon (:GROUDON_UNDERSANDS, 3 Bars, :DESERT -> :VOLCANIC)

(After clearing RG1_CRAGHOLM:)
[portrait: BASTIAN, sad] My miners... you broke the whole mountain over our heads...
(Ossaria shifts permanently to scorching ash-amber haze. Behind you, Kassan's caravan roads glow molten red.)
(Unlocks Cragholm Black-Market Fence: pf_ruin_fence(:CRAGHOLM) — zero LIFEORB.)
```

---

## Chapter 15 (Altered) — Antumbra: Gravenmoor Requiem Choir (`Map 380`)

*(You walk through Gravenmoor's mist wearing the same quiet courtesy. After silencing the outer chapels — Contract `:RUIN_CT_DEAD_BELLS` — you step onto the Grand Nave altar and drive a colorless pulse straight into the great Requiem Bell.)*

```
(CRACK! The bronze note bends backward — ringing downward into the crypt instead of up to the rafters.)
(Violet Distortion ribbons peel off the stained glass. The Dead Phase spills out across the flagstones!)
[portrait: YSOLDE, shocked] The Sanctum Bell! No — you didn't ring it wrong. You struck the seam!
[portrait: YSOLDE, angry] I swore to keep the dead quiet. You just woke every ghost in Antumbra!
[name: Ysolde Vance] Cantors! Embalmers! Bar the nave doors! Do not let them reach the crypt mirror!

>>> GAUNTLET 2 — GRAVENMOOR REQUIEM CHOIR (:RG2_GRAVENMOOR, 3 bouts, no heal, noBagItems)
    Bout 1/3: Synod Bell-Ringers [CANTOR, Sera, 96] (:HOLLOW_CATHEDRAL)
    Bout 2/3: Mourner's Choir [EMBALMER, Vane, 96] (:HOLLOW_CATHEDRAL)
    Bout 3/3: Warden Ysolde [LEADER_YSOLDE, Ysolde, 96] (Mega Gengar, :HOLLOW_CATHEDRAL + INVERSE)

(After clearing RG2_GRAVENMOOR:)
[portrait: YSOLDE, crying] The Veil is torn... listen.
[name: Ysolde Vance] Something behind the glass just sat up and clapped.
(Antumbra shifts permanently to violet Dead-Phase haze. From the cracked mirror behind the altar, a single golden laugh echoes — then vanishes.)
```

---

## Chapters 16–17 (Altered) — Zenith & Nadir: The Crossfire (`Map 400` & `Map 432`)

*(In Cogsworth, you copy Magnus's Lattice substation ciphers for the Sump Barons — Contract `:RUIN_CT_GRID_LEAK` — while simultaneously handing Voss's Directorate the exact map of Underveil's Hollow safe-houses. At midnight, both cities ignite at once.)*

```
(Black smoke pours up the lift shafts from Nadir while Meridian Lattice drones sweep the Cogsworth bridges.)
[portrait: MAGNUS, angry] You fed my telemetry straight to the Sump!
[portrait: NYX, angry] And you handed our tunnel charts straight to Voss!
[name: Nyx Veyra] Two cities burning, and you haven't even broken a sweat.
[portrait: MAGNUS, angry] Directorate! Sump! Forget each other for five minutes — stop THAT trainer!

>>> GAUNTLET 3 — ZENITH-NADIR CROSSFIRE (:RG3_CROSSFIRE, 4 bouts, noBagItems)
    Bout 1/4: Meridian Directorate Strike Squad [MERIDIAN_DIRECTORATE, Drax, 96] (:FACTORY)
    Bout 2/4: Sump Baron Enforcers [SUMP_BARON, Mirella, 96] (Double, :CORROSIVE_MIRE)
    --- 50% HP/PP Checkpoint ---
    Bout 3/4: Warden Magnus [LEADER_MAGNUS, Magnus, 1] (:FACTORY)
    Bout 4/4: Warden Nyx [LEADER_NYX, Nyx, 1] (:NEW_MOON + INVERSE)

(After clearing RG3_CROSSFIRE:)
(Cogsworth and Underveil sink into dark industrial smog. Unlocks Underveil Black-Market Fence: pf_ruin_fence(:UNDERVEIIL).)
```

---

## Chapter 17 Climax — HARD POINT OF NO RETURN (`Map 826`, Drowned Aurelia Sun Court)

*(Requirement for Tier 2 Lock: All 3 Act IV Gauntlets cleared + `>= 13` Ledger Game Overs including `>= 2` Act IV GOs, or full `23/23` Ledger unlock. Beneath sea-glass marble, Voss kneels before the AF 0 Sun Court mirror as Gilded King Aurelius mocks him as a courier — then turns his golden gaze onto YOU.)*

```
[portrait: AURELIUS, happy] Ha! All those graves, and you wear your own corpse for a shadow.
[name: Gilded King Aurelius] Four kingdoms already burning behind that polite little smile!
[portrait: AURELIUS, smug] Stand up, Voss. You thought you hired a courier — you opened the door for an arsonist.
(The submarine airlock hisses open behind you. Juno and Kestrel rush onto the marble, breathless, staring at the smoking Lattice logs in Juno's hands.)
[portrait: JUNO, crying] Wait... the Sump leak... Cragholm's lift winches... Gravenmoor's bells...
[name: Juno Hale] Those were ALL your badge-case signatures?! You were never trying to save Velmora!
[portrait: KESTREL, angry] I knew that look in your eyes back in Ebbmouth.
[name: Kestrel Vane] I lived in that dark for years — and you walked past me straight into the bottom of it.
[portrait: KESTREL, angry] Drop the mask right now, or walk back through that airlock with us. Last chance!

CHOICE (HARD POINT OF NO RETURN):
  > Drop the Mask — Break All Seven Crowns.     (pf_choose(:ruin_act5_choice, :drop_mask); Prismfall.start_ruin_route -> S193=true)
  > Kneel to Gilded King Aurelius.              (Prismfall.game_over(:GO_R_KNEEL))
  > Turn back to the Main Route.                (pf_choose(:ruin_act5_choice, :turn_back))

(If Drop the Mask:)
(You unclip the Accord's silver lapel pin and let it hit the flooded marble. It rings once, and sinks.)
(Title screen locks permanently to title_ruin.png. Quest Log cracks open: "SEVEN CROWNS, ZERO LIGHT".)
[portrait: JUNO, angry] ...Then I'll meet you in Gloamwood. And I won't be holding back!
[portrait: KESTREL, angry] Run ahead to Crownhaven, then. Every Warden still breathing will be waiting at the Gates!
[portrait: AURELIUS, happy] Magnificent! Bring all seven broken crowns to the Ring, hollow one!
```
