# Velmoran forms

Velmora's own regional variants. Data: `pbs/pokemon_forms_velmora.txt`, `pbs/moves_velmora.txt`,
`pbs/abilities_velmora.txt` (generated from one spec that checks every move and ability exists and that each form keeps
its species' base stat total). Code: `plugins/Prismfall Core/048_VelmoraForms.rb`. Test: `tools/harness/run_velmora_forms.rb`.

## How they fit the world

- **Velmoran forms are native.** Three hundred years under the Imprints reshaped these lines where they live. They're
  the opposite of *Imprinted variants* (other regions' forms, found only in Bleed zones; `POKEMON_AVAILABILITY.md`).
- **Every one of these species the player meets is Velmoran:** wild, gifts, eggs. Each line takes its look from one
  kingdom, but the form is region-wide, like Alolan forms in Alola.
- **Trainers keep their current form unless their entry says `Form = 1`.** Their movesets and balance stay as they are;
  local trainers can opt in one at a time (follow-up, below). Cameo champions from other regions stay form 0.
- Already-caught Pokémon keep their form. Each form is form 1 of its species, `FormName = Velmoran`.
- Until Gemini's sprites exist, Essentials shows the regular sprites.

## The forms

| Line | Kingdom | Types (was) | Signature | Found |
|---|---|---|---|---|
| Tropius | Elowen (the Gloamwood) | Grass/Fairy (Grass/Flying) | **Lantern Fruit**, **Gloam Harvest** | Marram Down after Badge 4 (25-28), Lantern Isle (46-50) |
| Goldeen → Seaking | Isenmar | Water/Ice (Water) | **Harpoon Lance** | rods from Act I on (Dyers' Ford, Thistledown Lea, Gossamer Deepwood, Frostwick, Ebbmouth, Reedholms) |
| Drifloon → Drifblim | Zenith (Lumen) | Electric/Flying (Ghost/Flying) | **Sky Lantern** | Thistledown Manor after Badge 4 (25-28), the Lowlight (39-43); Drifblim Act IV-V |
| Trapinch → Vibrava → Flygon | Ashkaar | Fire, then Fire/Dragon (Ground, Ground/Dragon) | **Cinder Song** | the Brass Dunes, Rib Road, Marrow Road (36-44); Vibrava in the Cinderglass Barrens |
| Ledyba → Ledian | Nadir | Bug/Fighting (Bug/Flying) | **Flurry Jab** | Gossamer Deepwood (29-31); Ledian at Mirror Mere |
| Bronzor → Bronzong | Antumbra | Ghost/Psychic (Steel/Psychic) | **Knell** | Bronzor (39-46) and Bronzong (64-70) where they already spawn |

(Chimecho was the first pick for the Antumbra bell, but the Gen 9 pack uses its form 1 for Mega Chimecho.)

---

### Velmoran Tropius: Grass/Fairy, the Gloamfruit Pokémon

**Dex:** *Born in the Gloamwood's endless dusk, its fruit stores what little light falls there and glows all night. Lost
travelers follow the glow home, and Elowen children tie ribbons to its neck in thanks.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Tropius | 99 | 68 | 83 | 72 | 87 | 51 | 460 |
| **Velmoran** | **104** | 55 | 80 | **88** | **95** | 38 | 460 |

- **Abilities:** Harvest / Sweet Veil. Hidden: **Gloam Harvest** (new): restores a used Berry at the end of *every*
  turn. Plain Harvest only manages that in sun; in the Gloamwood there's no sun, so the fruit learned to ripen without it.
- **Lantern Fruit** (new): Fairy, special, 80 power, 100% accuracy, 10 PP. 30% chance to lower the target's Attack.
  Learned at Lv 36.
- **Level-up highlights:** Draining Kiss 21, Aromatic Mist 26, Wide Guard 30, Lantern Fruit 36, **Strength Sap** 41,
  Moonblast 46, Moonlight 50. Learnable moves add Calm Mind, Trick Room, Pollen Puff, Life Dew, Heal Pulse and Misty Terrain;
  egg moves add Wish and Yawn. Its flying moves are gone (it can't fly any more).
- **Why it's fun:** a slow, bulky special tank that never runs out of Berry. Gloam Harvest with Sitrus heals a quarter
  every time it drops below half; with a Lum Berry it shrugs off a status every turn. Strength Sap and Lantern Fruit
  both cut the attacker's Attack, it can set Trick Room for itself, and Fairy turns Tropius's Dragon matchup around.
- **Design sketch (for Gemini):** same long-necked sauropod, darker and softer.
  - *Leaves:* no longer wings. Four broad leaves folded back along the flanks like a moth's wings at rest: deep
    moss-teal, edged and veined in pale silver-lilac, slightly translucent at the edges. They drape; they don't spread.
  - *Neck fruit:* five or six round **gloamfruit**, pale gold shading to rose, with a soft glow (one bright highlight
    pixel and a lighter halo ring each). This is the focal point of the design.
  - *Body:* bark-brown with moss on the back and legs, and a few tiny pale mushroom caps around the feet (a fairy ring).
  - *Face:* gentler, with soft lilac eyes. A couple of faded ribbons tied around the neck under the fruit.
  - *Palette:* bark #5B4636 / #7A5E48, moss #3E6B5A / #5E8F77, leaf edge #C9C3E6, fruit #F3D98B → #E9A6B5, glow #FFF4CF.
  - *Shiny:* night-blue leaves, with fruit that glows mint.
  - *Follower:* walks with the fruit swaying, and the glow pulses on a slow two-frame cycle.

---

### Velmoran Goldeen / Seaking: Water/Ice, the Ice Horn and Harpoon Pokémon

**Goldeen:** *It rams holes in the sea ice to breathe. Isenmar children race them across the frozen harbor, skating
behind on a rope tied to the tail.*
**Seaking:** *Its horn grows barbed from ramming through sea ice, and once it strikes it does not let go. In Isenmar a
fisher's worth is judged by the Seaking they have ridden.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Seaking | 80 | 92 | 65 | 65 | 80 | 68 | 450 |
| **Velmoran** | 80 | **105** | 72 | 50 | 71 | **72** | 450 |
| Goldeen | 45 | 67 | 60 | 35 | 50 | 63 | 320 |
| **Velmoran** | 45 | **72** | 62 | 33 | 50 | 58 | 320 |

- **Abilities:** Swift Swim / **Slush Rush**. Hidden: Lightning Rod, which cancels the form's Electric weakness.
- **Harpoon Lance** (new): Ice, physical, contact, 85 power, 100%, 10 PP. The target can't switch out or flee
  (Anchor Shot's effect). Seaking learns it on evolving. Ice Shard 20 and Icicle Crash 44 come by level; Liquidation,
  Icicle Spear, Ice Spinner and Avalanche are learnable.
- **Why it's fun:** a physical attacker you can fish up in Act I with Ice coverage nobody else has that early. It doubles
  its Speed in snow, and the harpoon pins a Dragon or a Ground type so it can't run.
- **Design sketch:** frost-white and steel-blue where the original is white and orange.
  - *Fins:* ragged like broken ice.
  - *Horn:* barbed, with two backward hooks, ivory with a dark tip.
  - *Body:* a rope-scar band near the tail fin (the harbor races).
  - *Seaking only:* rune-like nicks on its forehead from Isenmar riders.
  - *Palette:* body #EEF4F8 / #B9CFDD, markings #3C6E91, horn #E8DFC8 / #4A4440.
  - *Shiny:* aurora green markings.

---

### Velmoran Drifloon / Drifblim: Electric/Flying, the Spark Balloon and Sky Lantern Pokémon

**Drifloon:** *It drifts up the cliffs of the City Above on warm air, crackling. A child who holds its string gets a
static shock, but never floats away.*
**Drifblim:** *Lumen's lamplighters release them at dusk. They hang over the City Above all night, glowing with stored
lightning, and are reeled back in at dawn.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Drifblim | 150 | 80 | 44 | 90 | 54 | 80 | 498 |
| **Velmoran** | 130 | 50 | 60 | **100** | 70 | **88** | 498 |

- **Abilities:** Aftermath / Unburden. Hidden: **Electromorphosis**: each hit it takes charges its next Electric move.
- **Sky Lantern** (new): Flying, special, 70 power, 95%, 10 PP, raises the user's Sp. Atk by one every time. Drifblim
  learns it on evolving. Charge, Shock Wave, Electro Ball, Discharge and Thunderbolt come by level; Volt Switch,
  Thunder, Hurricane, Air Slash, Rising Voltage and Electric Terrain are learnable. Its Ghost moves are gone.
- **Why it's fun:** a snowballing special attacker. Every Sky Lantern makes the next hit bigger, and its big HP pairs with
  Electromorphosis (get hit, hit back twice as hard). Unburden with a Berry turns it fast mid-fight.
- **Design sketch:** a paper sky-lantern, not a ghost balloon.
  - *Balloon:* warm cream-and-amber, with visible paper ribs. It glows from inside (a lighter core) where the original
    is purple.
  - *Hands:* the two streamers become brass-tipped tether cords, with tiny sparks at the ends.
  - *Hat:* the puff becomes a little lamplighter's cap.
  - *Face:* the X mouth becomes a small round vent.
  - *Palette:* paper #F6E7C4 / #E0B977, core glow #FFF2B0, ribs #A07A45, cords #5A4A3A, sparks #FFF36B.
  - *Shiny:* moonlit blue paper.

---

### Velmoran Trapinch / Vibrava / Flygon: Fire, then Fire/Dragon

**Trapinch** (Ash Pit): *It digs its funnel in warm ash on the caldera's rim. Anything that slides in lands on embers, and
its jaws are waiting.*
**Vibrava** (Ember Hum): *Its wings can't lift it far yet. It beats them to fan the coals of Ashkaar's forges, and smiths
pay for the low hum it makes.*
**Flygon** (Cinderwing): *Ashkaar's legions ride them over the caldera. The cinder veil their wings hum into being is how
a scout tells a friendly rider from a raider.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Flygon | 80 | 100 | 80 | 80 | 80 | 100 | 520 |
| **Velmoran** | 80 | 90 | 75 | **105** | 70 | 100 | 520 |

(Trapinch and Vibrava keep their stats.)

- **Abilities:** Trapinch has Hyper Cutter / Arena Trap, hidden Sheer Force; Vibrava and Flygon have **Levitate**.
  **Fire/Dragon with Levitate is only weak to Rock and Dragon.**
- **Cinder Song** (new): Fire, special, sound, 90 power, 100%, 10 PP, hits both foes, 10% chance to burn (sound moves
  ignore Substitute). Vibrava and Flygon learn it at Lv 38. Fire Spin, Incinerate, Flamethrower, Dragon Pulse and
  Overheat come by level; Dragon Dance and Earthquake stay; Fire Blast, Heat Wave, Will-O-Wisp, Draco Meteor and
  Scorching Sands are learnable.
- **Why it's fun:** a fast mixed attacker with a typing that shrugs off most of the game's hitters. Arena Trap Trapinch is
  a menace in Act II, and Cinder Song is a strong spread move for doubles.
- **Design sketch:**
  - *Colours:* ash-grey and ember-orange where the original is sand-green.
  - *Wings:* Vibrava's and Flygon's are smoked glass with glowing orange veins, edges fading to cinder-black. The red
    eye-lenses become molten gold.
  - *Trapinch:* soot-black jaws, with a warm orange glow inside the mouth.
  - *Flygon only:* the tail fan carries an orange "banner" stripe (the legion mark).
  - *Palette:* body #5A5552 / #8A817A, ember #F07A2A / #FFB347, glow #FFE08A, wing glass #3B3836 at 60% value.
  - *Shiny:* blue flame.

---

### Velmoran Ledyba / Ledian: Bug/Fighting, the Shadowbox and Pit Brawler Pokémon

**Ledyba:** *Its spots faded long ago in Nadir's lightless mines. The colonies that came back up still box their own
shadows for hours, four fists blurring.*
**Ledian:** *The crowds at the Pit swear they hear one blow when it lands four. The pale stars on its shell are scars,
one for every bout it has won.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Ledian | 55 | 35 | 50 | 55 | 110 | 85 | 390 |
| **Velmoran** | 60 | **95** | 60 | 30 | 60 | 85 | 390 |

- **Abilities:** **Iron Fist** / Early Bird. Hidden: Scrappy, so its punches land on Ghosts.
- **Flurry Jab** (new): Fighting, physical, punching, 25 power, hits 2-5 times, 10 PP (Iron Fist powers it up).
  Ledyba learns it at Lv 22, Ledian on evolving. Mach Punch, Detect, Bulk Up, Drain Punch, Lunge and Close Combat come
  by level; the elemental punches, Power-Up Punch, Focus Punch, U-turn and Coaching are learnable.
- **Why it's fun:** Ledian finally gets to use its four fists. A real physical attacker for the early game, with Bulk Up,
  multi-hit punches that break Focus Sashes and Sturdy, and Iron Fist on every punch.
- **Design sketch:**
  - *Shell:* charcoal with **pale scar-stars** (Ledian) or faded dull spots (Ledyba) where the original is red with spots.
  - *Fists:* wrapped in cloth bands (pit tape), slightly bigger.
  - *Wings:* folded flat; it doesn't fly.
  - *Brow:* a dent in the antenna and a heavier brow.
  - *Palette:* shell #2F2C33 / #4C4752, stars #D9D2C3, body #E8D9A8, tape #C24A3A.
  - *Shiny:* gold shell with black stars.

---

### Velmoran Bronzor / Bronzong: Ghost/Psychic, the Mirror and Mourning Bell Pokémon

**Bronzor:** *Its back is a cold black mirror. In Antumbra it hangs above doorways, and whoever touches it sees, for an
instant, the face of someone they have lost.*
**Bronzong:** *Antumbra's chapels rang it once for every soul the glass took. Now it rings by itself, and the mourners know
what it means before the news comes.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Bronzong | 67 | 89 | 116 | 79 | 116 | 33 | 500 |
| **Velmoran** | **80** | 50 | 95 | **115** | 115 | 45 | 500 |

- **Abilities:** Levitate. Hidden: Cursed Body.
- **Knell** (new): Ghost, special, sound, 70 power, 100%, 10 PP. Double power if an ally fainted the turn before
  (Retaliate's effect). Bronzong learns it on evolving. Hex, Shadow Ball, Calm Mind, **Perish Song** and Trick Room come
  by level; Will-O-Wisp, Pain Split and Night Shade are learnable. Its Steel moves are gone.
- **Why it's fun:** a Trick Room special attacker and revenge-killer. When something falls, the bell answers at 140
  power, and Perish Song plus Levitate makes a nasty endgame. The trade-off is real: Ghost/Psychic takes four times
  damage from Dark and Ghost.
- **Design sketch:**
  - *Body:* dark verdigris bronze (green-black) with a **cracked glass inlay** across the face, where the original is
    bright bronze. The "eyes" glow pale violet behind the glass.
  - *Bronzong:* faint ribbons of mourning cloth hang from the rim.
  - *Bronzor's back:* a black mirror with one pale highlight.
  - *Palette:* bronze #2E3B36 / #4F6159, verdigris #6E9C8C, glass #B9B4D9, glow #E6D8FF, cloth #3A2F45.
  - *Shiny:* gold bell with crimson glass.

---

## Sprites Gemini needs (per form)
Same file names as the species' own with `_1`, in every folder the species has: `Graphics/Pokemon/Front`, `Back`,
`Front shiny`, `Back shiny`, `Icons`, `Icons shiny`, `Characters/Followers` (+ shiny followers if the game uses them),
and the EBDX battler folders if EBDX looks forms up there. 12 species: TROPIUS, GOLDEEN, SEAKING, DRIFLOON, DRIFBLIM,
TRAPINCH, VIBRAVA, FLYGON, LEDYBA, LEDIAN, BRONZOR, BRONZONG.

## Follow-ups
- **Trainers (done 2026-12-14, first pass):** 15 local generic trainers field the forms on every difficulty, each with a
  legal moveset that uses the signature move where the Pokemon has it: Noelani's Tropius (Lantern Isle); fishers Hale's
  Goldeen (Thistledown Lea) and Pike's Seaking (Lake Sallow); Corbin's Drifloon (Meridian Mainline) and Zia's Drifblim
  (Conductors' Causeway); Kadir's and Cyrus's Trapinch (Rib Road, Marrow Road), Gideon's Vibrava (Cinderglass Barrens),
  Brask's and Dunstan's Flygon (Jawbone Ridge, Duneholt Undersands); Morwenna's Ledyba (Dyers' Ford) and Linden's Ledian
  (Gossamer Deepwood); Anwar's Bronzor (Ossuary of Dunes), Ilia's and Seren's Bronzong (Yesterday's Road, Downflame Road).
  Gym trainers, Wardens, rivals and story bosses keep the regular forms (gym balance; bosses only with Reuben's OK).
  `run_velmora_forms.rb` checks them. Still to do: a win-rate pass once `run_winrates.rb` is on the post-reboot caps.
- **Encounters:** Ledyba and Bronzor already spawn outside their home kingdoms (fine, the form is region-wide). A Nadir
  mine slot for Ledyba and an Antumbra slot for Bronzor would put each where its lore is.
- **Codex / walkthrough:** list the forms on the species pages.
- More forms: Ossaria (Ground/Rock) has none yet.
