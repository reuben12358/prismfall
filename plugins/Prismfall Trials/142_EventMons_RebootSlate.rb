#===============================================================================
# Prismfall Trials - 142 More gifts and statics for the story reboot, one or two a chapter
# (Reuben, 2026-12-19: "need more of these!"). Claude, 2026-12-19.
#-------------------------------------------------------------------------------
# Placed by mapgen/layouts/story_zzz_gifts_statics.py as "RB ..." events (reboot saves only), each from its chapter on
# (V102 STORY_CHAPTER >= :chapter). Same rules as 130 / 141:
#   * :badges is the fewest badges at that chapter (Chapter n opens after Gym n-1). Act I picks answer none of
#     Wardens 1-4 at any point they can be had (no Fighting, Ghost, Fire, Flying, Rock, Electric before Badge 3,
#     Grass, Ground): Plusle / Minun are Electric and come in Chapter 4, after Marisol.
#   * every line is at or past its floor (design/line_floors.json): no promise needed.
#   * no legendary, no pseudo-legend; the levels are floors (006, level_floor): a gift meets the segment's band.
#   * most of these lines could not be had before (Panpour, Pansage, Pachirisu, Plusle, Minun, Darumaka, Abra,
#     Dondozo, Kanto Vulpix, Ursaluna, Kingambit); the rest came late and now come in their own act.
# Statics: catch it or knock it out and it is gone (:on_ko => :lost); run, or lose, and it waits.
#===============================================================================
em = Prismfall::EventMons

SLATE_GIFT = { :kind => :gift, :ivs => 20 }
SLATE_STATIC = { :kind => :battle, :can_run => true, :on_ko => :lost, :ivs => 25 }

#--- Act I
em.register(:RB_FERRY_PANPOUR, SLATE_GIFT.merge(
  :species => :PANPOUR, :level => 10, :nature => :MODEST, :badges => 0, :map => 520, :chapter => 1,
  :where => "The Ferrymen's Mile, the ferryman's daughter",
  :why => "Water, no answer to Dorian or Tamsin; Panpour could not be had before"))

em.register(:RB_SALTINGS_ZANGOOSE, SLATE_STATIC.merge(
  :species => :ZANGOOSE, :level => 18, :nature => :JOLLY, :badges => 0, :map => 541, :chapter => 1,
  :where => "The Grey Saltings, on the salt-flat",
  :why => "Normal: answers no early Warden; came at Badge 6 before"))

em.register(:RB_BRIARWICK_IGGLYBUFF, SLATE_GIFT.merge(
  :species => :IGGLYBUFF, :level => 22, :nature => :CALM, :happiness => 160, :badges => 1, :map => 120, :chapter => 2,
  :where => "Briarwick square, the lullaby singer",
  :why => "Fairy / Normal: no answer to Tamsin or Marisol; came at Badge 8 before"))

em.register(:RB_FORD_LICKITUNG, SLATE_STATIC.merge(
  :species => :LICKITUNG, :level => 24, :nature => :RELAXED, :badges => 1, :map => 552, :chapter => 2,
  :where => "The Dyers' Ford, licking the dye vats",
  :why => "Normal; came at Badge 8 before"))

em.register(:RB_CHEER_PLUSLE, SLATE_GIFT.merge(
  :species => :PLUSLE, :level => 32, :nature => :TIMID, :badges => 3, :map => 180, :chapter => 4,
  :where => "Lumen Concourse, the cheer duo (Plusle or Minun)",
  :why => "Electric after Marisol; no answer to Rook. Could not be had before"))

em.register(:RB_CHEER_MINUN, SLATE_GIFT.merge(
  :species => :MINUN, :level => 32, :nature => :TIMID, :badges => 3, :map => 180, :chapter => 4,
  :where => "Lumen Concourse, the cheer duo (Plusle or Minun)",
  :why => "Electric after Marisol; no answer to Rook. Could not be had before"))

em.register(:RB_CONCOURSE_ESPURR, SLATE_STATIC.merge(
  :species => :ESPURR, :level => 34, :nature => :TIMID, :badges => 3, :map => 180, :chapter => 4,
  :where => "Lumen Concourse, the north planters",
  :why => "Psychic; came at Badge 11 before"))

#--- Act II
em.register(:RB_BAZAAR_PANSAGE, SLATE_GIFT.merge(
  :species => :PANSAGE, :level => 37, :nature => :JOLLY, :badges => 4, :map => 200, :chapter => 5,
  :where => "Duneholt Terrace Bazaar, the spice-seller",
  :why => "Grass; could not be had before (Panpour comes in Act I, Pansear wild at Badge 6)"))

em.register(:RB_FLATS_DROWZEE, SLATE_STATIC.merge(
  :species => :DROWZEE, :level => 38, :nature => :CALM, :badges => 4, :map => 613, :chapter => 5,
  :where => "Sunbleach Flats, dozing in the temple court",
  :why => "Psychic; came at Badge 12 before"))

