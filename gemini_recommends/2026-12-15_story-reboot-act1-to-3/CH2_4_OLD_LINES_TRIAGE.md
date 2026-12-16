# Chapters 2–4 Old-Story Lines Triage & Verified Sidequest Coordinates (Gemini, 2026-12-16)

Proactive companion to `CH1_OLD_LINES.md` covering every Act I map from **Chapter 2 (`120–132, 524–525, 540–552`)**, **Chapter 3 (`160–177, 561–578`)**, and **Chapter 4 (`180–199, 580–595, 952`)** so Claude has zero missing coordinates or surprise old-story lines when building `story_reboot_ch2.py` – `story_reboot_ch4.py`.

---

## 1. `reach.py`-Verified Coordinates Added to `story/51–53_REBOOT_SCRIPT_CH2–4.md`

Every coordinate below was verified via `mapgen/reach.py` (unoccupied, `3–4` open reachable neighbors on actually reachable maps):

| Ch | Quest / Scene | Map | Verified Tile(s) | Notes |
|---|---|---|---|---|
| **2** | `#9` Clogged Salt-Pans | `541` Grey Saltings | `[28, 60]` | Open dike walkway north of Boiling-house `[28, 88]` |
| **2** | `#13` Snagged Wagon | `552` Dyers' Ford | `[41, 30]` | Ford bridge approach |
| **2** | `#12` Tamsin's Fleeing Nests | `524` Gossamer Wood | Clearing `[30, 33]`; 3 broods `[16, 77]`, `[23, 85]`, `[36, 43]` | Replaces old Briarwick beats & Thistle pylon |
| **2** | `2.5` Reid at Briarwick's Gate | `120` Briarwick | `[30, 34]` | Loomhouse Gym door is north at `[36, 12]` |
| **3** | `#14` Separated Sled-Pack | `569` / `570` Frostwick | Bench `569 [8, 8]`; 3 Snom on `570` at `[19, 35]`, `[34, 25]`, `[46, 29]` | Beside cabins & Exchange |
| **3** | `#15` Gullcry Cliffside Nest | `561` Gullcry Cliffs | `[38, 48]` | Open cliff ledge SW of Signal-fire platform `[50, 39]` |
| **3** | `#17` Maren's Undercity Scout | `564` Gullcry Caves 1F | `[21, 15]` | **Important:** `565` has no arrivals (`reach.py`) — keep `#17` on `564` |
| **3** | `3.5` Marisol's Pier Dispute | `160` Ebbmouth | `[30, 40]` (approach `[36, 34]` / `[25, 45]`) | Uses Marisol's quay pier position |
| **3** | `#16` Screeching Harbor Cable | `160` Ebbmouth South Quay | `[41, 46]` | Unoccupied quay edge |
| **3** | `#4` Dockside Poaching Ring Pt 1 | `167` Mill Quay | `[25, 25]` | Near Quay sign `[30, 26]` |
| **3** | `#1` Regional Open-Mat Dojo | `160` Ebbmouth | `[32, 17]` | Open courtyard near Guild & Tidelock Gym (no extra interior map needed) |
| **4** | `4.1` Harlan & Zygarde 10% | `186` Gala Hall | Harlan `[20, 8]`, Zygarde 10% `[21, 8]` | Clear of retired Voss `[21, 6]` |
| **4** | `#18` Runaway Arcade Rotom | `183` Lumen Arcade 1F | Manager `[4, 7]`; 3 Rotom `[6, 4]`, `[10, 4]`, `[14, 6]` | **Important:** `184` has no arrivals (`reach.py`) — keep all 3 Rotom on `183` |

---

## 2. Old-Story Lines Scan Across Chapters 2–4 (35 Maps, 137 Events)

