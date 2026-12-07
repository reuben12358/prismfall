# Festival cameo champions (design/CAMEOS.md). Levels are offsets from the ace (0).
# Art ids (VS bust / portraits / overworld sheet) are the cameo's name in capitals: FESTIVAL_SHELLY -> SHELLY. Their looks are
# the home-game ones (Reuben's cameo art rule, 2026-11-24); the wiring and the event placement table are in
# design/CAMEOS.md "Art, wiring and event placement". Signature species only; no legendaries.
# Sidequest cameos (design/CAMEOS.md, SPINE Rev 4): version 1 = the sidequest fight at its placement level,
# version 2 = post-game rematch at 100. Levels in team lists are offsets from the ace (0).
# versions: {version: (ace_level, mode)}; mode None = full team, "last4" = last four (tag-double halves), "flat" = all at ace.
PLACEMENT = {
    "FESTIVAL_SHELLY":    {1: (21, None), 2: (100, None)},   # Act I Gossamer Deepwood after Gym 2 (SPINE Rev 14), DOUBLE (v1 uses V1_TEAMS)
    "FESTIVAL_GARRET":    {1: (46, None), 2: (100, None)},   # Act II Ironreach lower shafts, :COLOSSEUM
    "FESTIVAL_AMARIA":    {1: (78, "last4"), 2: (100, None)},  # Act IV Aurelia, tag DOUBLE with Titania, :WATER_SURFACE
    "FESTIVAL_TITANIA":   {1: (78, "last4"), 2: (100, None)},
    "FESTIVAL_SHIV":      {1: (84, None), 2: (100, None)},   # Act V Gloaming dusk-chapels
    "FESTIVAL_LIN":       {1: (100, "flat")},                # post-game superboss
    "FESTIVAL_NOVA":      {1: (90, None)},                   # Ruin Route R5 Mirrorwalk
}