em.register(:RB_MIREFEN_PACHIRISU, SLATE_GIFT.merge(
  :species => :PACHIRISU, :level => 41, :nature => :JOLLY, :badges => 5, :map => 220, :chapter => 6,
  :where => "Mirefen boardwalk, the boatwright",
  :why => "Electric; could not be had before"))

em.register(:RB_GUTTERFALL_PINCURCHIN, SLATE_STATIC.merge(
  :species => :PINCURCHIN, :level => 42, :nature => :BRAVE, :badges => 5, :map => 633, :chapter => 6,
  :where => "The Gutterfall, on the rocks by the plunge pool",
  :why => "Electric; came at Badge 15 before"))

em.register(:RB_FORGE_ELGYEM, SLATE_GIFT.merge(
  :species => :ELGYEM, :level => 45, :nature => :MODEST, :badges => 6, :map => 240, :chapter => 7,
  :where => "Cindervault Forge Terraces, the slag-sifter",
  :why => "Psychic; came at Badge 11 before"))

em.register(:RB_SALLOW_SLAKOTH, SLATE_STATIC.merge(
  :species => :SLAKOTH, :level => 46, :nature => :ADAMANT, :badges => 6, :map => 641, :chapter => 7,
  :where => "Lake Sallow, asleep on the jetty",
  :why => "Normal (Truant holds Slaking back); came at Badge 16 before"))

em.register(:RB_IRONREACH_DEDENNE, SLATE_GIFT.merge(
  :species => :DEDENNE, :level => 49, :nature => :TIMID, :badges => 7, :map => 260, :chapter => 8,
  :where => "Ironreach boardwalk, the lamp lineman",
  :why => "Electric / Fairy; came at Badge 16 before"))

em.register(:RB_OREBRIDGE_INKAY, SLATE_STATIC.merge(
  :species => :INKAY, :level => 50, :nature => :ADAMANT, :badges => 7, :map => 635, :chapter => 8,
  :where => "The Ironway Ore-Bridge, clinging to the planks",
  :why => "Dark / Psychic; came at Badge 11 before"))

#--- Act III
em.register(:RB_VERDANCE_DARUMAKA, SLATE_GIFT.merge(
  :species => :DARUMAKA, :level => 52, :nature => :ADAMANT, :badges => 8, :map => 280, :chapter => 9,
  :where => "Verdance Market Terraces, the brazier keeper",
  :why => "Fire, at its line's floor (8); could not be had before"))

em.register(:RB_ROOTDEEP_MUNNA, SLATE_STATIC.merge(
  :species => :MUNNA, :level => 54, :nature => :BOLD, :badges => 8, :map => 680, :chapter => 9,
  :where => "The Rootdeep, floating over the old flagstones",
  :why => "Psychic; came at Badge 12 before"))

em.register(:RB_WHALEBONE_ARCTOVISH, SLATE_STATIC.merge(
  :species => :ARCTOVISH, :level => 58, :nature => :MODEST, :badges => 9, :map => 712, :chapter => 10,
  :where => "The Whalebone Road, thawing out of the road-ice",
  :why => "Water / Ice; came at Badge 10 as a fossil; here it walks out of the ice"))

#--- Act IV
em.register(:RB_CRAGHOLM_KADABRA, SLATE_GIFT.merge(
  :species => :KADABRA, :level => 67, :nature => :TIMID, :badges => 12, :map => 363, :chapter => 13,
  :where => "Cragholm Lift Galleries, the gallery scholar",
  :why => "Psychic, at its line's floor (12); the Abra line could not be had before"))

em.register(:RB_DARKGLASS_DONDOZO, SLATE_STATIC.merge(
  :species => :DONDOZO, :level => 69, :nature => :IMPISH, :badges => 12, :map => 785, :chapter => 13,
  :where => "Darkglass Mine B1F, the flooded chamber",
  :why => "Water, at its line's floor (12); could not be had before (it pairs with the Act III Tatsugiri)"))

em.register(:RB_GRAVENMOOR_VULPIX, SLATE_GIFT.merge(
  :species => :VULPIX, :form => 0, :level => 71, :nature => :TIMID, :badges => 13, :map => 380, :chapter => 14,
  :where => "Gravenmoor, the foxfire lamplighter",
  :why => "Fire, at its line's floor (12); only Velmora's Ice Vulpix could be had before"))

#--- Act V
em.register(:RB_GLOAMWOOD_URSALUNA, SLATE_STATIC.merge(
  :species => :URSALUNA, :level => 83, :nature => :BRAVE, :badges => 16, :map => 841, :chapter => 17,
  :where => "The Gloamwood Verge, at the foot of the great stair",
  :why => "Ground / Normal (floor 12); its Peat Block evolution is not in the game, so it could not be had before"))

em.register(:RB_RIMED_KINGAMBIT, SLATE_STATIC.merge(
  :species => :KINGAMBIT, :level => 86, :nature => :ADAMANT, :badges => 17, :map => 920, :chapter => 18,
  :where => "The Rimed Sands, holding the mine road",
  :why => "Dark / Steel (floor 12); Bisharp's evolution is not in the game, so it could not be had before"))
