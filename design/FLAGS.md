# FLAGS — Story Game Switches & Variables Registry (101–300)

> Owner: Story lead. Range per SPINE: **Switches 101–300, Variables 101–300 = story.** Gym puzzles use **301–400** (World lead). Core state is never stored here.
> **What goes here:** *event/world state*, meaning things map events need on page conditions (a map's look, an NPC's presence, a scene already played).
> **What does NOT go here:** player **choices, Bonds, Standing, Resonance, game overs and endings**. Those live in Core save data (`Prismfall.state.narrative`, SYSTEMS.md §8) under keys owned by `design/NARRATIVE_KEYS.md`. Events read them with `pf_choice(:key)`, `pf_bond(:ID)`, `pf_cond("…")`. Never mirror a choice into a switch by hand. If a mirror is ever needed for an event page, add it in the "Core-written mirrors" block below, written by Core only.
> Naming: `S###` switch, `V###` variable. "Set by" is where the story sets it. Reserved gaps are deliberate, so append inside each block.
> **Revision 14 (Saltmere is now Chapter 2 / Gym 1, Briarwick Chapter 3 / Gym 2):** IDs and names never change, so some names carry their old chapter prefix. `CH2_*` switches (S106, S107) are **Chapter 3, Briarwick**, and `CH3_*` switches (S108–S110) are **Chapter 2, Saltmere**. Only the descriptions below changed. Gym puzzle blocks follow the building, not the gym number: 305–309 = the Loomhouse (Gym 2), 310–314 = the Pell Playhouse (Gym 1) (GYM_PUZZLES §1).

## Variables (V101–V143 used, V150–V153 the story reboot's Act I steps, the rest of V144–V300 reserved)

