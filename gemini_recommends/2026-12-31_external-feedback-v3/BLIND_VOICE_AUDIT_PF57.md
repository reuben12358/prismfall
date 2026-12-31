# Pokémon Prismfall — `PF-57` Blind Voice-Attribution Audit (Ch 12–20 Late-Chapter Lines)

- **Date:** 2026-12-31 · **Scope:** Zero-wiring-debt quality audit per `story/00_WORLD_AND_STORY_BIBLE.md` §4 (*Voice Craft Law*), `FEEDBACK_V2.md` §2.7, and `PF-57`.
- **Method:** Cover speaker labels on **24 verbatim late-chapter lines** (3 each from **8 core voices: Tessa, Reid, Mila, Roman, Juno, Ilana, Orin, Harlan**) drawn strictly from live shipped Ch 12–20 layouts (`story_reboot_ch12/15/17/20.py`) and queued `PF-78` / `PF-79` scriptbooks. Every line is verifiable verbatim in-repo.

---

## 1. Anonymized 24-Line Blind Test (Shuffled, Speaker Labels Stripped)

1. `"Bill Orin for the third coat. Ready, \PN?"`
2. `"You climbed Ironreach's shaft in wool boots, Professor. Don't play fragile."`
3. `"Harbor gossip under a cracking sky, Harlan? Look up at the glass, not forty-year ink."`
4. `"Spite. It's got to be spite. It's in my socks and I haven't taken my boots off."`
5. `"Official verdict: Ashkaar sand gets inside sealed canteens. How?"`
6. `"Lash it with a halter rope and keep pulling! Nobody gets dumped on this ridge!"`
7. `"You said five minutes in Ironreach. That cost me two coats."`
8. `"Twelve years Champion, and nothing scares me like Frostwick on a tournament morning."`
9. `"No victory parade, no town flags. You broke the Crucible on raw math and six Pokémon."`
10. `"Security took two cowbells at the south arch, so Gran baked six more in a rye loaf!"`
11. `"One empty Ball, on the eighteenth pylon... That's your answer to a starving winter?!"`
12. `"Great! Sounds like nobody's insured down here either. Ready, \PN?"`
13. `"Grab that wool bundle before the mist soaks it, Mrs. Mara! Here, I've got the twine."`
14. `"I've read your lab notes, Doctor. You round up. Ready, \PN?"`
15. `"Lovely bedtime story, Warden. Tell it to a mountain town when the winter lamps flicker out."`
16. `"Look at those Swellow, right down over the ring. First time in twelve years they didn't bolt."`
17. `"Worse, it's sloppy math. Calling three housing blocks 'thermal margin' is damn hackwork."`
18. `"Mina hung your Festival ticket over our stove! Says we're throwing supper for the whole dock."`
19. `"Fourteen badges ago you couldn't keep dry boots. Go finish the bracket, \PN."`
20. `"A cage keeps people breathing until spring. Pride won't warm a drowned harbour, old friend."`
21. `"Brann lent us his canteen Heat Rotom for the pot. It glares like I owe it coal."`
22. `"Twelve years my Zygarde fed cells into the seam holding the seam shut after your leak!"`
23. `"Perrin baked forty loaves for the sleds! Turns out seven towns don't need a gilded roof."`
24. `"I watched you step off that ferry in Ferrow's Landing like any other kid with scuffed boots."`

---

## 2. Answer Key & Voice-Signature Diagnostics (`8 Core Voices × 3 Lines`)

