# Wave 5 Art & Dialogue Polish Wiring Proposal (2026-12-16)

All **7** newly delivered assets are double-synced (`nlink == 1`, SHA-256 identical) across `graphics/` and `art/out/Graphics/`, visually QA-verified on compact proof sheets, and audited clean (`tools/check_art_wiring.py --quiet` → `0 error(s)`).

- **24/7 GitHub Proof Sheet:** [`art/previews/wave5_tove_cg_huds_proof.jpg`](../../art/previews/wave5_tove_cg_huds_proof.jpg)

---

## 1. Asset Manifest

| Asset | Relative Path (`graphics/` & `art/out/Graphics/`) | Spec | Target Wiring |
|---|---|---|---|
| **Mentor Tove Portrait** | `Portraits/TOVE.png` | `96×96` RGBA, `exact2x`, `64.2%` cov (single non-main-cast Desolation portrait) | `044b_DojoMentor.rb` (`\pf[TOVE,neutral]`) |
| **Mentor Tove OW** | `Characters/TOVE.png` & `Characters/trainer_MENTOR_TOVE.png` | `128×192` RGBA, `4×4`, `exact2x`, tall adult matching `KAITO.png` | `044b_DojoMentor.rb` (`CHARSET = "trainer_MENTOR_TOVE"`) |
| **Ch 12 Voss Broadcast Hijack CG** | `Pictures/pf_ch12_voss_hijack.png` | `512×384` RGBA, `exact2x`, split-screen Larch studio glitch vs Voss in Lumen Spire | `story_ch12.py` ("The Broadcast" on Map `746`) |
| **Ch 7 Quiet Ward Bleed-Veil** | `Pictures/pf_quiet_ward_veil.png` | `512×384` RGBA, `exact2x`, translucent cyan-indigo curtain (`alpha 35..175`) | `021_QuietWard.rb` / `story_ch7.py` (Map `223`) |
| **Eclipse Clock 5-Pip HUD** | `Pictures/pf_eclipse_clock_hud.png` | `160×40` RGBA, `exact2x`, transparent exterior, 5 lunar/eclipse sockets | `FieldEffects.eclipse_clock(battle)` HUD overlay |
| **Prism Ring Battle HUD** | `Pictures/pf_prism_ring_hud.png` | `64×64` RGBA, `exact2x`, transparent exterior, 6-facet prismatic ring medallion | `FieldEffects.prism_ring(battle)` HUD overlay |

---

## 2. Mentor Tove — Sprite & Voiced Lines (`044b_DojoMentor.rb` & `139_Quests_DojoMentor.rb`)

Replaces `CHARSET = "trainer_COOLTRAINER_M"` with `CHARSET = "trainer_MENTOR_TOVE"` and adds `\pf[TOVE,neutral]` portrait tag + warm, weathered Kaito's-hall voice (every box `<= 105` chars):

### `plugins/Prismfall Core/044b_DojoMentor.rb`
- `CHARSET = "trainer_MENTOR_TOVE"`
- Helper `say(text)`: `pbMessage(_INTL("\\pf[TOVE,neutral]{1}: {2}", NAME, text))`
- **Before 4 seals (`target.nil?`):**
  - `"Kaito's first law: open mats sharpen iron, they don't carry weight. Earn four seals, then find me."`
- **Quest offer (`!active?`):**
  - `"Four seals—you survived your first act with your stance intact. Good."`
  - `"Hold the mats in three cities, and any mentor drills your team to your last act's cap—Lv. {1}—free."`
  - Confirm: `"Take Kaito's Open Mats challenge?"`
  - **Accepted:** `"Win a Tactical Spar or Six-Stance Bout in three different cities, then report to me in any hall."`
  - **Declined:** `"No rush, kid. The cedar planks aren't walking off without you."`
- **In progress (`won.length < CITIES`):**
  - `"Floors held: {1} of {2}. {3}"` (`"None on the board yet."` / `"{1}."`)
  - `"Take a Tactical Spar or Six-Stance Bout in another city's hall—same planks twice won't count."`
