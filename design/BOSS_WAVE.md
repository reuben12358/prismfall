# The boss wave: new boss encounters, by chapter (for Gemini)

Reuben, 2026-12-21: "as u said, we need both, so do both!" Every chapter's running average of boss fights has to
stay above Rejuvenation's (`design/benchmarks/boss_fights.json`). The story's own fights now count where their aces
are bosses (Wardens from Gym 5, the rivals and villains from Act II). These new encounters close the rest.

Each boss below is registered (`plugins/Prismfall Bosses/127_Boss_Wave.rb`) and has a test. What's left is yours:
put it on its map with `Prismfall::Bosses.wild_battle(:ID)` on a page a reboot save sees (an `RB ` event), one
time only (a map flag), and give it a name, an intro and a line for its break, in a file of yours loaded after
127 (for example `128_Boss_WaveText.rb`): `Prismfall::Bosses.dress(:ID, :nickname => "...", :intro => ["..."],
  :break_message => "...")`. The map is a suggestion: any map of the same chapter works, and a different species
of the same map's wild table too (tell me, and I'll rebuild it). `tools/audit/boss_count.rb` counts each one as
soon as it is on a built map, in the chapter its map (or its page's chapter condition) puts it.

| Ch | ID | Species | Lv | Moves | Suggested map |
|---|---|---|---|---|---|
| 1 | `WAVE_C01_FIDOUGH` | FIDOUGH | 14 | COVET, BITE, TACKLE, LICK | 532 Marram Down Rootway (dungeon) |
| 1 | `WAVE_C01_KRICKETUNE` | KRICKETUNE (Velmoran) | 14 | STRUGGLEBUG, SING, METALSOUND, GROWL | 519 Windfall Row Burrow (dungeon) |
| 1 | `WAVE_C01_SKWOVET` | SKWOVET | 14 | TACKLE, BITE, STUFFCHEEKS, TAILWHIP | 517 Windfall Row Hollow (dungeon) |
| 1 | `WAVE_C01_SQUAWKABILLY` | SQUAWKABILLY | 14 | QUICKATTACK, PECK, AERIALACE, TORMENT | 533 Lacecliff Walk Rootway (dungeon) |
| 2 | `WAVE_C02_DACHSBUN` | DACHSBUN | 27 | PLAYROUGH, COVET, WORKUP, BITE | 516 Gossamer Wood Fernhole (dungeon) |
| 2 | `WAVE_C02_GREEDENT` | GREEDENT | 27 | BODYSLAM, BITE, COVET, TACKLE | 515 Gossamer Wood Grotto (dungeon) |
| 2 | `WAVE_C02_VOLCARONA` | VOLCARONA | 27 | FIERYDANCE, BUGBITE, DOUBLEEDGE, QUIVERDANCE | 524 Gossamer Wood (dungeon, SILKWOOD) |
| 3 | `WAVE_C03_FLOATZEL` | FLOATZEL | 33 | CRUNCH, ICEFANG, BITE, AQUAJET | 564 Gullcry Caves 1F (dungeon, CAVE) |
| 4 | `WAVE_C04_EELEKTROSS` | EELEKTROSS | 38 | WILDCHARGE, DISCHARGE, THRASH, COIL | 584 Voltaic Sluiceworks (dungeon, SCRAPYARD) |
| 5 | `WAVE_C05_SANDACONDA` | SANDACONDA | 44 | EARTHQUAKE, EARTHPOWER, OUTRAGE, IRONDEFENSE | 616 Brass Dunes Rootway (dungeon) |
| 6 | `WAVE_C06_COALOSSAL` | COALOSSAL | 48 | FLAREBLITZ, STONEEDGE, EARTHQUAKE, CURSE | 624 Ossuary of Dunes (dungeon, CAVE) |
| 7 | `WAVE_C07_TOEDSCRUEL` | TOEDSCRUEL | 52 | LEAFSTORM, EARTHPOWER, SLUDGEBOMB, GROWTH | 639 Leechman's Walk Sump (dungeon) |
| 8 | `WAVE_C08_CENTISKORCH` | CENTISKORCH | 55 | FLAREBLITZ, LEECHLIFE, POWERWHIP, COIL | 674 Cinderglass Barrens Dune Grotto (dungeon) |
| 9 | `WAVE_C09_GOGOAT` | GOGOAT | 59 | LEAFBLADE, LEAFSTORM, DOUBLEEDGE, GROWTH | 677 Royal Chase Rootway (dungeon) |
| 10 | `WAVE_C10_ARBOLIVA` | ARBOLIVA | 63 | PETALDANCE, HYPERVOICE, EARTHPOWER, GROWTH | 697 Gossamer Heartwood Rootway (dungeon) |
| 11 | `WAVE_C11_LAPRAS` | LAPRAS | 67 | LIQUIDATION, AVALANCHE, OUTRAGE, CURSE | 723 Ebbmouth Sea Grotto (dungeon, CAVE) |
| 12 | `WAVE_C12_FLORGES` | FLORGES | 70 | MOONBLAST, PETALDANCE, WORRYSEED, ALLURINGVOICE | 737 Wired Wood Hollow (dungeon) |
| 13 | `WAVE_C13_TYRANITAR` | TYRANITAR | 74 | FOULPLAY, STONEEDGE, SUPERPOWER, IRONDEFENSE | 765 Geode Hollow B1F (dungeon, CRYSTAL_CAVERN) |
| 14 | `WAVE_C14_KOMMOO` | KOMMOO | 78 | OUTRAGE, CLOSECOMBAT, DOUBLEEDGE, THROATCHOP | 779 Jawbone Ridge Sand Den (dungeon) |
| 14 | `WAVE_C14_RHYPERIOR` | RHYPERIOR | 78 | EARTHQUAKE, STONEEDGE, OUTRAGE, CURSE | 776 Jawbone Ridge Tomb Cut (dungeon) |
| 15 | `WAVE_C15_CHANDELURE` | CHANDELURE | 82 | OVERHEAT, SHADOWBALL, ENERGYBALL, CURSE | 835 Noonless Road Shade Grotto (dungeon) |
| 15 | `WAVE_C15_CROBAT` | CROBAT | 82 | BRAVEBIRD, CROSSPOISON, DOUBLEEDGE, AGILITY | 804 Barrow of the Wardens (dungeon, CAVE) |
| 15 | `WAVE_C15_DUSKNOIR` | DUSKNOIR | 82 | POLTERGEIST, SHADOWBALL, EARTHQUAKE, CURSE | 823 Noonless Road Mirror Den (dungeon) |
| 15 | `WAVE_C15_HIPPOWDON` | HIPPOWDON | 82 | EARTHQUAKE, EARTHPOWER, SUPERPOWER, SLACKOFF | 829 Slag Mesa Grotto (dungeon) |
| 15 | `WAVE_C15_KLINKLANG` | KLINKLANG | 82 | FLASHCANNON, WILDCHARGE, ASSURANCE, FACADE | 837 Slag Mesa Den (dungeon) |
| 15 | `WAVE_C15_KROOKODILE` | KROOKODILE | 82 | EARTHQUAKE, FOULPLAY, THRASH, HONECLAWS | 847 Slag Mesa Fernhole (dungeon) |
| 15 | `WAVE_C15_MAGNEZONE` | MAGNEZONE | 82 | THUNDERBOLT, FLASHCANNON, TRIATTACK, ROLLOUT | 817 Slag Mesa Burrow (dungeon) |
| 15 | `WAVE_C15_MANDIBUZZ` | MANDIBUZZ | 82 | BRAVEBIRD, FOULPLAY, DOUBLEEDGE, IRONDEFENSE | 843 Noonless Road Wraith Den (dungeon) |
| 16 | `WAVE_C16_DHELMISE` | DHELMISE | 85 | POWERWHIP, POLTERGEIST, EARTHQUAKE, GROWTH | 824 Aurelia - Drowned Spires (dungeon, UNDERWATER) |
| 16 | `WAVE_C16_DURALUDON` | DURALUDON | 85 | DRACOMETEOR, FLASHCANNON, THUNDERBOLT, DARKPULSE | 828 Ironbloom (bleed_zone, BLEED) |
| 16 | `WAVE_C16_KINGDRA` | KINGDRA | 85 | WAVECRASH, OUTRAGE, DOUBLEEDGE, HURRICANE | 822 Under the Drownings (dungeon, UNDERWATER) |
| 16 | `WAVE_C16_METAGROSS` | METAGROSS | 85 | PSYCHICFANGS, METEORMASH, DOUBLEEDGE, STONEEDGE | 826 Aurelia - Gilded Throne Vault (dungeon, CAVE) |
| 16 | `WAVE_C16_SEISMITOAD` | SEISMITOAD | 85 | EARTHQUAKE, LIQUIDATION, ROCKSLIDE, STOMPINGTANTRUM | 825 Aurelia - Air Halls (dungeon, CAVE) |
| 17 | `WAVE_C17_GARDEVOIR` | GARDEVOIR | 88 | MOONBLAST, PSYCHIC, ENERGYBALL, SHADOWBALL | 858 Gloamwood Verge Fernhole (dungeon) |
| 17 | `WAVE_C17_HATTERENE` | HATTERENE | 88 | PSYCHIC, DAZZLINGGLEAM, DARKPULSE, CALMMIND | 866 Gloamwood Verge Den (dungeon) |
| 17 | `WAVE_C17_HYDREIGON` | HYDREIGON | 88 | DRACOMETEOR, DARKPULSE, FIREBLAST, WORKUP | 844 Lightless Deep (dungeon, DARK_CRYSTAL) |
| 17 | `WAVE_C17_OBSTAGOON` | OBSTAGOON | 88 | DOUBLEEDGE, THROATCHOP, CLOSECOMBAT, HONECLAWS | 853 Blindwater Fernhole (dungeon) |
| 17 | `WAVE_C17_TOGEKISS` | TOGEKISS | 88 | DAZZLINGGLEAM, AIRSLASH, FIREBLAST, AMNESIA | 854 Gloamwood Verge Rootway (dungeon) |
| 18 | `WAVE_C18_GARCHOMP` | GARCHOMP | 90 | OUTRAGE, EARTHQUAKE, DOUBLEEDGE, CRUNCH | 864 Wyrmscar Rift (dungeon, CAVE) |
| 18 | `WAVE_C18_SALAMENCE` | SALAMENCE | 90 | OUTRAGE, HURRICANE, DOUBLEEDGE, ROOST | 869 Wyrmscar Ash Hollow (dungeon) |
| 19 | `WAVE_C19_AERODACTYL` | AERODACTYL | 95 | STONEEDGE, WINGATTACK, DOUBLEEDGE, AGILITY | 886 Sovereign's Ascent Summit (dungeon, MOUNTAIN) |
| 19 | `WAVE_C19_DRAGONITE` | DRAGONITE | 95 | OUTRAGE, WINGATTACK, SUPERPOWER, ROOST | 885 Sovereign's Ascent 2F (dungeon, CAVE) |
| 19 | `WAVE_C19_MILOTIC` | MILOTIC | 95 | SURF, AQUATAIL, ICEBEAM, BRUTALSWING | 888 The Glassfall Scar (bleed_zone, BLEED) |
| 19 | `WAVE_C19_NOIVERN` | NOIVERN | 95 | DRACOMETEOR, HURRICANE, BOOMBURST, MOONLIGHT | 884 Sovereign's Ascent 1F (dungeon, CAVE) |
| 20 | `WAVE_C20_AGGRON` | AGGRON | 95 | IRONHEAD, STONEEDGE, DOUBLEEDGE, IRONDEFENSE | 892 Dominar's Toll (route, MOUNTAIN) |
| 20 | `WAVE_C20_MAMOSWINE` | MAMOSWINE | 95 | EARTHQUAKE, ICEFANG, THRASH, STONEEDGE | 880 The Pilgrim Pass (route, MOUNTAIN) |
