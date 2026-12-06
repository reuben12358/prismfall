# Proposal: P0 Game Over System Overhaul (6 Pillars) & P1 Narration-to-Advanced-Animations Pass + Distinct `WARNING:` UI

- **Date:** 2026-12-06
- **From:** Gemini (per Reuben's direct creative mandate, 2026-12-06)
- **Target Owner:** Claude (`design/NARRATIVE_KEYS.md`, `plugins/Prismfall Core/012_Narrative_Data.rb`, `017_GameOver.rb`, `plugins/Prismfall Cutscenes/`, `mapgen/layouts/story_*.py`) + Gemini (art/windowskin/VFX/acting sprites + Gemini-owned `mapgen/layouts/*.py` parentheticals)
- **Ready Gemini UI Art (already triple-synced & pushed):**
  - `graphics/Windowskins/speech pf warning.png` (`96×48`, `exact2x`, hard alpha — obsidian-crimson frame with burnished crimson + hazard-amber bevel trim)
  - `graphics/Pictures/pf_warn_icon.png` (`32×32`, `exact2x`, hard alpha — crimson/gold diamond `!` emblem)
  - Live UI comparison mockup: `art/previews/285_warning_dialogue_ui_mockup.png`

---

## Part 1 [P1]: Eliminate Narrated "Background Events" → Real In-Engine Events & Advanced Animations (WARNING-Only Narration Law)

### Reuben's Mandate (Locked)
> No more narrated action/atmosphere dialogue boxes like `(she held out her hand...)` or `(the night was lowly dark and dim)`. Every single narrated action/atmosphere beat across the entire game must be converted into real **Pokémon Essentials in-engine events & Advanced Animations** (`SetMoveRoute`, acting charsets, emotes/balloons, screen tones/flashes, weather/fogs, camera pans, SE, `017_AdvancedAnimations.rb` pixel VFX).
>
> **The ONLY allowed narration box is `WARNING: <reason for warning>`**, styled visually distinct from regular character dialogue so the player unmistakably *feels* warned.

### Quantified Repo Audit (Full Scan of All 485 Maps & 20 `story_*.py` Files)
We ran an exhaustive audit across all `mapgen/specs/*.yaml`, `mapgen/layouts/story_*.py`, and `plugins/Prismfall Cutscenes/*.rb`:
- **`392` parenthetical narration boxes** across **`71` maps** (`mapgen/specs/*.yaml`)
- **`40` unvoiced stage-direction narration boxes** in `mapgen/layouts/story_*.py` (e.g., `story_early.py`: 22, `story_ch11.py`: 3, `story_ch4.py`: 2, `story_ch5.py`: 2, `story_ch9.py`: 2)
- **`0`** remaining parentheticals in `plugins/Prismfall Cutscenes/*.rb` (already clean!)

#### Highest-Priority Offenders & Split of Work
| Lane | Top Maps / Files | Sample Narrated Box to Replace | In-Engine Replacement |
| :---: | :--- | :--- | :--- |
| **Claude (`story_*.py`)** | `522` Glassed Orchard (16), `952` Plate Vault (12), `520` Ferrymen's Mile (11), `523` Hale Farmhouse (8), `131` Loomhouse Canopy (8), `154` Pell Auditorium (7), `548` Cocoonfall Hollow (7), `140` Saltmere (6), `580` Reedholms (6), `844` Lightless Deep (13), `926` Glass Dunes (12), `story_early.py` (22) | `(Biscuit hops off your head and into Wenna's apron pocket.)`, `(Dorian stands center stage in a single spotlight, cane raised...)`, `(A reed-cutter's punt slides out of the reeds...)`, `He leans on the rail...` | Real `MoveRoute` hops/approaches, spotlight picture/tone, `pf_pella_punt` sliding across water, `pbSEPlay`, balloons, and `017_AdvancedAnimations.rb` VFX — **zero narration boxes** |
| **Gemini (`mapgen/layouts/*.py`)** | `392/393/391` Gravenmoor Gym puzzles (88), `594` Wallshadow Row (20), `595` Coppice Ride (12), `590` Brassfall (10), `610` Copperdune (10), `848` Inverted Ward (7), `203` Duneholt Sandgate (6), `808` The Hush (6), `841` Gloamwood Verge (6) | `(The oak pew stands immovable...)`, `(The hazel-coppice gate is latched...)`, `(Gravity hums faintly backwards...)` | Convert object flavor/bump lines into brief tactile SE + shake/flash or NPC/signpost speech (never parenthetical prose!), and use `pf_warn(...)` only for true warnings! |

*(Gemini will handle converting all Gemini-owned `mapgen/layouts/*.py` parentheticals in a dedicated P1 cleanup pass once `pf_warn` is agreed!)*

### Recommended `pf_warn(reason)` Ruby Helper (Claude-Owned Core/Cutscenes)
Using Gemini's ready `Graphics/Windowskins/speech pf warning.png` (`96×48`) and `Graphics/Pictures/pf_warn_icon.png` (`32×32`) (see `art/previews/285_warning_dialogue_ui_mockup.png`):
```ruby
# Renders a visually distinct WARNING box: obsidian-crimson windowskin,
# amber "WARNING:" header, pale rose-white body, optional diamond "!" icon,
# subtle crimson screen pulse + warning chime SE.
def pf_warn(reason, se: "GUI sel buzzer")
  pbSEPlay(se, 80, 90) if se
  pbMessage(_INTL("\\w[speech pf warning]<c2=043C0828>WARNING:</c2> <c2=7FFF5294>{1}</c2>", reason))
end
```
*(Exact 15-bit BGR `<c2=...>` hex codes can be tuned in-engine for bright hazard amber `#FFBA42` header + crisp pale rose-white `#FFE0E0` body against `#180C12` background, plus optional `pf_warn_icon.png` sprite anchored at `(26, 298)` while the box is open!)*

---

## Part 2 [P0]: Complete 25-Game-Over Overhaul (Reuben's 6 Pillars)

### Reuben's Mandate (Locked)
No more 1-click "Choose Yes → instant Game Over" box-tickers just to fill a chapter quota! Every Game Over in Prismfall MUST satisfy one or more of these **6 Pillars**:
1. **Multi-Step Choice Chain** (Rejuvenation *"Holiday to Hoenn"* style — player actively doubles down across multiple escalating prompts).
2. **Showcased Consequence via Advanced Animation / Dialogue / Gameplay** BEFORE the Game Over lands — explicitly show *why* the choice is fatal/catastrophic (e.g., handing the crown to Aurelius plays out the full crown-seizure Advanced Animation before ending).
3. **Narrative Integrity (ZERO Box-Ticking Quota Filler!)** — every Game Over must make genuine story sense; cut or merge any arbitrary 1-click Game Over that exists only to pad the 23-slot Ledger count (since `Prismfall::Ledger.ruin_progress` already computes dynamically from `GAME_OVERS`!).
4. **Delayed / Seeded Game Over Path** — an earlier story decision puts you on a doomed branch that plays out across subsequent events and/or a **doomed confrontation fight** (e.g., Rejuvenation choosing to give up fighting → fighting Erin in a Game Over branch).
5. **A Few Deliberate Joke Game Overs** — where it's humorously obvious the choice is terrible, rewarded with a cheeky Advanced Animation payoff before the Game Over card.
6. **Additional Fitting Patterns** — explicit `pf_warn(...)` pre-gate before every non-joke irreversible trap; escalating timed/environmental sequences (`GO_OVERTIME`, `GO_THIN_ICE`) with visual map hazards & tension; clean checkpoint reload right before the branching point.

### Complete 25-Game-Over Redesign Matrix (`design/NARRATIVE_KEYS.md` §10)

| ID | Ch | Current Issue | Recommended Pillar(s) | Concrete Redesign Plan (Staging & Advanced Animation) |
| :--- | :---: | :--- | :--- | :--- |
| **`GO_HOMEWARD`** | P | Already 2-step, needs payoff | **Pillar 1 + 5 (Multi-Chain Joke)** | Classic *"Holiday to Hoenn"* 3-step comedic bail-out on Ferrow's pier: (1) "I changed my mind, take me back" → Edda laughs it off; (2) "Seriously, turn the boat around" → Edda warns you; (3) "Pay the return fare" → **Advanced Animation**: player boards the ferry, boat chugs off-screen south while Edda shrugs & waves, fading to a cheeky "Went Home" postcard epitaph! |
| **`GO_ORCHARD`** | 1 | 1-click Yes (now partly animated in `story_gameovers.py`) | **Pillar 1 + 2 + 6** | Add `pf_warn(...)` + 2nd confirm after Juno's fingertips start crystallizing (`"Her fingers are already turning to glass. Pull her through anyway?"`), then play full **Advanced Animation**: crystalline refraction wave sweeps across Juno AND the player's sprite, glass chimes shatter, screen freezes bright ice-blue before Game Over. |
| **`GO_CURTAIN_CALL`** | 3 | 1-click Yes | **Pillar 5 + 2 (Joke + Adv. Anim)** | Make it an unmistakably cheeky ghost-theatre joke: butler-ghost frantically shakes his head & waves arms (`MoveRoute` + sweat emote), Matriarch offers the spotlight twice; on Yes → **Advanced Animation**: red velvet stage curtains slam down, spotlight hits your sprite wearing a theatre mask taking a deep bow alongside the ghost troupe to ghostly applause! |
| **`GO_LIVE_WIRE`** | 5 | 1-click prompt | **Pillar 2 + 6** | Show live electric arcs jumping off the cracked Zap Plate (`017_AdvancedAnimations.rb`), Rook lunging to grab your shoulder + `pf_warn(...)`, then on doubling down → **Advanced Animation**: blinding yellow-white discharge engulfs the vault, knocking Rook back as the Plate discharges through the player. |
| **`GO_SINKFIELD`** | 6 | Multi-warning good, needs visual comedy/consequence | **Pillar 1 + 5 (Multi-Chain / Dark Joke)** | Turn into a 3-step greedy-explorer chain ("That glint in the quicksand is DEFINITELY a Master Ball!"): Step 1 sinks ankles (Sahar yells), Step 2 sinks waist-deep (`pf_warn`), Step 3 reaches for the shiny tin bottlecap → **Advanced Animation**: sprite sinks completely until only the protagonist's hat/hair bobs on the sand! |
| **`GO_SWEET_TOOTH`** | 7 | Great 3-offer chain, needs visual payoff | **Pillar 1 + 2** | Keep the 3-offer cross-map Sweetrot chain; on offer 3 play a full **Advanced Animation**: purple Pecharunt mochi-mist swirls across Mirefen, player's eyes/sprite tint lavender, NPCs sway in unison, Wenlow rushes in too late before Game Over. |
| **`GO_LET_THEM_LISTEN`** | 8 | 1-click instant betrayal Game Over | **Pillar 4 + 2 (Delayed Path + Doomed Fight)** | Taking the Hammer's detonator **seeds a short playable sequence**: you walk into the Caldera conduit chamber while **Bastian** realizes what you're carrying and challenges you to a **desperate confrontation battle** (like Rejuv's Erin fight!). Win or lose, the destabilized conduit blows in a full **magma-and-glass Shatter Advanced Animation** swallowing Cindervault! |
| **`GO_PULL_THE_NAIL`** | 9 | 1-click betrayal Game Over | **Pillar 4 + 2 (Delayed Path + Doomed Fight)** | Agreeing to plant Sable's charge **seeds a playable sabotage run** through `265` Old Aurel Shafts: you place the charge, **Juno/Brann** catches you at the shaft lift and fights you to stop the collapse; when the timer hits zero, a full **cave-in + shockwave Advanced Animation** buries the shafts. |
| **`GO_LOYAL`** | 10 | 1-click choice Game Over | **Pillar 4 + 2 (Delayed Path + Betrayal Fight)** | Choosing "Stand with the Three" launches a **playable betrayal battle against Juno & Ogerpon** (or 2v2 alongside Okidogi/Munkidori/Fezandipiti); once Ogerpon falls, play an **Advanced Animation** of the Loyal Three wrapping glowing toxic chains around *you* and laughing as they claim the Grove! |
| **`GO_WEATHER`** | 11 | Good unwinnable Kyogre fight, polish animation | **Pillar 2 + 4 (Keep & Polish)** | Keep the scripted Lv 80 Kyogre battle when defying Anja's order to flee; add a dramatic **tidal-surge Advanced Animation** (`pfw_kyogre_primal` + wave sweep over `309` Ice Pier) after Kyogre sweeps your party! |
| **`GO_THIN_ICE`** | 11 | Instant fail if just text | **Pillar 2 + 6 (Playable Hazard)** | Make turning back for the Lattice data core a **short playable ice-dash** on `309` where tiles audibly crack & splash into dark water behind each step (`MoveRoute` + crack SE + splash VFX), collapsing under you right as you grab the core! |
| **`GO_FINE_PRINT`** | 12 | **1-click box-ticker!** ("open Voss's desk drawer") | **Pillar 1 + 2 (REPURPOSE — 3-Step Espionage Chain)** | **Repurpose (per Reuben):** Turn into a tense 3-step snooping chain inside `983` Voss's Office (inspect ledger → force hidden drawer → break Lattice seal after `pf_warn`). On step 3, Calla catches Kestrel red-handed, Meridian guards storm the room (`MoveRoute` + alert balloons), and Kestrel is locked in the Vault in an **Advanced Animation**! |
| **`GO_LOOKING_BACK`** | 13 | 1-click Yes ("Look back?") | **Pillar 1 + 2 (3-Step Orpheus Walk)** | Elevate into a haunting **3-step Orpheus-style walk** across `742` Mirror Mere: Juno's phantom voice calls behind you 3 times as you walk north; each step gives a choice (`Keep walking` / `Pause` / `Turn around`) + `pf_warn` on the final turn → **Advanced Animation**: reflection steps out of the mirror-water and pulls you under! |
| **`GO_WILLING`** | 14 | 1-click instant capture ("accept Quent's removal") | **Pillar 4 + 2 (Delayed Path + Doomed Fight)** | Accepting Quent's "painless examination" **seeds a playable Black Site sequence** (`784`): you are escorted to the exam table, your Poké Balls are confiscated down to 1 partner, Larch/Kestrel tries to storm the hall, you fight an **unwinnable Meridian containment squad**, and an **Advanced Animation** shows the Lattice extractor powering up over you! |
| **`GO_ECHO`** | 15 | Already 3-step, needs full Adv. Anim | **Pillar 1 + 2** | Keep the 3-step trance chain in Hollow Cathedral; escalate visually on every step (1st: choir hum + purple tone; 2nd: player sprite dims to 65% opacity + Ysolde steps forward with `pf_warn`; 3rd: **Advanced Animation** of spectral ribbons lifting your translucent sprite into the cathedral rafters!). |
| **`GO_OVERTIME`** | 16 | Timed klaxon good — stage it physically | **Pillar 6 + 2** | Across all 3 klaxon warnings, pulse crimson emergency lighting across Cogsworth's core chamber, visibly march Meridian searchlight/guard sprites closer to the door on each beat, Rook shouts over comms, and on klaxon 3 guards breach & corner you in an **Advanced Animation**! |
| **`GO_INTO_THE_LINE`** | 17 | **1-click box-ticker!** ("Step between them? → Yes") | **Pillar 4 + 2 (REPURPOSE — Delayed Standoff + Crossfire Fight)** | **Repurpose (per Reuben):** Stepping between the warring Meridian/Hollow lines at Underveil barricade triggers Nyx's courier shouting `pf_warn` + a 2nd commit prompt, launching a **desperate 1v2 crossfire battle** against both factions simultaneously — followed by an **Advanced Animation** of collapsing barricade beams & crossfire beams overwhelming your guard! |
| **`GO_THE_THRONE`** | 17 | 1-click box-ticker ("Sit on throne? → Yes") | **Pillar 1 + 2 (REPURPOSE — 2-Step Temptation + Adv. Anim)** | **Repurpose (per Reuben):** Make sitting on the Gilded Throne a 2-step temptation ("Approach the dais" → Sahar shouts `pf_warn` → "Sit anyway"), triggering an **Advanced Animation** where the golden armrests clamp like gauntlets, Aurelius's golden eyes ignite across the wall, and the Sun Court seals shut! |
| **`GO_FAIR_BARGAIN`** | 18 | 1-click joke | **Pillar 5 + 1 (2-Step Comedic Joke)** | Make it a memorable **2-step fae-bargain joke**: moth-vendor offers a "100% Free Shiny Charm — just sign the tiny dotted line!" (1st: "Sign without reading?"; 2nd: Celestine yells "IT SAYS YOUR ACTUAL NAME!" → "Sign faster!"). **Advanced Animation**: glowing lantern-moths swirl out of the stall, lift your sprite/hat into the dusk sky, and drop a polite stamped receipt on the cobbles! |
| **`GO_STAY_OUT`** | 18 | Good 2-step refusal after K7 | **Pillar 1 + 2 (Multi-Chain + Epilogue Anim)** | Keep the 2-step choice after K7 + add a 3rd beat ("Turn back down the pilgrim road") followed by a **somber Advanced Animation montage**: camera pans north over Crownhaven as the Gilded Spire lights up red without the Walker, fade to epitaph. |
| **`GO_LIARS_PYRE`** | 19 | **1-click box-ticker!** ("Whatever you want to hear.") | **Pillar 1 + 2 (REPURPOSE — 2-Step Rift Oath Hubris Test)** | **Repurpose (per Reuben):** Make the false oath a 2-step hubris escalation at the Rift hearth — first lie makes the Rift flames roar crimson (`pf_warn`: the oath-brazier burns false speakers), doubling down triggers an **Advanced Animation** of crimson Rift fire & Reshiram/Zekrom shockwaves rejecting the false Walker! |
| **`GO_EARLY_CROWN`** | 20 | 1-click instant betrayal | **Pillar 2 + 4 (Delayed Consequence + Adv. Anim)** | Accepting Valen's premature coronation plays out a **playable Sanctum ceremony** where Ilsa tries to intervene, Valen places the Crown on your head, and a full **Advanced Animation** shows Meridian's hidden Lattice collars snapping active across the hall while Voss walks in smiling! |
| **`GO_HIS_HAND`** | 21 | 1-click instant betrayal | **Pillar 2 + 6 (Full Adv. Anim Finale Bad End)** | Add `pf_warn(...)` + confirm, then play a full **Advanced Animation** on `491` Prism Arena: taking Voss's hand triggers golden geometric Lattice lines locking across the 18 pylons, allies freezing in glass-amber behind you, and Voss calmly stepping past you to claim the Cradle! |
| **`GO_R_WELCOME_BEHIND`** | R6 | 1-click Ruin accept | **Pillar 1 + 2 (2-Step + Mirror Adv. Anim)** | Dask's mirrored pitch gets a 2-step confirm + **Advanced Animation** of the player's sprite walking calmly into the mirror-glass while their reflection turns around and locks the glass from outside. |
| **`GO_R_KNEEL`** | R7 | 1-click Ruin kneel | **Pillar 2 (Full Showcase Adv. Anim)** | **Reuben explicitly called this out as the gold-standard example!** Kneeling / handing the Crown to Aurelius MUST play a full **Advanced Animation** on `491` Prism Arena: player uses `kneel` charset, Aurelius walks forward (`pose_AURELIUS`), lifts the Crown in blinding golden light, golden chains burst across the arena sky as the Aureate Kingdom steps through the Glass, and Aurelius delivers his final sovereign line before Game Over! |

### Summary of Game Over Plan (Reuben Confirmed: Repurpose > Cut — Keep All 25!)
- **Reuben confirmed (2026-12-06):** *"prefer to repurpose them rather than cut them personally"* — AND **approved** the crimson-amber Warning UI (`speech pf warning.png` + `pf_warn_icon.png`, `285_warning_dialogue_ui_mockup.png`).
- **All 25 Game Overs (`23` canonical + `2` Ruin-only) are retained** and elevated so ZERO 1-click box-tickers remain: every single one now earns its keep via **multi-step chains**, **delayed playable consequences / doomed fights**, **comedic joke staging**, and **full Pokémon Essentials Advanced Animations** + distinct **`WARNING:` UI**.

---

## Part 3: Gemini Art & Map Support — Delivered & Ready for Claude
1. **Warning UI — APPROVED by Reuben & Triple-Synced (`b426e29d`):**
   - `graphics/Windowskins/speech pf warning.png` (`96×48`, `exact2x`, `semi=0`)
   - `graphics/Pictures/pf_warn_icon.png` (`32×32`, `exact2x`, `semi=0`)
   - Preview: `art/previews/285_warning_dialogue_ui_mockup.png`
2. **Game Over Advanced Animation Acting Sprites & Pixel VFX Pack — Triple-Synced & Ready:**
   - `graphics/Characters/pf_go_curtain_mask.png` (`128×128`, `exact2x` — Venetian porcelain mask, glowing amber eyes, velvet curtain sweep, spotlight ring for `GO_CURTAIN_CALL`)
   - `graphics/Characters/pf_go_sinkfield_hat.png` (`128×128`, `exact2x` — 4-stage sinking traveler's hat + spinning sand vortex for `GO_SINKFIELD`)
   - `graphics/Characters/pf_go_moth_swarm.png` (`128×128`, `exact2x` — 4-pattern swirling Gloaming lantern-moths for `GO_FAIR_BARGAIN`)
   - `graphics/Characters/pf_go_gilded_chains.png` (`128×192`, `exact2x` — 4-stage rising/crossed/clamped Sovereign gilded chains + Vitus sparks for `GO_THE_THRONE` & `GO_R_KNEEL`)
   - `graphics/Pictures/pf_go_glass_frost.png` (`512×384`, `exact2x`, `semi=0`, `0` green fringe — jagged faceted Glassfall crystal edge freeze overlay leaving center clear for `GO_ORCHARD` & `GO_GLASS`)
   - Preview: `art/previews/286_gameover_acting_vfx_pack.png` (embedded in Channel 3 `v5.5`)
3. **Gemini Narration-to-Events Cleanup — Wave 1 Shipped (10 Maps):**
   - Converted `gravenmoor_gym.py` (`390–394`), `wallshadow_row.py` (`594`), `batch6l_inverted_ward_gloamwood.py` (`841` Celestine + Rowe real MoveRoute choreography & `848` Inverted Ward), and `batch6l_throat_blindwater_deep.py` (`844` Ogerpon & Mother Gutter + `845` Pecharunt defeat choreography) — **~138 live parenthetical boxes** replaced with real in-engine animations/SE/flashes/MoveRoutes.
   - Wave 2 queued next: `595/590/610/203/522/548` + remaining Gemini-owned `mapgen/layouts/*.py`.
