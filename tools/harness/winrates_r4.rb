#===============================================================================
# Round 4 of the win-rate test (trainer workstream): Gyms 4-18, the rivals K3-K8 / J2 / J4, the villains and the
# Festival bosses, against TYPICAL and PREPARED player teams built from what the game hands out by that badge count.
# Loaded by run_winrates.rb (which owns the battle loop); these fights carry :r4 => true.
#
# What a player can have by badge count b:
#   * wild: tools/harness/winrate_pools.json (tools/trainer_gen/pools.py): each species' best encounter rate on any
#     table usable with b badges (map segment, method unlocks, badge-tier overlays; trees / rocks / rods x0.3, Surf x0.6)
#   * hand-outs: EVENTS below (POKEMON_AVAILABILITY.md 2, EVENT_POKEMON.md; a designed event in chapter c counts from
#     c - 2 badges), the three starter eggs, the Act IV fossils
#   * evolution: by level at or under the level; stones, trade (Linking Cord), friendship and the rest from Lumen
#     (3 badges) on
#   * TMs (WORLD.md 6): gym TMs 1..b, field TMs by segment, HMs by badge, Protect / Thunder Wave from the Lumen mart
#   * the Mega Ring after Badge PrismfallMega::RING_BADGES (15 since SPINE Rev 26; MEGARING + the stones and Z-crystals of PrismfallMega::STONES / Z_CRYSTALS by then)
# TYPICAL (default): the starter at the cap plus five catches drawn by encounter rate x (final BST / 450)^4, with a
#   penalty for a type already on the team (a player keeps the strong ones and spreads types; no foe knowledge);
#   cap - 0..2; random natures, IV 5-25, EVs min(1.5 x level, 85) (what battling leaves); the three best attacks by
#   power x STAB x accuracy over level-up moves and the main-path TMs, a fourth attack or (half the time) a setup move;
#   a Sitrus on the lead, berries / type boosters / one Leftovers / one Life Orb by badges; a Mega only if a team
#   member's stone is out by then (6 in 10), no Z-moves.
# PREPARED (PRISM_PREPARED=1): the starter plus five of the six best answers to this foe's actual team (offence and
#   defence by type, weighed by the battle field's type multipliers as the field notes give them, BST), rare finds included; every catch at the cap, IV 20-31, a fitting nature,
#   252/252 EVs from 8 badges (85 each before); moves chosen against the foe's types with every TM out by then (Bleed
#   zones too), a setup or recovery move, Protect in doubles; Life Orb / Choice / Leftovers / Focus Sash / Assault Vest
#   by role; from the Ring (PrismfallMega::RING_BADGES) one Mega (the best member with a stone out by then) and one Z-crystal.
# 2026-12-22: the TMs, held items, stones and crystals are now the game's own by then (tools/harness/kit.rb, from
#   tools/audit/road_kit.rb over the built maps and the quest data): a typical team takes the road's, a prepared one
#   everything a save can reach. TMs are reusable (Core 067): once found, every member that can learn one may. Several assumed above come later or not at all (no Sitrus Berry anywhere, Leftovers
#   on the road only in Crownhaven, a Life Orb in Chapter 17); others sooner. PRISM_KIT=assumed: the lists above.
#===============================================================================
# 2026-12-27: and so are the Pokemon. Until today the catch list was the old story's (winrate_pools.json, 2026-11-25) with the gifts
#   and eggs below: a "prepared" team met Dorian with a Gyarados, which this game first gives after Badge 12. It is now
#   design/pokemon_by_badge.csv, the list the walkthrough and run_walls use, kept current by tools/availability/by_badge.py --check: what a save can hold with
#   b badges, wild, given or evolved, legendaries and the post-game left out. PRISM_CATCH=old: the lists below, to compare.
#===============================================================================
load File.join(HARNESS_DIR, "kit.rb")
require "csv"

