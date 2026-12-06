# Proposal: Froslass Yuki-onna Quest ("The Hearth in the Whiteout") & Lore-Accurate Pokédex Quests ("Myths of Velmora")

**Date:** 2026-12-05  
**Requested by:** Reuben  
**Author:** Gemini (Design Proposal + Optional Map/Sprite Deliverables; Claude owns `plugins/Prismfall Trials/`, `design/`, `story/`, `pbs/`)  
**Canon & Engine Audits Verified Against:**
- `design/EVENT_POKEMON.md` (52 existing EventMons — **0 duplicates**)
- `design/TRIALS_QUESTS.md` (111 existing Trial quests — **0 duplicates**)
- `design/POKEMON_AVAILABILITY.md` (elevates bare `Spiritomb` & `Larvesta` statics cleanly into full Pokédex quests)
- `design/warden_gates.json` (SPINE Rev 16 Warden-Gate horizon rule audited for every entry)
- `design/MEGA_EVOLUTION.md` §3.4–3.5 (respects Gen 9 Pack 3.2.5 harness lock + wild-boss Mega rule; includes clean Phase 2 hooks for `FROSLASSITE` & `CHANDELURITE`)
- Zero Main-Story Legendaries (`S160` compliant — 100% powerful non-legendary Pokémon)

---

## Part 1: Flagship Quest — Froslass Yuki-onna Arc (`IS_YUKI_HEARTH`)

