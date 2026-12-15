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
| Baltoy → Claydol | Ossaria | Rock/Ghost (Ground/Psychic) | **Tombstone** | Baltoy on the Rib Road and in the Ossuary of Dunes (38-43); Claydol in Crownhaven and on the Antumbra border |
| Murkrow → Honchkrow | Crownhaven | Steel/Dark (Dark/Flying) | **Iron Verdict** | Murkrow on the Ferrymen's Mile at night after Badge 2 (rare), then Zenith; Honchkrow wild with 10 badges and up (or a Dusk Stone) |
| Kricketot → Kricketune | Crownhaven (the Basilica choir) | Bug/Steel (Bug) | **Vesper Toll** | Kricketot in Elowen's meadows from the start (Marram Down, Gossamer Wood, Thistledown Lea, Dyers' Ford) |
| Barboach → Whiscash | Zenith (the Sluiceworks) | Water/Electric (Water/Ground) | **Silt Shock** | rods on the Dyers' Ford, Thistledown Lea, Frostwick, Ebbmouth and the Reedholms, from Badge 4 (Whiscash rates C) |
| Hoothoot → Noctowl | Antumbra | Dark/Psychic (Normal/Flying) | **Owl's Vigil** | Hoothoot at night from the start (the Ferrymen's Mile, Windfall Row) |
| Sunkern → Sunflora | Ashkaar (the caldera) | Grass, then Grass/Fire (Grass) | **Cinder Bloom** | Sunkern in Thistledown Lea's grass; Sunflora with a Sun Stone |
| Ducklett → Swanna | Isenmar (Rimeholt's lake) | Ice/Fairy (Water/Flying) | **Frost Waltz** | Ducklett at the Dyers' Ford |
| Woobat → Swoobat | Nadir (the deep mines) | Poison/Psychic (Psychic/Flying) | **Miasma Note** | Woobat in the Brinecut Mine; Swoobat by friendship |

(Chimecho was the first pick for the Antumbra bell, but the Gen 9 pack uses its form 1 for Mega Chimecho.)

**Wave 2 (2026-12-14).** Reuben: "we should look into more velmoran forms, dont go overboard but definitely show love."
Three lines: one for each kingdom that had none (Ossaria, Crownhaven) and one for a Pokémon that never gets picked
(Kricketune). Rejuvenation's Aevian forms are the model: each gets a new typing, a new spread on the same total and a
signature move, and none repeats an Aevian species. Every one of the three makes the early game a little harder, not
easier: Velmoran Baltoy loses the Ground type that answered Rook, Velmoran Murkrow loses the Flying type that answered
Tamsin, and Velmoran Kricketune's Steel is weak to Kaito's Fighting (`design/POKEMON_BY_BADGE.md` counts the answers).

**Wave 3 (2026-12-14).** Reuben: "generate more altforms, focus on the pokemon upto band B". Five lines whose strongest
form is band D, one for each kingdom that had a single line (Zenith, Antumbra, Ashkaar, Isenmar, Nadir), all common
early and all usually boxed. None is an Aevian species, and none answers an early Warden it didn't before: Velmoran
Sunkern stays pure Grass (it's wild before Tamsin; the Sun Stone after Rook makes Sunflora Grass/Fire), and Velmoran
Hoothoot's Dark/Psychic is four times weak to Tamsin's Bugs. The ratings (`design/POKEMON_STRENGTH.md`, by the regular
Pokémon nearest in base stats): Whiscash C, Noctowl, Sunflora, Swanna and Swoobat D. Velmoran Whiscash's C moves
Barboach's rod slots to Badge 4.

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

### Velmoran Baltoy / Claydol: Rock/Ghost, the Tomb Idol and Tomb Warden Pokémon

**Baltoy:** *Ossaria buried a clay Baltoy with every Elector to guard the tomb. When the Bleed came they woke, and they
still spin through the ossuaries at night, counting the dead.*
**Claydol:** *Its eyes are painted on, and they open only for grave robbers. The Mural Gallery's curators leave a Claydol
standing at the frieze every night and find the floor swept clean by morning.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Claydol | 60 | 70 | 105 | 70 | 120 | 75 | 500 |
| **Velmoran** | 60 | **100** | 100 | 45 | 110 | **85** | 500 |
| Baltoy | 40 | 40 | 55 | 40 | 70 | 55 | 300 |
| **Velmoran** | 40 | **60** | 60 | 25 | 60 | 55 | 300 |

- **Abilities:** Levitate. Hidden: **Mummy** (Ossaria's bandaged dead: whatever touches it loses its ability).
- **Tombstone** (new): Rock, physical, 90 power, 95%, 10 PP. It counts as Ghost type as well as Rock type for
  effectiveness, the way Flying Press counts as Flying, so it hits Ghost and Psychic types hard and **passes through
  Normal types**. Claydol learns it on evolving. Rapid Spin, Stealth Rock, Shadow Claw, Curse, Rock Slide, Stone Edge,
  Earthquake and Poltergeist come by level; Will-O-Wisp, Pain Split and Body Press are learnable.
- **Why it's fun:** the only Rock/Ghost in the game: immune to Normal and Fighting, and Levitate takes away its Ground
  weakness. A hazard setter that spins hazards away and blocks the foe's spin, with a dual-type nuke. The catch: weak to
  Water, Grass, Steel, Ghost and Dark, and Tombstone is useless against a Normal type.
- **Design sketch:**
  - *Body:* sun-baked terracotta with funeral paint: ochre and bone-white bands, the eyes painted shut in black.
    Where the original's eyes are red, Claydol's open eyes are a cold green glow.
  - *Claydol:* bandage strips trail from its arms; the head carries a cracked mural glyph (an Unown-N shape).
  - *Baltoy:* a single bandage wound round the base it spins on.
  - *Palette:* terracotta #B5653A / #8A4527, ochre #D9A441, bone #EDE3CC, paint #1E1A1A, glow #8FE3B0.
  - *Shiny:* black basalt with gold paint.

### Velmoran Murkrow / Honchkrow: Steel/Dark, the Gilt Crow and Ravenmaster Pokémon

**Murkrow:** *Three centuries of gilt dust from the Basilica's crown-spire have plated its feathers. Crownhaven says the
Crown stands as long as the crows roost on it.*
**Honchkrow:** *The Crown's ravenmaster. It never strikes first: it waits for the accused to speak, then answers with an
iron beak. The palace guard salute it in the halls.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Honchkrow | 100 | 125 | 52 | 105 | 52 | 71 | 505 |
| **Velmoran** | 100 | 125 | **80** | 60 | **70** | 70 | 505 |
| Murkrow | 60 | 85 | 42 | 85 | 42 | 91 | 405 |
| **Velmoran** | 60 | 90 | **60** | 50 | **55** | 90 | 405 |

- **Abilities:** Insomnia, Super Luck. Hidden: Prankster (Murkrow), Moxie (Honchkrow).
- **Iron Verdict** (new): Steel, physical, contact, 60 power, 100%, 10 PP. Double power if the target has already moved
  this turn (Payback's effect). Honchkrow learns it on evolving (Dusk Stone). Metal Claw, Assurance, Taunt, Sucker Punch,
  Night Slash, Iron Defense, Swords Dance, Iron Head and Foul Play come by level; Knock Off, Throat Chop and Parting
  Shot are learnable.
- **Why it's fun:** slow on purpose. Moving last, Honchkrow's Iron Verdict hits at 120; it keeps Sucker Punch for
  anything faster and snowballs with Moxie. Steel/Dark resists nine types and is immune to Psychic and Poison; its
  weaknesses are Fire, Ground and a double one to Fighting.
- **Design sketch:**
  - *Body:* gunmetal-black feathers whose tips are gilt, as if dipped in gold leaf; the eyes a pale gold.
  - *Honchkrow:* the "hat" becomes a small iron crown-crest; its white chest ruff is a pleated court collar.
  - *Murkrow:* a single gilt feather sticks up like a quill.
  - *Palette:* gunmetal #2B2E36 / #464B57, gilt #D4AF37 / #F2D675, collar #EFE9DC, eye #FFE9A3.
  - *Shiny:* white-silver feathers with rose-gold tips.

### Velmoran Kricketot / Kricketune: Bug/Steel, the Chime and Bellwing Pokémon

**Kricketot:** *Its antennae ring when they touch like tiny brass bells. Elowen children carry one in a jar to practice
their singing, and it rings back the right note.*
**Kricketune:** *Crownhaven's choirmasters took them from the Elowen meadows to the Basilica belfries, and in three
hundred years their wings tuned themselves to the bells. They sing Vespers with the choir.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Kricketune | 77 | 85 | 51 | 55 | 51 | 65 | 384 |
| **Velmoran** | 77 | 50 | **71** | **85** | **61** | 40 | 384 |
| Kricketot | 37 | 25 | 41 | 25 | 41 | 25 | 194 |
| **Velmoran** | 37 | 25 | **51** | 25 | 41 | 15 | 194 |

- **Abilities:** Kricketot: Shed Skin; hidden Punk Rock. Kricketune: **Punk Rock**, Swarm; hidden Technician.
- **Vesper Toll** (new): Steel, special, sound, 70 power, 100%, 10 PP, hits every foe. Kricketune learns it at 26, after
  Sing, Mirror Shot and Echoed Voice; then Screech, Bug Buzz, **Quiver Dance** and Perish Song. Hyper Voice, Flash
  Cannon and Dazzling Gleam are learnable.
- **Why it's fun:** the bug nobody keeps becomes a singer: Punk Rock powers up Vesper Toll, Bug Buzz and Hyper Voice
  by 30% and halves sound damage it takes, and Quiver Dance makes it a late-game sweeper. Early it is a slow Steel type
  that Kaito's Fighting Pokémon punish, so it is not a shortcut through Gym 1.
- **Design sketch:**
  - *Body:* brass-yellow and soft red, where the original is red and black; the wings are thin bell-bronze plates
    with fine lines like a bell's tuning rings.
  - *Kricketune:* the "mustache" becomes a curled bell-clapper; a small choir collar (white) at the neck.
  - *Kricketot:* the antennae end in tiny bell shapes.
  - *Palette:* brass #C9A227 / #8C6F16, bell-bronze #B07D3F, choir red #9E2F2F, collar #F4F1EA.
  - *Shiny:* silver bells with a deep blue body.


### Velmoran Barboach / Whiscash: Water/Electric, the Spark Whisker and Stormwhisker Pokémon

**Barboach:** *It lives in the Sluiceworks' spillways, where the water carries a charge. Its whiskers crackle in the
silt, and the stall-keepers of Lumen keep one in a bowl to tell them when a storm is coming.*
**Whiscash:** *It sleeps in the turbine pools of the Sluiceworks and wakes when the current changes. Zenith's engineers
swear it felt the Shatter coming an hour before the lamps did.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Whiscash | 110 | 78 | 73 | 76 | 71 | 60 | 468 |
| **Velmoran** | 110 | 58 | 73 | **96** | 71 | 60 | 468 |
| Barboach | 50 | 48 | 43 | 46 | 41 | 60 | 288 |
| **Velmoran** | 50 | 38 | 43 | **58** | 41 | 58 | 288 |

- **Abilities:** Hydration, Static. Hidden: Motor Drive.
- **Silt Shock** (new): Electric, special, 75 power, 100%, 10 PP. 30% chance to lower the target's accuracy. Whiscash
  learns it on evolving, Barboach at 31. Charge, Shock Wave, Muddy Water, Discharge, Aqua Ring, Thunderbolt, Hydro Pump
  and Zap Cannon come by level; Volt Switch, Scald, Rising Voltage and Electric Terrain are learnable.
- **Why it's fun:** a bulky special catfish that trades the Ground type for Electric: Motor Drive turns Electric
  attacks into Speed, and Rest with Hydration in the rain wakes it clean. Its only weaknesses are Grass and Ground.
- **Design sketch:**
  - *Body:* the same flat-headed catfish, slate-blue going to murky green underneath, with silt-brown speckles.
  - *Whiskers:* longer and kinked like a lightning bolt, pale yellow, with a faint glow at the tips (two highlight
    pixels each). Whiscash's "mustache" bolts cross under its chin.
  - *Palette:* slate #3D5A73 / #5F7F99, silt #8A7A5C, whisker #F2E27A, glow #FFF7C2.
  - *Shiny:* rust-orange body with white-blue whiskers.

### Velmoran Hoothoot / Noctowl: Dark/Psychic, the Night Watch and Vigil Pokémon

**Hoothoot:** *It stands on one leg on Antumbra's lamp posts and counts the hours of the long night aloud. It has never
once missed one, and it has never once been asked to.*
**Noctowl:** *The Fixed of Antumbra stand in glass in the squares, and a Noctowl keeps vigil over each of them. Their
families say it is watching for the moment they move again.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Noctowl | 100 | 50 | 50 | 86 | 96 | 70 | 452 |
| **Velmoran** | 100 | 40 | **60** | **106** | 86 | 60 | 452 |
| Hoothoot | 60 | 30 | 30 | 36 | 56 | 50 | 262 |
| **Velmoran** | 60 | 30 | 30 | **50** | 52 | 40 | 262 |

- **Abilities:** Insomnia, Forewarn. Hidden: Tinted Lens.
- **Owl's Vigil** (new): Dark, special, 80 power, 100%, 10 PP. 20% chance to lower the target's Sp. Def. Noctowl learns
  it on evolving. Snarl, Night Shade, Psybeam, Assurance, Extrasensory, Calm Mind, Dream Eater, Night Daze and Nasty
  Plot come by level; Dark Pulse, Foul Play, Psyshock and Trick Room are learnable. Its flying moves are gone.
- **Why it's fun:** Hypnosis and Dream Eater on a Pokémon that doesn't sleep, then Nasty Plot and Tinted Lens behind
  two Dark and Psychic STABs. Dark/Psychic is immune to Psychic, but Bug hits it four times over.
- **Design sketch:**
  - *Body:* soot-black plumage with a deep violet sheen; the face disc pale grey like moonlit stone.
  - *Eyes:* the "clock" eyes become two lantern-gold rings, the only bright thing on it. Noctowl's ear tufts hang like
    a hooded mourner's veil.
  - *Hoothoot:* the clock-hand "horns" are thin and silver, set to midnight.
  - *Palette:* soot #23202B / #3B3547, violet sheen #5B4B7A, face #B8B4C2, eye #F2C14E.
  - *Shiny:* white plumage with ember-red eyes.

### Velmoran Sunkern / Sunflora: Grass, then Grass/Fire, the Ember Seed and Cinderbloom Pokémon

**Sunkern:** *It falls from the caldera rim with the ash and lies warm in the cinders until something steps on it.
Ashkaar children carry one in a pocket through the winter.*
**Sunflora:** *It grows only where the Cinderhorn's ash has fallen, and turns its face to the caldera, not the sun. The
legions plant a row of them along the war roads to light the way home.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Sunflora | 75 | 75 | 55 | 105 | 85 | 30 | 425 |
| **Velmoran** | 75 | 55 | **65** | **115** | 85 | 30 | 425 |
| Sunkern | 30 | 30 | 30 | 30 | 30 | 30 | 180 |
| **Velmoran** | 30 | 30 | 30 | **40** | 30 | 20 | 180 |

- **Types:** Sunkern stays pure Grass (it's wild before Tamsin, and a Fire type would answer her Bugs); the Sun Stone
  makes Sunflora Grass/Fire.
- **Abilities:** Flash Fire, Solar Power. Hidden: Early Bird.
- **Cinder Bloom** (new): Fire, special, 80 power, 100%, 10 PP. 20% chance to burn. Sunflora learns it on evolving,
  Sunkern at 31. Incinerate, Leech Seed, Giga Drain, Sunny Day, Petal Dance, Lava Plume, Petal Blizzard, Solar Beam,
  Flamethrower, Leaf Storm and Fire Blast come by level; Will-O-Wisp, Mystical Fire, Scorching Sands and Weather Ball
  are learnable.
- **Why it's fun:** a sun sweeper that sets its own sun and fears nothing that burns: Flash Fire eats the Fire moves
  aimed at its Grass, and in sun Solar Power, Solar Beam and Cinder Bloom hit very hard. Grass/Fire is weak only to
  Flying, Poison and Rock.
- **Design sketch:**
  - *Sunflora:* the petals are ember-orange going to charcoal at the tips, as if burnt; the face is a warm coal-red
    with a glowing rim. The leaf "arms" are dark olive with ash-grey veins.
  - *Sunkern:* the seed is charcoal-brown with a thin glowing seam down its middle, like a coal about to split.
  - *Palette:* ember #E8622C / #F2A03D, char #3A2E2A, face #B8382A, glow #FFD27A, leaf #556B2F.
  - *Shiny:* white-gold petals with a blue flame face.

### Velmoran Ducklett / Swanna: Ice/Fairy, the Snow Duck and Frost Swan Pokémon

**Ducklett:** *Ducklings skate on the frozen lake by Rimeholt in long wobbling lines. The Holdfast's guards are forbidden
to laugh at them on duty, and fail every winter.*
**Swanna:** *At the first freeze they dance on Rimeholt's lake until the ice is thick enough to hold the town. The Thane
does not open the winter roads until the swans have danced.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Swanna | 75 | 87 | 63 | 87 | 63 | 98 | 473 |
| **Velmoran** | 75 | 57 | 63 | **105** | **85** | 88 | 473 |
| Ducklett | 62 | 44 | 50 | 44 | 50 | 55 | 305 |
| **Velmoran** | 62 | 40 | 50 | **50** | **55** | 48 | 305 |

- **Abilities:** Ice Body, Big Pecks. Hidden: Pastel Veil.
- **Frost Waltz** (new): Ice, special, dance, 75 power, 100%, 10 PP. Always lowers the target's Speed. Swanna learns it
  on evolving, Ducklett at 34. Fairy Wind, Ice Shard, Disarming Voice, Aurora Beam, Draining Kiss, Mist, Ice Beam,
  Moonblast, Calm Mind and Blizzard come by level; Freeze-Dry, Icy Wind, Snowscape and Misty Terrain are learnable.
  Its flying moves stay learnable, without the type.
- **Why it's fun:** a special dancer that slows everything it touches, and a Dancer on the other side copies Frost
  Waltz too. Ice/Fairy is immune to Dragon; Steel (four times), Poison and Rock hit it hard.
- **Design sketch:**
  - *Swanna:* frost-white feathers edged in pale ice-blue; the head plume curls like a skater's ribbon; legs and bill
    a soft rose. Its wings show faint snowflake patterns when spread.
  - *Ducklett:* fluffier, with a little knitted-looking scarf of darker blue down at the neck.
  - *Palette:* white #F4F8FC, ice #BFE3F2 / #7FB8D6, rose #E8A6B8, scarf #3E6C99.
  - *Shiny:* lilac feathers with gold plume.

### Velmoran Woobat / Swoobat: Poison/Psychic, the Miasma Bat Pokémon

**Woobat:** *It roosts where the mine air is worst and breathes it in. The Nadir miners say that while the Woobat are
still hanging from the beams, the air below is safe enough.*
**Swoobat:** *It hums one low note into the deep shafts, and the bad air settles to the floor. A Nadir crew that has a
Swoobat with it is a crew that comes home.*

| | HP | Atk | Def | SpA | SpD | Spe | Total |
|---|---|---|---|---|---|---|---|
| Swoobat | 67 | 57 | 55 | 77 | 55 | 114 | 425 |
| **Velmoran** | **75** | 57 | **63** | **87** | **63** | 80 | 425 |
| Woobat | 65 | 45 | 43 | 55 | 43 | 72 | 323 |
| **Velmoran** | 65 | 40 | **48** | **60** | 43 | 67 | 323 |

- **Abilities:** Unaware, Stench. Hidden: Simple.
- **Miasma Note** (new): Poison, special, sound, 75 power, 100%, 10 PP. 30% chance to poison. Swoobat learns it on
  evolving (friendship). Acid Spray, Heart Stamp, Venoshock, Calm Mind, Psychic, Sludge Bomb, Future Sight and Toxic
  come by level; Sludge Wave, Clear Smog and Toxic Spikes are learnable.
- **Why it's fun:** Simple Calm Mind is +2 a time, and Venoshock doubles on what Miasma Note poisoned. Or Unaware, and
  a setup sweeper's boosts mean nothing to it. Poison/Psychic is weak only to Ghost, Dark and Ground.
- **Design sketch:**
  - *Body:* dusty purple fur gone grey-green at the edges, like soot and moss; the heart-shaped nose is a muted
    yellow-green, and Swoobat's ears hang in tattered folds.
  - *Woobat:* a little puff of fur round the nose like a miner's breathing rag.
  - *Palette:* fur #6B4F7A / #8C7399, moss edge #7A8C5E, nose #C2D36B, wing #3A2F45.
  - *Shiny:* pale teal fur with a rose nose.

---

## Sprites Gemini needs (per form)
Same file names as the species' own with `_1`, in every folder the species has: `Graphics/Pokemon/Front`, `Back`,
`Front shiny`, `Back shiny`, `Icons`, `Icons shiny`, `Characters/Followers` (+ shiny followers if the game uses them),
and the EBDX battler folders if EBDX looks forms up there. 12 species: TROPIUS, GOLDEEN, SEAKING, DRIFLOON, DRIFBLIM,
TRAPINCH, VIBRAVA, FLYGON, LEDYBA, LEDIAN, BRONZOR, BRONZONG (done in v19). **Wave 2, 6 more:** BALTOY, CLAYDOL,
MURKROW, HONCHKROW, KRICKETOT, KRICKETUNE. **Wave 3, 10 more:** BARBOACH, WHISCASH, HOOTHOOT, NOCTOWL, SUNKERN,
SUNFLORA, DUCKLETT, SWANNA, WOOBAT, SWOOBAT.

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
- **Bosses (2026-12-14, Reuben's OK):** Ilsa's and Valen's Bronzong (Knell in place of Gyro Ball) and Sigrun's Flygon
  (a special set: Cinder Song, Dragon Pulse or Draco Meteor, Earth Power, U-turn) are Velmoran on every version.
- **Wave 2 trainers:** none opted in yet; the local candidates are Ossaria's ruin maniacs (Baltoy/Claydol), Crownhaven's
  guards (Honchkrow) and Elowen's bug catchers (Kricketune).
- **Wave 3 trainers:** none opted in yet; the local candidates are Lumen's Sluiceworks engineers (Whiscash), Antumbra's
  mourners (Noctowl), Ashkaar's legionnaires (Sunflora), Rimeholt's skaters (Swanna) and Nadir's miners (Swoobat).