module WR4
  POOL = JSON.parse(File.read(File.join(HARNESS_DIR, "winrate_pools.json")))["species"]

  OLD_CATCH = ENV["PRISM_CATCH"] == "old"
  # id => [badges it can first be held with, how, how common (percent; a gift or a one-off counts about like a common catch)]
  BY_BADGE = CSV.read(File.expand_path("../../design/pokemon_by_badge.csv", __dir__), headers: true).each_with_object({}) do |row, h|
    next if row["legendary"].to_s == "yes" || row["stage"].to_i >= 19
    h[row["id"].to_sym] = [row["badges"].to_i, row["how"], (row["where"].to_s[/(\d+)%/, 1] || 10).to_f]
  end

  # Can this one be held with b badges?
  def self.held?(id, b)
    row = BY_BADGE[id]
    return !row.nil? && row[0] <= b
  end

  def self.wild(b)
    out = {}
    POOL.each do |k, hist|
      r = nil
      hist.each { |bb, rate| r = rate if bb <= b }
      out[k.to_sym] = r if r && r > 0
    end
    out
  end

  # species => [min badges, weight] (gifts and quest Pokemon count about like a common catch: a player takes them)
  EVENTS = {
    :EEVEE => [1, 40], :ABRA => [1, 15], :TIMBURR => [1, 20], :CRABRAWLER => [1, 15], :RALTS => [1, 15],
    :PONYTA_1 => [1, 8], :HERACROSS => [2, 10], :PINSIR => [2, 8], :SPIDOPS => [2, 8], :LITLEO => [2, 12],
    :CHARCADET => [2, 12], :SUDOWOODO => [2, 8], :SNOM => [2, 10], :BOMBIRDIER => [3, 8], :WATTREL => [3, 10],
    :PORYGON => [3, 10], :AERODACTYL => [4, 12], :PICHU => [4, 8], :TRAPINCH => [4, 12], :CARBINK => [4, 5],
    :KABUTO => [5, 6], :OMANYTE => [5, 6], :GRIMER_1 => [5, 8], :STUNFISK_1 => [5, 5],
    :DEINO => [6, 15], :DRUDDIGON => [6, 8], :NOIBAT => [6, 10], :HOUNDOUR => [6, 12], :FALINKS => [7, 6],
    :AXEW => [7, 15], :RIOLU => [8, 15], :COMFEY => [8, 6], :FLOETTE => [8, 6], :SCATTERBUG => [8, 5],
    :LAPRAS => [9, 20], :SAWSBUCK => [9, 5], :CETODDLE => [9, 8], :TATSUGIRI => [9, 5], :KLEFKI => [10, 8],
    :TYPENULL => [10, 8], :INDEEDEE => [11, 5], :HATENNA => [11, 8], :KUBFU => [12, 15], :YAMASK_1 => [12, 6],
    :AMAURA => [13, 5], :TYRUNT => [13, 6], :CRANIDOS => [13, 5], :SHIELDON => [13, 4], :LILEEP => [13, 4],
    :ANORITH => [13, 4], :ARCHEN => [13, 5], :TIRTOUGA => [13, 5], :DRACOVISH => [13, 6], :ARCTOZOLT => [13, 4],
    :POLTCHAGEIST => [16, 5]
  }
  # The starter eggs (POKEMON_AVAILABILITY 2): any Grass starter after B6, Fire after B9, Water after B12
  # (not the line the player picked). Starters are strong, so a player raises one.
  EGGS = { 6 => [:CHESPIN, :TURTWIG, :TREECKO, :SNIVY, :ROWLET, :GROOKEY, :SPRIGATITO, :CHIKORITA],
           9 => [:TORCHIC, :CHIMCHAR, :TEPIG, :FENNEKIN, :LITTEN, :SCORBUNNY, :FUECOCO, :CYNDAQUIL],
           12 => [:MUDKIP, :PIPLUP, :OSHAWOTT, :FROAKIE, :POPPLIO, :SOBBLE, :QUAXLY, :TOTODILE] }
  EGG_WEIGHT = 25
  EGG_LINE = { 6 => "Grass", 9 => "Fire", 12 => "Water" }

  GYM_TMS = [nil, :FACADE, :UTURN, :WATERPULSE, :VOLTSWITCH, :BULLDOZE, :POISONJAB, :FLAMETHROWER, :BRICKBREAK,
             :ENERGYBALL, :ICEBEAM, :ROOST, :PSYCHIC, :STEALTHROCK, :SHADOWBALL, :FLASHCANNON, :DARKPULSE,
             :DAZZLINGGLEAM, :DRAGONPULSE]
  # field TMs by segment (WORLD.md 6); the Bleed-zone ones (optional) only for a prepared player
  FIELD_TMS = { :GIGADRAIN => 1, :XSCISSOR => 2, :BRINE => 2, :SCALD => 3, :THUNDERBOLT => 3, :PROTECT => 3,
                :THUNDERWAVE => 3, :EARTHQUAKE => 7, :DRAINPUNCH => 8, :CALMMIND => 12, :DRAGONCLAW => 17,
                :HYPERBEAM => 18, :ROCKSMASH => 1, :STRENGTH => 5, :SURF => 6, :FLY => 8, :WATERFALL => 11 }
  BLEED_TMS = { :WORKUP => 2, :WILLOWISP => 14, :TRICKROOM => 16 }
  HM_ONLY = [:ROCKSMASH, :STRENGTH, :FLY, :CUT]   # field moves ride on an HM slave, not on the team

  # The TMs a player has by then: the game's (Kit, tools/harness/kit.rb; PRISM_KIT=assumed: the lists above)
  def self.tms(b, prepared)
    return Kit.tms(b, prepared) if Kit.game?
    l = GYM_TMS[1..[b, 18].min].compact
    FIELD_TMS.each { |m, s| l << m if s <= b }
    BLEED_TMS.each { |m, s| l << m if s <= b } if prepared
    l.uniq
  end

  FIXED_POWER = { :LOWKICK => 70, :GRASSKNOT => 70, :HEAVYSLAM => 80, :HEATCRASH => 80, :GYROBALL => 70,
                  :ELECTROBALL => 70, :SEISMICTOSS => 65, :NIGHTSHADE => 65 }
  NEVER = [:FOCUSPUNCH, :EXPLOSION, :SELFDESTRUCT, :MISTYEXPLOSION, :DREAMEATER, :FAKEOUT, :LASTRESORT, :BELCH,
           :SYNCHRONOISE, :SNORE, :COUNTER, :MIRRORCOAT, :METALBURST, :ENDEAVOR, :FINALGAMBIT, :SUPERFANG, :NATUREPOWER,
           :FLING, :NATURALGIFT, :SPITUP, :MEMENTO, :HEALINGWISH, :UPROAR, :THRASH, :PETALDANCE, :OUTRAGE, :STEELBEAM,
           :MINDBLOWN, :SKYDROP, :BIDE, :FUTURESIGHT, :DOOMDESIRE, :ROLLOUT, :ICEBALL, :STOMPINGTANTRUM, :RAGE,
           :TRUMPCARD, :SPLASH, :PRESENT, :MAGNITUDE, :BEATUP, :RETURN, :FRUSTRATION, :HIDDENPOWER, :BURNUP,
           :DOUBLEIRONBASH, :PAYDAY, :STRUGGLE, :THIEF, :COVET, :ROUND, :ECHOEDVOICE, :FURYCUTTER, :STEELROLLER,
           :ICESPINNER, :EXPANDINGFORCE, :RISINGVOLTAGE, :GRAVAPPLE, :TERRAINPULSE, :WEATHERBALL, :LASHOUT,
           :BARBBARRAGE, :INFERNALPARADE, :CEASELESSEDGE, :STONEAXE,   # Gen 9 Pack 3.2.5 AI bug (`b` undefined)
           :POLTERGEIST, :SUCKERPUNCH, :FIRSTIMPRESSION, :BOLTBEAK, :FISHIOUSREND, :SOLARBLADE, :SOLARBEAM,
           :METEORBEAM, :SKYATTACK, :RAZORWIND, :SKULLBASH, :FREEZESHOCK, :ICEBURN, :GEOMANCY, :DIG, :DIVE,
           :BOUNCE, :PHANTOMFORCE, :SHADOWFORCE, :FLY]
  HALF = [:HYPERBEAM, :GIGAIMPACT, :BLASTBURN, :HYDROCANNON, :FRENZYPLANT, :ROCKWRECKER, :ROAROFTIME, :PRISMATICLASER,
          :ETERNABEAM, :METEORASSAULT, :OVERHEAT, :DRACOMETEOR, :LEAFSTORM, :PSYCHOBOOST, :FLEURCANNON, :MAKEITRAIN,
          :SUPERPOWER, :HAMMERARM, :ICEHAMMER, :VCREATE, :HEADSMASH, :BRAVEBIRD, :FLAREBLITZ, :WOODHAMMER,
          :VOLTTACKLE, :WAVECRASH, :DOUBLEEDGE, :HEADCHARGE, :TAKEDOWN, :SUBMISSION, :CLOSECOMBAT]
  SETUP = { :SWORDSDANCE => 0, :DRAGONDANCE => 0, :BULKUP => 0, :SHIFTGEAR => 0, :COIL => 0, :HONECLAWS => 0,
            :VICTORYDANCE => 0, :NASTYPLOT => 1, :CALMMIND => 1, :QUIVERDANCE => 1, :TAILGLOW => 1, :SHELLSMASH => 2,
            :WORKUP => 2, :GROWTH => 2, :AGILITY => 2 }
  RECOVERY = [:ROOST, :RECOVER, :SLACKOFF, :SOFTBOILED, :MOONLIGHT, :MORNINGSUN, :SYNTHESIS, :MILKDRINK, :SHOREUP,
              :STRENGTHSAP, :WISH]
  BOOST = { :NORMAL => :SILKSCARF, :FIRE => :CHARCOAL, :WATER => :MYSTICWATER, :GRASS => :MIRACLESEED,
            :ELECTRIC => :MAGNET, :ICE => :NEVERMELTICE, :FIGHTING => :BLACKBELT, :POISON => :POISONBARB,
            :GROUND => :SOFTSAND, :FLYING => :SHARPBEAK, :PSYCHIC => :TWISTEDSPOON, :BUG => :SILVERPOWDER,
            :ROCK => :HARDSTONE, :GHOST => :SPELLTAG, :DRAGON => :DRAGONFANG, :DARK => :BLACKGLASSES,
            :STEEL => :METALCOAT, :FAIRY => :FAIRYFEATHER }

  # Sensitivity knobs for the typical model (defaults = the round 4 model): PRISM_TYP_BST=6 PRISM_TYP_MIN=420 is a
  # player who boxes everything weak and keeps only the strongest catches.
  TYP_BST_EXP = (ENV["PRISM_TYP_BST"] || "4").to_f
  TYP_MIN_BST = (ENV["PRISM_TYP_MIN"] || "0").to_i

  def self.sp_data(sym)
    GameData::Species.try_get(sym)
  end

  def self.bst(sd)
    sd.base_stats.values.sum
  end

  # Evolve as a player would by then: level evolutions up to the level, and (from 3 badges, when Lumen sells stones
  # and the Linking Cord) every other kind; a branch is picked by rng.
  def self.evolve(sym, level, b, rng)
    sd = sp_data(sym) or return nil
    form = sd.form
    sp = sd.species
    8.times do
      cur = GameData::Species.get_species_form(sp, form)
      opts = cur.get_evolutions.select do |tgt, meth, par|
        ev = GameData::Evolution.try_get(meth)
        next false if !ev
        next false if !OLD_CATCH && !held?(GameData::Species.get_species_form(tgt, form).id, b)      # the stone, the trade, the place: when the game has them
        if ev.parameter == Integer
          par.to_i <= level
        else
          !OLD_CATCH || (b >= 3 && !meth.to_s.start_with?("Location"))
        end
      end
      break if opts.empty?
      sp = opts.sample(random: rng)[0]
    end
    form = 0 if !GameData::Species.exists?(GameData::Species.get_species_form(sp, form).id) ||
                GameData::Species.get_species_form(sp, form).form != form
    GameData::Species.get_species_form(sp, form)
  end

  # Can its line be reached by the level? (a Lv 1 egg or a Deino joins far under the cap: the player raises it)
  def self.catch_list(b, prepared)
    if !OLD_CATCH
      l = {}
      BY_BADGE.each { |id, (at, how, w)| l[id] = w if at <= b && how != "evolution" && how != "starter" && sp_data(id) }
      return l
    end
    l = wild(b)
    EVENTS.each { |sp, (mb, w)| l[sp] = [l[sp] || 0, w].max if b >= mb }
    EGGS.each { |eb, list| list.each { |sp| l[sp] = [l[sp] || 0, EGG_WEIGHT / 2.0].max } if b >= eb }
    l.reject! { |sp, _| !sp_data(sp) }
    l
  end

  #----------------------------------------------------------------------------- moves
  def self.atk_stats(sd)
    [sd.base_stats[:ATTACK], sd.base_stats[:SPECIAL_ATTACK]]
  end

  def self.move_power(m)
    d = GameData::Move.get(m)
    return 0 if d.category == 2 || NEVER.include?(m)
    pw = FIXED_POWER[m] || d.power.to_i
    return 0 if pw <= 1
    pw = pw * 0.75 if HALF.include?(m)
    pw
  end

  def self.eff(type, foe_types)
    Effectiveness.calculate(type, *foe_types)
  end

  # A prepared player reads the field notes: the battle field's type multipliers (FieldEffects :type_mods).
  def self.field_mods(field)
    return {} if !field || !defined?(FieldEffects) || !FieldEffects.exists?(field)
    FieldEffects.get(field)[:type_mods] || {}
  rescue StandardError
    {}
  end

  # foe: nil (typical) or a list of [types] of the foe's Pokemon; the score favours super-effective coverage
  def self.attack_score(sd, m, foe, fmods = {})
    d = GameData::Move.get(m)
    pw = move_power(m)
    return 0 if pw <= 0
    acc = (d.accuracy.to_i == 0) ? 100 : d.accuracy
    a, s = atk_stats(sd)
    st = (d.category == 0) ? a : s
    ratio = st.to_f / [a, s].max
    sc = pw * acc / 100.0 * (sd.types.include?(d.type) ? 1.5 : 1.0) * ratio**2 * (fmods[d.type] || 1.0)
    if foe && !foe.empty?
      mult = foe.sum { |ft| [eff(d.type, ft), 2.0].min } / foe.size
      sc *= mult**1.3
    end
    sc
  end

  def self.pick_moves(pk, b, prepared, foe, double, rng, fmods = {})
    sd = pk.species_data
    learned = sd.moves.select { |lv, _m| lv <= pk.level }.map { |_lv, m| m }
    # a TM the game gave (Kit): reusable, so the purse never runs out of one; were TMs single-use, a copy taught is gone
    pool = (learned + tms(b, prepared).select { |m| pk.compatible_with_move?(m) && (!@tm_purse || @tm_purse.has?(m)) }).uniq - HM_ONLY
    attacks = pool.select { |m| move_power(m) > 0 }
    chosen = []
    3.times do
      best = attacks.reject { |m| chosen.include?(m) }.max_by do |m|
        t = GameData::Move.get(m).type
        attack_score(sd, m, prepared ? foe : nil, prepared ? fmods : {}) * (chosen.any? { |c| GameData::Move.get(c).type == t } ? 0.35 : 1.0)
      end
      chosen << best if best
    end
    a, s = atk_stats(sd)
    phys = a >= s
    setup = pool.select { |m| SETUP.key?(m) && (SETUP[m] == 2 || SETUP[m] == (phys ? 0 : 1)) }
    rec = pool.select { |m| RECOVERY.include?(m) }
    fourth = nil
    if double && pool.include?(:PROTECT) && (prepared || rng.rand < 0.4)
      fourth = :PROTECT
    elsif prepared
      fourth = setup.first || rec.first
    elsif rng.rand < 0.5
      fourth = setup.first || rec.first
    end
    if !fourth
      fourth = attacks.reject { |m| chosen.include?(m) }.max_by do |m|
        t = GameData::Move.get(m).type
        attack_score(sd, m, prepared ? foe : nil, prepared ? fmods : {}) * (chosen.any? { |c| GameData::Move.get(c).type == t } ? 0.35 : 1.0)
      end
    end
    chosen << fourth if fourth
    chosen = (chosen + learned.reverse).uniq.first(4) if chosen.size < 4
    chosen = chosen.compact
    chosen.each { |m| @tm_purse.take(m) if @tm_purse && !learned.include?(m) }
    chosen
  end

  #----------------------------------------------------------------------------- one Pokemon
  def self.make(sd, level, b, prepared, foe, double, rng, fmods = {})
    pk = Pokemon.new(sd.species, level)
    pk.form = sd.form if sd.form > 0
    GameData::Stat.each_main do |st|
      pk.iv[st.id] = prepared ? 20 + rng.rand(12) : 5 + rng.rand(21)
      pk.ev[st.id] = prepared ? 85 : [level * 3 / 2, 85].min
    end
    a, s = atk_stats(sd)
    fast = sd.base_stats[:SPEED] >= 85
    if prepared
      pk.nature = (a >= s) ? (fast ? :JOLLY : :ADAMANT) : (fast ? :TIMID : :MODEST)
      if b >= 8
        GameData::Stat.each_main { |st| pk.ev[st.id] = 0 }
        pk.ev[(a >= s) ? :ATTACK : :SPECIAL_ATTACK] = 252
        pk.ev[fast ? :SPEED : :HP] = 252
        pk.ev[fast ? :HP : :DEFENSE] = 4
      end
    else
      pk.nature = GameData::Nature.keys.sample(random: rng)
    end
    abil = sd.abilities
    pk.ability_index = rng.rand([abil.size, 1].max) if abil.size > 1
    pk.forget_all_moves
    pick_moves(pk, b, prepared, foe, double, rng, fmods).each { |m| pk.learn_move(m) }
    pk.calc_stats
    pk
  end

  #----------------------------------------------------------------------------- the foe
  def self.foe_types(f)
    return f[:foe_types].call if f[:foe_types]   # a wild boss cell (no trainer to load)
    tt, nm, ver = f[:foe].call
    tr = pbLoadTrainer(tt, nm, ver) rescue nil
    return [] if !tr
    tr.party.compact.map { |pk| pk.types }
  end

  # How good an answer is this species to the foe's team? Offence by STAB, defence against the foe's own types,
  # base stats; Mega-capable species from the ring on get their stone's lift.
  def self.answer_score(sd, foe, fmods = {})
    return 0 if foe.empty?
    off = foe.sum { |ft| sd.types.map { |t| [eff(t, ft), 2.0].min * (fmods[t] || 1.0) }.max } / foe.size
    dfn = foe.sum { |ft| ft.map { |t| eff(t, sd.types) * (fmods[t] || 1.0) }.max } / foe.size
    (bst(sd) / 500.0)**2.5 * off**1.4 / [dfn, 0.25].max**0.9
  end

  def self.mega_for(species, b, prepared = true)
    return nil if b < PrismfallMega::RING_BADGES
    return nil if Kit.game? && !Kit.ring?(b, prepared)
    PrismfallMega::STONES.each do |stone, h|
      next if Kit.game? ? !Kit.has?(stone, b, prepared) : h[:badges] > b
      found = false
      GameData::Species.each { |s| found = true if s.species == species && s.mega_stone == stone }
      return stone if found
    end
    nil
  end

  def self.zcrystal_for(type, b, prepared = true)
    return nil if b < PrismfallMega::RING_BADGES
    return nil if Kit.game? && !Kit.ring?(b, prepared)
    PrismfallMega::Z_CRYSTALS.each do |cr, h|
      next if Kit.game? ? !Kit.has?(cr, b, prepared) : h[:badges] > b
      it = GameData::Item.try_get(cr)
      next if !it
      zt = PrismfallZ::CRYSTALS[cr] rescue nil
      zt = zt[:type] if zt.is_a?(Hash)
      return cr if zt == type
    end
    nil
  end

  #----------------------------------------------------------------------------- the team
  @cache = {}
  def self.party(fight, f, starter_lines, seed, prepared, mode)
    rng = Random.new(seed)
    b, cap, double = f[:badges], f[:cap], f[:double]
    sname = WR::STARTERS.key(starter_lines)
    key = [fight, mode, sname, prepared]
    foe = (@cache[[:foe] + key] ||= foe_types(f))
    st_sd = evolve(starter_lines[0], cap, b, rng)
    team = [[st_sd, cap]]
    taken = [st_sd.species]
    egg_skip = EGG_LINE.select { |_eb, nm| nm == sname }.keys   # no second copy of the player's own starter type
    cands = (@cache[[:cands, b]] ||= catch_list(b, prepared).to_a)
    if prepared
      scored = (@cache[[:scored] + key] ||= begin
        seen = {}
        cands.each do |sp, _w|
          sd = evolve(sp, cap, b, Random.new(sp.to_s.sum))
          next if !sd || seen[sd.species]
          next if OLD_CATCH && egg_skip.any? { |eb| EGGS[eb].include?(sp) }
          sc = answer_score(sd, foe, field_mods(f[:field]))
          sc *= 1.25 if mega_for(sd.species, b)
          seen[sd.species] = [sd, sc]
        end
        seen.values.sort_by { |_sd, sc| -sc }
      end)
      picks = []
      scored.each do |sd, sc|
        break if picks.size >= 8
        next if taken.include?(sd.species) || picks.any? { |p| p[0].species == sd.species }
        # spread types a little: a third Pokemon of one type has to be much better than the alternatives
        same = (picks.map { |p| p[0] } + [st_sd]).count { |o| (o.types & sd.types).any? }
        next if same >= 2
        picks << [sd, sc]
      end
      chosen = picks.first(6).shuffle(random: rng).first(f[:size] - 1)
      chosen.each { |sd, _| team << [sd, cap] }
    else
      bag_w = cands.map do |sp, w|
        sd = evolve(sp, cap, b, rng)
        next nil if !sd || (OLD_CATCH && egg_skip.any? { |eb| EGGS[eb].include?(sp) })
        next nil if bst(sd) < TYP_MIN_BST
        [sd, w * (bst(sd) / 450.0)**TYP_BST_EXP]
      end.compact
      offsets = [0, 0, 1, 1, 2]
      (f[:size] - 1).times do |i|
        ws = bag_w.map do |sd, w|
          next 0 if taken.include?(sd.species)
          shared = team.count { |o, _| (o.types & sd.types).any? }
          w * (0.35**shared)
        end
        tot = ws.sum
        break if tot <= 0
        r = rng.rand * tot
        j = ws.index { |w| (r -= w) < 0 } || (ws.size - 1)
        sd = bag_w[j][0]
        taken << sd.species
        team << [sd, cap - offsets[i % offsets.size]]
      end
    end
    @tm_purse = Kit.game? ? Kit::Purse.new(b, prepared, true) : nil   # the TMs to share out (each copy taught once)
    party = team.map { |sd, lv| make(sd, lv, b, prepared, prepared ? foe : nil, double, rng, field_mods(f[:field])) }
    give_items(party, b, prepared, rng)
    @tm_purse = nil
    party = party.rotate(rng.rand(party.size))
    party
  end

  # The items the game has handed out by then (Kit): each once per copy found (a mart's or a berry plant's without
  # end). Prepared: the Mega and Z-crystal as below, then Life Orb, a Choice item, Leftovers, Assault Vest, Focus Sash
  # by role when the game has given them, the rest a type booster it has, else a berry, else Expert Belt and the like.
  # Typical: the lead a berry, and by chance Leftovers, a Life Orb, a booster or a berry, as below.
  def self.give_items_game(party, b, prepared, rng)
    purse = Kit::Purse.new(b, prepared)
    phys = lambda { |pk| pk.attack >= pk.spatk }
    power = lambda { |pk| [pk.attack, pk.spatk].max * (pk.speed + 100) }
    bulk = lambda { |pk| pk.totalhp * (pk.defense + pk.spdef) }
    booster = lambda do |pk|
      t = pk.moves.map { |m| GameData::Move.get(m.id) }.select { |d| d.category != 2 && pk.types.include?(d.type) }.first
      purse.take(t && BOOST[t.type])
    end
    party.each { |pk| pk.item = nil }
    if prepared
      order = party.sort_by { |pk| -power.call(pk) }
      if b >= PrismfallMega::RING_BADGES
        mpk = order.find { |pk| (st = mega_for(pk.species, b, true)) && purse.has?(st) }
        mpk.item = purse.take(mega_for(mpk.species, b, true)) if mpk
        order.each do |pk|
          next if pk.item
          d = pk.moves.map { |m| GameData::Move.get(m.id) }.select { |x| x.category != 2 }.max_by { |x| move_power(x.id) }
          cr = d && zcrystal_for(d.type, b, true)
          next if !cr || !purse.has?(cr)
          pk.item = purse.take(cr)
          break
        end
      end
      free = order.reject { |pk| pk.item }
      if purse.has?(:LIFEORB) && (lo = free.shift)
        lo.item = purse.take(:LIFEORB)
      end
      if (ch = free.first)
        want = phys.call(ch) ? :CHOICEBAND : :CHOICESPECS
        want = :CHOICESCARF if !purse.has?(want) && purse.has?(:CHOICESCARF)
        if purse.has?(want)
          free.shift
          ch.item = purse.take(want)
          st = ch.moves.find { |m| GameData::Move.get(m.id).category == 2 }
          if st   # a Choice item with a status move is wasted: that slot gets the best attack it doesn't have
            sd = ch.species_data
            lv_moves = sd.moves.select { |lv, _m| lv <= ch.level }.map { |_lv, m| m }
            pool = (lv_moves + tms(b, true).select { |m| ch.compatible_with_move?(m) && (!@tm_purse || @tm_purse.has?(m)) }).uniq - HM_ONLY
            alt = pool.reject { |m| ch.hasMove?(m) }.select { |m| move_power(m) > 0 }.max_by { |m| attack_score(sd, m, nil) }
            if alt
              ch.moves[ch.moves.index(st)] = Pokemon::Move.new(alt)
              @tm_purse.take(alt) if @tm_purse && !lv_moves.include?(alt)
            end
          end
        end
      end
      if purse.has?(:LEFTOVERS) && (lf = free.max_by { |pk| bulk.call(pk) })
        lf.item = purse.take(:LEFTOVERS)
        free.delete(lf)
      end
      if purse.has?(:ASSAULTVEST) && (av = free.select { |pk| pk.moves.all? { |m| GameData::Move.get(m.id).category != 2 } }.max_by { |pk| bulk.call(pk) })
        av.item = purse.take(:ASSAULTVEST)
        free.delete(av)
      end
      if purse.has?(:FOCUSSASH) && (fs = free.min_by { |pk| bulk.call(pk) })
        fs.item = purse.take(:FOCUSSASH)
        free.delete(fs)
      end
      free.each_with_index { |pk, i| pk.item = (i.even? && booster.call(pk)) || purse.berry || purse.fallback }
    else
      party.each_with_index do |pk, i|
        r = rng.rand
        pk.item = if i == 0 then purse.berry
                  elsif r < 0.2 && purse.has?(:LEFTOVERS) then purse.take(:LEFTOVERS)
                  elsif r < 0.35 && purse.has?(:LIFEORB) then purse.take(:LIFEORB)
                  elsif r < 0.65 then booster.call(pk) || purse.berry
                  elsif r < 0.9 then purse.berry
                  end
      end
      if b >= PrismfallMega::RING_BADGES   # a typical player uses a Mega if one of the team's stones is out by then (6 in 10)
        cand = party.select { |pk| (st = mega_for(pk.species, b, false)) && purse.has?(st) }
        if !cand.empty? && rng.rand < 0.6
          pk = cand.sample(random: rng)
          pk.item = purse.take(mega_for(pk.species, b, false))
        end
      end
    end
  end

  def self.give_items(party, b, prepared, rng)
    return give_items_game(party, b, prepared, rng) if Kit.game?
    used = []
    phys = lambda { |pk| pk.attack >= pk.spatk }
    power = lambda { |pk| [pk.attack, pk.spatk].max * (pk.speed + 100) }
    bulk = lambda { |pk| pk.totalhp * (pk.defense + pk.spdef) }
    booster = lambda do |pk|
      t = pk.moves.map { |m| GameData::Move.get(m.id) }.select { |d| d.category != 2 && pk.types.include?(d.type) }.first
      it = t && BOOST[t.type]
      (it && GameData::Item.exists?(it)) ? it : :SITRUSBERRY
    end
    if prepared
      order = party.sort_by { |pk| -power.call(pk) }
      party.each { |pk| pk.item = nil }
      if b >= PrismfallMega::RING_BADGES   # the ring: one Mega, one Z-crystal
        mpk = order.find { |pk| mega_for(pk.species, b) }
        mpk.item = mega_for(mpk.species, b) if mpk
        order.each do |pk|
          next if pk.item
          d = pk.moves.map { |m| GameData::Move.get(m.id) }.select { |x| x.category != 2 }.max_by { |x| move_power(x.id) }
          cr = d && zcrystal_for(d.type, b)
          if cr
            pk.item = cr
            break
          end
        end
      end
      free = order.reject { |pk| pk.item }
      lo = free.shift if b >= 7
      lo.item = :LIFEORB if lo
      if b >= 10 && (ch = free.shift)
        ch.item = phys.call(ch) ? :CHOICEBAND : :CHOICESPECS
        # a Choice item with a status move is wasted: that slot gets the best attack it doesn't have
        st = ch.moves.find { |m| GameData::Move.get(m.id).category == 2 }
        if st
          sd = ch.species_data
          pool = (sd.moves.select { |lv, _m| lv <= ch.level }.map { |_lv, m| m } +
                  tms(b, true).select { |m| ch.compatible_with_move?(m) }).uniq - HM_ONLY
          alt = pool.reject { |m| ch.hasMove?(m) }.select { |m| move_power(m) > 0 }.max_by { |m| attack_score(sd, m, nil) }
          ch.moves[ch.moves.index(st)] = Pokemon::Move.new(alt) if alt
        end
      end
      if b >= 5 && (lf = free.max_by { |pk| bulk.call(pk) })
        lf.item = :LEFTOVERS
        free.delete(lf)
      end
      if b >= 12 && (av = free.max_by { |pk| bulk.call(pk) })
        av.item = :ASSAULTVEST if av.moves.all? { |m| GameData::Move.get(m.id).category != 2 }
        free.delete(av) if av.item
      end
      if b >= 8 && (fs = free.min_by { |pk| bulk.call(pk) })
        fs.item = :FOCUSSASH
        free.delete(fs)
      end
      free.each_with_index { |pk, i| pk.item = i.even? ? booster.call(pk) : :SITRUSBERRY }
    else
      party.each_with_index do |pk, i|
        r = rng.rand
        pk.item = if i == 0 then :SITRUSBERRY
                  elsif b >= 5 && !used.include?(:LEFTOVERS) && r < 0.2 then :LEFTOVERS
                  elsif b >= 8 && !used.include?(:LIFEORB) && r < 0.35 then :LIFEORB
                  elsif r < 0.65 then booster.call(pk)
                  elsif r < 0.9 then :SITRUSBERRY
                  end
        used << pk.item
      end
      if b >= PrismfallMega::RING_BADGES   # a typical player uses a Mega if one of the team's stones is out by then (6 in 10)
        cand = party.select { |pk| mega_for(pk.species, b) }
        if !cand.empty? && rng.rand < 0.6
          pk = cand.sample(random: rng)
          pk.item = mega_for(pk.species, b)
        end
      end
    end
  end

  BAG = { :mid => [:SUPERPOTION, :SUPERPOTION, :HYPERPOTION, :HYPERPOTION], :late => [:HYPERPOTION] * 3,
          :ring => [:FULLRESTORE, :FULLRESTORE, :HYPERPOTION, :HYPERPOTION] }
  def self.bag_for(b)
    (b >= 13) ? :ring : (b >= 6) ? :late : :mid
  end

  #----------------------------------------------------------------------------- the fights
  def self.gym(n, b, size = 6)
    g = Prismfall.gym(n)
    foe = if g[:rival_battle]
            proc { [g[:trainer_type], g[:trainer_name], Prismfall::Rival.version_for(g[:rival_battle])] }
          else
            proc { [g[:trainer_type], g[:trainer_name], g[:version] || 0] }
          end
    { :label => "Gym #{n} #{g[:trainer_name]} (#{g[:field]}#{g[:double] ? ', double' : ''})", :cap => g[:cap], :field => g[:field],
      :badges => b, :size => size, :double => g[:double], :foe => foe, :r4 => true,
      :start => proc { Prismfall.gym_battle(n, :can_lose => true) } }
  end

  def self.rival(tt, nm, num, b, cap, field, label)
    { :label => label, :cap => cap, :badges => b, :size => 6, :field => field, :foe => proc { [tt, nm, Prismfall::Rival.version_for(num)] },
      :r4 => true, :start => proc { Prismfall.rival_battle(tt, nm, num, :can_lose => true, :field => field) } }
  end

  def self.story(tt, nm, v, b, cap, field, label)
    { :label => label, :cap => cap, :badges => b, :size => 6, :field => field, :foe => proc { [tt, nm, v] }, :r4 => true,
      :start => proc { setBattleRule("canLose"); setBattleRule("field", field) if field; TrainerBattle.start(tt, nm, v) } }
  end

  # Ch10 Loyal Three (Bosses 112): one boss a cell; partner = the Ogre beside you (:ch10_ogre == :ogre).
  def self.loyal(boss, partner, label)
    { :label => label, :cap => 51, :badges => 8, :size => 6, :field => :BLEED, :foe => proc { [:NONE, "", 0] }, :r4 => true,
      :foe_types => proc { [GameData::Species.get(Prismfall::Bosses.get(boss)[:species]).types] },
      :start => proc {
        setBattleRule("canLose")
        Prismfall::Bosses.loyal_three_partner_rules if partner
        Prismfall::Bosses.wild_battle(boss)
        pbDeregisterPartner if partner
      } }
  end

  # A wild multi-bar boss at its chapter's cap (TODO_QUOTA §3: the Ch14-16 captures saw these sweep AI parties).
  def self.wild_boss(boss, cap, badges, label)
    { :label => label, :cap => cap, :badges => badges, :size => 6, :foe => proc { [:NONE, "", 0] }, :r4 => true,
      :foe_types => proc { [GameData::Species.get(Prismfall::Bosses.get(boss)[:species]).types] },
      :start => proc { setBattleRule("canLose"); Prismfall::Bosses.wild_battle(boss) } }
  end

  # The True Finale (Bosses 103): bars by story variant, each bar on its three gym fields. consent: a
  # proc { |gym| } (who releases), or nil for whatever the harness save's WARDEN_CONSENT conditions give.
  def self.arceus(variant, consent, label)
    { :label => label, :cap => 100, :badges => 18, :size => 6, :field => :PRISM_ARENA, :foe => proc { [:NONE, "", 0] }, :r4 => true,
      :foe_types => proc { [[:NORMAL]] },
      :start => proc {
        b = Prismfall::Bosses
        b.arceus_variant_override = variant
        b.arceus_consent_override = consent
        begin
          setBattleRule("canLose")
          b.wild_battle(:ARCEUS_FINALE)
        ensure
          b.arceus_variant_override = nil
          b.arceus_consent_override = nil
        end
      } }
  end

  # The Hijack with the conduit live (Bosses 114): Kestrel fallen and :ch21_reach_kestrel == :let_go, so NULL
  # regenerates through bar 3. The narrative state is put back afterwards.
  def self.hijack_conduit(tt, nm, v, label)
    cell = story(tt, nm, v, 18, 100, :PRISM_ARENA, label)
    cell[:start] = proc {
      saved = Marshal.load(Marshal.dump(Prismfall.state.narrative))
      begin
        Prismfall::Bonds.change(:KESTREL, -8)
        Prismfall::Choices.make(:ch21_reach_kestrel, :let_go, false)
        setBattleRule("canLose"); setBattleRule("field", :PRISM_ARENA)
        TrainerBattle.start(tt, nm, v)
      ensure
        Prismfall.state.instance_variable_set(:@narrative, saved)
      end
    }
    cell
  end

  # A tag double with a registered partner (Ch17 barricade, Ch19 the lines).
  def self.tag(ptt, pnm, pv, foes, b, cap, field, label)
    { :label => label, :cap => cap, :badges => b, :size => 6, :field => field, :double => true, :foe => proc { foes[0, 3] }, :r4 => true,
      :start => proc {
        setBattleRule("canLose"); setBattleRule("double"); setBattleRule("field", field) if field
        pbRegisterPartner(ptt, pnm, pv)
        TrainerBattle.start(*foes)
        pbDeregisterPartner
      } }
  end

  def self.fights
    h = {}
    # Ch16-21 story fights added 2026-11-25 (gen.py "CH16-CH21 STORY FIGHTS ...").
    h["GUT"] = story(:SUMP_BARON, "Mother Gutter", 0, 15, 75, :CORROSIVE_MIRE, "Ch17 Mother Gutter's Ledger (Corrosive Mire)")
    h["BARR"] = tag(:SUMP_BARON, "Mother Gutter", 17, [:MERIDIAN_DIRECTORATE, "Mallory", 0, :MERIDIAN_DIRECTORATE, "Kade", 0], 15, 75,
                    :CORROSIVE_MIRE, "Ch17 the barricade: PC + Mother Gutter vs Mallory + Kade (Corrosive Mire)")
    h["TWARD"] = story(:GILDER_AUTOMATON, "Terrace Warden", 0, 16, 80, :UNDERWATER, "Ch17 the Terrace Warden (Underwater)")
    h["ROWE"] = story(:THORNGUARD, "Captain Rowe", 0, 16, 80, :FAIRY_TALE, "Ch18 Thornguard Captain Rowe (Fairy Tale)")
    h["HIRD"] = tag(:LEADER_SIGRUN, "Sigrun", 19, [:ISENMAR_HIRDMAN, "Hjalmar", 0, :ISENMAR_HIRDMAN, "Torunn", 0], 17, 85,
                    :FROZEN_LAKE, "Ch19 the lines: PC + Sigrun vs the Thane's Hirdmen (Frozen Lake)")
    h["EMBR"] = tag(:LEADER_MARISOL, "Marisol", 19, [:ASHKAAR_EMBER_RIDER, "Vharn", 0, :ASHKAAR_EMBER_RIDER, "Ashild", 0], 17, 85,
                    :DESERT, "Ch19 the lines: PC + Marisol vs the Ember-Riders (Desert)")
    h["MIXD"] = tag(:LEADER_SIGRUN, "Sigrun", 19, [:ISENMAR_HIRDMAN, "Styr", 0, :ASHKAAR_EMBER_RIDER, "Kessa", 0], 17, 85,
                    :BLEED, "Ch19 the lines: PC + Sigrun vs the mixed pair (Bleed)")
    h["TOLL"] = story(:ASHKAAR_OFFICER, "Orrin", 0, 18, 90, :MOUNTAIN, "Ch19 the Dominar's Toll (Mountain)")
    h["LAD12"] = story(:CANTOR, "Anselm", 0, 18, 90, :HOLLOW_CATHEDRAL, "Ch20 Grounds Ladder rung 12, Cantor Anselm (Hollow Cathedral)")
    h["LAD6"] = story(:WYRM_RIDER, "Tova", 0, 18, 90, :DRAGONS_DEN, "Ch20 Grounds Ladder rung 6, Wyrm Rider Tova (Dragon's Den)")
    h["BKYO"] = wild_boss(:KYOGRE_ISENMAR, 55, 10, "Ch12 Kyogre, Isenmar (Frozen Lake -> Water Surface; cap 55)")
    h["BGRO"] = wild_boss(:GROUDON_UNDERSANDS, 67, 13, "Ch14 Groudon, the Undersands (Desert; cap 67)")
    # the new story's (S195, Bosses 135): Chapter 13, in the lava under Darkglass; BGRB is the same fight in the desert
    { "BGRA" => [true, "Ch13 Groudon, under Darkglass (Volcanic; cap 74)"], "BGRB" => [false, "Ch13 Groudon, as it was (Desert; cap 74)"] }.each do |id, (on, label)|
      h[id] = wild_boss(:GROUDON_UNDERSANDS, 74, 13, label).merge(:start => proc {
        was = $game_switches[195]
        $game_switches[195] = on
        setBattleRule("canLose")
        r = Prismfall::Bosses.wild_battle(:GROUDON_UNDERSANDS, can_lose: true)
        $game_switches[195] = was
        r
      })
    end
    h["BZOR"] = wild_boss(:ZOROARK_CATHEDRAL, 85, 15, "Ruin Ch16 the Zoroark under the Drowned Cathedral (New Moon; cap 85)")
    h["BGIR"] = wild_boss(:GIRATINA_DEPTHS, 71, 14, "Ch15 Giratina, Reverse Depths (Inverse; cap 71)")
    h["BZEK"] = wild_boss(:ZEKROM_ENGINE, 75, 15, "Ch16 Zekrom, the Cogsworth Engine (Factory -> Scrapyard; cap 75)")
    h["BORI"] = wild_boss(:GIRATINA_ORIGIN_TRIAL, 71, 14, "Ruin R1 Giratina-Origin trial (Inverse; cap 71; the AI never holds back: the :overpowered road)")
    h["ARC"] = arceus(:ARCEUS_BOUND, proc { |_gym| true }, "True Finale: Arceus, Bound, 6 bars, every Warden releases (Prism Arena, gym order; cap 100)")
    h["ARCF"] = arceus(:ARCEUS_BOUND, proc { |gym| gym % 3 != 0 }, "True Finale: Arceus, Bound, one Warden in three refuses (a forced lock every bar)")
    h["ARCM"] = arceus(:ARCEUS_MISCALIBRATED, proc { |_gym| true }, "True Finale: Arceus, Miscalibrated, 5 bars (TELEMETRY_SABOTAGED)")
    h["ARCG"] = arceus(:ARCEUS_GILDED, proc { |_gym| true }, "True Finale: Arceus, Gilded, 6 bars; the last refills 3x, then the Gilded Chain (a 'win' = the binding)")
    h["ARCW"] = arceus(:ARCEUS_WAR, proc { |_gym| true }, "True Finale: Arceus, War (resonance <= -6), 7 bars, every lock forced, the seventh the Legend Plate")
    h["ARCJ"] = arceus(:ARCEUS_JUDGMENT, proc { |_gym| true }, "True Finale (Ruin): Arceus, Judgment, 7 bars, every lock forced, Giratina-Origin at your side")
    h["L3O"] = loyal(:LOYAL_THREE_OKIDOGI, true, "Ch10 Loyal Three 1/3 Okidogi, with the Ogre (Bleed)")
    h["L3M"] = loyal(:LOYAL_THREE_MUNKIDORI, true, "Ch10 Loyal Three 2/3 Munkidori, with the Ogre (Bleed)")
    h["L3F"] = loyal(:LOYAL_THREE_FEZANDIPITI, true, "Ch10 Loyal Three 3/3 Fezandipiti, with the Ogre (Bleed)")
    h["L3OA"] = loyal(:LOYAL_THREE_OKIDOGI, false, "Ch10 Loyal Three 1/3 Okidogi, alone (:hesitate)")
    h["L3FA"] = loyal(:LOYAL_THREE_FEZANDIPITI, false, "Ch10 Loyal Three 3/3 Fezandipiti, alone (:hesitate)")
    (1..18).each { |n| h["G#{n}"] = gym(n, n - 1) }           # 1 to 3 since 2026-12-27 (PF-58): the same prepared team as everywhere else
    h["K3"] = rival(:RIVAL_KESTREL, "Kestrel", 3, 5, 35, :DESERT, "K3 Kestrel (Ossuary exit, Desert)")
    h["J2"] = rival(:RIVAL_JUNO, "Juno", 2, 5, 35, :CORROSIVE_MIRE, "J2 Juno (Mirefen stilt-walk, Corrosive Mire)")
    h["K4"] = rival(:RIVAL_KESTREL, "Kestrel", 4, 7, 43, :COLOSSEUM, "K4 Kestrel (Ironreach Open final, Colosseum)")
    h["K5"] = rival(:RIVAL_KESTREL, "Kestrel", 5, 10, 55, :STORMFRONT, "K5 Kestrel (Skyreach, Stormfront)")
    h["K6"] = rival(:RIVAL_KESTREL, "Kestrel", 6, 13, 67, :HOLLOW_CATHEDRAL, "K6 Kestrel (Gravenmoor, Hollow Cathedral)")
    h["K7"] = rival(:RIVAL_KESTREL, "Kestrel", 7, 16, 80, :FAIRY_TALE, "K7 Kestrel (Gloaming, Fairy Tale)")
    h["K8"] = rival(:RIVAL_KESTREL, "Kestrel", 8, 18, 94, :PRISM_ARENA, "K8 Kestrel (Festival SF, Prism Arena)")
    h["K9"] = rival(:RIVAL_KESTREL, "Kestrel", 9, 18, 94, :PRISM_ARENA, "K9 Kestrel, fallen (Festival SF, Prism Arena)")
    h["J4"] = rival(:RIVAL_JUNO, "Juno", 4, 18, 90, :PRISM_ARENA, "J4 Juno (Festival R16, Prism Arena)")
    h["WICK"] = story(:HOLLOW_WICK, "Wick", 0, 5, 35, :HOLLOW_CATHEDRAL, "Ch7 Brother Wick (Hollow Cathedral)")
    h["Q8"] = story(:MERIDIAN_QUENT, "Percival", 0, 6, 39, :VOLCANIC, "Ch8 Dr. Quent (Volcanic)")
    h["MOURN"] = story(:HOLLOW_MOURNER, "Mourner", 0, 7, 43, :COLOSSEUM, "Ch9 the Mourner (Colosseum; Trevenant boss)")
    h["M12"] = story(:MERIDIAN_MARCHETTI, "Helene", 0, 10, 55, :STORMFRONT, "Ch12 Marchetti (Stormfront; Mega Manectric)")
    h["KR13"] = story(:MERIDIAN_KROLL, "Sabine", 0, 11, 59, :MINDSCAPE, "Ch13 Kroll (Mindscape; Mega Sharpedo)")
    h["M14"] = story(:MERIDIAN_MARCHETTI, "Helene", 1, 13, 63, :DARK_CRYSTAL, "Ch14 Marchetti (Dark Crystal; Mega Houndoom)")
    h["KR17"] = story(:MERIDIAN_KROLL, "Sabine", 1, 15, 75, :CAVE, "Ch17 Kroll (Sun Court, Cave; Mega Sharpedo)")
    h["Q17"] = story(:MERIDIAN_QUENT, "Percival", 2, 15, 75, :CAVE, "Ch17 Quent (Sun Court, Cave; Mega Metagross)")
    h["VALEN"] = story(:CHAMPION_VALEN, "Valen", 0, 18, 96, :PRISM_ARENA, "Final: Valen (Prism Arena; Mega Gallade)")
    h["VOSS"] = story(:MERIDIAN_VOSS, "Aurelian", 0, 18, 100, :PRISM_ARENA, "Hijack: Voss (Prism Arena; Mega Ampharos)")
    h["KING"] = story(:GILDED_AURELIUS, "Aurelius", 0, 18, 100, :PRISM_ARENA, "Hijack (Ruin): Gilded King Aurelius (Prism Arena)")
    h["QH"] = story(:MERIDIAN_QUENT, "Percival", 99, 18, 100, :PRISM_ARENA, "Hijack: Quent (Prism Arena; Mega Metagross)")
    # The post-game: the Unseen Quorum (Bosses 131, tools/content/quorum_teams.py), at the cap of 100
    q = lambda do |tt, nm, v, field, label|
      story(tt, nm, v, 18, 100, field, "PG Quorum #{label}")
    end
    h["PGQ1"]  = q.call(:QUORUM_CALISTA, "Calista", 1, :FLOWER_GARDEN, "#1 Calista (Flower Garden; Glimmora)")
    h["PGQ2"]  = q.call(:QUORUM_SOREN, "Kellen", 1, :BEACH, "#2 Kellen (Beach; Basculegion)")
    h["PGQ3"]  = q.call(:QUORUM_CALISTA, "Calista", 2, :CAVE, "#3 Calista (Cave, Trick Room; Hatterene)")
    h["PGQ4"]  = q.call(:QUORUM_LYRA, "Mireya", 1, :GLASS_DUNES, "#4 Mireya (Glass Dunes; Dragapult)")
    h["PGQ5"]  = q.call(:QUORUM_DAX, "Dax", 1, :GLITCH, "#5 Dax (Glitch; Magnezone)")
    h["PGQ6"]  = tag(:RIVAL_ROMAN, "Roman", 61, [:QUORUM_DAX, "Dax", 2], 18, 100, :FACTORY, "PG Quorum #6 PC + Roman vs Dax (Factory; Excadrill)")
    h["PGQ7"]  = tag(:CAPTAIN_ASTRID, "Astrid", 61, [:DIRECTORATE_RECON, "Halstead", 1, :SCIENTIST, "Verity", 1], 18, 100, :WATER_SURFACE,
                     "PG Quorum #7 PC + Astrid vs the Auditor Squad (Water Surface; Pelipper and Archaludon, 2 bars each)")
    h["PGQ8"]  = q.call(:QUORUM_SOREN, "Kellen", 2, :UNDERWATER, "#8 Kellen (Underwater; Palafin)")
    h["PGQ9"]  = tag(:LEADER_MARISOL, "Marisol", 61, [:QUORUM_SOREN, "Kellen", 3], 18, 100, :STORMFRONT, "PG Quorum #9 PC + Marisol vs Kellen (Stormfront; Iron Bundle)")
    h["PGQ10"] = q.call(:QUORUM_CALISTA, "Calista", 3, :MINDSCAPE, "#10 Calista (Mindscape; Mega Gardevoir)")
    h["PGQ11"] = q.call(:QUORUM_LYRA, "Mireya", 2, :NEW_MOON, "#11 Mireya (New Moon; Kingambit)")
    h["PGQ12"] = q.call(:QUORUM_SOREN, "Kellen", 4, :FROZEN_LAKE, "#12 Kellen (Frozen Lake; Baxcalibur)")
    h["PGQ13"] = q.call(:QUORUM_DAX, "Dax", 3, :DESERT, "#13 Dax (Desert; Mega Tyranitar)")
    h["PGQ14"] = q.call(:QUORUM_ROWE, "Falk", 1, :VOLCANIC, "#14 Falk (Volcanic; Mega Metagross, 3 bars)")
    h["PGQ15"] = q.call(:QUORUM_DAX, "Dax", 4, :STORMFRONT, "#15 Dax (Stormfront; Mega Aggron)")
    h["PGQ16"] = q.call(:QUORUM_LYRA, "Mireya", 3, :STARLIGHT, "#16 Mireya (Starlight; Mega Salamence, 3 bars)")
    h["PGQ17"] = tag(:RIVAL_REID, "Reid", 98, [:QUORUM_SOREN, "Kellen", 5, :QUORUM_CALISTA, "Calista", 4], 18, 100, :FACTORY,
                     "PG Quorum #17 PC + Reid vs Kellen and Calista (Factory; 3 bars each)")
    h["PGQ18"] = tag(:QUORUM_LYRA, "Mireya", 61, [:QUORUM_DAX, "Dax", 5, :WARDGUARD, "Borin", 1], 18, 100, :NEON_GRID,
                     "PG Quorum #18 PC + Mireya vs Dax and Borin (Neon Grid; Mega Tyranitar 3 bars, Metagross 2)")
    h["PGQ19"] = q.call(:QUORUM_ROWE, "Falk", 2, :GLITCH, "#19 Falk (Glitch; Silvally, 3 bars)")
    h["PGQ20"] = q.call(:QUORUM_ROWE, "Falk", 3, :PRISM_ARENA, "#20 Falk, the last (Prism Arena; Mega Metagross, 4 bars)")
    # The post-game's story trainers (tools/content/postgame_trainers.py), by roster number: PGT01 .. PGT96
    if defined?(Prismfall::GlassHorizon::TRAINERS)
      n = 0
      Prismfall::GlassHorizon::TRAINERS.each do |sec, list|
        list.each do |tt, nm, v, field, double, _map|
          n += 1
          cell = story(tt, nm, v, 18, 100, field, format("PG story %02d %s (%s, %s%s)", n, nm, sec, field, double ? ", double" : ""))
          if double
            cell[:double] = true
            cell[:start] = proc { setBattleRule("canLose"); setBattleRule("double"); setBattleRule("field", field); TrainerBattle.start(tt, nm, v) }
          end
          h[format("PGT%02d", n)] = cell
        end
      end
    end
    h["VOSSC"] = hijack_conduit(:MERIDIAN_VOSS, "Aurelian", 0, "Hijack: Voss, the conduit live (Kestrel fallen, :let_go: NULL regenerates on bar 3)")
    h
  end
end