### *"The Hearth in the Whiteout"*
- **Kingdom / Trial Board:** Isenmar · *The Tally* (`IS_YUKI_HEARTH`)
- **Chapter & Unlock Gate:** Chapter 11 · `badges >= 10` (immediately after Anja's Ice Gym 10, cap 51; wild `FROSLASS` is already Lv 51–54 at 10% on `728 Stillwater` in `pbs/encounters.txt:1774`).
  - *SPINE Rev 16 Warden-Gate Note:* Ghost hits Ilsa (Gym 12 Psychic) & Ysolde (Gym 14 Ghost) super-effectively. Because wild Froslass is already catchable on `728 Stillwater` right after Badge 10, `badges >= 10` matches current wild progression cleanly. If Ilsa/Ysolde strictly gate Ghost gifts once their `warden_gates.json` `answers` arrays are populated, Claude can trivially move the final cairn recruitment beat (or full quest unlock) to `badges >= 12` or `badges >= 14` without altering a single scene beat.
- **Locations:** `710 Snowbriar` (rumor & Tally posting) → `704 Frostfang Pass` (blizzard lure) → **New Interior Map: `Frostfang Cabin — The Hearth in the Whiteout`** *(Gemini can build this dedicated `prismfall-map-v2` interior + Yuki-onna overworld/portrait sprite on approval!)*
- **Anime & Folklore DNA:**
  1. **Pokémon Horizons Ep. 160 (*"Yumeko and Roy's Song"*)**: Lost in a blizzard, guided by Misdreavus/ghost-lanterns to a warm hidden mountain cabin kept by a singing woman (*"Yumeko"*, a Froslass using telepathy & illusion) who tries to force an eternal "bond" to keep the traveler forever — shattered when told *"a true bond isn't forcing someone to stay, it's genuine care and trust"*; afterwards the cabin vanishes into driven snow, leaving only a **small stone cairn and a white winter flower**.
  2. **Pokémon DP Ep. 116 (*"The Drifting Snorunt"*)**: Snow-spirit illusions in a mountain whiteout & frozen hostages in an ice-rimmed den.
  3. **Pokémon Legends: Arceus Request 82 (*"Traces of a Lost Village"*)**: Classic Japanese *Yuki-onna* mountain-hut refuge & broken-vow tragedy.
  4. **Froslass Pokédex Lore (DPPt / HGSS / SM / SwSh / PLA)**: Born from the lingering regrets of a woman lost on a snowy mountain; −60 °F breath; knocks on doors in blizzards (*"do not open it"*); freezes humans and Pokémon she loves and lines them up neatly as ice decorations in her hidden den.
- **Velmora Thematic Resonance (Why This Belongs in Prismfall):**
  - Velmora's entire central tragedy is **Fixing people in glass to "keep them safe forever"** vs **choosing freedom, risk, and real connection**. Froslass freezing lost travelers and Pokémon in her warm illusory cabin (*"The storm can't touch you if you stay with me"*) is an intimate, haunting folkloric mirror of the Sovereign's Fixing!

### Act-by-Act Script & Gameplay Beats

1. **Act I — *Three Knocks in a Whiteout* (`710 Snowbriar`):**
   - **Giver:** Old trapper **Kari** by the Snowbriar lodge hearth (`pf_quest_run(:IS_YUKI_HEARTH, :offer)`).
   - **Hook:** Two couriers' Pokémon (a Delibird and a Sneasel) went missing on `704 Frostfang Pass` during a sudden whiteout. Kari warns: *"If you hear three slow knocks in a whiteout — or see chimney smoke where no timber stands — do not open the door. The mountain remembers everyone it took."*
2. **Act II — *Lanterns in the Snow* (`704 Frostfang Pass`):**
   - Walking the upper cliffside trail triggers a sudden **whiteout weather shift** + faint echoing lullaby BGS (`Wind - Isenmar.ogg` hushed).
   - A lone **Misdreavus** and two blue-flamed **Litwick** drift along a snowbound fissure previously blocked by drift-snow, beckoning the PC toward a **warmly lit timber cabin** nestled against the glacier wall (`SE`: three slow wooden knocks, then the door creaks open by itself).
3. **Act III — *Signe's Hearth* (New Interior Map — Warm Illusion State):**
   - Inside is **impossibly cozy**: crackling blue-amber hearth, hanging herbs, steam rising from two bowls of broth, a Misdreavus humming softly, and a pale, gentle woman in a **white-and-crimson fur-trimmed kimono-cloak** named **Signe** (Isenmar-native counterpart to *Yumeko*).
   - **Subtle Uncanny Clues (Explore Before Confrontation):**
     - Her dialogue plays with a subtle telepathic chime — *her lips never move when she speaks*.
     - Touching the hearth logs: *"The fire is bright, yet the logs are frost-cold."*
     - Examining the broth bowl: *"Steam curls off the surface, but the spoon clicks against solid ice."*
     - **The Back Curtain (Trigger):** Pulling aside the crimson drape at the back of the cabin reveals the **Frozen Gallery** — neatly lined-up translucent ice sculptures housing the missing courier's **Delibird**, **Sneasel**, and an old snowbound traveler's **Vulpix** (alive in stasis, preserved like museum glass).
4. **Act IV — *A Bond Is Not a Cage* (Illusion Shatter + 2-Bar Boss Battle):**
   - Signe glides silently behind the PC, lantern flames turning glacial blue:
     - **Signe**: *"They were shivering so badly. Nobody gets cold in here. Nobody leaves. Stay by the hearth with me — I will keep you safe forever."*
   - **Choice (Prismfall Resonance Moment):**
     - `> "Keeping someone frozen isn't love. Let them go."` *(Triggers truth shatter!)*
     - `> "I know what it feels like to lose people to the cold — but you can't trap them."` *(Triggers truth shatter + `HARMONY` sympathy flag!)*
   - **Cutscene Beat:** The cabin walls shatter into swirling snow-motes (screen flash + `Pokemon.play_cry(:FROSLASS)`), dropping the player onto `:SNOWY_MOUNTAIN` / `:FROZEN_LAKE` against a **2-Bar Boss Froslass (`Lv 52`, `CURSEDBODY`)**:
     - **Bar 1:** `BLIZZARD`, `HEX`, `WILLOWISP`, `AURORAVEIL` (field-boosted snow/veil pressure).
     - **Bar 2 Shield Break:** *"The forced illusion cracks — frostbite wind howls through the ruin!"* Gains +1 Speed & switches into desperate `ICEBEAM`, `SHADOWBALL`, `DESTINYBOND`, `BITTERMALICE` (or `FROSTBREATH` / `OMINOUSWIND`).
     - *Note (`MEGA_EVOLUTION.md` §3.4–3.5):* Wild bosses cannot Mega Evolve in Essentials, and Gen 9 Pack 3.2.5 harness doesn't place Z-A stones yet. **Phase 2 Hook:** Once harness moves to 3.3.8 (post-Badge 12), revisiting the cairn with Froslass in lead grants **`FROSLASSITE`**!
5. **Act V — *The Cairn and the White Flower* (Aftermath & Voluntary Bond):**
   - The blizzard stops. The cozy cabin is **gone** — replaced by a collapsed, century-old timber frame, a **small snow-covered stone cairn**, and a **single white winter flower** pushing through the frost. The thawed Delibird, Sneasel, and Vulpix wake safely and bound back toward Snowbriar.
   - **Resonance Choice at the Cairn:**
     - `> Lay a warm hearth-coal beside the white flower and speak kindly.` (`RES+1` Harmony): The snow behind you parts; **Froslass** drifts forward — no illusions, no cold mist — and taps an empty Poké Ball gently with her sleeve. **She chooses to travel with you freely.**
     - `> Turn away in silence.` (Neutral): You still earn the Tally bounty & Never-Melt Ice; Froslass watches from the ridge and can be invited later if you return and leave a flower (`:on_ko => :retry` / zero missable lock!).

### `Prismfall::EventMons` Spec (`IS_YUKI_FROSLASS`)
```ruby
:IS_YUKI_FROSLASS => {
  :species       => :FROSLASS,
  :level         => 50,
  :gender        => 1,          # Female (required for Froslass)
  :ability       => :CURSEDBODY,
  :nature        => :TIMID,
  :item          => :NEVERMELTICE,
  :moves         => [:ICEBEAM, :HEX, :WILLOWISP, :DESTINYBOND],
  :special_moves => [:BITTERMALICE], # optional flavor swap for :HEX if Claude approves thematic signature!
  :ivs           => { :SPEED => 31, :SPECIAL_ATTACK => 31, :HP => 25 },
  :kind          => :boss_joins,
  :boss_level    => 52,
  :boss_bars     => 2,
  :on_ko         => :retry,
  :quest         => :IS_YUKI_HEARTH,
  :tally_pts     => 4,
}
```

### Gemini-Owned Deliverables Ready to Build (If Approved)
1. **Interior Map:** `Frostfang Cabin — The Hearth in the Whiteout` (2-state cozy hearth + curtain-curtained **Frozen Gallery** back alcove, built to `prismfall-map-v2` with sculpted winter void, warm hearth glow, and icy display pedestals).
2. **Yuki-onna Human Disguise ("Signe") Sprite Kit:**
   - 1 crisp overworld sheet (`NPC_SIGNE.png`, 4×4 exact2×, pale kimono-cloak with crimson sash).
   - 1 Desolation-style dialogue portrait (`SIGNE.png` — strictly ONE portrait per Law #6!).
   - 3 frozen-Pokémon ice-sculpture prop tiles (Delibird / Sneasel / Vulpix in translucent glacial crystal).

---

## Part 2: Lore-Accurate Powerful Pokémon Pokédex Quests (*"Myths of Velmora"*)

Ten curated, high-impact **non-legendary** Pokémon quests — **1–2 per Kingdom**, **0 overlap** with the 52 existing `EVENT_POKEMON.md` entries, **every single one built around canonical Pokédex horror/mythology** and **audited against `design/warden_gates.json` (SPINE Rev 16)**:

| # | Pokémon (Reward Lv · Ability) | Quest Title & ID | Kingdom · Trial | Ch · Badge Gate | Verified Map(s) | Canonical Pokédex Lore Hook | Signature Gameplay Twist & Special Reward |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **1** | **Froslass** (Lv 50 · `CURSEDBODY`) | **The Hearth in the Whiteout** `IS_YUKI_HEARTH` | Isenmar · *The Tally* | Ch 11 · `badges >= 10` *(Rev 16 note above)* | `710 Snowbriar` → `704 Frostfang Pass` → *Cabin* | Woman lost on a snowy mountain; knocks in blizzards; freezes beloved humans/Pokémon as ice art in her den (`HZ160`/`DP116`/`PLA Req 82`). | Uncanny warm cabin exploration → Frozen Gallery reveal → 2-bar Boss Froslass → stone cairn & white flower Resonance choice (`NEVERMELTICE`; Phase 2 `FROSLASSITE`). |
| **2** | **Spiritomb** (Lv 64 or scaled Ch6 Lv 34 · `INFILTRATOR`) | **One Hundred and Eight** `OS_ODD_KEYSTONE` *(elevates `POKEMON_AVAILABILITY.md` L48 bare static!)* | Ossaria / Antumbra · *Rolls of Unearthing* | Ch 14 · `badges >= 14` *(after Ysolde — zero Ghost/Dark clash!)* | `624 Ossuary of Dunes` → `760 Obsidian Barrows` | *"Formed by uniting 108 spirits. Bound to a fissure in an Odd Keystone for misdeeds 500 years ago."* (DPPt / PLA) | Replaces tedious 32-NPC grind with **9 Echo-Bundles (12 spirits each = 108)** across Bleed zones; each bundle whispers a 2-line AF 290 confession before a 2-bar `:NEW_MOON` Boss Spiritomb (`PAINSPLIT`, `NASTYPLOT`, `SPELLTAG`). |
| **3** | **Mimikyu** (Lv 65 · `DISGUISE`) | **Do Not Lift the Hem** `EL_MIMIKYU_HEM` | Elowen · *The Quiet Way* | Ch 15 · `badges >= 14` *(matches Badge 14 avail tier; alt `>= 18` if Nyx/Sigrun gate Fairy)* | `145 Lantern Theatre Backstage` (Saltmere revisit!) | *"Conceals its terrifying appearance beneath an old rag so it can get closer to people... A scholar who saw underneath died from the shock."* (Sun/Moon) | Gather 3 costume-mending scraps & **stitch Mimikyu's torn rag in the dark**. Live temptation prompt *"Peek under the hem?"*: peeking triggers static-scream enraged boss (`RES-1`); keeping eyes shut earns trust, a fair `:GRAND_STAGE` spar & loyal Mimikyu (`SHADOWSNEAK`, `SWORDSDANCE`, `PLAYROUGH`, `LIFEORB`). |
| **4** | **Basculegion** (Lv 62 · `ADAPTABILITY`) | **The Upstream Wake** `IS_UPSTREAM_WAKE` | Isenmar · *The Tally* | Ch 15 · `badges >= 14` *(after Ysolde — Water/Ghost hits neither Magnus nor Nyx!)* | `160 Ebbmouth` → `723 Sea Grotto` → `728 Stillwater` | *"Clads itself in the souls of comrades that perished before fulfilling their goals of journeying upstream."* (PLA / SV) | Escort a lone scarred White-Striped Basculin past 3 shattered Ebb sluice-weirs (`Surf`/current puzzle). At the summit falls, fallen comrades' spirits surge around it into a 2-bar `:WATER_SURFACE` Boss Basculegion (`WAVECRASH`, `LASTRESPECTS`, `AQUAJET`, `MYSTICWATER`; player choice picks Male or Female form!). |
| **5** | **Absol** (Lv 64 · `SUPERLUCK` / `JUSTIFIED`) | **The Blamed Messenger** `OS_BLAMED_MESSENGER` | Ossaria / Nadir · *Rolls of Unearthing* | Ch 15 · `badges >= 14` *(after Ysolde — Dark hits neither Magnus nor Nyx!)* | `801 The Slag Mesa` / `784 Darkglass Mine` | *"Senses coming disasters and appears before people only to warn them... superstitiously blamed for bringing doom."* (RSE / Moon) | Panicked overseers try to chase a howling Absol off the slag terrace. Siding with Absol & following it up the faultline uncovers a fatal hairline collapse — ringing the evacuation bell saves the camp just as the rockslide hits! Honor-spar earns Absol (`PLAYROUGH` egg move, `SUCKERPUNCH`, `NIGHTSLASH`, `SCOPELENS`). |
| **6** | **Volcarona** (Lv 68 · `FLAMEBODY`) | **When the Ash Hid the Sun** `AS_ASHEN_SUN` *(expands Cinderhorn Hermit lore!)* | Ashkaar · *Trial by Flames* | Ch 16 · `badges >= 15` *(after Magnus Steel — zero Fire/Bug clash with Ilsa/Magnus!)* | `666 Cinderhorn Caldera` / `861 Thornwar Marches` | *"When volcanic ash darkened the atmosphere, it is said that Volcarona's fire provided a replacement for the sun."* (Black / Y) | Volcanic ash-storm blacks out the caldera (`:ASHEN_WASTE`). Follow ember-scale trails rescuing stranded miners & relight 3 Ash-Shrine Braziers. Awakens 2-bar Boss Volcarona whose Bar-2 break burns away the ash into blazing daylight (`QUIVERDANCE`, `FIERYDANCE`, `BUGBUZZ`, `MORNINGSUN`, `HEAVYDUTYBOOTS`). |
| **7** | **Hisuian Zoroark** (Lv 69 · `ILLUSION`) | **Wounds of the Banished** `AN_BANISHED_FOX` | Antumbra · *Rite of Reflection* | Ch 16 · `badges >= 15` *(after Magnus — Normal/Ghost hits neither Nyx nor Celestine!)* | `440 Gloaming` → `840 Blindwater` / `844 Lightless Deep` | *"Exiled from human lands out of fear, perished in the cold, reborn from bitter malice... yet fiercely compassionate to those it trusts, especially Hisuian Zorua."* (PLA / SV) | Travelers are driven back by waking nightmares (including a phantom Juno/Kestrel accusing the PC!). Spotting crimson fur tufts & a shivering Hisuian Zorua behind the mirage reveals a mother defending her cub from Meridian sweepers. Lowering your guard / stopping the sweepers leads to an honor-duel on `:NEW_MOON` — **sole source of Hisuian Zoroark in Velmora** (`BITTERMALICE`, `NASTYPLOT`, `HYPERVOICE`, `FLAMETHROWER`, `SPELLTAG`). |
| **8** | **Chandelure** (Lv 71 · `FLASHFIRE`) | **The Unburning Wick** `AN_UNBURNING_WICK` | Antumbra · *Rite of Reflection* | Ch 16 · `badges >= 15` *(after Magnus — Ghost/Fire hits neither Nyx, Celestine, nor Sigrun!)* | `380 Gravenmoor` Lantern Hospice / `546 Thistledown Manor` revisit | *"Being consumed in Chandelure's flame burns up the spirit, leaving the body behind."* (White / B2W2) | Residents fall into waking comas staring at an ornate violet chandelier that never burns oil. Shadow-deduction puzzle: spot & snuff the 3 decoy Litwicks that cast *no shadow* before the chandelier drops into a 2-bar `:HOLLOW_CATHEDRAL` Boss Chandelure (`SHADOWBALL`, `FLAMETHROWER`, `ENERGYBALL`, `CALMMIND`, `CHARCOAL`; **Phase 2 `CHANDELURITE` hook!**). |
| **9** | **Annihilape** (Lv 72 · `DEFIANT`) | **The Rage That Outlived the Body** `NA_UNFETTERED_RAGE` | Nadir · *The Gutter Book* | Ch 17 · `badges >= 16` *(after Nyx Dark — Fighting/Ghost hits neither Celestine nor Sigrun!)* | `688 Echo Coliseum` / `263 The Iron Pit` (night revisit) | *Primeape (Sun): "Becomes so angry it dies... its face looks peaceful in death."* / *Annihilape (Scarlet): "Anger rose beyond a critical point, gaining power unfettered by its physical body."* | An undefeated pit-champion Primeape kept swinging past death; its phantom haunts the midnight ring. 2-bar `:COLOSSEUM` Boss Annihilape punishes reckless multi-hits via `RAGEFIST`, rewarding burn/Protect/calculated burst play. Beating it honourably loosens its spectral shackles — its face turns peaceful — and it joins (`RAGEFIST`, `DRAINPUNCH`, `BULKUP`, `TAUNT`, `LEFTOVERS`). |
| **10** | **Aegislash** (Lv 76 · `STANCECHANGE`) | **The Blade That Measures Kings** `CR_KINGS_BLADE` | Crownhaven / Aurelia · *Hall of Petitions* | Ch 18 · `badges >= 17` *(after Celestine Fairy — Steel/Ghost doesn't answer Sigrun Dragon!)* | `826 Aurelia — Gilded Throne Vault` | *"Detects innate qualities of leadership... Once upon a time, a king with an Aegislash reigned over the land; his Pokémon drained him of life, and his kingdom fell with him."* (X/Y/Shield) | **Direct mirror to Gilded King Aurelius!** The untouched Reliquary Blade in Drowned Aurelia puts you through 3 spectral court dilemmas (control vs mercy, myth vs truth, crown vs sacrifice) before a rhythmic 2-bar `:HOLLOW_CATHEDRAL` Boss Aegislash duel. Defeated, it bows flat in the dust (`KINGSSHIELD`, `SHADOWBALL`, `FLASHCANNON`, `SACREDSWORD`, `WEAKNESSPOLICY`). |
| **11** | **Kingambit** (Lv 78 · `SUPREMEOVERLORD`) | **Crown of the Last Cohort** `AS_LAST_COHORT` | Ashkaar · *Trial by Flames* | Ch 19 · `badges >= 17` *(after Celestine Fairy — Dark/Steel doesn't answer Sigrun Dragon!)* | `684 Grudgestone` → `820 Hanging Stair` → `460 Wyrmrest` | *"Only a Bisharp that stands above all others in its vast army can evolve into Kingambit."* (Scarlet / Violet) | Literally enacts Kingambit's Gen 9 evolution myth as a warfront quest! Accompany a scarred, blade-chipped Bisharp holding a `LEADER'S CREST` to defeat **3 Rival Bisharp Cohort Captains** (flanked by Pawniards). After the 3rd captain kneels, it ascends into a 2-bar `:COLOSSEUM` Boss Kingambit demanding one final duel against *you* (`KOWTOWCLEAVE`, `SUCKERPUNCH`, `IRONHEAD`, `SWORDSDANCE`, `BLACKGLASSES`). |

---

## Part 3: Warden-Gate & System Compliance Summary (For Claude)

- **SPINE Rev 16 Warden-Gate Audit:**
  - Quests `#2` (`Spiritomb`), `#4` (`Basculegion`), `#5` (`Absol`), `#6` (`Volcarona`), `#7` (`Hisuian Zoroark`), `#8` (`Chandelure`), `#9` (`Annihilape`), `#10` (`Aegislash`), and `#11` (`Kingambit`) all sit cleanly outside every Warden `b+1` / `b+2` type-answer horizon!
  - Quests `#1` (`Froslass`, `badges >= 10`) and `#3` (`Mimikyu`, `badges >= 14`) match their exact existing wild/availability badge tiers (`pbs/encounters.txt:1774` & `POKEMON_AVAILABILITY.md:80`), with clean optional later-badge toggles noted if Ilsa/Ysolde/Nyx/Sigrun lock those types when their `warden_gates.json` entries are populated.
- **Zero Duplicate EventMons:** Checked against all 52 entries in `design/EVENT_POKEMON.md` and all 111 quests in `design/TRIALS_QUESTS.md` (explicitly skipped Gimmighoul/Gholdengo, Charcadet/Ceruledge/Armarouge, Deino/Hydreigon, and G-Yamask/Runerigus because they already have quests!).
- **Implementation Modularity:** Can be added cleanly as a single new plugin data file (`plugins/Prismfall Trials/136_EventMons_DexMyths.rb` + quest rows in `11x_Quests_*.rb`) with zero edits to core battle plugins.
- **Optional Gemini Art/Map Package:** Ready to build on Reuben's go-ahead — starting with **Frostfang Cabin (The Hearth in the Whiteout)** + **Signe (Yuki-onna human disguise OW + 1 Desolation portrait)** + **3 Frozen Pokémon Ice-Sculpture prop tiles**, plus optional custom overworld/prop accents (Odd Keystone Well, Reliquary Aegislash Pedestal, Ash-Shrine Braziers, Torn Mimikyu Costume Table).
