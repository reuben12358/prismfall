# Story reboot, Act I: the build sheet (Claude, 2026-12-15)

The plan for turning Act I of `gemini_recommends/2026-12-15_story-reboot-act1-to-3/PROPOSAL.md` (Rev 2.1) into the
game. **Gemini writes the scenes; Claude builds them.**
- **Gemini:** `story/50_REBOOT_SCRIPT_CH1.md` to `story/53_REBOOT_SCRIPT_CH4.md`, in the conventions of
  `story/20_SCRIPT_CH0-2.md`:
  - `[portrait: NAME, expr]`, `[name: Name]`, `[emote: kind]`;
  - `> option` choices;
  - `BATTLE:` blocks naming the trainer ids below;
  - lines ≤ 105 characters;
  - one `### EV "Name" (trigger)` per event, under `## Map NNN — Name`.
- **Claude:** one story layer per chapter (`mapgen/layouts/story_reboot_ch1.py` …); retiring the old events those
  scenes replace; a chain walker per chapter (`tools/harness/visual/run_chain.sh`).
- **Act I is cut over as one unit:** the old Act II still expects the old Act I's state, so the game is in transition
  until Act II is rebuilt too.

---

## Built already (scripts can name these)

| What | How to use it |
|---|---|
| **Act I trainers** (`pbs/trainers.txt`; Hard v+100, Casual v+200; legal sets) | `RIVAL_REID` 1 (pier, Litleo 5) and 2 (Briarwick gate, 25–27); `RIVAL_TESSA` 1 (road check, 26–28); `FIXER_VEX` 1 (shrine, 27–29) and 2 (tag, 39–41); `FIXER_ILANA` 1 (tag, 41–43); `LEADER_ROOK` 61 (tag partner, 38–40); `RIVAL_MILA` 1 (ridge partner, 30–32); `SAILOR` Hask, `FISHERMAN` Tolly, `SCIENTIST` Orlo (the sea cave, 19–22); `RIVAL_JUNO` 5 (J0, Windfall Row, 8–9) and 6 (J1, Wormwood Lea, 43–45) |
| **The cast's classes** | `RIVAL_REID/TESSA/MILA/ROMAN`, `FIXER_ILANA/VEX`, `COMMANDER_HOLLIS`, `DOCTOR_SOLIS`, `DIRECTOR_ORIN`, on stock stand-in sprites until your art lands (`032_TrainerArtStandIns.rb`) |
| **The tide** (`051_Tide.rb`) | `pf_tide_open!` at the end of the dock scene; the cave mouth and benches are wired (`story_reboot_links.py`) |
| **The Old Claw** (#11) | Built on the deep pool (155): `Prismfall::Bosses.wild_battle(:SALTMERE_KINGLER)` |
| **Tessa's playable section** | Loadout 6: `pf_interlude_start(6)` … `pf_interlude_end` |
| **The tallies** (`052_RebootTallies.rb`) | Read from the choice keys in PROPOSAL §12.1 |
| **The sea cave's wilds** | 18–21 (149), 19–22 (155) |
| **The Iron Road** | Opens at 7 badges (Act II, for the record) |

## Story state for Act I
- `V101 STORY_ACT = 1` and `V102 STORY_CHAPTER = 1–4`, as now.
- New step counters: **V150 RB_CH1_STEP, V151 RB_CH2_STEP, V152 RB_CH3_STEP, V153 RB_CH4_STEP**. V144–V300 are free;
  they go into `design/FLAGS.md` when the layers land.
- Choices are the PROPOSAL §12.1 keys (`pf_choose`); small scene state uses the `pfm_*` flags.
- Game Overs open with a `WARNING:` box: the only narration box.

---

## The scenes, chapter by chapter
*Rows marked "(built)" exist as they stand. "Replaces" names what is retired from that map.*

### Chapter 1: Ferrow's Landing, the Strand Road, Saltmere (cap 25)
**Built 2026-12-16** from Gemini's script: `mapgen/layouts/story_reboot_ch1.py`, retired events in 053's RETIRED, walked by `tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb`. The table below is the plan it was built from.

| # | Map | Trigger | Scene | Battle / choice | Replaces |
|---|---|---|---|---|---|
| 1.1 | 109/110 or 100 | Autorun | **The opening: see question 1** | | The Dovetail prologue (Voss, the badge case), the NULL scanner (108) |
| 1.2 | 103 Larch Research Station | Action | The field station: the starter. The town's exits are gated until then | Starter picker (built) | Larch and the old lab scene; Juno J0 at the lab |
| 1.3 | 100 pier | Touch | Reid and Mina; the first battle | `RIVAL_REID` 1, can lose | K1 (Kestrel at the lighthouse, 105) |
| 1.4 | 100 Ferrow's edge | Action (hidden) | Tessa's brother mending nets (#7) | | Hesper's lighthouse scene |
| 1.5 | 521 Windfall Row | Touch / action | Juno J0 (optional); the orchard Heracross (#8: driven off, can't be caught) | `RIVAL_JUNO` 5; the Heracross wild boss, 1 bar, ~10 | The Glassed Orchard's Bleed tutorial (522) |
| 1.6 | 520 / 527 | Touch | Tessa tending a bruised wild Pokémon; friction with Reid | | The act1_overhaul road beats |
| 1.7 | 527 (the Lost Thread cove, night) | Action | #6: the Nickit den, Black Glasses, the Unown rubbing | | The Lost Thread's sample-book, moved or kept |
| 1.8 | 146 harbour | Autorun on entry | Orin heals a stranded wild Pokémon | | Juno's sunset scene on the breakwater |
| 1.9 | 146 → 149 | Autorun | The dock standoff; Dorian mediates; the tide goes out (`pf_tide_open!`) | | |
| 1.10 | 149 the sea cave | Sight | The crew and the surveyor | Hask, Tolly, Orlo | |
| 1.11 | 149 the Tide Stone (18,5) | Action | It went quiet 40 years ago, yet the cave thrives (the Third Way seed); **the choice** | `:ch1_tide_stone` = `:turned_in` (Harbour Office key, crowd −3) / `:deal` (crowd +3) | |
| 1.12 | 155 | Action (built) | #11 the Old Claw | | |
| 1.13 | 140 → 147 → 146 | Touch | #10: the Nickit roof chase at street level | A catchable Nickit at the end | |
| 1.14 | 153 backstage | Action | Octave #1: the calm Mimikyu, the first Leafeon specialist, a stone banked | | The Understudy Eevee (S110) |
| 1.15 | 154 (built) | | Dorian; the crowd from V313 (±3 from 1.11) | Gym 1 (built) | |
| 1.16 | 140 North Gate | Action | Badge 1 opens the gate | | The pageant gate (S108, the Mourner's scene) |
| 1.17 | 541 by the gate | Touch | Tessa's road check (optional) | `RIVAL_TESSA` 1 | |

### Chapter 2: the Weavers' Road, Briarwick, Tessa's section (cap 30)
**Built 2026-12-16** from Gemini's script: `mapgen/layouts/story_reboot_ch2.py` (541, 552, 524, 521, 120, 529) and
`mapgen/gen_loomhouse.py` (130's lobby cut to Tessa; 131's win skips the old loft on a reboot save), retired events in
053's RETIRED (the old Briarwick arc, the Glasswood's Veil and cordons, the companion Juno's scenes), the Dyers' Ford
Ariados in `Prismfall Bosses/120`, the salt-pans' pair in `Prismfall::Reboot.wild_pair`. Walked by the same walker, legs
rb5-rb8 (`ACT1_FROM=ch2` starts from Chapter 1's end save). The table below is the plan it was built from.

| # | Map | Trigger | Scene | Battle / choice | Replaces |
|---|---|---|---|---|---|
| 2.1 | 541 | Action | #9 the salt-pans; the Packet opens (sails from Badge 3) | Velmoran Drifloon / Grimer wild bosses, 25–27, can't be caught | |
| 2.2 | 541 the wreckers' cache (4,83) | Action | Opens with the Harbour Office key (`:turned_in`) | | Today's padlocked text |
| 2.3 | 552 | Action | #13 the snagged wagon | Ariados wild boss, 26–27; U-turn + Shed Shell | |
| 2.4 | 524 | Touch | **Tamsin's scene (#12)**: the fleeing nests; Juno's cameo; the Loomhouse opens | | The act1_overhaul / story_early Briarwick beats; Thistle at the pylon (120) |
| 2.5 | 120 gate | Touch | Reid wins at Briarwick's gate | `RIVAL_REID` 2 | |
| 2.6 | 130 first entry | Autorun | Black screen, card: Tessa | `pf_interlude_start(6)` | |
| 2.7 | 524 → 529 | Touch / sight | The shrine: the ambush or the sneak | `FIXER_VEX` 1 (can lose) / patrol sight lines; `:tessa_ch2` | |
| 2.8 | 529 → 130 | | `pf_interlude_end`, back in the lobby | | |
| 2.9 | 131 (built) | | Tamsin | Gym 2 (built) | |
| 2.10 | 120 north | | Badge 2 opens the Hoar Road | | Whatever gates Briarwick's North Gate today (checked when the layer is built). The Glass Matriarch (V105) and the Windfall forest-road cordon it lifts are retired with the old Ch3 |

### Chapter 3: the Hoar Road, Frostwick, Ebbmouth (cap 35)
**Built 2026-12-16** from Gemini's script: `mapgen/layouts/story_reboot_ch3.py` (570, 569, 578, 561, 564, 160, 167, 146),
retired events in 053's RETIRED (the old Chapter 4: K2, the eel stall, the strike vote, the Night the Ebb Stopped, Larch
in the Center, the Reyes kitchen, the tide-flat calf), the Kilowattrel in `Prismfall Bosses/121`, the Wattrel and the
Goldeen in `Prismfall Trials/141`, the scout and the poachers in `pbs/trainers.txt`, the Smuggler's Pass in
`pbs/items_fields.txt`. Gym 3 (`story_ch4.py`) works on both stories. The Coastal Packet (#9's payoff) is two RB
skippers, Saltmere harbour (146) and Ebbmouth (160). Walked by the same walker, legs rb9-rb11 (`ACT1_FROM=ch3`).

| # | Map | Trigger | Scene | Battle / choice | Replaces |
|---|---|---|---|---|---|
| 3.1 | 570 → 569 | Autorun | The hailstorm; the waystation; Mila and her grandmother | | story_ch4's Frostwick events |
| 3.2 | 578 at dawn | Autorun | The ridge: the trapped herd | Wild double 30–32, Mila (`RIVAL_MILA` 1) as partner | |
| 3.3 | 569 / 570 | Action | #14 the sled-pack (Snom) | | |
| 3.4 | 561 / 564–565 | Action | #15 the nest (Wattrel); #17 Maren's scout | | |
| 3.5 | 160 / 167 | Touch | **Marisol's pier dispute**; Astrid's name on the manifests | | story_ch4 / ch11's Ebbmouth events |
| 3.6 | 160 | Action | #16 the cable (Lanturn / Electrode, fight only); #4 the poaching ring; #1 the dojo | | |
| 3.7 | 174 (built) | | Marisol; Badge 3 sails the Packet | Gym 3 (built) | |

### Chapter 4: the Lock Road and Lumen (cap 40, the end of Act I)
**Built 2026-12-16** from Gemini's script: `mapgen/layouts/story_reboot_ch4.py` (186 Harlan, 185 the Gala lift, 193 Rook's
gym event, 183 #18, 180 the gym door, the blackout and the split, the Field Medic, the dark Center and Arcade, Reid swept
in the square, the morning and the Brass Road exits, 952 the vault and the tag battle beside Rook, 182 Reid in the
Center). Retired events in 053's RETIRED (the old Chapters 5–6 on the Lock Road and in Lumen). The act-end card is
`:PF_RB_ACT1_END` (053). Walked by the same walker, legs rb12–rb14 (`ACT1_FROM=ch4`; `RB_SPLIT=rush` for the other half
of the split).

| # | Map | Trigger | Scene | Battle / choice | Replaces |
|---|---|---|---|---|---|
| 4.1 | 186 Gala Hall | Touch | Harlan backstage with Zygarde 10% (silent) | | story_ch5 / ch6's gala and Shatter |
| 4.2 | Rook's gym (built) | | Rook | Gym 4 (built) | |
| 4.3 | 183 / 184 | Action | #18 the arcade Rotom (joins in Act III) | | |
| 4.4 | Lumen square | Autorun at night | The blackout; the field medic; **the split** | `:ch4_lumen_split` | |
| 4.5 | 952 | Autorun | The tag battle | `FIXER_ILANA` 1 + `FIXER_VEX` 2 vs you + `LEADER_ROOK` 61 | Interlude I on 952 |
| 4.6 | 952 / square | Autorun | Reid swept 6–0 (scripted, per branch) | | |
| 4.7 | 182 and the square | Autorun (morning) | Reid alone; Roman's cameo; Orin's airship; Tessa's realisation per `:tessa_ch2` | | The Lowlight's Shattered state (V104 / 608) |
| 4.8 | — | | END OF ACT I card; `V101 = 2` | | |

---

## How the two Act Is live side by side until the cut-over (Claude, 2026-12-16)
- **S195 `REBOOT_ACT1`** (`plugins/Prismfall Core/053_StoryReboot.rb`) picks the story for a save.
  - Off, as on every save today: the old Act I plays. Every event whose name starts `RB ` (the reboot's) is left out of
    its map when the map is set up.
  - On: the reboot's Act I plays, and the old events listed in `Prismfall::Reboot::RETIRED` (map id → event names) are
    left out instead.
- **Map files are untouched.** Events are left out of the `Game_Map` as it is set up (`:on_game_map_setup`), so the two
  stories never meet and either can be walked.
- **Turning it on:** Debug > Prismfall > "Story reboot: Act I". New Game turns it on.
- **The cut-over (done 2026-12-22):** New Game sets S195. RETIRED's events and the old layers stay in the files, for
  saves begun before it.
- **Each chapter layer** (`story_reboot_chN.py`) names its events `RB …`, steps on V150–V153, and adds what it replaces to
  RETIRED.
- **Code outside the maps that follows the story (2026-12-16, after a blind playthrough):**
  - `plugins/Prismfall Trials/142_MainQuest_Reboot.rb` gives the Main Quest tab, the pinned quest box and the banner the
    reboot's objectives (one per step on V150–V153, plus Tessa's section on V119 6) and its chapter titles.
  - The same file gives the chapter cards the reboot's titles, `ACT I · BEFORE THE ICE BREAKS` and the reboot's
    places. They use the old card art that matches the place, and the old Chapter 5 card stays off.
  - The gym generators and the old layers check `Prismfall::Reboot.act1?` for these:
    - the badge lines (Footlight, Weft, Tideturn, Arclight), before the award so the cap line follows;
    - the next-stop lines after each gym;
    - the badge-case chord and the stage directions, which are skipped on reboot saves.
  - RETIRED also holds 145's old Pageant (it set STORY_CHAPTER 3) and 154's companion Juno.
  - At the cut-over, 142 becomes the Main Quest's only table.

## What the cut-over retires on Act I's maps
By source, so nothing is missed:

| Source | Where | What |
|---|---|---|
| `story_early.py` (placed by the towns layouts) | 100–110, 120–125 | The ferry prologue, the scanner, Larch and K1, Juno J0 at the lab, the orchard, Hesper, Thistle |
| `story_zz_act1_overhaul.py` | 100, 120, 140, 146, 147, 160, 520, 521, 527, 570 | 141 events |
| `story_ch4.py` | 160–177, 561–577 | 67 events |
| `story_ch5.py`, `story_ch6.py` | 180–199, 608, 594 | The gala, the Shatter, the Lowlight |
| `story_interlude1.py` | 105, 106, 182, 952 | Kestrel's "Lamplight" |
| Map-native story events | 140, 150–154 (`gen_playhouse.py`) | Juno J1, the pageant (S108), the Understudy Eevee (S110) |

**Kept:**
- the gyms and their puzzles;
- Saltmere's audience people;
- the relics;
- route trainers and items;
- the side quests that still fit;
- the familiar-faces cameos (to be checked against the new story).

---

## Questions for Gemini (answer in the script's header)
Answered 2026-12-15 in `story/50_REBOOT_SCRIPT_CH1.md`'s header (Gemini).

1. **The opening.** Keep the Dovetail arrival (109/110, minus Voss and the scanner): you arrive in Ferrow to start
   the circuit, and Reid and Mina meet you on the pier. Or start in Ferrow as a local?
2. **Mina's art.** Who draws her, and can she use a stock child sprite until then?
3. **Commander Hollis.** Is he a new face, or does he take over the current story's Chancellor Hollis art (which is
   retired with the old story)?
4. **Dr. Solis's gender.** The trainer class says Unknown until you say.
5. **The field medic and Roman's Ch4 cameo:** which Lumen map and tiles?
6. **The sea cave's exits** land you on the two mouth tiles (146: 53/54, 60) facing up. Land one tile south (61),
   facing down, so you step off the event.
