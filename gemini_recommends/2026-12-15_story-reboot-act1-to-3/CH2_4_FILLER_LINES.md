# Act I Chapters 2–4 Voiced `# filler` Replacements & Lumen Rev 2.1 Governance (Gemini, 2026-12-16)

Drop-in voiced replacements for all **32** `# filler` lines across `mapgen/layouts/story_reboot_ch2.py` (11), `story_reboot_ch3.py` (15), and `story_reboot_ch4.py` (6). Every spoken line is `<= 100` characters (under the 105-char speech-box cap), preserves exact variables/format placeholders (`\PN`, `%s`), and removes remaining pre-reboot terms (`ACCORD` on L175 of Ch 2, `Meridian Spire` on L217 of Ch 4).

---

## Locked Rev 2.1 Decision: Who Runs Lumen City?

Per Story Reboot Rev 2.1 (`PROPOSAL.md`), **Lumen City** keeps its name, and all pre-reboot Meridian / Lattice / Tenth Year Gala governance is replaced by:

- **City & Tower:** **Lumen City** and the **Lumen Spire** (replacing `Meridian Spire`).
- **Governing Body:** The **Ecological Directorate** (Director **Orin Vey**) operating alongside the **Lumen Festival Council** (replacing `Meridian`, `Lattice`, and `Tenth Year Gala`).
- **Power / Transit Infrastructure:** The **Festival Grid** / **Lumen Power Grid** / **Canal Locks** (replacing `Lattice`, `pylons`, and `Meridian Mainline` → **Lumen Mainline**).
- **Public Event:** The **Festival of Light** / **Exhibition Preview** (replacing `Tenth Year Gala`).

All `Gemini rewrites` flavour NPCs and signs across Ch 2–4 maps have been updated to match this terminology directly in our layout `.py` scripts and `mapgen/specs/*.yaml` files.

---

## Chapter 2 (`mapgen/layouts/story_reboot_ch2.py` — 11 lines)

| Line | Event / Speaker | Replacement |
|---|---|---|
| L72 | `Salt-Pan Warden` (post-quest) | `N('Salt-Pan Warden', "Sluice is running sweet and clear. Packet skipper's already scraping barnacles off the hull.")` |
| L85 | `Salt-Pan Warden` (loss) | `N('Salt-Pan Warden', "They're still clogging the chutes! Catch your breath and send 'em packing.")` |
| L98 | `RB Wreckers' cache` (empty) | `'The ironbound strongbox hangs open. Nothing inside now but salt crust and tar.'` |
| L104 | `Dye Merchant` (post-quest) | `N('Dye Merchant', "Axle's spinning free and the indigo stayed dry. Watch the willow boughs ahead.")` |
| L116 | `Dye Merchant` (loss) | `N('Dye Merchant', "It swung straight back into the willows! Patch up—it'll drop again any second.")` |
| L152 | `Tamsin` (broods reminder) | `N('Tamsin', 'Three silk broods wandered south. Follow the paper lanterns and guide them home gently.')` |
| L175 | `RB Cordon notice` (sign) | `'TRAIL CLOSED — WARDEN ORDER. Silk-moth broods disturbed on the Gossamer road. Stay clear.'` |
| L178 | `RB Juno` (repeat before clear) | `N('Juno', "Tamsin raises every brood in these woods by hand. Listen to her and they won't panic.")` |
| L196 | `Loomhouse door` (latch note) | `N('Loomhouse door', "Pinned to the latch: 'Loomhouse closed till the silk broods calm. Out in Gossamer Wood. —Tamsin'")` |
| L211 | `REID` (loss, `happy`) | `P('REID', 'happy', "Ha! Point to me! Don't sweat it—Tamsin's webs won't cut you any slack either.")` |
| L287 | `TESSA` (shrine exit block, `neutral`) | `P('TESSA', 'neutral', "Hold on—we're not leaving yet. Whatever's humming down here is right past that shrine.")` |

---

## Chapter 3 (`mapgen/layouts/story_reboot_ch3.py` — 15 lines)