def CAMEOS(P):
    C = []
    def c(tt, nm, exhib, lose, mons, mega_std=False):
        C.append(dict(tt=tt, nm=nm, exhib=exhib, lose=lose, mons=mons, mega_std=mega_std))

    c("FESTIVAL_LIN", "Lin", 96, "hm. you're still holding it gently. keep doing that.", [
        P("FERROTHORN", -4, "IRONBARBS", "LEFTOVERS", "RELAXED", "STEALTHROCK,LEECHSEED,POWERWHIP,GYROBALL", "PD", tr=True),
        P("VOLCARONA", -2, "FLAMEBODY", "HEAVYDUTYBOOTS", "TIMID", "QUIVERDANCE,FIERYDANCE,BUGBUZZ,GIGADRAIN", "S"),
        P("GARDEVOIR", -2, "TRACE", "CHOICESPECS", "TIMID", "MOONBLAST,PSYCHIC,FOCUSBLAST,TRICK", "S",
          hard={"item": "GARDEVOIRITE", "moves": "HYPERVOICE,PSYSHOCK,FOCUSBLAST,CALMMIND"},
          casual={"item": "SITRUSBERRY", "moves": "MOONBLAST,PSYCHIC,FOCUSBLAST,CALMMIND"}),
        P("GARCHOMP", -1, "ROUGHSKIN", "LIFEORB", "JOLLY", "EARTHQUAKE,OUTRAGE,STONEEDGE,SWORDSDANCE", "A",
          casual={"item": "SITRUSBERRY"}),
        P("HYDREIGON", -1, "LEVITATE", "CHOICESCARF", "TIMID", "DRACOMETEOR,DARKPULSE,FLAMETHROWER,UTURN", "S",
          casual={"item": "SITRUSBERRY"}),
        P("TOGEKISS", 0, "SERENEGRACE", "LEFTOVERS", "TIMID", "OBLIVIONWING,DAZZLINGGLEAM,NASTYPLOT,ROOST", "S",
          hard={"moves": "OBLIVIONWING,DAZZLINGGLEAM,FLAMETHROWER,NASTYPLOT"},
          casual={"moves": "AIRSLASH,DAZZLINGGLEAM,NASTYPLOT,ROOST"}),
    ])
    c("FESTIVAL_AMARIA", "Amaria", 93, "Oh... the water says you won. I think I knew that.", [
        P("STARMIE", -3, "NATURALCURE", "LIFEORB", "TIMID", "HYDROPUMP,PSYCHIC,ICEBEAM,THUNDERBOLT", "S", nick="Twinkle",
          casual={"item": "SITRUSBERRY"}),
        P("GOLISOPOD", -3, "EMERGENCYEXIT", "ASSAULTVEST", "ADAMANT", "FIRSTIMPRESSION,LIQUIDATION,LEECHLIFE,KNOCKOFF", "BA"),
        P("LUDICOLO", -2, "SWIFTSWIM", "LIFEORB", "MODEST", "HYDROPUMP,GIGADRAIN,ICEBEAM,RAINDANCE", "S", nick="Indiana",
          casual={"item": "SITRUSBERRY"}),
        # Water Surface (v1): the water soothes burns, so the Flame Orb + Marvel Scale trick doesn't hold. Competitive
        # punishes Intimidate in the tag double instead.
        P("MILOTIC", -2, "COMPETITIVE", "LEFTOVERS", "BOLD", "SCALD,ICEBEAM,RECOVER,HAZE", "BPD"),
        P("KINGDRA", -1, "SWIFTSWIM", "DAMPROCK", "MODEST", "HYDROPUMP,DRACOMETEOR,ICEBEAM,RAINDANCE", "S", nick="Atlantica"),
        P("LAPRAS", 0, "SHELLARMOR", "LEFTOVERS", "MODEST", "SPARKLINGARIA,FREEZEDRY,THUNDERBOLT,HYDROPUMP", "BS",
          nick="Deliverer", hard={"ab": "WATERABSORB", "item": "ASSAULTVEST"}),
    ])
    c("FESTIVAL_SHELLY", "Shelly", 93, "S-sorry! Um. That was really good. Your bugs— er, Pokémon— are lovely.", [
        P("MASQUERAIN", -3, "INTIMIDATE", "FOCUSSASH", "TIMID", "STICKYWEB,AIRSLASH,BUGBUZZ,QUIVERDANCE", "S"),
        P("GALVANTULA", -2, "COMPOUNDEYES", "LIFEORB", "TIMID", "THUNDER,BUGBUZZ,ELECTROWEB,STICKYWEB", "S",
          casual={"item": "SITRUSBERRY"}),
        P("ARAQUANID", -2, "WATERBUBBLE", "SITRUSBERRY", "ADAMANT", "LIQUIDATION,LEECHLIFE,WIDEGUARD,PROTECT", "HA"),
        P("FROSMOTH", -1, "ICESCALES", "LEFTOVERS", "TIMID", "QUIVERDANCE,ICEBEAM,BUGBUZZ,HURRICANE", "S"),
        P("SCIZOR", -1, "TECHNICIAN", "LIFEORB", "ADAMANT", "BULLETPUNCH,UTURN,KNOCKOFF,SWORDSDANCE", "HA",
          casual={"item": "METALCOAT"}),
        P("VOLCARONA", 0, "FLAMEBODY", "HEAVYDUTYBOOTS", "MODEST", "HEATWAVE,BUGBUZZ,QUIVERDANCE,PROTECT", "S",
          hard={"moves": "HEATWAVE,BUGBUZZ,QUIVERDANCE,GIGADRAIN"}),
    ])
    c("FESTIVAL_SHIV", "Shiv", 94, "Huh. In the dream, you lost. Dreams lie. Most of them, anyway.", [
        P("SABLEYE", -4, "PRANKSTER", "LEFTOVERS", "CAREFUL", "WILLOWISP,FOULPLAY,RECOVER,TAUNT", "SD"),
        P("LIEPARD", -3, "PRANKSTER", "FOCUSSASH", "JOLLY", "FAKEOUT,FOULPLAY,ENCORE,THUNDERWAVE", "A"),
        P("HYPNO", -2, "INSOMNIA", "LEFTOVERS", "CALM", "PSYCHIC,FOCUSBLAST,TRICKROOM,NASTYPLOT", "SD"),
        P("MALAMAR", -2, "CONTRARY", "SITRUSBERRY", "ADAMANT", "SUPERPOWER,KNOCKOFF,PSYCHOCUT,TOPSYTURVY", "BA"),
        P("CINCCINO", -1, "SKILLLINK", "KINGSROCK", "JOLLY", "TAILSLAP,ROCKBLAST,BULLETSEED,UTURN", "A"),
        P("AMBIPOM", 0, "TECHNICIAN", "SILKSCARF", "JOLLY", "FAKEOUT,DOUBLEHIT,KNOCKOFF,UTURN", "HS", nick="Aipom",
          hard={"moves": "FAKEOUT,DOUBLEHIT,KNOCKOFF,TAUNT", "item": "LIFEORB", "ev": "HA"}),
    ])
    c("FESTIVAL_GARRET", "Garret", 94, "...Good. Now we talk.", [
        P("HARIYAMA", -4, "GUTS", "FLAMEORB", "ADAMANT", "CLOSECOMBAT,KNOCKOFF,BULLETPUNCH,HEAVYSLAM", "HA",
          casual={"item": "SITRUSBERRY"}),
        P("SCRAFTY", -3, "INTIMIDATE", "LEFTOVERS", "CAREFUL", "DRAINPUNCH,KNOCKOFF,BULKUP,FAKEOUT", "SPD"),
        P("BRELOOM", -2, "TECHNICIAN", "LIFEORB", "JOLLY", "MACHPUNCH,BULLETSEED,ROCKTOMB,SPORE", "A",
          casual={"moves": "MACHPUNCH,BULLETSEED,ROCKTOMB,STUNSPORE", "item": "SITRUSBERRY"}),
        P("PANGORO", -2, "IRONFIST", "ASSAULTVEST", "ADAMANT", "DRAINPUNCH,KNOCKOFF,ICEPUNCH,BULLETPUNCH", "HA"),
        # Colosseum (v1): Steadfast is +1 crit stage here and the Leek +2, so every hit is a critical hit.
        P("SIRFETCHD", -1, "STEADFAST", "LEEK", "JOLLY", "METEORASSAULT,CLOSECOMBAT,BRAVEBIRD,KNOCKOFF", "A"),
        # SPINE Rev 21: Mega Lucario isn't a weak Mega, so the Act II sidequest fight (v1, ace 46) has none; the post-game
        # rematch (v2, ace 100) Megas on every difficulty (gen.py MEGA_FROM).
        P("LUCARIO", 0, "JUSTIFIED", "LIFEORB", "JOLLY", "SWORDSDANCE,CLOSECOMBAT,METEORMASH,EXTREMESPEED", "A",
          mega="LUCARIONITE"),
    ])
    c("FESTIVAL_TITANIA", "Titania", 94, "Hmph. A worthy blade. Amaria, we're leaving— no, fine, ONE photo.", [
        P("KLEFKI", -4, "PRANKSTER", "LIGHTCLAY", "BOLD", "REFLECT,LIGHTSCREEN,SPIKES,PLAYROUGH", "PD"),
        P("ESCAVALIER", -3, "OVERCOAT", "ASSAULTVEST", "ADAMANT", "IRONHEAD,MEGAHORN,KNOCKOFF,DRILLRUN", "HA", tr=True),
        P("CORVIKNIGHT", -2, "MIRRORARMOR", "LEFTOVERS", "IMPISH", "BRAVEBIRD,BODYPRESS,BULKUP,ROOST", "BPD"),
        P("MAWILE", -2, "INTIMIDATE", "LIFEORB", "ADAMANT", "PLAYROUGH,IRONHEAD,SUCKERPUNCH,SWORDSDANCE", "HA",
          hard={"item": "MAWILITE"}, casual={"item": "SITRUSBERRY"}),
        P("KINGAMBIT", -1, "SUPREMEOVERLORD", "BLACKGLASSES", "ADAMANT", "KOWTOWCLEAVE,IRONHEAD,SUCKERPUNCH,SWORDSDANCE", "HA",
          casual={"ab": "DEFIANT"}),
        P("AEGISLASH", 0, "STANCECHANGE", "WEAKNESSPOLICY", "QUIET", "KINGSSHIELD,SHADOWBALL,SACREDSWORD,SHADOWSNEAK", "BS",
          casual={"item": "LEFTOVERS"}),
    ])
    c("FESTIVAL_NOVA", "Nova", 96, "Wake up, then. ...It'll still be here when you're tired.", [
        P("BANETTE", -4, "CURSEDBODY", "SITRUSBERRY", "ADAMANT", "SHADOWCLAW,SHADOWSNEAK,GUNKSHOT,WILLOWISP", "A",
          hard={"item": "BANETTITE", "ab": "FRISK"}),
        P("FARIGIRAF", -3, "ARMORTAIL", "LEFTOVERS", "MODEST", "TWINBEAM,HYPERVOICE,NASTYPLOT,THUNDERBOLT", "BS"),
        P("MUSHARNA", -2, "TELEPATHY", "LEFTOVERS", "BOLD", "MOONBLAST,PSYCHIC,YAWN,CALMMIND", "BPD"),
        P("REUNICLUS", -2, "MAGICGUARD", "LIFEORB", "QUIET", "PSYCHIC,FOCUSBLAST,SHADOWBALL,TRICKROOM", "BS", tr=True,
          casual={"item": "SITRUSBERRY"}),
        P("ESPATHRA", -1, "OPPORTUNIST", "LIFEORB", "TIMID", "LUMINACRASH,DAZZLINGGLEAM,SHADOWBALL,CALMMIND", "S",
          casual={"item": "SITRUSBERRY"}),
        P("GOTHITELLE", 0, "SHADOWTAG", "LEFTOVERS", "BOLD", "PSYCHIC,THUNDERBOLT,CALMMIND,REST", "BPD",
          casual={"ab": "COMPETITIVE"}),
    ])
    V1 = {"FESTIVAL_SHELLY": [
        P("MASQUERAIN", -1, "INTIMIDATE", "SITRUSBERRY", "TIMID", "STRUGGLEBUG,BUBBLEBEAM,QUICKATTACK,STICKYWEB", "S"),
        P("JOLTIK", -1, "COMPOUNDEYES", "ORANBERRY", "TIMID", "ELECTROWEB,STRUGGLEBUG,BUGBITE,THUNDERWAVE", "S", only="nocasual"),
        P("ARAQUANID", 0, "WATERBUBBLE", "SITRUSBERRY", "ADAMANT", "BUBBLEBEAM,BUGBITE,WIDEGUARD,PROTECT", "HA", only="hard"),
        P("LARVESTA", 0, "FLAMEBODY", "ORANBERRY", "MODEST", "FLAMECHARGE,STRUGGLEBUG,LEECHLIFE,STRINGSHOT", "S"),
        P("SCYTHER", 0, "TECHNICIAN", "EVIOLITE", "JOLLY", "FURYCUTTER,WINGATTACK,QUICKATTACK,FOCUSENERGY", "A",
          hard={"moves": "BUGBITE,AERIALACE,QUICKATTACK,SWORDSDANCE"}),
    ]}
    for cm in C:
        cm["versions"] = PLACEMENT[cm["tt"]]
        cm["v1_mons"] = V1.get(cm["tt"])
    return C
