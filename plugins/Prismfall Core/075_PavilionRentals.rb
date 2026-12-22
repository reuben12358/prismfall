#===============================================================================
# Prismfall Core - 075 The Pavilion's twelve rental teams (Claude, 2026-12-22)
# Titles and blurbs are Gemini's (Core 072's RENTAL_TEAMS); each team is built to do what its blurb says.
#===============================================================================
module Prismfall
  module Pavilion
    RENTALS = {
      :REID => [
        { :species => :TALONFLAME, :form => 0, :ability => :GALEWINGS, :item => :HEAVYDUTYBOOTS, :nature => :JOLLY, :moves => [:FLAREBLITZ, :BRAVEBIRD, :UTURN, :ROOST],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :DRAGAPULT, :form => 0, :ability => :INFILTRATOR, :item => :LIFEORB, :nature => :NAIVE, :moves => [:DRAGONDARTS, :SHADOWBALL, :FLAMETHROWER, :UTURN],
          :ev => { :ATTACK => 252, :SPECIAL_ATTACK => 4, :SPEED => 252 } },
        { :species => :SCIZOR, :form => 0, :ability => :TECHNICIAN, :item => :CHOICEBAND, :nature => :ADAMANT, :moves => [:BULLETPUNCH, :UTURN, :KNOCKOFF, :SUPERPOWER],
          :ev => { :HP => 252, :ATTACK => 252, :DEFENSE => 4 } },
        { :species => :ROTOM, :form => 2, :ability => :LEVITATE, :item => :LEFTOVERS, :nature => :CALM, :moves => [:HYDROPUMP, :VOLTSWITCH, :WILLOWISP, :THUNDERBOLT],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_DEFENSE => 252 } },
        { :species => :GARCHOMP, :form => 0, :ability => :ROUGHSKIN, :item => :ROCKYHELMET, :nature => :JOLLY, :moves => [:EARTHQUAKE, :DRAGONCLAW, :STEALTHROCK, :FIREFANG],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :LUCARIO, :form => 0, :ability => :INNERFOCUS, :item => :LUCARIONITE, :nature => :ADAMANT, :moves => [:CLOSECOMBAT, :METEORMASH, :BULLETPUNCH, :SWORDSDANCE],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } }
      ],
      :TESSA => [
        { :species => :BRONZONG, :form => 0, :ability => :LEVITATE, :item => :MENTALHERB, :nature => :RELAXED, :moves => [:TRICKROOM, :GYROBALL, :STEALTHROCK, :EXPLOSION],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :PORYGON2, :form => 0, :ability => :DOWNLOAD, :item => :EVIOLITE, :nature => :SASSY, :moves => [:TRICKROOM, :TRIATTACK, :ICEBEAM, :RECOVER],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_DEFENSE => 252 } },
        { :species => :HATTERENE, :form => 0, :ability => :MAGICBOUNCE, :item => :LIFEORB, :nature => :QUIET, :moves => [:PSYCHIC, :DAZZLINGGLEAM, :MYSTICALFIRE, :TRICKROOM],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_ATTACK => 252 } },
        { :species => :CONKELDURR, :form => 0, :ability => :GUTS, :item => :FLAMEORB, :nature => :BRAVE, :moves => [:DRAINPUNCH, :MACHPUNCH, :KNOCKOFF, :FACADE],
          :ev => { :HP => 252, :ATTACK => 252, :DEFENSE => 4 } },
        { :species => :TORKOAL, :form => 0, :ability => :DROUGHT, :item => :CHARCOAL, :nature => :QUIET, :moves => [:ERUPTION, :SOLARBEAM, :EARTHPOWER, :LAVAPLUME],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_ATTACK => 252 } },
        { :species => :RHYPERIOR, :form => 0, :ability => :SOLIDROCK, :item => :ASSAULTVEST, :nature => :BRAVE, :moves => [:STONEEDGE, :EARTHQUAKE, :MEGAHORN, :ICEPUNCH],
          :ev => { :HP => 252, :ATTACK => 252, :DEFENSE => 4 } }
      ],
      :HARLAN => [
        { :species => :TYRANITAR, :form => 0, :ability => :SANDSTREAM, :item => :SMOOTHROCK, :nature => :CAREFUL, :moves => [:STONEEDGE, :CRUNCH, :STEALTHROCK, :THUNDERWAVE],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_DEFENSE => 252 } },
        { :species => :EXCADRILL, :form => 0, :ability => :SANDRUSH, :item => :LIFEORB, :nature => :ADAMANT, :moves => [:EARTHQUAKE, :IRONHEAD, :ROCKSLIDE, :SWORDSDANCE],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :MILOTIC, :form => 0, :ability => :MARVELSCALE, :item => :LEFTOVERS, :nature => :BOLD, :moves => [:SCALD, :ICEBEAM, :RECOVER, :HAZE],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :ARCANINE, :form => 0, :ability => :INTIMIDATE, :item => :SITRUSBERRY, :nature => :IMPISH, :moves => [:FLAREBLITZ, :EXTREMESPEED, :WILLOWISP, :MORNINGSUN],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :CLEFABLE, :form => 0, :ability => :MAGICGUARD, :item => :ROCKYHELMET, :nature => :BOLD, :moves => [:MOONBLAST, :FLAMETHROWER, :THUNDERWAVE, :SOFTBOILED],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :DRAGONITE, :form => 0, :ability => :MULTISCALE, :item => :LUMBERRY, :nature => :ADAMANT, :moves => [:DRAGONDANCE, :DRAGONCLAW, :EXTREMESPEED, :EARTHQUAKE],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } }
      ],
      :MAGNUS => [
        { :species => :SKARMORY, :form => 0, :ability => :STURDY, :item => :ROCKYHELMET, :nature => :IMPISH, :moves => [:SPIKES, :BRAVEBIRD, :BODYPRESS, :ROOST],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :FERROTHORN, :form => 0, :ability => :IRONBARBS, :item => :LEFTOVERS, :nature => :CAREFUL, :moves => [:LEECHSEED, :POWERWHIP, :GYROBALL, :STEALTHROCK],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_DEFENSE => 252 } },
        { :species => :MAGNEZONE, :form => 0, :ability => :MAGNETPULL, :item => :CHOICESPECS, :nature => :MODEST, :moves => [:THUNDERBOLT, :FLASHCANNON, :BODYPRESS, :VOLTSWITCH],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :STEELIX, :form => 0, :ability => :STURDY, :item => :CUSTAPBERRY, :nature => :IMPISH, :moves => [:EARTHQUAKE, :HEAVYSLAM, :STONEEDGE, :EXPLOSION],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :COPPERAJAH, :form => 0, :ability => :SHEERFORCE, :item => :LIFEORB, :nature => :ADAMANT, :moves => [:IRONHEAD, :HIGHHORSEPOWER, :PLAYROUGH, :ROCKSLIDE],
          :ev => { :HP => 252, :ATTACK => 252, :DEFENSE => 4 } },
        { :species => :AGGRON, :form => 0, :ability => :STURDY, :item => :AGGRONITE, :nature => :ADAMANT, :moves => [:HEAVYSLAM, :EARTHQUAKE, :BODYPRESS, :ICEPUNCH],
          :ev => { :HP => 252, :ATTACK => 252, :DEFENSE => 4 } }
      ],
      :ANJA => [
        { :species => :NINETALES, :form => 1, :ability => :SNOWWARNING, :item => :LIGHTCLAY, :nature => :TIMID, :moves => [:AURORAVEIL, :BLIZZARD, :MOONBLAST, :FREEZEDRY],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :CETITAN, :form => 0, :ability => :SLUSHRUSH, :item => :SITRUSBERRY, :nature => :ADAMANT, :moves => [:BELLYDRUM, :ICESPINNER, :LIQUIDATION, :ICESHARD],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :MAMOSWINE, :form => 0, :ability => :THICKFAT, :item => :LIFEORB, :nature => :ADAMANT, :moves => [:EARTHQUAKE, :ICICLECRASH, :ICESHARD, :STONEEDGE],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :AVALUGG, :form => 0, :ability => :STURDY, :item => :HEAVYDUTYBOOTS, :nature => :IMPISH, :moves => [:AVALANCHE, :BODYPRESS, :RAPIDSPIN, :RECOVER],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :FROSLASS, :form => 0, :ability => :CURSEDBODY, :item => :FOCUSSASH, :nature => :TIMID, :moves => [:SPIKES, :BLIZZARD, :SHADOWBALL, :DESTINYBOND],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :BAXCALIBUR, :form => 0, :ability => :THERMALEXCHANGE, :item => :LOADEDDICE, :nature => :ADAMANT, :moves => [:DRAGONDANCE, :ICICLESPEAR, :GLAIVERUSH, :EARTHQUAKE],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } }
      ],
      :SIGRUN => [
        { :species => :GRIMMSNARL, :form => 0, :ability => :PRANKSTER, :item => :LIGHTCLAY, :nature => :CAREFUL, :moves => [:REFLECT, :LIGHTSCREEN, :SPIRITBREAK, :THUNDERWAVE],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_DEFENSE => 252 } },
        { :species => :DRAGONITE, :form => 0, :ability => :MULTISCALE, :item => :LUMBERRY, :nature => :ADAMANT, :moves => [:DRAGONDANCE, :DRAGONCLAW, :EXTREMESPEED, :FIREPUNCH],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :HAXORUS, :form => 0, :ability => :MOLDBREAKER, :item => :LIFEORB, :nature => :JOLLY, :moves => [:DRAGONDANCE, :DRAGONCLAW, :EARTHQUAKE, :POISONJAB],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :GYARADOS, :form => 0, :ability => :INTIMIDATE, :item => :LEFTOVERS, :nature => :JOLLY, :moves => [:DRAGONDANCE, :WATERFALL, :EARTHQUAKE, :ICEFANG],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :KOMMOO, :form => 0, :ability => :BULLETPROOF, :item => :THROATSPRAY, :nature => :TIMID, :moves => [:CLANGOROUSSOUL, :CLANGINGSCALES, :AURASPHERE, :FLASHCANNON],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :SALAMENCE, :form => 0, :ability => :INTIMIDATE, :item => :SALAMENCITE, :nature => :JOLLY, :moves => [:DRAGONDANCE, :DOUBLEEDGE, :EARTHQUAKE, :ROOST],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } }
      ],
      :NYX => [
        { :species => :SABLEYE, :form => 0, :ability => :PRANKSTER, :item => :ROCKYHELMET, :nature => :BOLD, :moves => [:WILLOWISP, :FOULPLAY, :RECOVER, :TAUNT],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :UMBREON, :form => 0, :ability => :SYNCHRONIZE, :item => :LEFTOVERS, :nature => :CAREFUL, :moves => [:FOULPLAY, :WISH, :PROTECT, :YAWN],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_DEFENSE => 252 } },
        { :species => :WEAVILE, :form => 0, :ability => :PRESSURE, :item => :CHOICEBAND, :nature => :JOLLY, :moves => [:TRIPLEAXEL, :KNOCKOFF, :ICESHARD, :LOWKICK],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :MIMIKYU, :form => 0, :ability => :DISGUISE, :item => :LIFEORB, :nature => :JOLLY, :moves => [:SWORDSDANCE, :PLAYROUGH, :SHADOWCLAW, :SHADOWSNEAK],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :HONCHKROW, :form => 0, :ability => :MOXIE, :item => :SCOPELENS, :nature => :ADAMANT, :moves => [:BRAVEBIRD, :SUCKERPUNCH, :NIGHTSLASH, :SUPERPOWER],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :GENGAR, :form => 0, :ability => :CURSEDBODY, :item => :GENGARITE, :nature => :TIMID, :moves => [:SHADOWBALL, :SLUDGEBOMB, :FOCUSBLAST, :DESTINYBOND],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } }
      ],
      :SHELLY => [
        { :species => :GALVANTULA, :form => 0, :ability => :COMPOUNDEYES, :item => :FOCUSSASH, :nature => :TIMID, :moves => [:STICKYWEB, :THUNDER, :BUGBUZZ, :GIGADRAIN],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :ARAQUANID, :form => 0, :ability => :WATERBUBBLE, :item => :CHOICEBAND, :nature => :ADAMANT, :moves => [:LIQUIDATION, :LEECHLIFE, :CRUNCH, :POISONJAB],
          :ev => { :HP => 252, :ATTACK => 252, :DEFENSE => 4 } },
        { :species => :FORRETRESS, :form => 0, :ability => :STURDY, :item => :LEFTOVERS, :nature => :RELAXED, :moves => [:SPIKES, :RAPIDSPIN, :GYROBALL, :VOLTSWITCH],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :HERACROSS, :form => 0, :ability => :GUTS, :item => :FLAMEORB, :nature => :ADAMANT, :moves => [:CLOSECOMBAT, :MEGAHORN, :FACADE, :SWORDSDANCE],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :SCIZOR, :form => 0, :ability => :TECHNICIAN, :item => :SCIZORITE, :nature => :ADAMANT, :moves => [:BULLETPUNCH, :UTURN, :KNOCKOFF, :SWORDSDANCE],
          :ev => { :HP => 252, :ATTACK => 252, :DEFENSE => 4 } },
        { :species => :VOLCARONA, :form => 0, :ability => :FLAMEBODY, :item => :HEAVYDUTYBOOTS, :nature => :TIMID, :moves => [:QUIVERDANCE, :FIERYDANCE, :BUGBUZZ, :GIGADRAIN],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } }
      ],
      :SHIV => [
        { :species => :GLIMMORA, :form => 0, :ability => :TOXICDEBRIS, :item => :FOCUSSASH, :nature => :TIMID, :moves => [:STEALTHROCK, :POWERGEM, :SLUDGEWAVE, :EARTHPOWER],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :GRENINJA, :form => 0, :ability => :PROTEAN, :item => :LIFEORB, :nature => :TIMID, :moves => [:HYDROPUMP, :ICEBEAM, :DARKPULSE, :GUNKSHOT],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :INFERNAPE, :form => 0, :ability => :IRONFIST, :item => :EXPERTBELT, :nature => :NAIVE, :moves => [:FLAREBLITZ, :CLOSECOMBAT, :GRASSKNOT, :MACHPUNCH],
          :ev => { :ATTACK => 252, :SPECIAL_ATTACK => 4, :SPEED => 252 } },
        { :species => :ALAKAZAM, :form => 0, :ability => :MAGICGUARD, :item => :ALAKAZITE, :nature => :TIMID, :moves => [:PSYCHIC, :FOCUSBLAST, :SHADOWBALL, :NASTYPLOT],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :HYDREIGON, :form => 0, :ability => :LEVITATE, :item => :CHOICESCARF, :nature => :TIMID, :moves => [:DRACOMETEOR, :DARKPULSE, :FLAMETHROWER, :UTURN],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :GARCHOMP, :form => 0, :ability => :ROUGHSKIN, :item => :LUMBERRY, :nature => :JOLLY, :moves => [:SWORDSDANCE, :OUTRAGE, :EARTHQUAKE, :STONEEDGE],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } }
      ],
      :NOVA => [
        { :species => :NINETALES, :form => 0, :ability => :DROUGHT, :item => :HEATROCK, :nature => :TIMID, :moves => [:FLAMETHROWER, :SOLARBEAM, :ENCORE, :WILLOWISP],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :VENUSAUR, :form => 0, :ability => :CHLOROPHYLL, :item => :LIFEORB, :nature => :MODEST, :moves => [:GROWTH, :GIGADRAIN, :SLUDGEBOMB, :WEATHERBALL],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :CHARIZARD, :form => 0, :ability => :SOLARPOWER, :item => :CHOICESPECS, :nature => :TIMID, :moves => [:FIREBLAST, :AIRSLASH, :SOLARBEAM, :FOCUSBLAST],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :SYLVEON, :form => 0, :ability => :PIXILATE, :item => :LEFTOVERS, :nature => :CALM, :moves => [:HYPERVOICE, :WISH, :PROTECT, :MYSTICALFIRE],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_DEFENSE => 252 } },
        { :species => :TOGEKISS, :form => 0, :ability => :SERENEGRACE, :item => :BABIRIBERRY, :nature => :TIMID, :moves => [:AIRSLASH, :DAZZLINGGLEAM, :NASTYPLOT, :FLAMETHROWER],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :GARDEVOIR, :form => 0, :ability => :TRACE, :item => :GARDEVOIRITE, :nature => :TIMID, :moves => [:HYPERVOICE, :PSYSHOCK, :MYSTICALFIRE, :CALMMIND],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } }
      ],
      :TOVE => [
        { :species => :BRELOOM, :form => 0, :ability => :TECHNICIAN, :item => :FOCUSSASH, :nature => :JOLLY, :moves => [:SPORE, :MACHPUNCH, :BULLETSEED, :SWORDSDANCE],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :HAWLUCHA, :form => 0, :ability => :UNBURDEN, :item => :SITRUSBERRY, :nature => :ADAMANT, :moves => [:ACROBATICS, :CLOSECOMBAT, :SWORDSDANCE, :ROOST],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :MACHAMP, :form => 0, :ability => :NOGUARD, :item => :LUMBERRY, :nature => :ADAMANT, :moves => [:DYNAMICPUNCH, :KNOCKOFF, :STONEEDGE, :BULLETPUNCH],
          :ev => { :HP => 252, :ATTACK => 252, :DEFENSE => 4 } },
        { :species => :CONKELDURR, :form => 0, :ability => :IRONFIST, :item => :ASSAULTVEST, :nature => :ADAMANT, :moves => [:DRAINPUNCH, :MACHPUNCH, :THUNDERPUNCH, :ICEPUNCH],
          :ev => { :HP => 252, :ATTACK => 252, :DEFENSE => 4 } },
        { :species => :KOMMOO, :form => 0, :ability => :BULLETPROOF, :item => :LEFTOVERS, :nature => :IMPISH, :moves => [:BODYPRESS, :DRAGONCLAW, :IRONDEFENSE, :STEALTHROCK],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :GALLADE, :form => 0, :ability => :JUSTIFIED, :item => :GALLADITE, :nature => :JOLLY, :moves => [:SWORDSDANCE, :CLOSECOMBAT, :PSYCHOCUT, :SHADOWSNEAK],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } }
      ],
      :LYRA => [
        { :species => :DRAGAPULT, :form => 0, :ability => :INFILTRATOR, :item => :CHOICESPECS, :nature => :TIMID, :moves => [:DRACOMETEOR, :SHADOWBALL, :FIREBLAST, :UTURN],
          :ev => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 } },
        { :species => :CORVIKNIGHT, :form => 0, :ability => :MIRRORARMOR, :item => :ROCKYHELMET, :nature => :IMPISH, :moves => [:BRAVEBIRD, :BODYPRESS, :ROOST, :UTURN],
          :ev => { :HP => 252, :ATTACK => 4, :DEFENSE => 252 } },
        { :species => :TOGEKISS, :form => 0, :ability => :SERENEGRACE, :item => :LEFTOVERS, :nature => :CALM, :moves => [:THUNDERWAVE, :AIRSLASH, :DAZZLINGGLEAM, :ROOST],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_DEFENSE => 252 } },
        { :species => :MIMIKYU, :form => 0, :ability => :DISGUISE, :item => :REDCARD, :nature => :JOLLY, :moves => [:SWORDSDANCE, :PLAYROUGH, :SHADOWCLAW, :TRICKROOM],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } },
        { :species => :AEGISLASH, :form => 0, :ability => :STANCECHANGE, :item => :WEAKNESSPOLICY, :nature => :QUIET, :moves => [:KINGSSHIELD, :SHADOWBALL, :FLASHCANNON, :SHADOWSNEAK],
          :ev => { :HP => 252, :DEFENSE => 4, :SPECIAL_ATTACK => 252 } },
        { :species => :SALAMENCE, :form => 0, :ability => :INTIMIDATE, :item => :SALAMENCITE, :nature => :NAIVE, :moves => [:DRAGONDANCE, :DOUBLEEDGE, :EARTHQUAKE, :FIREBLAST],
          :ev => { :HP => 4, :ATTACK => 252, :SPEED => 252 } }
      ]
    }.freeze
  end
end