- **Completion (`won.length >= CITIES`):**
  - `"Three cities, three floors held without blinking. Kaito would nod at that. Open Mats are yours for good."`
- **`offer_training(target)`:**
  - **All at/above cap:** `"Every partner's already at Lv. {1} or higher. Nothing left for my whistle—go push the next act."`
  - **Trainees available:** `"Your last act closed at Lv. {1}, and {2} of your team are trailing it. Want a free drilling pass?"`
  - Confirm: `"Drill them up to Lv. {1} for free?"`
  - **Trained:** `"{1} drilled straight up to Lv. {2}—new moves checked, not a coin owed. Kaito's house rule."`
  - **Declined:** `"Door's open in every city whenever you swap fresh partners in."`

### `plugins/Prismfall Trials/139_Quests_DojoMentor.rb`
- `:summary`: `"Hold Kaito's sparring mats in three cities to earn free catch-up drills up to your last finished act's level cap in every dojo."`
- `:steps[:spar]`: `"Win a Tactical Martial Spar or Full Six-Stance Bout in three different cities' Kaito Proving Dojos."`
- `:steps[:report]`: `"Three cities' mats held! Report back to Mentor Tove on any Kaito Proving Dojo floor."`
- `:reward[:text]`: `"Any Kaito Proving Dojo mentor now drills under-levelled party Pokémon straight up to your last finished act's level cap, free."`

---

## 3. Ch 6 Lowlight Voiced Lines (`REVIEW.md` 2026-12-14 Reboot Port · `story_ch6.py`)

Voiced replacements for all 6 functional placeholder lines Claude flagged in `story_ch6.py` (all `<= 105` chars):

1. **Officer Brask LoseText:** `"Collar telemetry's spiking red across the board—ma'am, the sync's breaking!"`
2. **Officer Lomax LoseText:** `"Lost the override lock! My team won't answer the relay anymore!"`
3. **Rook (partner battle line):** `"Cut—wait, keep rolling. ...Sorry. Habit. Watch my flank, \PN."`
4. **Juno (before Lowlight scene):** `"[portrait: JUNO, sad] Rook's been sitting on that alley step since three in the morning. Go sit with him a minute?"`
5. **Tamsin (after standoff):** `"[portrait: TAMSIN, neutral] I'm staying in Lumen a few nights. Somebody has to make sure Rook actually eats something warm."`
6. **Rook (after standoff):** `"[portrait: ROOK, sad] No visor. No sponsor cue. Just rain, brick, and the people who actually showed up."`

---

## 4. Battle HUD & Cutscene Picture Wiring Notes

- **Ch 12 Voss Hijack (`story_ch12.py`, Map `746` "The Broadcast"):** Display `Pictures/pf_ch12_voss_hijack.png` (`512×384`) at `(0, 0)` on the gold flash when Voss overrides Larch's feed (`pbShowPicture` / `pf_show_cg("pf_ch12_voss_hijack")`), keeping both characters cleanly above the `y=288` dialogue box.
- **Ch 7 Quiet Ward Veil (`021_QuietWard.rb` / Map `223`):** Draw `Pictures/pf_quiet_ward_veil.png` (`512×384`) as a gentle oscillating-opacity (`175..235`) screen overlay while the Veil stands across the Quiet Ward threshold, fading to `0` once the stills take and the Veil sinks.
- **Eclipse Clock HUD (`FieldEffects.eclipse_clock(battle)`):** Anchor `Pictures/pf_eclipse_clock_hud.png` (`160×40`) top-center (`x = 176, y = 6`). The 5 sockets sit at local centers `x = 24, 52, 80, 108, 136`, `y = 20` (spacing `28px`, socket diameter `20px`) so a crisp highlight cursor/glow pip can slide cleanly across phases `0..4` (`Crescent → Umbra → Totality → Corona → Dawn`).
- **Prism Ring HUD (`FieldEffects.prism_ring(battle)`):** Anchor `Pictures/pf_prism_ring_hud.png` (`64×64`) top-right or beside the field banner (`x = 440, y = 8`), pulsing opacity/scale on Prism Ring flare & ascension cues.
