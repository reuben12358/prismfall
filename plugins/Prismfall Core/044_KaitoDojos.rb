#===============================================================================
# Pokémon Prismfall — Major-City Kaito Proving Dojos (EV Training, Sparring &
# Kaito Ren Lore Chronicle)
#
# Places a Kaito Dojo Envoy inside every major city's Pokémon Center across all
# 18 cities of Velmora (plus Ferrow's Accord Proving Ring post-Badge 1). Talking
# to any Envoy opens the city's Kaito Proving Dojo floor (cleanly staged on
# Map 111 with zero MapInfos.rxdata / story_ch*.py collisions), offering:
#   - 6 Pure-EV Stance Masters (HP / Atk / Def / SpA / SpD / Spe) with Quick
#     (3-mon) and Full (6-mon) circuits, safe no-stall rosters scaled below cap
#   - Live EV Inspector & Dojo Quartermaster (Power Items, Macho Brace, EV Berries)
#   - Badge-Scaled Exp Surge & Competitive Tactical Sparring Master
#   - City-Specific 8-Region Kaito Ren Lore Chronicle (non-spoiler pre-Ch13,
#     full Marrowgate reflection post-Badge 12) + Sakuga Five-Stance Demo replay
#   - Instant Free Party Heal & clean return to the exact origin city tile
#===============================================================================

class PokemonGlobalMetadata
  attr_accessor :pf_dojo_return
  attr_accessor :pf_dojo_lore_seen
end