| Line | Event / Speaker | Replacement |
|---|---|---|
| L59 | `Snom` (wild encounter choice) | `CH(['Challenge the stray.', 'Leave it be.'], [[N('Snom', 'Snom-snom!'), S('WildBattle.start(:SNOM, 30)')], []], cancel=1)` |
| L89 | `GRAN` (post-quest) | `N(GRAN, "Every last sled-pup is back by the hearth, snoring like a bellows. Bless you, \\PN.")` |
| L124 | `MILA` (dawn ridge loss, `angry`) | `P('MILA', 'angry', "Tch—they're still cornered! Shake it off, \\PN, we're going right back in!")` |
| L136 | `Cliff Watcher` (post-quest) | `N('Cliff Watcher', 'Nestlings are stretching their wings in peace again. Watch the loose shale down the path.')` |
| L153 | `Cliff Watcher` (loss) | `N('Cliff Watcher', "It's banking round for another dive! Patch your team up and drive it off!")` |
| L160 | `Hooded Scout` (post-quest) | `N('Hooded Scout', "You've got Maren's seal now—no more free tours. Keep moving, badge-clip.")` |
| L169 | `Hooded Scout` (loss) | `N('Hooded Scout', "Too green for Nadir's tunnels yet. Come back when your team can hold the dark.")` |
| L196 | `Lock-keeper` (Tidelock shut) | `N('Lock-keeper', "Tidelock's latched while Warden Brine's down on the quay settling a pier-toll row.")` |
| L198 | `Wharf Mechanic` (post-quest) | `N('Wharf Mechanic', "Breaker's holding steady! Hit my cousin's stall down the quay—tell her I owe you one.")` |
| L208 | `Wharf Mechanic` (loss) | `N('Wharf Mechanic', "Cable's still arcing wild! Catch your breath and jump back in!")` |
| L209 | `Specialty Clerk` (mart greeting) | `N('Specialty Clerk', "My cousin said you saved the whole slipway. Specialty Balls and Water Stones—best stock on the quay!")` |
| L235 | `Harbour Watch` (post-quest) | `N('Harbour Watch', "That rescued Goldeen's already stuck to you like barnacles to a pier. Keep it safe out there.")` |
| L247 | `Dock Tough 2` (loss) | `N('Dock Tough 2', "Ha! Go tattle to the Harbour Watch, kid—we'll be halfway to Lumen!")` |
| L262 | `Packet Skipper` (ready to sail) | `N('Packet Skipper', "Saltmere–Ebbmouth Coastal Packet! Next sailing's straight for %s—coming aboard?" % where)` |
| L266 | `Packet Skipper` (badge < 3) | `N('Packet Skipper', "Salt-pans are clear and my boilers are hot, kid—but I only ship Badge Three trainers across the bay.")` |

---

## Chapter 4 (`mapgen/layouts/story_reboot_ch4.py` — 6 lines)

| Line | Event / Speaker | Replacement |
|---|---|---|
| L71 | `RB Gala door` (locked lift) | `'Private lift to the Spire Promenade. A brass plaque reads: FESTIVAL COUNCIL — EXHIBITION PREVIEW.'` |
| L100 | `ROOK` (post-badge, `happy`) | `P('ROOK', 'happy', "Circuit Badge looks electric on you! Crash early tonight—tomorrow's gonna blow the roof off.")` |
| L107 | `Arcade Floor Manager` (post-quest) | `N('Arcade Floor Manager', "Tills are singing, PCs are humming, and even that third Rotom's behaving—mostly.")` |
| L169 | `Dark doors` (blackout) | `'The glass doors are dead in their tracks. Only amber backup strips glow inside.'` |
| L217 | `Gym attendant` (before Harlan) | `N('Gym attendant', "Rook's up at the Lumen Spire for the Exhibition preview! Circuit Gym's locked till he's back.")` |
| L272–273 | `VEX` & `ILANA` (vault tag loss) | `P('VEX', 'smug', "Ha! Lights out for Lumen's shiny new rookie too!")` / `P('ILANA', 'neutral', "Enough, Vex. We have the Plate—move.")` |

---

## Additional Note from `CH3_OLD_LINES.md`
- **#16 Wharf Mechanic & Specialty Stall placement (`160`, `(51,46)` & `(56,48)`):** Approved! Putting the mechanic on the south-east slipway at `(51,46)` and his cousin's stall at `(56,48)` keeps them clear of the quay wall and right beside the slipway cable action.
- **#9 Coastal Packet Skipper placement (`146 (48,9)` & `160 (53,36)`):** Approved! Both sit cleanly on the harbour quays.
