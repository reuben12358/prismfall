# The item curve

Reuben, 2026-12-25: "i think we are getting 'special' items very quickly compared to reborn/rejuv, please compare how they are
rewarding held items vs how we are rewarding them out and balance accordingly / also feels like we are giving out too many freebies".

**Method.** Both of BIGJRA's 100% walkthroughs (Reborn E19, Rejuvenation V13.5) as text, every sentence that hands an item out, placed
by how many Gym badges the player holds at that point. Ours: every source in the built game (`design/benchmarks/road_kit.json`).
Chapter n of Prismfall is walked holding n - 1 badges. "Shop" means it can only be bought there.

## Held items: when the first free copy turns up (badges held)

| Item | Reborn | Rejuvenation | Prismfall before | Prismfall now |
|---|---|---|---|---|
| Leftovers | 13 (2, a quest); shop at 17, $40,000 | 17 | **4**, and 7 copies | 13 (the Cracked Glyph room), 3 copies |
| Eviolite | shop at 9, $20,000 | 13 | **3**, and 4 copies | 8 (the Twin Stones room), 2 copies |
| Assault Vest | 14 | 13 | **8**, and 10 copies | 15, 4 copies, two of them won from a fight |
| Rocky Helmet | 14 | 14 | **9** | 14 |
| Life Orb | 16 | 13 | 12 | 16 |
| Expert Belt | 13 | shop at 14 | **5**, and 13 copies | 13 (Ashkaar's top rank), 4 copies |
| Choice Band, Specs | 14 | 15 | 15 to 18 | the same |
| Choice Scarf | 18 | 17 | 17 | the same |
| Muscle Band | 16 | 6 | **0**, and 10 copies | 7, 5 copies |
| Wise Glasses | 14 | 6 | **1**, and 13 copies | 3 (Rook's own pair, his bond quest), 3 copies |
| Weakness Policy | 5 | 5 | **1** | 9 |
| Heavy-Duty Boots | none | 12 | **2** | 12 |
| Scope Lens | shop at 7 | 4 | **0** | 3 (the Lift Shafts room) |
| Quick Claw | shop at 7 | 8 | **1**, and 20 copies | 9, 2 copies |
| Shell Bell | none | 6 | **0**, and 7 copies | 3, 4 copies |
| Amulet Coin | 14 | 15 | **0** | 14 |
| Ability Patch | none before the end | none | **0**, and 14 copies | 13, 6 copies, none of them lying on the ground before Chapter 19 |
| Lum Berry | shop at 13 | 10 | **1**, a plant that grows back | 10 (the plant moved to the Steamline) |

Vex's five offers are not in this table and did not move: Leftovers in Chapter 5, an Assault Vest in 6, a Choice Band in 7, a Life
Orb in 9, a Choice Scarf in 11. They were always meant to be "a long way further on"; now they really are.

## TMs

| Move | Reborn | Rejuvenation | Before | Now |
|---|---|---|---|---|
| Earthquake | 16 | 17 | **7** | 17 |
| Ice Beam | 16 | 12 | **3** (a rank reward) | 12 (the same reward, kept until 12 badges) |
| Thunderbolt | none | 12 | **4** | 11 |
| Scald | 16 | 14 | **3** | 15 |
| U-turn | 13 | 14 | **1** | 13 |
| Volt Switch | 14 | 9 | **2** | 9 |
| Flamethrower | 11 | 11 | 6 (a rank reward) | 13 |
| Rock Slide | 17 | 13 | 8 | 15 |
| X-Scissor | 13 | 6 | 2 | 9 |

In their old places: Overheat, Charge Beam, Water Pulse, Aerial Ace, Shock Wave, Rock Tomb. The Wardens' own TMs are as they were.

## The things in every cave

165 side caves and 48 item boxes took their loot from one table (`tools/content/plan_boxes.py`): from Chapter 6 on, each held a PP Up,
a PP Max or an Ability Capsule, and one cave in four a strong held item.

| | Reborn | Rejuvenation | Before | Now |
|---|---|---|---|---|
| Ability Capsule | about 18 | about 13 | 50 | 6, and a Mart from Chapter 10 |
| PP Max | 3 | 1 | 64 | 17 places, 15 of them in Chapter 19 |
| PP Up | about 13 | about 13 | 42 | 17 places |
| Heart Scale | about 23 | about 14 | 33, plus 42 from boxes | 26, plus about 20 from boxes |

The caves and boxes hold Ethers, Elixirs, Revives, field seeds and one-use herbs now. Exp. Candies were left: the Exp Surge Drill is
free and the cap is what holds a team back, so a candy is a convenience, not a gift.

## What decides it from now on

`design/content/item_curve.yaml` (the first chapter and the number of copies for each) and `tools/audit/item_curve.py`, in the check
suite. `mapgen/layouts/story_zzz_item_curve.py` is the layer that sets what the hand-placed balls and gifts hold.

## Gift Pokemon (measured, not changed yet)

Of about 310 event Pokemon before the credits, 56 are handed over for saying yes (the second wave's townspeople) and about 20 more for
little else. In Reborn's first five badges I count about 55 event Pokemon and three or four of them are plain gifts. The rest need the
weather or the hour (about 12), PokeSnax or an item in the Bag (about 12), a fight (about 9), a quest (about 8), a puzzle or a trade.
Proposal with Reuben: keep every one (the content count needs them) and make each cost something of that kind.