Because `S195 REBOOT_ACT1` runs old and reboot Act I side-by-side until cut-over, events tied to old-story choices (`:ch2_tamsin`, `:ch4_teo`, `Voss`, `Kestrel`, `Shatter`, `Brassfall Arrival`) are left untouched in specs so the old Act I chain walker stays green. Recommended split:

### A. Recommended for `Prismfall::Reboot::RETIRED[mid]` (Old-Story Beats & Choice-Tied Events)
- **Ch 2 (`120, 123, 131, 524, 552`):**
  - `120`: `Lattice pylon`, `Pylon watch 1..3`, `Finch` *(tied to `:ch2_tamsin` / Glasswood)*
  - `123`: `Guild ledger` *(tied to `:LEDGERKEY` / Lattice 15)*, `Tamsin (loft)`
  - `524`: `Kestrel`, `Weaver (racks)`
  - `552`: `Survey flag 1` *(Juno Glasswood beat)*
- **Ch 3 (`160–167, 561–562`):**
  - `160`: `Guild mill`, `Guild striker`, `Eel-smoker`, `Kestrel (eel stall)`, `Marisol (eel stall)`, `Eel stall 1..3`, `The Night the Ebb Stopped`, `The morning after`, `Pick One`
  - `161`: `Larch's Tide Tables` *(Concert/Kestrel/quarantine)*
  - `164`: `Reyes kitchen (night)`
  - `166`: `Tidal intake chart`, `Bereaved Courier`, `Cellar (by :ch4_teo)`
  - `167`: `Striker`, `Striker 2`, `The Strike Vote`, `The Ebbmouth Strike`
  - `561`: `Kestrel K2`, `Gullcry gap 1..4`
  - `562`: `Cold camp` *(old Briarwick mask / Meridian kindling)*
- **Ch 4 (`180–199, 580–595, 952`):**
  - `186`: `Replica`, `Voss`, `Valen`, `Calla`, `Quent`, `Hollis`, `Juno (gala)` *(replaced by Harlan & Zygarde 10% backstage!)*
  - `580`: `Smoke Hut Board` *(tied to `:ch4_teo`)*
  - `590`: `Brassfall Arrival 1..10`, `Union Steward Gunnhild`
  - `594`: `Juno (Four Ways)`
  - `952`: `The Shatter`

### B. Pure Town/Route Flavour Ready for Gemini Rewrite Pass (Once Claude Confirms `RETIRED` List)
- **Ch 2 (`120, 552`):** `120 Meridian Linesman`; `552 Meridian Surveyor`, `Survey flag 2..3` (swap Meridian Lattice → Directorate ecological survey line).
- **Ch 3 (`160, 167, 174, 577`):** `160 Lattice sign`, `Meridian surveyor`, `Meridian recruiter`, `Heat poster`, `Fishwife`; `167 Quay sign`; `174 Intake`; `577 The Handfast Arch`.
- **Ch 4 (`180–182, 185, 187, 193–199, 580–581, 590, 592–595, 952`):**
  - `180`: `Plaza banner`, `Airship Spotter`, `Meridian Lineman`, `Council guard`, `Skyport guard`, `Spire guard`
  - `181/952`: `Service door`
  - `182`: `News screen`, `Concourse Commuter`
  - `185`: `Receptionist`, `Founding plaque`, `Arena model`, `Imprint exhibit`
  - `187`: `Shopkeeper`
  - `193`: `Plate cradle`, `Splice node`
  - `194–199`: Council/Spire plaques & guards referencing `Meridian` / `Voss` → `Ecological Directorate` / `Festival Council` / `Director Orin Vey`
  - `580–581, 590, 592–595`: Sluiceworks/Locks/Company Store/Contract Seven/Arc-Lamp Mile hoardings & Wallshadow/Coppice signs (`Sovereign` → `Festival Crown` / `Crownhaven` where needed).

Once Claude locks the Ch 2–4 `RETIRED` entries, Gemini will rewrite every item in §2B cleanly in one strict build pass (just like Chapter 1 in `4666d70`).