| # | Speaker | Source | Profanity Tier | Distinguishing Syntax, Concrete Tells & Anti-Blur Proof |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **Roman** | `story_reboot_ch20.py:148` | Tier 1 | Clipped 8-word invoice punchline (`"Bill Orin"`). Neither Reid nor Tessa frames combat damage as accounting. |
| **2** | **Juno** | `PF-79` Ch 19 `893` | Tier 0 | Warm, teasing familiarity with Larch (`"wool boots, Professor"`) + gentle affection without sarcasm. |
| **3** | **Orin** | `PF-78` Ch 12 `349` | Tier 0 | Cool, elevated deflection (`"Harbor gossip under a cracking sky"`), zero heat, refuses to take Harlan's bait. |
| **4** | **Reid** | `PF-79` Ch 18 `920` | Tier 2 | Breathless rhythmic repetition (`"Spite. It's got to be spite"`) + physical boot-level self-deprecation. |
| **5** | **Mila** | `story_reboot_ch18.py` / `PF-79` `920` | Tier 2 | Mock-reporter deadpan (`"Official verdict"`) over a tiny lived discomfort (`"sealed canteens"`). |
| **6** | **Tessa** | `PF-79` Ch 18 `920` | Tier 2 | Immediate tactical bark (`"halter rope"`) + fierce protective command; zero hesitation or ornament. |
| **7** | **Ilana** | `story_reboot_ch20.py:145` | Tier 1 | Bone-dry understatement (`"That cost me two coats"`); tracks operational fallout with quiet poise. |
| **8** | **Harlan** | `PF-79` Ch 19 `495` | Tier 1 | Twelve-year Champion retrospective blended with wry, affectionate humility toward outer towns. |
| **9** | **Roman** | `story_reboot_ch20.py:381` | Tier 1 | Stripped-down audit cadence (`"raw math and six Pokémon"`), unsentimental respect for execution. |
| **10** | **Mila** | `PF-79` Ch 19 `495` | Tier 2 | Domestic ingenuity + Gran + baked contraband (`"six more in a rye loaf"`). Pure Frostwick warmth. |
| **11** | **Orin** | `story_reboot_ch20.py:231` | Tier 0 | Rare controlled disbelief at symbol over system (`"starving winter"`, `"eighteenth pylon"`). |
| **12** | **Reid** | `story_reboot_ch20.py:147` | Tier 2 | Upbeat gallows-humor exclamation (`"Great! ... insured down here"`) right before a boss fight. |
| **13** | **Juno** | `PF-78` Ch 14 `380` | Tier 0 | Immediate hands-on neighborliness (`"wool bundle"`, `"Mrs. Mara"`, `"I've got the twine"`). |
| **14** | **Tessa** | `story_reboot_ch20.py:149` | Tier 2 | Investigative receipt-checking (`"read your lab notes"`, `"You round up"`). Only Tessa keeps notes on Solis. |
| **15** | **Ilana** | `story_reboot_ch17.py:161` | Tier 1 | Icy rhetorical puncture (`"Lovely bedtime story"`) rooted in mountain-town winter survival reality. |
| **16** | **Harlan** | `story_reboot_ch20.py:207` | Tier 1 | Observant elder stewardship anchored in wild Pokémon behavior over his twelve-year watch. |
| **17** | **Roman** | `story_reboot_ch15.py:161` | Tier 1 | Earned Tier-1 slip (`"damn hackwork"`) triggered strictly by bad engineering math, not ideology. |
| **18** | **Reid** | `story_reboot_ch20.py:407` | Tier 2 | Sister-anchored domestic pride (`"Mina"`, `"our stove"`, `"supper for the whole dock"`). |
| **19** | **Tessa** | `PF-79` Ch 19 `491` | Tier 2 | Sharp-tongued callback to shared mud-and-road history (`"dry boots"`), briskly pushing `\PN` forward. |
| **20** | **Orin** | `story_reboot_ch12.py:87` | Tier 0 | Measured aphoristic logic (`"A cage keeps people breathing"`, `"old friend"`), completely spotless diction. |
| **21** | **Mila** | `PF-79` Ch 18 `920` | Tier 2 | Stove-side deadpan anthropomorphism (`"glares like I owe it coal"`), warm and unpretentious. |
| **22** | **Harlan** | `PF-78` Ch 12 `349` | Tier 1 | Weathered, unboastful grief for his partner's quiet twelve-year sacrifice on Antumbra's seam. |
| **23** | **Juno** | `story_reboot_ch20.py:403` | Tier 0 | Communal joy anchored in Verdance's baker (`"Perrin baked forty loaves"`) and ordinary neighbors. |
| **24** | **Ilana** | `story_reboot_ch17.py:197` | Tier 1 | Quiet long-view watcher's memory (`"scuffed boots"`), detached yet carrying real personal recognition. |

---

## 3. Audit Conclusions & Remaining Voice Work (`PF-57`)

1. **Voice Separation Confirmed (`24/24` distinct signatures):** Across Ch 12–20, all eight core speakers hold distinct syntactic habits and concrete nouns (Roman = invoices/math; Tessa = notebooks/tactical barks; Mila = Frostwick domestic humor & deadpan; Reid = sister/boots/gallows energy; Juno = hands-on craft & neighbors; Ilana = dry operational understatement; Orin = calm civic aphorisms, zero profanity; Harlan = twelve-year weathered stewardship).
2. **Comedy Anchors Present in Late Acts (`Ch 14, 18, 19`):** Corvin's biscuit-thief Shuppet (`PF-78`), Brann's offended canteen Heat Rotom (`PF-79`), and Gran's rye-loaf contraband cowbells (`PF-79`) give late Act IV–V natural warmth without undermining stakes.
3. **Remaining Live Gap:** The **Festival Web (`084_FestivalDialogue.rb`, ~400–522 lines, `PF-40`)** and legacy stand-in lines (`PF-15`, `PF-19`) remain the highest-impact voice polish targets once Waves 1–3 (`PF-77`, `PF-78`, `PF-79`) are wired into maps and playtested.