module Prismfall
  module KaitoDojos
    DOJO_MAP_ID = 111

    # Verified open, passable, event-free coordinates inside all 18 Major City
    # Pokémon Centers + Map 111 (Ferrow's Accord Proving Ring, post-Badge 1).
    CITY_ENVOYS = {
      111 => { city: "Ferrow's Landing", region: :ELOWEN,     x: 6,  y: 13, dir: 2, badge_gate: 1 },
      121 => { city: "Briarwick",        region: :ELOWEN,     x: 5,  y: 11, dir: 2, badge_gate: 0 },
      141 => { city: "Saltmere",         region: :ELOWEN,     x: 8,  y: 15, dir: 8, badge_gate: 0 },
      182 => { city: "Lumen City",       region: :ZENITH,     x: 8,  y: 15, dir: 8, badge_gate: 0 },
      201 => { city: "Duneholt",         region: :OSSARIA,    x: 8,  y: 15, dir: 8, badge_gate: 0 },
      221 => { city: "Mirefen",          region: :NADIR,      x: 6,  y: 13, dir: 2, badge_gate: 0 },
      241 => { city: "Cindervault",      region: :ASHKAAR,    x: 8,  y: 15, dir: 8, badge_gate: 0 },
      261 => { city: "Ironreach",        region: :NADIR,      x: 8,  y: 15, dir: 8, badge_gate: 0 },
      281 => { city: "Verdance",         region: :ELOWEN,     x: 8,  y: 15, dir: 8, badge_gate: 0 },
      301 => { city: "Rimeholt",         region: :ISENMAR,    x: 14, y: 15, dir: 8, badge_gate: 0 },
      321 => { city: "Skyreach",         region: :ZENITH,     x: 8,  y: 15, dir: 8, badge_gate: 0 },
      341 => { city: "Lucent",           region: :ANTUMBRA,   x: 8,  y: 15, dir: 8, badge_gate: 0 },
      361 => { city: "Cragholm",         region: :OSSARIA,    x: 8,  y: 15, dir: 8, badge_gate: 0 },
      381 => { city: "Gravenmoor",       region: :ANTUMBRA,   x: 6,  y: 13, dir: 2, badge_gate: 0 },
      401 => { city: "Cogsworth",        region: :ZENITH,     x: 8,  y: 15, dir: 8, badge_gate: 0 },
      421 => { city: "Underveil",        region: :NADIR,      x: 8,  y: 15, dir: 8, badge_gate: 0 },
      441 => { city: "Gloaming",         region: :ELOWEN,     x: 6,  y: 13, dir: 2, badge_gate: 0 },
      461 => { city: "Wyrmrest",         region: :ASHKAAR,    x: 12, y: 13, dir: 2, badge_gate: 0 },
      481 => { city: "Crownhaven",       region: :CROWNHAVEN, x: 8,  y: 15, dir: 8, badge_gate: 0 }
    }.freeze

    # 8-Region Kaito Ren Lore Chronicle (aligns with canon: Wardguard Captain ->
    # AF 285 Marrowgate Quiet Town -> cedar latchless public dojos across Velmora
    # funded silently from his own Warden pension -> Ironreach Pit Conclave).
    REGION_LORE = {
      ELOWEN: {
        title: "Stance I — The Cliffside Ring (Elowen)",
        pre_ch13: [
          "Every Proving Dojo in Velmora starts from the same blueprint Kaito Ren drafted on the cliffs above Ferrow's Landing.",
          "Most folks only know him as the First Warden — the smiling veteran who trades his heavy Poké Balls for rookies' partners so every challenger gets a fair test.",
          "What he never advertises is that he pays the lease on these timber halls out of his own Warden pension. No guild dues, no Accord sponsors, no locked doors."
        ],
        post_ch13: [
          "Now that he's said Marrowgate's name aloud, the cedar boards of these Elowen halls make a different kind of sense.",
          "Kaito built his first public ring right after AF 285 — and insisted every single hall be fitted with sliding cedar doors. Not one iron latch in the whole network.",
          "He never stopped trying to build places where a trainer's strength belonged to the people standing inside, not the seal on a decree."
        ]
      },
      ZENITH: {
        title: "Stance II — Open Mats in a Gilded City (Zenith)",
        pre_ch13: [
          "Directorate sponsors offered Kaito a marble tower in Lumen and a glass mezzanine in Skyreach. He turned both down on the same afternoon.",
          "Instead, he rented modest floors right beside the Pokémon Centers so any kid off the rail line could drill EVs and footwork without signing a corporate contract.",
          "A trainer who borrows their strength from a patron, he told us, forgets whose voice to listen to when the bell rings."
        ],
        post_ch13: [
          "Sovereign Valen once offered Kaito a permanent seat in Crownhaven's upper council after AF 285. Kaito handed back his Captain's shoulder-cord instead.",
          "Building open dojos inside Zenith's own cities was his quiet answer: teach ten thousand trainers to think on their feet before anyone can order them to stand down."
        ]
      },
      OSSARIA: {
        title: "Stance III — Dust on the Borderline (Ossaria)",
        pre_ch13: [
          "If you ask the Duneholt caravan guides, Kaito still walks the sandstone roads east of Cragholm alone every autumn with Sawk and Lucario at his heels.",
          "He checks the cisterns, drills the miners' apprentices, and leaves a fresh rack of Power Weights before heading back to the coast.",
          "Once an apprentice asked why he checked the border cairns at dusk. Kaito only said a soldier who forgets the ground he marched over shouldn't teach anyone how to stand."
        ],
        post_ch13: [
          "Marrowgate lay out past Ossaria's eastern ridge — scrubbed from every official map in AF 285, except the one Kaito carries in his head.",
          "Every autumn he still walks that ridge with Sawk and Lucario, then comes straight back to Cragholm and Duneholt to drill the next generation twice as hard."
        ]
      },
      NADIR: {
        title: "Stance IV — The Pit Beneath the Lifts (Nadir)",
        pre_ch13: [
          "Down here in Nadir, Accord badges don't buy much respect — unless the badge came off Kaito Ren's belt.",
          "Years ago he walked into Ironreach's underground pit with zero Wardguard escorts, fought six pit-champions back-to-back without using his ace, and bought out the fighters' debts.",
          "He turned a rigged wager-ring into a public training floor. Even Mother Gutter's runners wipe their boots before stepping onto Kaito's crimson mat."
        ],
        post_ch13: [
          "When the Mandate locked the lifts, Kaito's Nadir dojos stayed lit on hand-cranked lamps.",
          "He knew better than anyone what happens when the upper cities seal a gate on the people below. Here in Nadir, his mats are the one Accord promise nobody ever broke."
        ]
      },
      ASHKAAR: {
        title: "Stance V — Tempered Without Breaking (Ashkaar)",
        pre_ch13: [
          "Brann Holloway and Kaito Ren used to spar in Cindervault's slag-yard until their knuckles split. Brann forged the iron weights still stacked in our corner.",
          "Kaito calls Ashkaar's lesson 'Temper': raw effort without precision just burns a Pokémon out. That is why every Stance Master here isolates one single stat cleanly.",
          "Measure the fire, he says. Strength that cannot stop on a dime is only weight falling downhill."
        ],
        post_ch13: [
          "Brann always said Kaito fought like a man trying to out-train a mistake he couldn't unmake.",
          "After Lucent, we finally understood what Brann meant. Kaito forged these halls so no apprentice would ever mistake blind obedience for discipline."
        ]
      },
      ISENMAR: {
        title: "Stance VI — The Quiet Watch (Isenmar)",
        pre_ch13: [
          "Up in Rimeholt's frost, Kaito drilled the harbor watch through three winters without taking a single crown of northern stipends.",
          "His Sawk used to stand motionless on the breakwater for six hours in sleet, just listening to the tide. Kaito said stillness is half of every strike.",
          "Even when northern elders argued with the Accord, they kept Kaito's dojo stove burning day and night."
        ],
        post_ch13: [
          "In Rimeholt, where people remember every lost ship by name, nobody mocked Kaito when Marrowgate came to light.",
          "They looked at the fifteen years of quiet service he poured into every harbor and coal-town since AF 285, and kept the dojo stove burning for him anyway."
        ]
      },
      ANTUMBRA: {
        title: "Stance VII — Weight of the Seal (Antumbra)",
        pre_ch13: [
          "Lucent's scholars study the mind; Gravenmoor's lantern-keepers tend the dead. Yet Kaito insisted Antumbra needed open proving mats more than anywhere.",
          "His Lucario reads aura the way Antumbra's Wardens read echoes. Some nights, the disciples say, Lucario pauses at the threshold as if listening for a knock that never comes.",
          "Kaito carved a single line onto this hall's cedar beam: 'Train until your judgment is heavier than any seal.'"
        ],
        post_ch13: [
          "In Lucent, with the ledger open in front of him, Kaito didn't hide behind anybody's order or his years of service. He named Marrowgate, and he named the year.",
          "And look at the cedar beam above this ring — he carved that vow fifteen years before anyone else knew why: 'Train until your judgment is heavier than any seal.'"
        ]
      },
      CROWNHAVEN: {
        title: "Stance VIII — The Unbound Ring (Crownhaven)",
        pre_ch13: [
          "Right beneath Crownhaven's crystal spires, Kaito leased the smallest timber hall on the avenue and painted the floor the exact same crimson as Ferrow's cliffside ring.",
          "Champions, rookies, refugees, and Festival challengers all warm up on the same cedar planks here.",
          "Before the Festival bracket begins, Kaito still slips in at dawn to sweep the mat himself."
        ],
        post_ch13: [
          "Through the Mandate and the war and every dark night over Crownhaven, Kaito's eighteen dojos never closed for a single day.",
          "Trainers from every kingdom of Velmora stand shoulder to shoulder on these mats now. Whatever Kaito broke in AF 285, he spent fifteen years building a world strong enough to mend it."
        ]
      }
    }.freeze

    # Pure-EV Stance Masters (100% single-stat EV yields verified in PBS/pokemon.txt;
    # harmless moves & :KLUTZ ability eliminate Sturdy/Intimidate/status-on-contact stall).
    EV_MASTERS = {
      HP: {
        name: "Master Torin",
        stance: "Iron Root (HP EVs)",
        stat: :HP,
        stat_label: "HP",
        charset: "trainer_BLACKBELT",
        trainer_type: :BLACKBELT,
        x: 6, y: 5, dir: 2,
        quick_ev: 8,  full_ev: 16,
        quick_team: [:BLISSEY, :WIGGLYTUFF, :AUDINO],
        full_team:  [:BLISSEY, :WIGGLYTUFF, :BLISSEY, :AUDINO, :WIGGLYTUFF, :AUDINO],
        power_item: "Power Weight"
      },
      ATTACK: {
        name: "Master Kenzo",
        stance: "Shatter Palm (Attack EVs)",
        stat: :ATTACK,
        stat_label: "Attack",
        charset: "trainer_BLACKBELT",
        trainer_type: :BLACKBELT,
        x: 8, y: 5, dir: 2,
        quick_ev: 8,  full_ev: 15,
        quick_team: [:CONKELDURR, :LEAVANNY, :MACHOKE],
        full_team:  [:CONKELDURR, :LEAVANNY, :CONKELDURR, :MACHOKE, :HERACROSS, :URSARING],
        power_item: "Power Bracer"
      },
      DEFENSE: {
        name: "Master Bram",
        stance: "Stone Stance (Defense EVs)",
        stat: :DEFENSE,
        stat_label: "Defense",
        charset: "trainer_COOLTRAINER_M",
        trainer_type: :COOLTRAINER_M,
        x: 12, y: 5, dir: 2,
        quick_ev: 6,  full_ev: 12,
        quick_team: [:PELIPPER, :SLOWBRO, :AVALUGG],
        full_team:  [:PELIPPER, :SLOWBRO, :AVALUGG, :CLOYSTER, :SLOWBRO, :PELIPPER],
        power_item: "Power Belt"
      },
      SPECIAL_ATTACK: {
        name: "Master Lyra",
        stance: "Prism Focus (Sp. Atk EVs)",
        stat: :SPECIAL_ATTACK,
        stat_label: "Sp. Atk",
        charset: "trainer_COOLTRAINER_F",
        trainer_type: :COOLTRAINER_F,
        x: 14, y: 5, dir: 2,
        quick_ev: 9,  full_ev: 18,
        quick_team: [:GARDEVOIR, :AMPHAROS, :ALAKAZAM],
        full_team:  [:GARDEVOIR, :AMPHAROS, :ALAKAZAM, :CHANDELURE, :GARDEVOIR, :AMPHAROS],
        power_item: "Power Lens"
      },
      SPECIAL_DEFENSE: {
        name: "Master Soren",
        stance: "Still Water (Sp. Def EVs)",
        stat: :SPECIAL_DEFENSE,
        stat_label: "Sp. Def",
        charset: "trainer_COOLTRAINER_F",
        trainer_type: :COOLTRAINER_F,
        x: 5, y: 10, dir: 6,
        quick_ev: 8,  full_ev: 16,
        quick_team: [:FLORGES, :GOODRA, :TENTACRUEL],
        full_team:  [:FLORGES, :GOODRA, :FLORGES, :GOODRA, :MANTINE, :MILOTIC],
        power_item: "Power Band"
      },
      SPEED: {
        name: "Master Jett",
        stance: "Gale Step (Speed EVs)",
        stat: :SPEED,
        stat_label: "Speed",
        charset: "trainer_COOLTRAINER_M",
        trainer_type: :COOLTRAINER_M,
        x: 15, y: 10, dir: 4,
        quick_ev: 9,  full_ev: 18,
        quick_team: [:RAICHU, :CROBAT, :TALONFLAME],
        full_team:  [:RAICHU, :CROBAT, :TALONFLAME, :RAICHU, :CROBAT, :TALONFLAME],
        power_item: "Power Anklet"
      }
    }.freeze

    DOJO_MART_ITEMS = [
      :POWERWEIGHT, :POWERBRACER, :POWERBELT,
      :POWERLENS,   :POWERBAND,   :POWERANKLET,
      :MACHOBRACE,
      :POMEGBERRY,  :KELPSYBERRY, :QUALOTBERRY,
      :HONDEWBERRY, :GREPABERRY,  :TAMATOBERRY
    ].freeze

    #---------------------------------------------------------------------------
    # State helpers
    #---------------------------------------------------------------------------
    def self.in_regional_dojo?
      return false if !$PokemonGlobal
      ret = $PokemonGlobal.pf_dojo_return
      return ret.is_a?(Hash) && ret[:map_id].to_i > 0
    end

    def self.current_city_info
      if in_regional_dojo?
        mid = $PokemonGlobal.pf_dojo_return[:map_id].to_i
        return CITY_ENVOYS[mid] || CITY_ENVOYS[111]
      end
      return CITY_ENVOYS[111]
    end

    def self.current_cap
      if defined?(Prismfall::LevelCap) && Prismfall::LevelCap.respond_to?(:base_cap)
        return Prismfall::LevelCap.base_cap.to_i
      end
      badges = ($player) ? $player.badge_count : 0
      return [[20 + badges * 4, 15].max, 100].min
    end

    def self.training_level(offset = 5)
      cap = current_cap
      return [[cap - offset, 10].max, 95].min
    end

    #---------------------------------------------------------------------------
    # Dynamic event builder (called inside Game_Map#setup BEFORE Spriteset_Map)
    #---------------------------------------------------------------------------
    def self.build_event(id, name, x, y, charset, dir, trigger, script_call)
      rpg = RPG::Event.new(x, y)
      rpg.id = id
      rpg.name = name
      page = RPG::Event::Page.new
      page.graphic.character_name = charset
      page.graphic.direction = dir
      page.trigger = trigger # 0 = Action Button, 1 = Player Touch
      page.through = (charset.nil? || charset.empty?)
      cmd1 = RPG::EventCommand.new(355, 0, [script_call])
      cmd0 = RPG::EventCommand.new(0, 0, [])
      page.list = [cmd1, cmd0]
      rpg.pages = [page]
      return rpg
    end

    def self.populate_map(game_map)
      return if !game_map
      mid = game_map.map_id

      # Case 1: Inside a Regional Kaito Proving Dojo (staged on Map 111)
      if mid == DOJO_MAP_ID && in_regional_dojo?
        # Hide Ch1 Accord Proving Ring story events (IDs 4..11) cleanly
        (4..11).each do |eid|
          ev = game_map.events[eid]
          ev.erase if ev
        end

        # Replace exit mats (9..11, 15) so stepping out returns to origin city
        [[1, 9, 15], [2, 10, 15], [3, 11, 15]].each do |eid, ex, ey|
          rpg = build_event(eid, "Dojo Regional Exit", ex, ey, "", 2, 1,
                            "Prismfall::KaitoDojos.exit_dojo!")
          game_map.events[eid] = Game_Event.new(mid, rpg, game_map)
        end

        # Senior Dojo Disciple at upper dais (10, 4) — Lore, Heal, Sakuga Demo, Exit
        rpg_senior = build_event(9810, "Dojo Senior Disciple", 10, 4, "trainer_BLACKBELT", 2, 0,
                                 "Prismfall::KaitoDojos.talk_senior_disciple")
        game_map.events[9810] = Game_Event.new(mid, rpg_senior, game_map)

        # 6 EV Training Stance Masters
        eid = 9811
        EV_MASTERS.each do |stat_key, cfg|
          rpg_m = build_event(eid, cfg[:name], cfg[:x], cfg[:y], cfg[:charset], cfg[:dir], 0,
                              "Prismfall::KaitoDojos.talk_ev_master(:#{stat_key})")
          game_map.events[eid] = Game_Event.new(mid, rpg_m, game_map)
          eid += 1
        end

        # Dojo Quartermaster & Live EV Inspector (7, 13)
        rpg_qm = build_event(9818, "Dojo Quartermaster", 7, 13, "trainer_COOLTRAINER_F", 2, 0,
                             "Prismfall::KaitoDojos.talk_quartermaster")
        game_map.events[9818] = Game_Event.new(mid, rpg_qm, game_map)

        # Badge-Scaled Exp & Tactical Sparring Master (13, 13)
        rpg_sp = build_event(9819, "Sparring Master", 13, 13, "trainer_BLACKBELT", 2, 0,
                             "Prismfall::KaitoDojos.talk_sparring_master")
        game_map.events[9819] = Game_Event.new(mid, rpg_sp, game_map)
        return
      end

      # Case 2: Major City Pokémon Center (or Ferrow Map 111 post-Badge 1)
      info = CITY_ENVOYS[mid]
      return if !info
      if info[:badge_gate].to_i > 0
        badges = ($player) ? $player.badge_count : 0
        return if badges < info[:badge_gate].to_i
      end
      rpg_env = build_event(9801, "Kaito Dojo Envoy", info[:x], info[:y],
                            "trainer_BLACKBELT", info[:dir], 0,
                            "Prismfall::KaitoDojos.talk_envoy(#{mid})")
      game_map.events[9801] = Game_Event.new(mid, rpg_env, game_map)
    end

    #---------------------------------------------------------------------------
    # Entry & Exit transitions
    #---------------------------------------------------------------------------
    def self.talk_envoy(map_id)
      info = CITY_ENVOYS[map_id] || CITY_ENVOYS[111]
      city = info[:city]
      pbMessage(_INTL("Welcome, challenger! I'm the Envoy for {1}'s Kaito Proving Dojo.", city))
      cmd = pbMessage(
        _INTL("All six EV Stance Masters, our Power-Item Quartermaster, and our Sparring Ring are open free of charge. Step inside?"),
        [_INTL("Enter {1} Dojo", city), _INTL("Inspect Party EVs"), _INTL("Not right now")],
        3
      )
      case cmd
      when 0
        enter_dojo!(map_id)
      when 1
        inspect_party_evs
      end
    end

    def self.enter_dojo!(origin_map_id)
      return if !$PokemonGlobal || !$game_player || !$game_temp
      $PokemonGlobal.pf_dojo_return = {
        map_id: origin_map_id,
        x:      $game_player.x,
        y:      $game_player.y,
        dir:    $game_player.direction
      }
      pbSEPlay("Door enter") rescue nil
      pbFadeOutIn do
        $map_factory.maps.delete(DOJO_MAP_ID) if $map_factory && $map_factory.respond_to?(:maps)
        $game_temp.player_new_map_id    = DOJO_MAP_ID
        $game_temp.player_new_x         = 10
        $game_temp.player_new_y         = 14
        $game_temp.player_new_direction = 8
        $scene.transfer_player if $scene && $scene.respond_to?(:transfer_player)
      end
      info = current_city_info
      pbMessage(_INTL("You step onto the cedar floor of the {1} Kaito Proving Dojo.", info[:city]))
    end

    def self.exit_dojo!
      return if !$PokemonGlobal || !$game_temp
      ret = $PokemonGlobal.pf_dojo_return
      $PokemonGlobal.pf_dojo_return = nil
      dest_map = (ret && ret[:map_id]) ? ret[:map_id].to_i : 100
      dest_x   = (ret && ret[:x]) ? ret[:x].to_i : 10
      dest_y   = (ret && ret[:y]) ? ret[:y].to_i : 10
      dest_dir = (ret && ret[:dir]) ? ret[:dir].to_i : 2
      pbSEPlay("Door exit") rescue nil
      pbFadeOutIn do
        $map_factory.maps.delete(DOJO_MAP_ID) if $map_factory && $map_factory.respond_to?(:maps)
        $game_temp.player_new_map_id    = dest_map
        $game_temp.player_new_x         = dest_x
        $game_temp.player_new_y         = dest_y
        $game_temp.player_new_direction = dest_dir
        $scene.transfer_player if $scene && $scene.respond_to?(:transfer_player)
      end
    end

    #---------------------------------------------------------------------------
    # Senior Disciple (City-Specific Kaito Lore, Free Heal, Sakuga Demo, Exit)
    #---------------------------------------------------------------------------
    def self.talk_senior_disciple
      info = current_city_info
      region = info[:region]
      lore = REGION_LORE[region] || REGION_LORE[:ELOWEN]
      seen_map = ($PokemonGlobal.pf_dojo_lore_seen ||= {})
      seen_count = seen_map.keys.length

      loop do
        cmd = pbMessage(
          _INTL("{1} Proving Dojo — Kaito's open floor. How may I assist your training? (Chronicles read: {2}/8)",
                info[:city], seen_count),
          [
            _INTL("Heal my party"),
            _INTL("Read Cedar Plaque ({1})", lore[:title]),
            _INTL("Watch Kaito's Five-Stance Demo"),
            _INTL("Return to {1}", info[:city]),
            _INTL("Keep training")
          ],
          5
        )
        case cmd
        when 0
          $player.heal_party if $player
          pbMEPlay("Pkmn healing") rescue nil
          pbMessage(_INTL("Your Pokémon are restored to full vigor. Step back onto the mats whenever you're ready!"))
        when 1
          # he has told it: at the old story's Tribunal, or to you in the Athenaeum (340, the new Chapter 12)
          post_tribunal = ($game_variables && $game_variables[134].to_i >= 8) || (respond_to?(:pfm_get, true) && pfm_get(:kaito_marrowgate_told))
          lines = post_tribunal ? lore[:post_ch13] : lore[:pre_ch13]
          pbMessage(_INTL("— {1} —", lore[:title]))
          lines.each { |ln| pbMessage(_INTL("{1}", ln)) }
          seen_map[region] = true
          seen_count = seen_map.keys.length
        when 2
          if defined?(pfm_cutscene)
            pbMessage(_INTL("Watch closely — this is how Warden Kaito Ren and his solo Lucario dismantle a 2-on-1 ambush!"))
            pfm_cutscene(:CH01_KAITO_DOJO_SAKUGA, preview: true)
          else
            pbMessage(_INTL("The Senior Disciple demonstrates Kaito's Five-Stance breathwork in silence."))
          end
        when 3
          exit_dojo!
          break
        else
          break
        end
      end
    end

    #---------------------------------------------------------------------------
    # 6 Pure-EV Stance Masters
    #---------------------------------------------------------------------------
    def self.build_ev_trainer(cfg, species_list, lv)
      trainer = NPCTrainer.new(cfg[:name], cfg[:trainer_type])
      trainer.id = 98000 + species_list.length
      trainer.items = []
      trainer.lose_text = _INTL("Clean form! Your {1} discipline is getting sharper.", cfg[:stat_label])
      trainer.party = species_list.map do |sp|
        pkmn = Pokemon.new(sp, lv)
        pkmn.moves = []
        pkmn.learn_move(:SPLASH)
        pkmn.learn_move(:TACKLE)
        # Safe neutral ability so EV training never stalls on Sturdy/Intimidate/Static
        pkmn.ability = :KLUTZ if GameData::Ability.exists?(:KLUTZ)
        GameData::Stat.each_main { |s| pkmn.iv[s.id] = 0; pkmn.ev[s.id] = 0 }
        pkmn.calc_stats
        pkmn.hp = pkmn.totalhp
        pkmn
      end
      return trainer
    end

    def self.talk_ev_master(stat_key)
      cfg = EV_MASTERS[stat_key]
      return if !cfg
      lv = training_level(5)
      pbMessage(_INTL("I am {1}, keeper of {2}. Equip a {3} for +8 extra {4} EVs per KO!",
                      cfg[:name], cfg[:stance], cfg[:power_item], cfg[:stat_label]))
      cmd = pbMessage(
        _INTL("Choose your {1} EV drill (Lv.{2}, zero-stall pure {1} squad):", cfg[:stat_label], lv),
        [
          _INTL("Quick Circuit (3 Pokémon · +{1} base EVs)", cfg[:quick_ev]),
          _INTL("Full Circuit (6 Pokémon · +{1} base EVs)", cfg[:full_ev]),
          _INTL("Cancel")
        ],
        3
      )
      return if cmd < 0 || cmd >= 2
      team = (cmd == 0) ? cfg[:quick_team] : cfg[:full_team]
      trainer = build_ev_trainer(cfg, team, lv)
      setBattleRule("canLose")
      setBattleRule("noMoney")
      setBattleRule("field", :COLOSSEUM) if defined?(FieldEffects)
      outcome = TrainerBattle.start_core(trainer)
      $player.heal_party if $player
      if outcome == 1
        pbMessage(_INTL("Well fought! Your party has been healed on the mat. Check with the Quartermaster anytime to inspect exact EVs."))
      else
        pbMessage(_INTL("No harm done — every stance begins with a stumble. Your party is healed and ready whenever you want another round."))
      end
    end

    #---------------------------------------------------------------------------
    # Dojo Quartermaster (Live EV Inspector + Power Items & EV Berries Mart)
    #---------------------------------------------------------------------------
    def self.talk_quartermaster
      loop do
        cmd = pbMessage(
          _INTL("Kaito's Dojo Quartermaster at your service! Power gear, reset berries, and exact EV readouts."),
          [
            _INTL("Inspect Party EVs"),
            _INTL("Dojo Supply Counter (Power Items & EV Berries)"),
            _INTL("Heal my party"),
            _INTL("That's all")
          ],
          4
        )
        case cmd
        when 0
          inspect_party_evs
        when 1
          pbPokemonMart(DOJO_MART_ITEMS,
                        _INTL("All Power gear and EV-reset berries stocked at Kaito's dojo rate!"),
                        _INTL("Need anything else for your training?"))
        when 2
          $player.heal_party if $player
          pbMEPlay("Pkmn healing") rescue nil
          pbMessage(_INTL("All patched up!"))
        else
          break
        end
      end
    end

    def self.inspect_party_evs
      return if !$player || $player.party.empty?
      choices = $player.party.map do |pkmn|
        if pkmn.egg?
          _INTL("Egg")
        else
          tot = GameData::Stat.each_main.sum { |s| pkmn.ev[s.id].to_i }
          _INTL("{1} (Lv.{2} · {3}/510 EVs)", pkmn.name, pkmn.level, tot)
        end
      end
      choices.push(_INTL("Back"))
      idx = pbMessage(_INTL("Which Pokémon's EV spread would you like to inspect?"), choices, choices.length)
      return if idx < 0 || idx >= $player.party.length
      pkmn = $player.party[idx]
      if pkmn.egg?
        pbMessage(_INTL("That's still an Egg — hatch it first before hitting the mats!"))
        return
      end
      hp  = pkmn.ev[:HP].to_i
      atk = pkmn.ev[:ATTACK].to_i
      dfn = pkmn.ev[:DEFENSE].to_i
      spa = pkmn.ev[:SPECIAL_ATTACK].to_i
      spd = pkmn.ev[:SPECIAL_DEFENSE].to_i
      spe = pkmn.ev[:SPEED].to_i
      tot = hp + atk + dfn + spa + spd + spe
      rem = [Pokemon::EV_LIMIT - tot, 0].max
      pbMessage(_INTL("{1} (Lv.{2}) — Total EVs: {3}/{4} ({5} remaining)\nHP: {6} | Atk: {7} | Def: {8}\nSpA: {9} | SpD: {10} | Spe: {11}",
                      pkmn.name, pkmn.level, tot, Pokemon::EV_LIMIT, rem,
                      hp, atk, dfn, spa, spd, spe))
    end

    #---------------------------------------------------------------------------
    # Badge-Scaled Exp Surge & Competitive Tactical Sparring Master
    #---------------------------------------------------------------------------
    def self.talk_sparring_master
      cap = current_cap
      exp_lv = [[cap - 2, 12].max, 96].min
      tac_lv = [[cap - 1, 15].max, 98].min
      cmd = pbMessage(
        _INTL("Ready to test your steel? Current badge cap is Lv.{1}. Pick your sparring drill:", cap),
        [
          _INTL("Exp Surge Drill (3x Audino/Blissey · Lv.{1})", exp_lv),
          _INTL("Tactical Martial Spar (4-Mon Balanced Team · Lv.{1})", tac_lv),
          _INTL("Full Six-Stance Bout (6-Mon Competitive Team · Lv.{1})", tac_lv),
          _INTL("Cancel")
        ],
        4
      )
      return if cmd < 0 || cmd >= 3

      case cmd
      when 0
        trainer = NPCTrainer.new("Mentor Vance", :BLACKBELT)
        trainer.id = 98201
        trainer.items = []
        trainer.lose_text = _INTL("Solid conditioning! Your squad soaked up every ounce of experience.")
        species = (cap >= 40) ? [:BLISSEY, :AUDINO, :BLISSEY] : [:AUDINO, :CHANSEY, :AUDINO]
        trainer.party = species.map do |sp|
          p = Pokemon.new(sp, exp_lv)
          p.moves = []
          p.learn_move(:SPLASH)
          p.learn_move(:POUND)
          p.ability = :KLUTZ if GameData::Ability.exists?(:KLUTZ)
          p.calc_stats
          p.hp = p.totalhp
          p
        end
        setBattleRule("canLose")
        setBattleRule("noMoney")
        setBattleRule("field", :COLOSSEUM) if defined?(FieldEffects)
        TrainerBattle.start_core(trainer)
        $player.heal_party if $player
        pbMessage(_INTL("Drill complete! Your party is healed and ready for the road."))
      when 1, 2
        trainer = NPCTrainer.new("Master Reika", :CRUSHGIRL)
        trainer.id = (cmd == 1) ? 98202 : 98203
        trainer.items = []
        trainer.lose_text = _INTL("Sharp reads! Kaito would be proud of that footwork.")
        roster = if cap < 30
                   [:RIOLU, :TIMBURR, :MEDITITE, :CROAGUNK, :MAKUHITA, :HAWLUCHA]
                 elsif cap < 55
                   [:SAWK, :LUCARIO, :BRELOOM, :GALLADE, :HAWLUCHA, :HERACROSS]
                 else
                   [:LUCARIO, :SAWK, :CONKELDURR, :GALLADE, :HAWLUCHA, :KOMMOO]
                 end
        roster = roster.first(cmd == 1 ? 4 : 6)
        trainer.party = roster.map do |sp|
          sp = :MACHAMP if !GameData::Species.exists?(sp)
          p = Pokemon.new(sp, tac_lv)
          p.reset_moves
          GameData::Stat.each_main { |s| p.iv[s.id] = 24 }
          p.calc_stats
          p.hp = p.totalhp
          p
        end
        setBattleRule("canLose")
        setBattleRule("field", :COLOSSEUM) if defined?(FieldEffects)
        won = (TrainerBattle.start_core(trainer) == 1)
        Prismfall::DojoMentor.record_spar_win if won && defined?(Prismfall::DojoMentor)   # Open Mats (044b)
        $player.heal_party if $player
        if won
          pbMessage(_INTL("Outstanding bout! Your team held the ring cleanly. Full heal on the house."))
        else
          pbMessage(_INTL("Good spar — that's what the proving floor is for. Healed you right back up!"))
        end
      end
    end
  end
end

# Hook Game_Map#setup BEFORE Spriteset_Map builds character sprites so every
# Dojo Envoy & Dojo Floor Master renders cleanly on first frame.
class Game_Map
  if !method_defined?(:__pf_kaito_dojo_setup)
    alias __pf_kaito_dojo_setup setup
    def setup(map_id)
      if defined?(Prismfall::KaitoDojos) && $PokemonGlobal &&
         map_id != Prismfall::KaitoDojos::DOJO_MAP_ID
        $PokemonGlobal.pf_dojo_return = nil
      end
      __pf_kaito_dojo_setup(map_id)
      Prismfall::KaitoDojos.populate_map(self) if defined?(Prismfall::KaitoDojos)
    end
  end
end