| ID | Name | Values / meaning | Set by |
|---|---|---|---|
| V101 | STORY_ACT | 0 = Prologue, 1–5 = Act, 6 = post-game | Story state (the act's END OF ACT card plays before it moves on; there is no act-opening card) |
| V102 | STORY_CHAPTER | 0 = Prologue, 1–21 = chapter (2 = Saltmere "Curtain Call", 3 = Briarwick "The Weaver's Debt"), 22 = epilogue, 23 = post-game | Chapter openers / closers; setting it plays that chapter's opening card once a save (Cutscenes 020, `pf_chapter_card`) (2 at the Ch1 cutscene, 3 at Saltmere's North Gate, 4 at Briarwick's charcoal child) |
| V103 | FESTIVAL_DAY | 0–7 (Ch20–21 scene day; Core's `festival_stage` tracks the bracket separately) | Crownhaven day transitions |
| V104 | LOWLIGHT_STATE | 0 = intact, 1 = Shattered (608 replaces 181), 2 = spreading (Act IV), 3 = healed (Homecoming) | Ch5, Act IV opener, ending |
| V105 | BRIARWICK_GLASSWOOD | 0 = edge, 1 = receded (Matriarch beaten; the Windfall Row forest-road cordon lifts), 2 = at the looms (Act IV), 3 = gone | Ch3, Act IV, ending |
| V106 | VERDANCE_BLOOM | 0 = normal, 1 = runaway (Ch10 arrival), 2 = tamed (Juno confirmed), 3 = autumn (Homecoming) | Ch10, ending |
| V107 | RIMEHOLT_STATE | 0 = frozen, 1 = Thaw (lower town sunk), 2 = rebuilding (epilogue). On a new save Core 053 `sync_world` moves this, V109 and V122 with the chapters | Ch11, epilogue |
| V108 | EBB_STATE | 0 = two-way, 1 = stuttering, 2 = stopped (Ch4 night), 3 = restored (Ebbmouth Strike) | Ch4, Ch11 transit |
| V109 | DUNEHOLT_WELL | 0 = sinking, 1 = dry (Act IV), 2 = refilling (Groudon calmed) | Ch6, Ch14 transit |
| V110 | CINDERVAULT_STATE | 0 = normal, 1 = ashen (vented), 2 = overdrawn (dampers) | Ch8 (per choice result) |
| V111 | NADIR_STATE | 0 = normal, 1 = Mandate checkpoints, 2 = Purge, 3 = independent | Ch9, Ch16, Ch17 |
| V112 | GLOAMING_DUSK | 0 = local, 1 = spreading south (Act V), 2 = night sky (Homecoming) | Act V opener, ending |
| V113 | ROWAN_STATUS | 0 = free (Warden), 1 = Meridian custody, 2 = tribunal, 3 = escaped / Lantern Hollow, 4 = at the Festival, 5 = reunited with Elin, 6 = drowned in the Fault (`:ch13_fault == :marchetti`) | Ch9, Ch13, Ch14, Ch20, ending |
| V114 | KESTREL_STAGE | 0 = intro, 1 = hunting the Mourner, 2 = Meridian-sponsored, 3 = post-Gravenmoor, 4 = Festival entrant, 5 = resolved | K1–K8 aftermaths |
| V115 | LARCH_STATUS | 0 = Tidewatch, 1 = in Skyreach, 2 = fugitive (Cragholm), 3 = at the Festival | Ch12, Ch14, Ch20 |
| V116 | VALEN_STATUS | 0 = Sovereign, 1 = dying (post-ceremony), 2 = dead | Ch20, Ch21 |
| V117 | ENGINE_WEAKPOINTS | 0–6 count (telemetry sabotaged, Zekrom freed, governor, grid cut, comms, schematics) for staging lines. Endings read Core keys, not this | Recomputed by Core helper before Ch21 (story mirror) |
| V118 | WARDENS_RELEASED | 0–18 during the Arceus battle staging (Core owns consent logic) | Ch21 battle script |
| V119 | INTERLUDE_ACTIVE | 0 = none, 1 = Kestrel "Lamplight", 2 = Rowan "Bride Tree", 3 = Kestrel "Dead Letters", 4 = Wenlow "Clear Air", 5 = Valen "The Last Night" | Interlude start/end (party swap scripts read it) |
| V120 | UNDERSTUDY_FORM | 0 = Eevee, 1–8 = Eeveelution (for Vesper's line) | Evolution hook / Ch20 |
| V121 | ZYGARDE_CELLS_STORY | Story-placed cells collected (side quest) | Cell events |
| V122–V140 | (reserved: per-chapter scene step counters, one per chapter as needed) | | |

## Switches: progression milestones (S101–S160)

| ID | Name | Meaning |
|---|---|---|
| S101 | PRO_FERRY_DONE | Prologue deck scene finished |
| S102 | PRO_SCANNED_NULL | Dock scan played (customs gate NPC changes) |
| S103 | CH1_STARTER_GOT | Starter received |
| S104 | CH1_K1_DONE | K1 fought |
| S105 | CH1_ORCHARD_DONE | Glassed Orchard tutorial cleared |
| S106 | CH2_THISTLE_DONE | Thistle admin battle at Briarwick's pylon (Ch3) |
| S107 | CH2_MATRIARCH_DONE | Glass Matriarch boss cleared (Ch3, after Gym 2) |
| S108 | CH3_PAGEANT_DONE | Mourner's Saltmere pageant scene (Ch2, after Gym 1; opens the North Gate) |
| S109 | CH3_J1_DONE | J1 on Saltmere's promenade green (Ch2, before Gym 1) |
| S110 | CH3_UNDERSTUDY_GOT | Gift Eevee "Understudy" received (Ch2, right after Gym 1) |
| S111 | CH4_K2_DONE | K2 |
| S112 | CH4_TEO_MET | Teo admin battle |
| S113 | CH5_GALA_DONE | Gala and raid finished |
| S114 | CH5_SHATTER | Lowlight Shattered (see V104) |
| S115 | CH5_MANDATE | Mandate granted (Directorate checkpoint NPCs appear realm-wide) |
| S116 | CH6_OSSUARY_DONE | Unown ruins / murals |
| S117 | CH6_K3_DONE | K3 |
| S118 | CH7_J2_DONE | J2 |
| S119 | CH7_WICK_DONE | Wick met (battle or talk) |
| S120 | CH8_CALDERA_DONE | Caldera Crisis resolved (V110 holds the result) |
| S121 | CH8_WAR_DRUMS | Ashkaar closed the eastern passes (Ashkaar NPC dialogue swaps) |
| S122 | CH9_K4_DONE | K4 (Ironreach Open final) |
| S123 | CH9_CONCLAVE_DONE | Conclave attack finished |
| S124 | CH9_MOURNER_UNMASKED | Rowan unmasked (realm-wide NPC gossip swaps) |
| S125 | CH10_JUNO_WARDEN | Juno confirmed. Verdance gym open as J3 |
| S126 | CH10_ROYAL_CHASE_OPEN | Royal Chase (Safari) opened |
| S127 | CH10_LOYAL_THREE_DONE | Bride Grove boss sequence cleared |
| S128 | CH11_THAW | The Thaw happened |
| S129 | CH11_KYOGRE_DONE | Kyogre boss cleared |
| S130 | CH11_EBB_STRIKE | Ebbmouth Strike scene played |
| S131 | CH12_LARCH_PAPERS | Broadcast happened (NPCs reference it) |
| S132 | CH12_GALE_RAID | Gale Post raided |
| S133 | CH12_K5_DONE | K5 |
| S134 | CH13_ANTUMBRA_ENTERED | Crossed the Glass |
| S135 | CH13_MINDSCAPE_DONE | Mindscape scene played |
| S136 | CH13_TRIBUNAL_DONE | Tribunal finished |
| S137 | CH13_FAULT | **The Fault.** South coast drained, encounter version 1 from Act IV |
| S138 | CH14_TELEMETRY_SCENE | Larch dismantled the badge case |
| S139 | CH14_RAID_DONE | Cragholm raid finished |
| S140 | CH14_GROUDON_DONE | Groudon boss cleared |
| S141 | CH15_ECHO_DONE | Cathedral AF 290 echo played |
| S142 | CH15_K6_DONE | K6 |
| S143 | CH15_GIRATINA_DONE | Reverse Depths boss cleared |
| S144 | CH16_BLUEPRINTS_GOT | Arbiter Blueprints obtained |
| S145 | CH16_ZEKROM_DONE | Zekrom freed (story event; Core key `ZEKROM_FREED` is authoritative) |
| S146 | CH16_PURGE_BEGUN | Sump Purge underway (Nadir maps → Purge state) |
| S147 | CH17_AURELIA_DONE | Sun Court sequence finished |
| S148 | CH17_SHARD_NAMED | The PC knows what they carry (dialogue swaps everywhere) |
| S149 | CH17_NADIR_INDEPENDENT | Nadir independence proclaimed |
| S150 | CH18_PECHARUNT_DONE | Lightless Deep boss cleared (Sweetrot vendors wake) |
| S151 | CH18_HYMN_GOT | Full Hymn received |
| S152 | CH18_K7_DONE | K7 |
| S153 | CH19_OATH_SPOKEN | Sigrun's trial oath given |
| S154 | CH19_RESHIRAM_DONE | Reshiram boss cleared |
| S155 | CH20_VEIL_GATE_OPEN | Champions arrived (cameo NPCs appear in Crownhaven) |
| S156 | CH20_CEREMONY_DONE | Opening ceremony and vision |
| S157 | CH20_MASQUES_DONE | Night of Masques played |
| S158 | CH20_AUDIENCE_DONE | Valen's audience played |
| S159 | CH21_FINALE_DONE | Arceus battle finished. Ending sequence running |
| S160 | POSTGAME | Post-game unlocked (Spire, Warden's Gauntlet, Distortion Core) |

## Switches: world/NPC presence and side content (S161–S220)

| ID | Name | Meaning |
|---|---|---|
| S161 | LARCH_AT_TIDEWATCH | Larch NPC present at Ferrow's Landing (off after Ch12) |
| S162 | EDDA_SMUGGLER | Edda's smuggler boat available (from Ch5 aftermath) |
| S163 | HESPER_WARM | Hesper sends care packages (after Ch15) |
| S164 | DEX_SHRINE | Lowlight shrine event (Act II on) |
| S165 | THORNGUARD_HEARTGARDEN | Thornguard occupy the Heartgarden (Ch10, before confirmation) |
| S166 | THORNGUARD_GLOAMING | Thornguard checkpoint at Gloamwood Verge (Act V, cleared by Celestine) |
| S167 | DOMINAR_LEGIONS | Ashkaar legions camp at Wyrmrest |
| S168 | ISENMAR_MARTIAL_LAW | Isenmar refugee NPCs in Elowen and Cragholm |
| S169 | LANTERN_THEATRE_SHUT | Saltmere theatre closed (Act III–IV) |
| S170 | GLOAMING_DISGUISED_CELESTINE | Ch3 old-woman NPC at Briarwick's Loyal Three shrine (off once Tamsin's badge is won) |
| S171 | HOLLOW_SANCTUARY_OPEN | Branch map 698 entrance visible (set when Core's Standing check passes at Ch10 start) |
| S172 | BLACK_SITE_OPEN | Branch map 699 entrance visible |
| S173 | ACCORD_ARCHIVE_OPEN | Branch map 838 entrance visible |
| S174 | DOCTORS_CELL_QUEST | "The Doctor's Cell" side quest active (Ch11–13) |
| S175 | LITTLE_OWL_QUEST | Ilsa's "Little Owl" quest active (Ch13–20) |
| S176 | THISTLEDOWN_CLEARED | Haunted manor completed (Ch3, on the Weavers' Road) |
| S177 | EEVEE_OCTAVE_DONE | Eeveelution gauntlet cleared (set by the Trials quest `CR_OCTAVE` on the win; SPINE Rev 19) |
| S178 | VANE_HALL_DONE | Vane Hall sequence completed |
| S179 | WENLOW_ALIVE | Retired 2026-12-25: nothing ever set it. Wenlow's Mirefen page goes by S146 alone (REVIEW 50, 53); the number is free |
| S180 | TYPE_NULL_GIFT | Black Site Type: Null *promised* (NULL CRADLE KEY); collected in the postgame `PG_TYPENULL` chain, since no main-story legendary captures or gifts are allowed |
| S181–S220 | (reserved: per-Warden post-gym side-arc steps, two per Warden = 36, plus 4 spare) | |

## Switches: Core-written mirrors (S221–S260), events read-only

Core writes these from NARRATIVE_KEYS only if an event page condition needs one. The story team adds a row on request, and Narrative Systems confirms the key.

| ID | Mirrors | Why an event needs it |
|---|---|---|
| S221 | Teo alive (`TEO_SAVED`) | Teo NPC pages in Ebbmouth / Lantern Hollow / Festival |
| S222 | Corvin freed (`CORVIN_FREED`) | Corvin vs Wenlow at Cragholm hospital |
| S223 | Ogerpon trusted (`OGERPON_TRUSTED`) | Ogerpon follower / Festival presence |
| S224 | Marchetti turned (`MARCHETTI_TURNED`) | Hijack staging |
| S225 | Magnus kept faith (`MAGNUS_KEPT_FAITH`) | Magnus NPC location in Act V |
| S226 | Dominar swayed (`DOMINAR_SWAYED`) | Legion NPCs at Crownhaven vs gone |
| S227 | Ilsa reconciled (`ILSA_RECONCILED`) | Sanctum door scene |
| S228 | Kestrel redeemed (Narrative Systems' Kestrel state) | SF/hijack staging |
| S229–S260 | (reserved) | |

## Switches: endings and post-game (S261–S300)

| ID | Name | Meaning |
|---|---|---|
| S261 | ENDING_PLAYING | Ending sequence active (blocks menus) |
| S262 | EPILOGUE_DONE | Epilogue slides finished. Post-game map states apply |
| S263 | PG_HOMECOMING_WORLD | Post-game world uses Homecoming map states (fields fading, the Fixed awake). Set from Core's ending ID |
| S264 | PG_VIGIL_WORLD | Post-game uses Long Vigil / Borrowed Crown map states |
| S265 | PG_RUIN_WORLD | Ruin Route aftermath states |
| S266 | PG_SPIRE_OPEN | Concordance Spire (Battle Tower) open. S266 and S268: on a new save, from the credits (Core 053 `sync_world`) |
| S267 | PG_GAUNTLET_OPEN | Warden's Gauntlet open |
| S268 | PG_DISTORTION_OPEN | Distortion Core (910) open |
| S269 | PG_CONCORD_ZERO | Quent's post-game arc started |
| S270 | PG_LEGENDS_BOARD_OPEN | Larch's Registry open (post-game legendary network; `story/41_SCRIPT_POSTGAME.md`) |
| S271–S278 | PG_T1_* | Tier 1 clears: Meloetta, Ogerpon, Pecharunt, Regis, Lakes, Type: Null, Kubfu, Roamers |
| S279 | PG_TIER2_RIFTS_OPEN | ≥ 4 Tier-1 clears + S268 |
| S280–S284 | PG_T2_* | Tier 2 clears: UBs, Tapus, Ruin Quartet, Paradox, Calyrex |
| S285 | PG_TIER3_APEX_OPEN | Tier-2 keystones + S267 |
| S286–S293 | PG_T3_* | Tier 3 apex captures |
| S294 | PG_ARCEUS_CONVERGENCE_DONE | The 18-Plate Convergence (non-Ruin endings only) |
| S295–S300 | (reserved) | |

---

## Narrative keys, game overs and endings

**Superseded:** the crosswalk that used to sit here has been adopted and finalized by Narrative Systems. The single source is **`design/NARRATIVE_KEYS.md`**:
- Choice keys are lowercase symbols (`:ch9_teo_sable`, `:war_climax`), §4 and §4.3.
- Derived flags keep their uppercase names (`TEO_SAVED`, `WAR_STOPPED`), §5.
- Game overs are `GO_<NAME>` (23 canonical plus 2 Ruin-only), §9. "Encore" was cut. `GO_WEATHER` and `GO_STAY_OUT` were added.
- Endings: 1 Good, 1 Bad, 6 Grey, 2 Ruin, §12.

Story-side proposals still waiting on Narrative Systems: `:ch20_colors` (the PC's delegation colors, flavor) and `:ch21_boon` (the Blessed's one decree in the Good ending). Both are described in `story/14_WAR_AND_BLESSING.md`.

## Additions since the first registry (Revisions 4–6)

| ID | Name | Meaning |
|---|---|---|
| V122 | WAR_STATE | 0 = tension, 1 = passes closed (Ch8), 2 = war declared (Ch11), 3 = Siege of Skaldfast (Ch15), 4 = Battle of the Glass Dunes fought (Ch19), 5 = Peace of Plates (Festival), 6 = settled (ending) |
| V123 | CAMEO_QUESTS_DONE | Count of sister-game sidequests completed (0–8) for NPC chatter |
| S181 | CAMEO_SHELLY_DONE | "Lost in the Gossamer" complete (Ch3, after Gym 2) |
| S182 | (retired 2026-12-06; was CAMEO_VENAM_DONE) | not set by anything; do not reuse |
| S183 | CAMEO_GARRET_DONE | "Two Lucarios" complete |
| S184 | (retired 2026-12-06; was CAMEO_MELIA_DONE) | not set by anything; do not reuse |
| S185 | (retired 2026-12-06; was CAMEO_ALEXANDRA_DONE) | not set by anything; do not reuse |
| S186 | CAMEO_AMARIA_TITANIA_DONE | "Deliverer" complete |
| S187 | CAMEO_SHIV_DONE | "Dreamwalker" complete |
| S188 | CAMEO_LIN_DONE | Lin superboss beaten (post-game) |
| S189 | CAMEO_NOVA_DONE | Nova fought (Ruin Route) |
| S190 | VESPER_MET_SALTMERE | Eevee Octave first meeting (Ch2) |
| S191 | VESPER_MET_LUCENT | Eevee Octave second meeting (Ch13). SPINE Rev 19: the gauntlet no longer needs S190/S191; it opens when all eight singers are helped (Trials state `octave_ready`) |
| S192 | WAR_CUTSCENE_SEEN | WAR-1 has played (enables skip and theater replay) |
| S193 | RUIN_ROUTE_ACTIVE | Event-page mirror of Core's `ruin_route` (Full Act V Ruin Route, Core-written, read-only) |
| S194 | RUIN_ACT4_ACTIVE | Event-page mirror of Core's `ruin_act4` (Altered Act IV: The Hollow Mask, Core-written, read-only) |
| S195 | REBOOT_ACT1 | The story reboot's Act I plays on this save (`053_StoryReboot.rb`): "RB " events run, the old Act I events in `Prismfall::Reboot::RETIRED` are left off their maps. On for every new game since 2026-12-22 (`NEW_GAME`). Off: the old Act I, only on saves begun before that |
| S229 | Mirror: Rowan alive (`ROWAN_ALIVE`) | Rowan vs Teo/Thistle NPC pages in Acts IV–V (Core-written) |
| S230 | Mirror: war outcome is a victory for Ashkaar | Banner events at Skaldfast and the Festival pavilions (Core-written) |
| S231 | Mirror: war outcome is a victory for Isenmar | Banner events over the Ashkaar Siege Camp (924) and the Festival pavilions (Core-written) |
| S232 | Mirror: `WAR_BOTH_BROKEN` | Empty pavilions for both kingdoms |

S181–S195 use part of the block previously reserved for per-Warden side-arc steps; S196–S220 remain reserved for those. V122–V123 use two of the reserved chapter counters.

## Chapter step counters (story editor, 2026-11-21; scripts `23_SCRIPT_CH4.md` to `26_SCRIPT_CH7.md`)

From the V122–V140 block reserved for per-chapter scene counters. Events page on `>=`, so a value means "this step and everything before it has played".

| ID | Name | Values |
|---|---|---|
| V124 | CH4_STEP | 0 = on the Hoar Road · 1 = K2 fought on Gullcry Cliffs (with S111) · 2 = met Marisol at the eel stall (comedy scene) · 3 = the strike vote on the Mill Quay (Teo met by day) · 4 = **the Night the Ebb Stopped** played (with S112; V108 goes 1 → 2 → 1 during it) · 5 = the morning after (the quay shows the `:ch4_teo` consequence; the gym opens) · 6 = Gym 3 won · 7 = Larch's confession and Hesper's letter (Chapter 4 closed: the towpath gate east to 580 opens, V102 = 5) |
| V125 | CH5_STEP | 0 = leaving Ebbmouth · 1 = Juno's letter read at Brassfall · 2 = Juno rejoined at the Four Ways on Wallshadow Row · 3 = through Lumen West Gate (GALA INVITATION) · 4 = met Dex on the Lowlight stairs · 5 = the Lowlight blackout fixed (Circuit Gym opens) · 6 = Gym 4 won (the Spire's Gala door opens) · 7 = the Gala started · 8 = the raid: into the service lifts (951) · 9 = the Shatter and the Electivire boss done (with S113, S114; V104 = 1, 608 replaces 181) · 10 = the Lowlight aftermath with Valen done · 11 = testimony given (`:ch5_lowlight_testimony`; S115 with the broadcast) · 12 = Larch's 3 a.m. scene in the vault · 13 = Interlude I done (V101 = 2, V102 = 6) |
| V126 | CH6_STEP | 0 = leaving Lumen · 1 = the Lowlight at dawn (Dex's glass warms; Rook's "Off Camera" and "Sanitation Order", pfm flags `:ch6_off_camera` / `:ch6_sanitation` and `:ch6_lowlight_memorial`, all inside 0; Juno's goodbye) · 2 = the Mandate checkpoint on the Mainline · 3 = arrived at Duneholt's Sandgate · 4 = the deep-works and `:ch6_drillsite` · 5 = Gym 5 won · 6 = the Ossuary door (Sahar's confession) · 7 = the murals (with S116) · 8 = K3 (with S117) · 9 = Juno's letter (chapter closed, V102 = 7) |
| V127 | CH7_STEP | 0 = east on the Marrow Road · 1 = down the Gutterfall (the first descent into Nadir) · 2 = the Infirmary and the Quiet Ward (Wenlow's introductions) · 3 = J2 and the ledger (with S118) · 4 = Wick at the Weeping Fen (with S119) · 5 = Gym 6 won · 6 = the Ward Night · 7 = chapter closed (V102 = 8) |
| V129 | CH8_STEP | 0 = down Leechman's Walk · 1 = Lake Sallow / Scaldwater · 2 = the Pyre Road oath · 3 = Cindervault, "The Hug" · 4 = Hearthguild Hall (envoys, Sigrun) · 5 = Gym 7 won · 6 = the Caldera Crisis (S120, V110) · 7 = the Light Stone · 8 = chestnuts (the slip) · 9 = the herald (S121, V122 = 1) · 10 = chapter closed (`story/29_SCRIPT_CH8.md`) |
| V130 | CH9_STEP | 0 = leaving Cindervault · 1 = Larch's goodbye on the Ashmarch · 2 = down the Long Drop into Ironreach · 3 = the Conclave opens (the roll-call) · 4 = the Open sign-up ("The Bracket") · 5 = K4 won (with S122) · 6 = Gym 8 won (Fly) · 7 = the vote and the attack (the Sable + Brisk tag battle) · 8 = the Mourner unmasked (with S124) · 9 = `:ch9_teo_sable` made · 10 = the aftermath (Rowan led away; S123, V113 = 1, V111 = 1) · 11 = Valen's "Come to Verdance" · 12 = Interlude II done (V101 = 3, V102 = 10) |
| V131 | CH10_STEP | 0 = the Act III opener (Ironreach) · 1 = the Lift Road branch (Black Site / Hollow Sanctuary / refugees) · 2 = Kestrel at the Lift's top station · 3 = arrived in Verdance (S165, V106 = 1) · 4 = the testament (Juno named; the ring) · 5 = the Bride Tree with Juno · 6 = into the Bride Grove · 7 = the Loyal Three done (S127) · 8 = the Plate accepts Juno (S125, V106 = 2, S165 off) · 9 = Gym 9 won (J3) · 10 = Juno's first act and `:ch10_succession_stance` · 11 = the Royal Chase opened (S126) and the Queen's garden · 12 = "Dear Uncle Rowan" (chapter closed, V102 = 11) |
| V132 | CH11_STEP | 0 = leaving Verdance · 1 = `:war_warning` made on Frostfang Pass · 2 = through Rimeholt's Icewall Gate · 3 = "Toes" (Anja meets Juno; the gym opens) · 4 = Gym 10 won · 5 = the Thaw (S128, V107 = 1; the partner battle) · 6 = Kyogre (S129) · 7 = `:ch11_anja` made in the Thane's Seat · 8 = the third day: war declared (V122 = 2), the column leaves · 9 = the Ebbmouth Strike (S130, V108 = 3) · 10 = Anchorhold, "LARCH SPEAKS TONIGHT" (chapter closed; V102 = 12) (`story/30_SCRIPT_CH11.md`) |
| V133 | CH12_STEP | 0 = aboard the mail-ship · 1 = moored on the Tetherline · 2 = up the Cloudstair into the Mast Ward (the curfew) · 3 = the Gale Post Hall: Larch and Odessa · 4 = "Flight Safety" (the gym opens) · 5 = Gym 11 won · 6 = the Larch Papers broadcast (S131) · 7 = the raid: the bomb, Marchetti, Larch away, the Fellowship SUSPENDED (S132) · 8 = K5 and `:ch12_letter` (S133, V114 = 2) · 9 = Interlude III done (V119 3 → 0) · 10 = Conductors' Causeway, the late reflection (chapter closed; V102 = 13) (`story/31_SCRIPT_CH12.md`) |
| V134 | CH13_STEP | 0 = on Conductors' Causeway · 1 = Kingsmead and the Glassfall Scar · 2 = Mirror Mere: Dask's rule · 3 = across the Threshold (S134) · 4 = Lucent: Ilsa, "Thinking Loudly" (the gym opens) · 5 = Gym 12 won · 6 = the Mindscape (S135) · 7 = Juno and the Ralts · 8 = the tribunal (S136) · 9 = the Fault (S137) · 10 = dawn: the Secret Articles (Act III closed; V101 = 4, V102 = 14) (`story/32_SCRIPT_CH13.md`) |
| V135 | CH14_STEP | 0 = on Yesterday's Road · 1 = through the Grave Glass (Vigil) · 2 = Cragholm: "Sit down" · 3 = the deep seams (Larch's warning) · 4 = day two: Anja's column and the meal · 5 = Bastian's account · 6 = "Selectively" (the gym opens) · 7 = Gym 13 won · 8 = the Ring-Day · 9 = the badge case (S138) · 10 = the raid done (S139) · 11 = Duneholt: Kassan and the Lease · 12 = Groudon (S140, V109 = 2) · 13 = Hindmoor: the sponsor ship (chapter closed; V102 = 15) (`story/33_SCRIPT_CH14.md`) |
| V136 | CH15_STEP | 0 = Duneholt: Marisol's sledges · 1 = the convoy through · 2 = Vigil: the Siege news · 3 = Gravenmoor: Dask and Ysolde · 4 = Vane Hall walked · 5 = Gym 14 won · 6 = the Cathedral echo (S141) · 7 = K6 (S142; V114 = 3) · 8 = Morwen's Ring · 9 = the prisoner · 10 = the Barrow of the Wardens · 11 = Giratina (S143) · 12 = the Hush (chapter closed; V102 = 16) (`story/34_SCRIPT_CH15.md`) |
| V137 | CH16_STEP | 0 = on the Slag Mesa · 1 = Cogsworth: the Unity Rally · 2 = Rook in the canteen (`:ch16_rook`) · 3 = Gym 15 won · 4 = the casting floor won · 5 = the blueprints (S144) · 6 = Zekrom freed (S145) · 7 = Magnus (`:ch16_magnus`) · 8 = Operation Clear Air (S146) · 9 = Interlude IV (V119 4 → 0) · 10 = the supply-lift at dawn (chapter closed; V102 = 17) (`story/35_SCRIPT_CH16.md`) |
| V138 | CH17_STEP | 0 = the Drowned Road · 1 = Underveil's barricades · 2 = Nyx in the Moon Market · 3 = independence (S149, V111 = 3) · 4 = Gym 16 won · 5 = Nyx's bargain and confession · 6 = the Archive (branch) · 7 = the dive · 8 = the Sun Court: the cradle (S148) · 9 = Voss's offer · 10 = the cradle taken (S147) · 11 = Ysolde's lanterns · 12 = Brann's confession · 13 = the docks: END OF ACT IV (V101 = 5; V102 = 18) (`story/36_SCRIPT_CH17.md`) |
| V139 | CH18_STEP | 0 = the Throat · 1 = the Lightless Deep: the first thrall · 2 = Pecharunt (S150) · 3 = the Gloamwood Verge: Celestine · 4 = Gloaming · 5 = the envoys (`:war_legend`) · 6 = Gym 17 won · 7 = the Hymn (S151) · 8 = K7 (S152; V114 = 4) · 9 = Kestrel leaves (chapter closed; V102 = 19) (`story/37_SCRIPT_CH18.md`) |
| V140 | CH19_STEP | 0 = the Truce Road · 1 = Wyrmrest's gate · 2 = "Weighed" · 3 = the oath (S153) · 4 = the word from the front, the night flight · 5 = the Dry Tide at dawn (`:war_climax`) · 6 = the lines and the partner battle · 7 = the beam clash (WAR-1; S154 if a legend fought) · 8 = the truce · 9 = the Dominar (`:ch19_dominar`), the armistice (`:war_terms`) · 10 = Wyrmrest again (Reshiram on `:neither`; S154) · 11 = Gym 18 won · 12 = the Rainbow Scar and the Pilgrim Road · 13 = Crownhaven's gate (chapter closed; V102 = 20) (`story/38_SCRIPT_CH19.md`) |
| V141 | CH20_STEP | (the Festival day itself is `Prismfall::Festival::Draw.day`) 0 = Day 0 arrival · 1 = the draw (`:ch20_colors`) · 2 = Day 1 the ceremony and the vision (S156) · 3 = Day 2 R16 · 4 = the garden court · 5 = Day 3 exhibitions and Okoro (`:ch20_envoy`) · 6 = Day 4 QF · 7 = Day 5 Corvin · 8 = the Night of Masques (S157) · 9 = Calla (`:ch20_calla`) · 10 = Valen's audience (`:ch20_audience`; S158) · 11 = Little Owl · 12 = Interlude V (V119 5 → 0) · 13 = Day 6 SF (K8; V114 = 5) · 14 = Morwen's letter · 15 = the eve of the Final (chapter closed; V102 = 21) (`story/39_SCRIPT_CH20.md`) |
| V142 | CH21_STEP | 0 = dawn · 1 = the Final won · 2 = the Coronation (`:ch21_crown`) · 3 = the Hijack (`:ch21_hand`) · 4 = the allies move · 5 = the tag battle · 6 = the hijacker beaten (`:ch21_reach_kestrel` between bars) · 7 = Arceus descends (`:ch21_spare_voss`) · 8 = Valen holds the Ring · 9 = the True Finale won (S159) · 10 = Valen's death · 11 = Arceus speaks (`:ch21_final`) · 12 = the ending runs (`story/40_SCRIPT_CH21.md`) |
| V143 | PG_STEP | 0 = the morning after · 1 = the Registry opens (S270) · 2 = the lighthouse (Hesper) · 3 = Valen's memorial (Zygarde) · 4 = the Spire and the Gauntlet · 5 = Concord Zero begins (S269) (`story/41_SCRIPT_POSTGAME.md`) |
| V150 | RB_CH1_STEP | Story reboot (Rev 2.1) Chapter 1 scene step: the build sheet `design/REBOOT_ACT1_BUILD.md`. Reserved until the Act I layers land |
| V151 | RB_CH2_STEP | Story reboot Chapter 2 scene step (`mapgen/layouts/story_reboot_ch2.py`): 0 the Weavers' Road, 1 Tamsin's broods home (the Loomhouse and the forest-road cordons open), 2 Reid beaten at the gate, 3 Tessa's section (Interlude 6), 4 back in the lobby, 5 Gym 2 (053's badge hook) |
| V152 | RB_CH3_STEP | Story reboot Chapter 3 scene step (`mapgen/layouts/story_reboot_ch3.py`): 0 the Hoar Road, 1 the waystation night (Mila), 2 the dawn ridge beside Mila, 3 Marisol's pier dispute (the Tidelock opens), 4 Gym 3 (053's badge hook; V102 STORY_CHAPTER 4 with it) |
| V153 | RB_CH4_STEP | Story reboot Chapter 4 scene step (`mapgen/layouts/story_reboot_ch4.py`): 0 the Lock Road and Lumen (the Circuit Gym shut), 1 Harlan backstage (the gym opens), 2 Gym 4 (053's badge hook; the blackout waits on the Concourse), 3 the split chosen (`:ch4_lumen_split`; the vault, the night, the morning run on map flags `:rb_ch4_vault` / `:rb_ch4_square` / `:rb_ch4_night_over` / `:rb_ch4_reid_bench`), 4 the morning done: END OF ACT I, V101 2 and V102 5 |
| V154 | RB_CH5_STEP | Story reboot Chapter 5 scene step (`mapgen/layouts/story_reboot_ch5.py`): 0 Sunbleach Flats (Roman's wall), 1 Elector's Palace Mural III (Solis & Tessa), 2 Gym 5 Sahar (053's badge hook -> 3), 3 Ossuary Script Vault 625 (Unown & Solis proof), 4 Ch5 done (V102 = 6) |
| V155 | RB_CH6_STEP | Story reboot Chapter 6 scene step (`mapgen/layouts/story_reboot_ch6.py`): 0 Wormwood Lea (Juno J1), 1 Mirefen Infirmary (Corvin, Maren & Vex battle), 2 Mirefen strike choice (`:ch6_mirefen_strike`; optional Bone-Char Filter Towers `:sq_mirefen_filters_done`), 3 Gym 6 Corvin (053's badge hook -> 4, V102 = 7), 4 Ch6 done |
| V156 | RB_CH7_STEP | Story reboot Chapter 7 scene step (`mapgen/layouts/story_reboot_ch7.py`): 0 Cindervault Forge Gate (Brann vs Daro), 1 Gym 7 Brann (053's badge hook -> triggers Reid POV Interlude 7 on Ashmarch 660), 2 Reid POV done (V102 = 8) |
| V157 | RB_CH8_STEP | Story reboot Chapter 8 scene step (`mapgen/layouts/story_reboot_ch8.py`): 0 Ironreach Pit Arch (Kaito & Hollis), 1 Gym 8 Kaito (053's badge hook -> 2), 2 Ore-Bridge 635 night climax (`:ch8_reids_bridge`), 3 END OF ACT II (V101 = 3, V102 = 9) |
| V158 | RB_CH9_STEP | Story reboot Chapter 9 scene step (`mapgen/layouts/story_reboot_ch9.py`): 0 Rootdeep (Rook's Mandate & Rotom Catalog call), 1 Verdance two-front siege (`:ch9_siege`, Hollis or Roman), 2 Gym 9 Juno (053's badge hook -> 3, V102 = 10), 3 Ch9 done |
| V159 | RB_CH10_STEP | Story reboot Chapter 10 scene step (`mapgen/layouts/story_reboot_ch10.py`): 0 Whalebone Road standoff (Tessa split check & `:ch10_standoff`), 1 Gym 10 Anja (053's badge hook -> 2), 2 Ice Vault 308 (Kyogre & `:ch10_mila_split`), 3 Ch10 done (V102 = 11) |
| V160 | RB_CH11_STEP | Story reboot Chapter 11 scene step (`mapgen/layouts/story_reboot_ch11.py`): 0 Airship Windcutter 733 (Dr. Solis boarding battle), 1 Skyreach Gym / Mila POV Interlude 8 (Stormwatch Spire 744-746 vs Vex), 2 Gym 11 Odessa (053's badge hook -> 3, V102 = 12), 3 Ch11 done |
| V161 | RB_CH12_STEP | Story reboot Chapter 12 scene step (`mapgen/layouts/story_reboot_ch12.py`): 0 Lucent Gym 12 Ilsa (053's badge hook -> 1), 1 Palace of Glass Veiled Throne 349 (Orin vs Harlan & `:ch12_ruin_ponr`), 2 END OF ACT III (V101 = 4, V102 = 13) |
| V162 | RB_CH13_STEP | Story reboot Chapter 13 scene step (`mapgen/layouts/story_reboot_ch13.py`): 0 Cragholm Lift Galleries 363 (Bastian lifts), 1 Gym 13 Bastian (053's badge hook -> 2), 2 Darkglass Mine 785 (Ilana raid & Groudon `:GROUDON_UNDERSANDS`), 3 Ch13 done (V102 = 14); optional Dry Tide / Bone-Carters' Camp 930 White Banner (`:sq_bone_carters_banner_done`) |
| V163 | RB_CH14_STEP | Story reboot Chapter 14 scene step (`mapgen/layouts/story_reboot_ch14.py`): 0 Gravenmoor 380 / Lantern Hospice 384 (Ysolde; Octave #6 Gift Eevee + banked stones payoff on 380), 1 Gym 14 Ysolde (053's badge hook -> 2), 2 Giratina's Reverse Depths 806 (`:GIRATINA_DEPTHS`; Ruin Juno intercept), 3 Ch14 done (V102 = 15) |
| V164 | RB_CH15_STEP | Story reboot Chapter 15 scene step (`mapgen/layouts/story_reboot_ch15.py`): 0 Cogsworth 400 (Roman clash / Ruin Hollis+Roman tag), 1 Strade Works 405 (Playable POV #4 Roman Interlude 9 & computed `:ch15_roman_deal`), 2 Strade Works 403 (`:ZEKROM_ENGINE` + optional Hollis/Magnus tag if `:backs_orin`), 3 Gym 15 Magnus (053's badge hook -> 4, V102 = 16), 4 Ch15 done |
| V165 | RB_CH16_STEP | Story reboot Chapter 16 scene step (`mapgen/layouts/story_reboot_ch16.py`): 0 Underveil 420 (Maren/Nyx welcome or Ruin 4-Rival Gauntlet; Octave #7 Umbreon), 1 Drowned Cathedral 429 (Vex final stand), 2 Gym 16 Nyx (053's badge hook -> 3), 3 Underveil Gym 433: Brann's Mega Ring (`AS_FORGE_REMEMBERS`) & End-of-Act-IV Plates Lost Ledger check (`ignition?` -> `:GO_RB_CRUCIBLE_EARLY` on Canon), 4 END OF ACT IV (V101 = 5, V102 = 17) |
| V166 | RB_CH17_STEP | Story reboot Chapter 17 scene step (`mapgen/layouts/story_reboot_ch17.py`): 0 Gloaming 440 (Celestine Third Way Proof + Ilana final ambush w/ Reid/Mila partner or Ruin solo; Octave #8 Sylveon on 841), 1 Gym 17 Celestine (053's badge hook -> 2, V102 = 18), 2 Ch17 done |
| V167 | RB_CH18_STEP | Story reboot Chapter 18 scene step (`mapgen/layouts/story_reboot_ch18.py`): 0 Wyrmrest Gym 18 Sigrun (053's badge hook -> 1), 1 Wyrmscar Depths 865 (the runner on the causeway once, `:rb_ch18_wyrmscar_brief`; `:RESHIRAM_WYRMREST` -> Playable POV #5 Tessa Interlude 10 on 920; Ruin skips the war-front straight to 4 and Ch19), 2 Tessa on the Rimed Sands 920, 3 the battle (Astrid/Brann ceasefire OR `:ch18_front` gauntlet/`:GO_RB_WARFRONT`), 4 the fire that night (`:ch18_fire`; `:rb_ch18_fire_defied` if you pushed back), and in the morning V102 = 19. All one scene from 3 on |
| V168 | RB_CH19_STEP | Story reboot Chapter 19 scene step (`mapgen/layouts/story_reboot_ch19.py`): 0 Coronation Road 893 (Hollis honorable stand OR Ruin Alliance Gauntlet Hollis+Astrid & Juno), 1 Processional Plaza 495 (Harlan eve bench OR Ruin Harlan & Zygarde Complete) & Altar Stage 491 Festival R16, 2 QF, 3 SF, 4 Grand Final Harlan Lv 100, 5 Ch19 done (V102 = 20) |
| V169 | RB_CH20_STEP | Story reboot Chapter 20 scene step (`mapgen/layouts/story_reboot_ch20.py`): 0 Altar Stage 491 Canon Finale (Magnus sabotage payoff, Solis+Ilana 2v2, Orin `:ch20_seat` / `:GO_RB_GILDED_SEAT`, `:ARCEUS_FINALE`, 3 Canon Endings) OR Ruin Finale (Tessa+Mila, Reid+Roman, Orin, `:ARCEUS_FINALE`, Hollow Jewel Ending), 1 Finale cleared & Postgame Cap 100 unlocked (`:rb_finale_clear`) |
| V128 | SWEETROT_TAKEN | 0–3: Sweetrot offers accepted in Ch7 (the third acceptance is GO_SWEET_TOOTH; NARRATIVE_KEYS §10). Event state, not a choice |

Existing IDs these scripts set: S111 CH4_K2_DONE, S112 CH4_TEO_MET (the night), V108 EBB_STATE (1 stuttering from Ch4 arrival, 2 during the night, back to 1), V114 KESTREL_STAGE = 1 (K2), S113 CH5_GALA_DONE, S114 CH5_SHATTER, S115 CH5_MANDATE, V104 LOWLIGHT_STATE = 1, V119 INTERLUDE_ACTIVE = 1 then 0, S162 EDDA_SMUGGLER (Interlude I), S164 DEX_SHRINE (from Act II), S116 CH6_OSSUARY_DONE, S117 CH6_K3_DONE, S118 CH7_J2_DONE, S119 CH7_WICK_DONE. No new switches: choices stay in Core (`:ch4_kestrel_mourner`, `:ch4_teo`, `:ch5_lowlight_testimony`), and one-off scenes use self switches.

Chapters 9–10 (`27_SCRIPT_CH9.md`, `28_SCRIPT_CH10.md`) set these existing IDs: S122 CH9_K4_DONE, S123 CH9_CONCLAVE_DONE, S124 CH9_MOURNER_UNMASKED, V113 ROWAN_STATUS = 1, V111 NADIR_STATE = 1, V119 INTERLUDE_ACTIVE = 2 then 0 (Interlude II, Rowan), V101 STORY_ACT = 3, S165 THORNGUARD_HEARTGARDEN (on at arrival, off when the Plate accepts Juno), V106 VERDANCE_BLOOM = 1 then 2, S125 CH10_JUNO_WARDEN, S126 CH10_ROYAL_CHASE_OPEN, S127 CH10_LOYAL_THREE_DONE, S171 HOLLOW_SANCTUARY_OPEN or S172 BLACK_SITE_OPEN (the branch), S180 TYPE_NULL_GIFT (`:ch10_null == :take`). They read `:ch7_ward_night` (the long speech under the Bride Tree) and V345 (Gym 9's hedges, for J3's field stage). No new switches: the choices stay in Core (`:ch9_teo_sable`, `:ch9_rowan_words`, `:ch10_null`, `:ch10_ogre`, `:ch10_succession_stance`), and Ch9 applies the deferred Bond deltas of `:ch6_kestrel_rumor` and `:ch7_ledger` by hand at the unmasking (NARRATIVE_KEYS §4.2).

## Pointer rows: puzzle IDs the story touches (outside 101–300)

These IDs belong to the puzzle blocks (gyms 301–494, GYM_PUZZLES §1; dungeons 501–600, DUNGEON_PUZZLES §0). Their names
and owners live in **`mapgen/flags.yaml`**. They are listed here only because story scripts and story staging read them.
Story events never set them. **A switch and a variable with the same number are different objects** (S305 is not V305).

| ID | Name | Meaning | Owner / where |
|---|---|---|---|
| V305 | CANOPY_WEB_A | Gym 2, the Canopy (131): the bottom Joltik web. 0 = as built (slack), 1 = flipped. The gold Joltik (ledge 3) flips A and B | Loomhouse block (Tamsin); `mapgen/puzzles/canopy.py`, runtime `008_Puzzles_Webs.rb`; script `21_SCRIPT_CH3.md` Map 131 |
| V306 | CANOPY_WEB_B | The middle web, on both strands: the gold Joltik and the blue Joltik (west perch) each flip it | as V305 |
| V307 | CANOPY_WEB_C | The top web. The blue Joltik flips B and C. Solved = A 1, B 0, C 1 (spark both Joltik once each); Pim's reset sets all three to 0 | as V305 |
| V313 | STAGE_AUDIENCE | Gym 1, the Saltmere audience: Saltmere townsfolk met (each counts once) plus Saltmere Trial-board quests done. 0–6 → the Grand Stage starts at stage 1 (Opening Night), 7–13 → stage 2 (Encore), 14+ → stage 3 (Standing Ovation). Map 154's seats fill by it. From 7, your fans cheer for **your** side (your Pokémon bask in the applause), and at Standing Ovation the house cheers you, not Dorian (his troupe loses the bask; his Normal moves stay ×1.5). Pays $150 a head after the win | Playhouse block (Dorian); `plugins/Prismfall Puzzles/007_Puzzles_SaltmereCrowd.rb`, the townsfolk call `pfm_audience(:key)`; script `20_SCRIPT_CH0-2.md` Saltmere |
| S531 | D7_CURTAIN_1 | Dungeon D7, the Rimewood's Frost Loom (562): icicle curtain 1 broken. The left thread cracks curtains 1+2, the middle one 2+3, the right one 3. A thread refreezes any curtain on its line that's already broken | D7 block 531–535; `design/DUNGEON_PUZZLES.md` D7 |
| S532 | D7_CURTAIN_2 | Curtain 2 broken | as S531 |
| S533 | D7_CURTAIN_3 | Curtain 3 broken. All three = the trapper's cache (Snowball ×2) on the east side path. Unique answer: left + right | as S531 |

*Not in this list:* S305–S309 are the Loomhouse's switches (S305–S307 are the Upper Lofts cords α/brass/γ, S308
Granny's Knot), V309 is the Upper Lofts bridge, and 310–314 are the Playhouse backstage. See `mapgen/flags.yaml`.

## Map flags of the story reboot (Rev 2.1)
`PrismfallMaps.flags`, saved with the game:

| Flag | Meaning | Set by |
|---|---|---|
| `:tide_open` | Saltmere's dock scene has opened the sea cave (149) | `pf_tide_open!` (`plugins/Prismfall Core/051_Tide.rb`) |
| `:tide_low` | the tide is out, until the breakwater bench turns it; always out at night once open | `pf_tide_open!`, `pf_tide_wait` |
