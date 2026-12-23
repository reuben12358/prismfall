#===============================================================================
# Prismfall Core - 028 Interludes: play as someone else for a scene
#-------------------------------------------------------------------------------
# The ONE party / charset swap every Interlude uses (design/FLAGS.md V119
# INTERLUDE_ACTIVE). Scripts: story/24_SCRIPT_CH5.md "Interlude I" (Kestrel),
# 27_SCRIPT_CH9.md "Interlude II" (Rowan), 31_SCRIPT_CH12.md "Interlude III"
# (Kestrel), 35_SCRIPT_CH16.md "INTERLUDE IV - Clear Air" (Wenlow) and
# 39_SCRIPT_CH20.md "INTERLUDE V, The Last Night" (Valen).
#
# Event usage (Script commands):
#   pf_interlude_start(4)     store the PC's party, load the Interlude's loadout,
#                             swap the walking charset (and the name shown by \PN),
#                             set V119 = 4. Call it on a black screen.
#   pf_interlude_end          restore the party, the look and the name; V119 = 0.
#                             Anything from the loadout is taken back, wherever it
#                             went (party or PC boxes), so nothing leaks into the
#                             save, legendaries least of all.
#   pf_interlude?             is one running?     pf_interlude?(4)  is it this one?
#   pf_interlude_heal         heal the loadout (a lost Interlude battle only resets
#                             the task: "can't be failed, only replayed")
#   pf_interlude_title(4)     the title card text ("INTERLUDE IV - Clear Air")
#
# A loadout's :stay => [map ids] keeps the scene on its own maps: a door or road
# that leads anywhere else is refused while it runs (the character says
# :stay_line and steps back). pf_interlude_end comes before a scene's own way
# out, so scripted exits are never refused.
#
# While an Interlude runs: wild encounters are off unless the loadout says
# :encounters => true; Poke Balls do nothing (:can_catch => true to allow);
# the loadout's :menu => false shuts the pause menu and :walk_only => true
# stops running (Valen: "slow, one arm").
#
# Loadouts (LOADOUTS below) are either inline Pokemon rows
#   [:SPECIES, level, { :ability, :item, :nature, :moves, :nickname, :form, :gender, :ivs, :evs }]
# or a PBS trainer's own party
#   :trainer => [:TYPE, "Name", version or proc], :drop => [species], :only => [species],
#   :level_shift => n, :no_legendaries => true
# A missing trainer or species never crashes a scene: the row is skipped (and
# logged), and if nothing at all could be built the PC keeps a healed copy of
# their own lead so the scene can still run.
#
# The Bag and the Pokedex are the PC's own (2026-12-15, Reuben: "fix them"):
#   the Bag     the Interlude character carries their own, empty unless the loadout
#               gives :bag => { :POTION => 3, ... }; the PC's Bag is put away and
#               comes back untouched. Anything the character picked up or bought
#               on the way (beyond the kit) is handed over to the PC at the end,
#               so no item ball is lost from the world. :own_bag => false keeps
#               the old behaviour (the PC's Bag, shared).
#   the Pokedex the character's sightings don't count: the scene runs on a copy
#               and the PC's Pokedex is put back at the end, plus anything caught
#               (only with :can_catch), which stays with the PC. :keep_dex => true
#               lets the scene's sightings stand.
#
# The stash is Prismfall.state.custom[:interlude], so saving mid-Interlude is
# safe; on load a stash with V119 == 0 (a debug warp out of a scene) is put back.
#===============================================================================
module Prismfall
  module Interlude
    VARIABLE = 119   # V119 INTERLUDE_ACTIVE (design/FLAGS.md)

    # :charset is a list of candidates in Graphics/Characters; the first one that exists is used
    # (the cast's own sheet, then the trainer placeholder), else the PC's own sheet stays.
    LOADOUTS = {
      # I "Lamplight" (Ch5, Ferrow Lighthouse 105/106): Doublade "Morwen", Staraptor, Kirlia, the counter-starter, K2's levels + 2.
      1 => { :id => :LAMPLIGHT, :title => "INTERLUDE I — Lamplight", :name => "Kestrel",
             :charset => ["KESTREL", "trainer_RIVAL_KESTREL", "trainer_RIVAL1"], :trainer_type => :RIVAL_KESTREL,
             :trainer => [:RIVAL_KESTREL, "Kestrel", proc { Prismfall::Rival.version_for(2) }],
             :drop => [:SANDILE, :KROKOROK], :level_shift => 2,
             :encounters => true },   # the Bleed-touched Haunter on the stairs is a scripted wild battle
      # II "Bride Tree" (Ch9, the Heartgarden 294): Rowan's Warden team at K4's levels. No battles, no encounters.
      2 => { :id => :BRIDE_TREE, :title => "INTERLUDE II — The Bride Tree", :name => "Rowan",
             :charset => ["ROWAN", "trainer_LEADER_ROWAN", "MOURNER"], :trainer_type => :LEADER_ROWAN,
             :party => [
               [:TREVENANT, 42, { :nickname => "Glasswood", :ability => :NATURALCURE, :item => :SITRUSBERRY, :nature => :ADAMANT,
                                  :moves => [:WOODHAMMER, :SHADOWCLAW, :HORNLEECH, :WILLOWISP] }],
               [:LEAVANNY, 41, { :ability => :SWARM, :nature => :JOLLY, :moves => [:LEAFBLADE, :XSCISSOR, :STICKYWEB, :SWORDSDANCE] }],
               [:ROSERADE, 41, { :ability => :NATURALCURE, :nature => :TIMID, :moves => [:GIGADRAIN, :SLUDGEBOMB, :SLEEPPOWDER, :SYNTHESIS] }],
               [:SUNFLORA, 41, { :ability => :CHLOROPHYLL, :nature => :MODEST, :moves => [:SOLARBEAM, :EARTHPOWER, :SUNNYDAY, :LEECHSEED] }]
             ] },
      # III "Dead Letters" (Ch12, Voss's office): Kestrel's K5 team, healed.
      3 => { :id => :DEAD_LETTERS, :title => "INTERLUDE III — Dead Letters", :name => "Kestrel",
             :charset => ["KESTREL", "trainer_RIVAL_KESTREL", "trainer_RIVAL1"], :trainer_type => :RIVAL_KESTREL,
             :trainer => [:RIVAL_KESTREL, "Kestrel", proc { Prismfall::Rival.version_for(5) }] },
      # IV "Clear Air" (Ch16, Mirefen 220/223): Wenlow with Corvin's spare Pokemon, Lv 62. Two Directorate officers
      # (Grane, Tull) on :CORROSIVE_MIRE; the Interlude can't be failed.
      4 => { :id => :CLEAR_AIR, :title => "INTERLUDE IV — Clear Air", :name => "Wenlow",
             :charset => ["WENLOW", "trainer_WENLOW"], :trainer_type => :WENLOW,   # Graphics/Trainers/WENLOW(_back)
             :party => [
               [:AMOONGUSS, 62, { :ability => :REGENERATOR, :item => :BLACKSLUDGE, :nature => :BOLD,
                                  :moves => [:SPORE, :GIGADRAIN, :SLUDGEBOMB, :CLEARSMOG], :ivs => 25,
                                  :evs => { :HP => 252, :DEFENSE => 128, :SPECIAL_DEFENSE => 128 } }],
               [:SWALOT, 62, { :ability => :STICKYHOLD, :item => :SITRUSBERRY, :nature => :RELAXED,
                               :moves => [:SLUDGEBOMB, :EARTHQUAKE, :ICEBEAM, :YAWN], :ivs => 25,
                               :evs => { :HP => 252, :DEFENSE => 128, :SPECIAL_ATTACK => 128 } }],
               [:GASTRODON, 62, { :ability => :STORMDRAIN, :item => :LEFTOVERS, :nature => :MODEST,
                                  :moves => [:EARTHPOWER, :SCALD, :ICEBEAM, :RECOVER], :ivs => 25,
                                  :evs => { :HP => 252, :SPECIAL_ATTACK => 252 } }]
             ] },
      # V "The Last Night" (Ch20, the Sovereign's Sanctum): Valen, slow, one arm. No battles. His own team, without
      # Zygarde (the Cell is on the windowsill, and no legendary ever sits in the player's party in the story).
      5 => { :id => :LAST_NIGHT, :title => "INTERLUDE V — The Last Night", :name => "Valen",
             :charset => ["VALEN_GLOVELESS", "VALEN", "trainer_CHAMPION_VALEN"], :trainer_type => :CHAMPION_VALEN,
             :trainer => [:CHAMPION_VALEN, "Valen", 0], :no_legendaries => true,
             :menu => false, :walk_only => true, :walk_speed => 2 },
      # 6 Tessa (story reboot Rev 2.1, Ch2: Gossamer Wood 524 -> her shrine 529, while you and Reid take Gym 2). Her own
      # four at 27 (the cap 30 - 3), Act I lines only; her own Bag; the woods' wild Pokemon on, Poke Balls off. Her
      # fight with Vex can be lost without a Game Over (the scene's battle carries canLose).
      6 => { :id => :TESSA_SHRINE, :title => "Tessa", :name => "Tessa",
             :charset => ["TESSA", "trainer_RIVAL_TESSA", "trainer_RIVAL2"], :trainer_type => :RIVAL_TESSA,
             :party => [
               [:FLAAFFY, 27, { :nature => :MODEST, :moves => [:THUNDERBOLT, :VOLTSWITCH, :POWERGEM, :THUNDERWAVE] }],
               [:SWADLOON, 27, { :nature => :ADAMANT, :moves => [:LUNGE, :SEEDBOMB, :FACADE, :SYNTHESIS] }],
               [:GOLDEEN, 27, { :form => 1, :nature => :ADAMANT, :moves => [:ICESHARD, :HORNATTACK, :WATERPULSE, :AQUARING] }],
               [:HERDIER, 27, { :item => :ORANBERRY, :nature => :ADAMANT, :moves => [:STRENGTH, :RETALIATE, :PLAYROUGH, :THUNDERWAVE] }]
             ],
             :bag => { :SUPERPOTION => 2, :POTION => 2, :REVIVE => 1 },
             :encounters => true },
      # 7 Reid (story reboot Rev 2.1, Ch7: The Ashmarch 660, right after Gym 7). His own five at Lv 49 (cap 52 - 3),
      # anchored by Stoutland (evolved from his Lillipup/Herdier per Reuben's ruling). Wilds on, Poke Balls off.
      7 => { :id => :REID_ASHMARCH, :title => "Reid", :name => "Reid",
             :charset => ["REID", "trainer_RIVAL_REID", "trainer_RIVAL1"], :trainer_type => :RIVAL_REID,
             :party => [
               [:STOUTLAND, 49, { :ability => :INTIMIDATE, :item => :SITRUSBERRY, :nature => :ADAMANT,
                                  :moves => [:PLAYROUGH, :RETALIATE, :CRUNCH, :WORKUP] }],
               [:LUXRAY, 49, { :ability => :INTIMIDATE, :nature => :ADAMANT,
                               :moves => [:WILDCHARGE, :CRUNCH, :ICEFANG, :VOLTSWITCH] }],
               [:FLOATZEL, 49, { :ability => :SWIFTSWIM, :nature => :JOLLY,
                                 :moves => [:LIQUIDATION, :ICEFANG, :CRUNCH, :AQUAJET] }],
               [:MUDSDALE, 49, { :ability => :STAMINA, :nature => :ADAMANT,
                                 :moves => [:HIGHHORSEPOWER, :HEAVYSLAM, :BODYPRESS, :ROCKSLIDE] }],
               [:LYCANROC, 49, { :ability => :SANDRUSH, :nature => :JOLLY,
                                 :moves => [:ACCELEROCK, :STONEEDGE, :CRUNCH, :SWORDSDANCE] }]
             ],
             :bag => { :SUPERPOTION => 3, :HYPERPOTION => 1, :REVIVE => 1 },
             :stay => [660], :stay_line => "\\pf[REID,angry]Reid: No. I'm not walking away from this one.",
             :encounters => true },
      # 8 Mila (story reboot Rev 2.1, Ch11: Stormwatch Spire 744 -> 745 -> 746, while the player takes Gym 11).
      # Her own five at Lv 64 (cap 67 - 3); wilds OFF inside the spire, Poke Balls off.
      8 => { :id => :MILA_STORMWATCH, :title => "Mila", :name => "Mila",
             :charset => ["MILA", "trainer_RIVAL_MILA", "trainer_RIVAL2"], :trainer_type => :RIVAL_MILA,
             :party => [
               [:FROSMOTH, 64, { :ability => :ICESCALES, :item => :SITRUSBERRY, :nature => :MODEST,
                                 :moves => [:BLIZZARD, :BUGBUZZ, :QUIVERDANCE, :GIGADRAIN] }],
               [:SAWSBUCK, 64, { :form => 3, :ability => :SAPSIPPER, :nature => :JOLLY,
                                 :moves => [:HORNLEECH, :DOUBLEEDGE, :JUMPKICK, :MEGAHORN] }],
               [:MUDSDALE, 64, { :ability => :STAMINA, :nature => :ADAMANT,
                                 :moves => [:EARTHQUAKE, :HEAVYSLAM, :BODYPRESS, :PROTECT] }],
               [:BRAVIARY, 64, { :ability => :DEFIANT, :nature => :ADAMANT,
                                 :moves => [:BRAVEBIRD, :CLOSECOMBAT, :TAILWIND, :UTURN] }],
               [:BEARTIC, 64, { :ability => :SLUSHRUSH, :nature => :ADAMANT,
                                :moves => [:ICICLECRASH, :SUPERPOWER, :AQUAJET, :PLAYROUGH] }]
             ],
             :bag => { :HYPERPOTION => 3, :FULLHEAL => 1, :REVIVE => 1 },
             :stay => [744, 745, 746], :stay_line => "\\pf[MILA,serious]Mila: Not yet. The switchboard's up top, and nobody else is coming.",
             :encounters => false },
      # 9 Roman (story reboot Rev 2.1, Ch15: Strade Works Foundry 403 -> 405 Drafting Vault). His own six at Lv 79
      # (cap 82 - 3); wilds off, Poke Balls off.
      9 => { :id => :ROMAN_FOUNDRY, :title => "Roman", :name => "Roman",
             :charset => ["ROMAN", "trainer_RIVAL_ROMAN", "trainer_RIVAL1"], :trainer_type => :RIVAL_ROMAN,
             :party => [
               [:WEAVILE, 79, { :ability => :PRESSURE, :item => :FOCUSSASH, :nature => :JOLLY,
                                :moves => [:ICICLECRASH, :NIGHTSLASH, :ICESHARD, :LOWKICK] }],
               [:ELECTIVIRE, 79, { :ability => :MOTORDRIVE, :item => :EXPERTBELT, :nature => :JOLLY,
                                   :moves => [:WILDCHARGE, :ICEPUNCH, :CROSSCHOP, :EARTHQUAKE] }],
               [:GLISCOR, 79, { :ability => :POISONHEAL, :item => :TOXICORB, :nature => :IMPISH,
                                :moves => [:EARTHQUAKE, :ROOST, :KNOCKOFF, :UTURN] }],
               [:DRAPION, 79, { :ability => :SNIPER, :item => :SCOPELENS, :nature => :JOLLY,
                                :moves => [:CROSSPOISON, :NIGHTSLASH, :EARTHQUAKE, :SWORDSDANCE] }],
               [:MAGMORTAR, 79, { :ability => :FLAMEBODY, :item => :SITRUSBERRY, :nature => :MODEST,
                                  :moves => [:FLAMETHROWER, :THUNDERBOLT, :FOCUSBLAST, :SCORCHINGSANDS] }],
               [:KINGAMBIT, 79, { :ability => :SUPREMEOVERLORD, :item => :BLACKGLASSES, :nature => :ADAMANT,
                                  :moves => [:KOWTOWCLEAVE, :IRONHEAD, :SUCKERPUNCH, :SWORDSDANCE] }]
             ],
             :bag => { :HYPERPOTION => 3, :MAXPOTION => 1, :REVIVE => 2 },
             :encounters => false },
      # 10 Tessa (story reboot Rev 2.1, Ch18: Glass Dunes Evacuation Front 930 -> 920). Her own six at Lv 87
      # (cap 90 - 3); wilds off, Poke Balls off.
      10 => { :id => :TESSA_WARFRONT, :title => "Tessa", :name => "Tessa",
              :charset => ["TESSA", "trainer_RIVAL_TESSA", "trainer_RIVAL2"], :trainer_type => :RIVAL_TESSA,
              :party => [
                [:AMPHAROS, 87, { :ability => :STATIC, :item => :SITRUSBERRY, :nature => :MODEST,
                                  :moves => [:THUNDERBOLT, :DRAGONPULSE, :POWERGEM, :VOLTSWITCH] }],
                [:LEAVANNY, 87, { :ability => :CHLOROPHYLL, :item => :FOCUSSASH, :nature => :JOLLY,
                                  :moves => [:LEAFBLADE, :XSCISSOR, :STICKYWEB, :SWORDSDANCE] }],
                [:SEAKING, 87, { :form => 1, :ability => :LIGHTNINGROD, :item => :MYSTICWATER, :nature => :ADAMANT,
                                 :moves => [:WATERFALL, :ICICLECRASH, :MEGAHORN, :AQUAJET] }],
                [:STOUTLAND, 87, { :ability => :INTIMIDATE, :item => :LEFTOVERS, :nature => :ADAMANT,
                                   :moves => [:PLAYROUGH, :RETALIATE, :CRUNCH, :SUPERPOWER] }],
                [:ALCREMIE, 87, { :ability => :SWEETVEIL, :item => :LEFTOVERS, :nature => :BOLD,
                                  :moves => [:DAZZLINGGLEAM, :MYSTICALFIRE, :CALMMIND, :RECOVER] }],
                [:CORVIKNIGHT, 87, { :ability => :MIRRORARMOR, :item => :SITRUSBERRY, :nature => :IMPISH,
                                     :moves => [:BRAVEBIRD, :IRONHEAD, :BULKUP, :ROOST] }]
              ],
              :bag => { :MAXPOTION => 2, :FULLRESTORE => 1, :REVIVE => 2 },
              :encounters => false }
    }

    class << self
      #-------------------------------------------------------------------------
      # State
      #-------------------------------------------------------------------------
      def stash
        return Prismfall.state.custom[:interlude]
      end

      def active?(n = nil)
        st = stash
        return false if !st.is_a?(Hash)
        return n.nil? || st[:n] == n
      end

      def current
        return active? ? stash[:n] : 0
      end

      def loadout(n = nil)
        n ||= current
        return LOADOUTS[n]
      end

      # The running Interlude's effective settings (LOADOUTS row + start overrides).
      def settings
        return {} if !active?
        return (LOADOUTS[stash[:n]] || {}).merge(stash[:overrides] || {})
      end

      def title(n)
        row = LOADOUTS[n]
        return (row) ? _INTL(row[:title]) : ""
      end

      def log(msg)
        PBDebug.log("[Prismfall Interlude] #{msg}") if defined?(PBDebug)
        echoln("[Prismfall Interlude] #{msg}") if $DEBUG && defined?(echoln)
      end

      #-------------------------------------------------------------------------
      # Building the loadout
      #-------------------------------------------------------------------------
      def build_row(row)
        species, level, o = row
        o ||= {}
        if !GameData::Species.exists?(species)
          log("unknown species #{species.inspect}; skipped")
          return nil
        end
        pkmn = Pokemon.new(species, level)
        pkmn.form = o[:form] if o[:form]
        pkmn.makeMale if o[:gender] == 0
        pkmn.makeFemale if o[:gender] == 1
        pkmn.nature = o[:nature] if o[:nature] && GameData::Nature.exists?(o[:nature])
        pkmn.ability = o[:ability] if o[:ability] && GameData::Ability.exists?(o[:ability])
        pkmn.item = o[:item] if o[:item] && GameData::Item.exists?(o[:item])
        if o[:moves]
          moves = o[:moves].select { |m| GameData::Move.exists?(m) }
          if !moves.empty?
            pkmn.forget_all_moves
            moves.each { |m| pkmn.learn_move(m) }
          end
        end
        if o[:ivs]
          GameData::Stat.each_main do |s|
            pkmn.iv[s.id] = o[:ivs].is_a?(Hash) ? (o[:ivs][s.id] || pkmn.iv[s.id]) : o[:ivs].to_i
          end
        end
        (o[:evs] || {}).each { |stat, v| pkmn.ev[stat] = v }
        pkmn.name = _INTL(o[:nickname]) if o[:nickname]
        return pkmn
      end

      def trainer_party(cfg)
        type, name, version = cfg[:trainer]
        version = version.call if version.respond_to?(:call)
        version ||= 0
        data = GameData::Trainer.try_get(type, name, version)
        if !data
          log("no trainer #{[type, name, version].inspect}; loadout skipped")
          return []
        end
        party = data.to_trainer.party.compact
        party = party.reject { |p| cfg[:drop].include?(p.species) } if cfg[:drop]
        party = party.select { |p| cfg[:only].include?(p.species) } if cfg[:only]
        if cfg[:no_legendaries] && Prismfall.respond_to?(:legendary_species?)
          party = party.reject { |p| Prismfall.legendary_species?(p.species) }
        end
        if cfg[:level_shift].to_i != 0
          max = GameData::GrowthRate.max_level
          party.each { |p| p.level = (p.level + cfg[:level_shift]).clamp(1, max) }
        end
        return party
      end

      # Returns the Pokemon for a loadout Hash (never raises on missing data).
      def build_party(cfg)
        party = []
        party.concat(trainer_party(cfg)) if cfg[:trainer]
        (cfg[:party] || []).each do |row|
          pkmn = row.is_a?(Pokemon) ? row : build_row(row)
          party.push(pkmn) if pkmn
        end
        party = party.first(Settings::MAX_PARTY_SIZE)
        party.each do |p|
          p.owner = Pokemon::Owner.new_from_trainer($player) if $player   # no disobedience, no boosted Exp
          p.calc_stats
          p.heal
        end
        return party
      end

      def resolve_charset(cfg)
        Array(cfg[:charset]).each do |c|
          return c if pbResolveBitmap("Graphics/Characters/#{c}")
        end
        return nil
      end

      #-------------------------------------------------------------------------
      # Start / finish
      #-------------------------------------------------------------------------
      # overrides: any LOADOUTS key (e.g. party: [...], charset: "X", name: "Y", encounters: true).
      # Returns true when the swap happened.
      def start(n, **overrides)
        row = LOADOUTS[n]
        raise ArgumentError, "Unknown Interlude #{n.inspect}" if !row
        if active?
          log("start(#{n}) while Interlude #{current} runs; ignored")
          return false
        end
        return false if !$player
        cfg = row.merge(overrides)
        party = build_party(cfg)
        if party.empty?   # nothing could be built: keep the scene playable
          lead = $player.party.find { |p| p && !p.egg? }
          if lead
            copy = lead.clone
            copy.heal
            party = [copy]
          end
          log("Interlude #{n}: empty loadout; using a copy of the lead")
        end
        st = {
          :n          => n,
          :overrides  => overrides.reject { |k, _| k == :party },
          :party      => $player.party.dup,
          :name       => $player.name,
          :ids        => party.map { |p| p.personalID },
          :held       => party.map { |p| [p.personalID, p.item_id] }.to_h,
          :charset    => resolve_charset(cfg),
          :encounters => ($game_system) ? $game_system.encounter_disabled : false,
          :menu       => ($game_system) ? $game_system.menu_disabled : false
        }
        if cfg[:own_bag] != false && $bag
          st[:bag] = $bag
          st[:kit] = {}
          $bag = PokemonBag.new
          (cfg[:bag] || {}).each do |item, qty|
            next if !GameData::Item.exists?(item)
            $bag.add(item, qty.to_i)
            st[:kit][GameData::Item.get(item).id] = qty.to_i
          end
        end
        if !cfg[:keep_dex] && $player.pokedex
          st[:dex] = $player.pokedex
          $player.instance_variable_set(:@pokedex, Marshal.load(Marshal.dump(st[:dex])))
        end
        Prismfall.state.custom[:interlude] = st
        $player.party = party
        $player.name = _INTL(cfg[:name]) if cfg[:name] && cfg[:rename] != false
        if $game_system
          $game_system.encounter_disabled = true if !cfg[:encounters]
          $game_system.menu_disabled = true if cfg[:menu] == false
        end
        $game_variables[VARIABLE] = n if $game_variables
        refresh_look
        return true
      end

      # Takes back every loadout Pokemon, wherever it went.
      def purge(ids)
        return if !ids || ids.empty?
        if $PokemonStorage
          (0...$PokemonStorage.maxBoxes).each do |box|
            (0...$PokemonStorage.maxPokemon(box)).each do |i|
              pkmn = $PokemonStorage[box, i]
              $PokemonStorage[box, i] = nil if pkmn && ids.include?(pkmn.personalID)
            end
          end
        end
      rescue StandardError => e
        log("purge: #{e.class}: #{e.message}")
      end

      def finish
        st = stash
        return false if !st.is_a?(Hash)
        cfg = settings
        reconcile_items(st)
        purge(st[:ids])
        # Anything caught as the Interlude character (only if :can_catch) stays with the PC, in the boxes.
        extras = ($player.party || []).reject { |p| !p || st[:ids].include?(p.personalID) }
        $player.party = st[:party] || []
        $player.name = st[:name] if st[:name]
        restore_bag(st)
        restore_dex(st, extras)
        extras.each do |p|
          next if $player.party.include?(p)
          if !$player.party_full? then $player.party.push(p)
          elsif $PokemonStorage then $PokemonStorage.pbStoreCaught(p)
          end
        end
        if $game_system
          $game_system.encounter_disabled = st[:encounters] ? true : false
          $game_system.menu_disabled = st[:menu] ? true : false if cfg[:menu] == false
        end
        Prismfall.state.custom.delete(:interlude)
        $game_variables[VARIABLE] = 0 if $game_variables
        refresh_look
        return true
      end
      alias stop finish

      # The character's Bag goes; what they picked up or bought beyond their kit goes to the PC's Bag.
      def restore_bag(st)
        return if !st[:bag]
        kit = st[:kit] || {}
        handed = []
        if $bag && $bag != st[:bag]
          $bag.pockets.each do |pocket|
            pocket.each do |entry|
              item, qty = entry
              extra = qty.to_i - kit[item].to_i
              next if extra <= 0 || !GameData::Item.exists?(item)
              st[:bag].add(item, extra)
              handed << "#{item} x#{extra}"
            end
          end
        end
        $bag = st[:bag]
        log("bag back; handed over: #{handed.join(', ')}") if !handed.empty?
      rescue StandardError => e
        $bag = st[:bag] if st[:bag]
        log("restore_bag: #{e.class}: #{e.message}")
      end

      # The PC's own Pokedex comes back; only what the character caught (and the PC keeps) is entered in it.
      def restore_dex(st, caught = [])
        return if !st[:dex] || !$player
        dex = st[:dex]
        caught.each do |p|
          next if !p || p.egg?
          dex.register(p)
          dex.set_owned(p.species)
        end
        $player.instance_variable_set(:@pokedex, dex)
      rescue StandardError => e
        log("restore_dex: #{e.class}: #{e.message}")
      end

      def heal
        return false if !active?
        $player.party.each { |p| p&.heal }
        return true
      end

      # Re-reads the player's charset (the PlayerMetadata aliases below answer for the Interlude).
      def refresh_look
        return if !$game_player
        $game_player.charsetData = nil if $game_player.respond_to?(:charsetData=)
        $game_player.refresh_charset if $game_player.respond_to?(:refresh_charset)
        speed = settings[:walk_speed]
        $game_player.move_speed = speed if speed && $game_player.respond_to?(:move_speed=)
      rescue StandardError => e
        log("refresh_look: #{e.class}: #{e.message}")
      end

      def charset
        return (active?) ? stash[:charset] : nil
      end

      def trainer_type
        return nil if !active?
        tt = settings[:trainer_type]
        return nil if !tt || !GameData::TrainerType.exists?(tt)
        return nil if !pbResolveBitmap("Graphics/Trainers/#{tt}_back") && !pbResolveBitmap("Graphics/Trainers/#{tt}")
        return tt
      end

      # Is this one of the loadout's Pokemon (someone else's team, lent for the scene)?
      def loadout?(pkmn)
        st = stash
        return false if !pkmn || !st.is_a?(Hash) || !st[:ids]
        return st[:ids].include?(pkmn.personalID)
      end

      # Held items never cross between the loadout and the PC's Bag (break hunt 2026-12-14: taking K5's Life Orb and
      # Choice Scarf into the shared Bag kept them after the scene; an item given to a lent Pokemon was lost with it).
      # The menus refuse it (below); this squares anything that got through some other way before the team goes back.
      # Battles put held items back at their end, so the only differences left here are the Bag's doing.
      def reconcile_items(st)
        held = st[:held]
        return if !held.is_a?(Hash) || !$bag
        mons = ($player.party || []).compact
        if $PokemonStorage
          (0...$PokemonStorage.maxBoxes).each do |box|
            (0...$PokemonStorage.maxPokemon(box)).each { |i| mons << $PokemonStorage[box, i] if $PokemonStorage[box, i] }
          end
        end
        mons.each do |p|
          next if !held.key?(p.personalID)
          was = held[p.personalID]
          now = p.item_id
          next if was == now
          $bag.add(now) if now                                  # the PC's own item, handed over: back to the Bag
          $bag.remove(was) if was && $bag.has?(was)             # the loadout's item, taken: not the PC's to keep
          p.item = was
          log("reconcile: #{p.name} #{now.inspect} -> #{was.inspect}")
        end
      rescue StandardError => e
        log("reconcile_items: #{e.class}: #{e.message}")
      end

      def item_refusal(pkmn)
        return _INTL("{1} is on loan for now. Better leave what it's holding alone.", pkmn.name)
      end

      # After loading a save: a stash without V119 means a scene was left by a debug warp; put the PC back.
      def repair
        return if !active? || !$game_variables
        finish if $game_variables[VARIABLE].to_i == 0
      end
    end
  end
end

#-------------------------------------------------------------------------------
# The Interlude character's look: every movement set uses the one walking sheet
#-------------------------------------------------------------------------------
module GameData
  class PlayerMetadata
    [:walk_charset, :run_charset, :cycle_charset, :surf_charset, :dive_charset, :fish_charset,
     :surf_fish_charset].each do |meth|
      next if !method_defined?(meth)
      old = :"pf_interlude_#{meth}"
      next if method_defined?(old)
      alias_method old, meth
      define_method(meth) do
        cs = Prismfall::Interlude.charset
        next cs if cs
        next send(old)
      end
    end

    if method_defined?(:trainer_type) && !method_defined?(:pf_interlude_trainer_type)
      alias_method :pf_interlude_trainer_type, :trainer_type
      def trainer_type
        tt = Prismfall::Interlude.trainer_type
        return tt || pf_interlude_trainer_type
      end
    end
  end
end

class Game_Player
  if method_defined?(:can_run?) && !method_defined?(:pf_interlude_can_run?)
    alias pf_interlude_can_run? can_run?
    def can_run?
      return false if Prismfall::Interlude.active? && Prismfall::Interlude.settings[:walk_only] && !@move_route_forcing
      return pf_interlude_can_run?
    end
  end

  if method_defined?(:set_movement_type) && !method_defined?(:pf_interlude_set_movement_type)
    alias pf_interlude_set_movement_type set_movement_type
    def set_movement_type(type)
      pf_interlude_set_movement_type(type)
      speed = Prismfall::Interlude.active? ? Prismfall::Interlude.settings[:walk_speed] : nil
      self.move_speed = speed if speed && !@move_route_forcing
    end
  end
end

# Nobody else's Pokemon are caught on someone's last night (or with someone else's hands).
class Battle
  if method_defined?(:pbThrowPokeBall) && !method_defined?(:pf_interlude_pbThrowPokeBall)
    alias pf_interlude_pbThrowPokeBall pbThrowPokeBall
    def pbThrowPokeBall(*args)
      if Prismfall::Interlude.active? && !Prismfall::Interlude.settings[:can_catch] && !@internalBattle.nil? && @internalBattle
        pbDisplay(_INTL("This isn't the time for that."))
        return
      end
      return pf_interlude_pbThrowPokeBall(*args)
    end
  end
end

# A lent Pokemon's held item stays put, and the PC's items stay in the Bag (see reconcile_items).
if defined?(pbGiveItemToPokemon) && !defined?(pf_interlude_pbGiveItemToPokemon)
  alias pf_interlude_pbGiveItemToPokemon pbGiveItemToPokemon
  def pbGiveItemToPokemon(item, pkmn, scene, pkmnid = 0)
    if Prismfall::Interlude.loadout?(pkmn)
      msg = Prismfall::Interlude.item_refusal(pkmn)
      (scene && scene.respond_to?(:pbDisplay)) ? scene.pbDisplay(msg) : pbMessage(msg)
      return false
    end
    return pf_interlude_pbGiveItemToPokemon(item, pkmn, scene, pkmnid)
  end
end

if defined?(pbTakeItemFromPokemon) && !defined?(pf_interlude_pbTakeItemFromPokemon)
  alias pf_interlude_pbTakeItemFromPokemon pbTakeItemFromPokemon
  def pbTakeItemFromPokemon(pkmn, scene)
    if Prismfall::Interlude.loadout?(pkmn) && pkmn.hasItem?
      msg = Prismfall::Interlude.item_refusal(pkmn)
      (scene && scene.respond_to?(:pbDisplay)) ? scene.pbDisplay(msg) : pbMessage(msg)
      return false
    end
    return pf_interlude_pbTakeItemFromPokemon(pkmn, scene)
  end
end

class PokemonStorageScreen
  if method_defined?(:pbItem) && !method_defined?(:pf_interlude_pbItem)
    alias pf_interlude_pbItem pbItem
    def pbItem(selected, heldpoke)
      pokemon = heldpoke || @storage[selected[0], selected[1]]
      if Prismfall::Interlude.loadout?(pokemon)
        pbDisplay(Prismfall::Interlude.item_refusal(pokemon))
        return
      end
      return pf_interlude_pbItem(selected, heldpoke)
    end
  end
end

#-------------------------------------------------------------------------------
# :stay - a side story does not wander off its own maps (2026-12-18). Reid's
# starts on the Ashmarch's east edge and Mila's inside the Spire's front door:
# one step the wrong way walked them out into the world with a borrowed party
# (and Reid, back in Cindervault, into the autorun that is waiting for the PC,
# which never ends while a side story runs: a frozen game). A blackout did the
# same by another door (Reid's road has wild Pokemon): it now comes back to the
# spot the side story began at, healed.
#-------------------------------------------------------------------------------
module Prismfall
  module Interlude
    @fence_hit = false

    # Would this transfer take the running side story off its :stay maps?
    def self.fenced?(to_map)
      return false if !active?
      stay = settings[:stay]
      return false if !stay.is_a?(Array) || stay.empty?
      return false if !$game_map || !stay.include?($game_map.map_id)   # already outside (an old save): never trap them there
      return !stay.include?(to_map)
    end

    def self.fence_hit!; @fence_hit = true; end
    def self.fence_hit?; return @fence_hit ? true : false; end

    # Where the side story began on its own maps: [map, x, y, direction]. A blackout during it comes back here (the
    # engine would send the character to the PC's last Pokemon Center, off the :stay maps).
    def self.home_spot
      st = stash
      return st.is_a?(Hash) ? st[:home] : nil
    end

    def self.note_home
      st = stash
      return if !st.is_a?(Hash) || st[:home] || !$game_map || !$game_player || $game_temp.player_transferring
      stay = settings[:stay]
      return if !stay.is_a?(Array) || !stay.include?($game_map.map_id)
      st[:home] = [$game_map.map_id, $game_player.x, $game_player.y, $game_player.direction]
    end

    # After a refused transfer: the character's own line, then one step back off the door or the edge.
    def self.turn_back
      note_home if active?
      return if !@fence_hit
      return if pbMapInterpreterRunning? || $game_temp.player_transferring || $game_temp.message_window_showing
      return if $game_temp.in_battle || $game_temp.in_menu || !$game_player || $game_player.moving?
      @fence_hit = false
      line = settings[:stay_line].to_s
      pbMessage(line) if !line.empty?
      pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)
    end
  end
end

if defined?(Scene_Map) && !Scene_Map.method_defined?(:pf_interlude_fence_transfer)
  class Scene_Map
    alias pf_interlude_fence_transfer transfer_player
    def transfer_player(*args)
      if Prismfall::Interlude.fenced?($game_temp.player_new_map_id)
        home = Prismfall::Interlude.home_spot
        if home && $game_switches[Settings::STARTING_OVER_SWITCH]     # a blackout (pbStartOver): the party is healed already
          $game_switches[Settings::STARTING_OVER_SWITCH] = false      # no Pokemon Center nurse is waiting for this one
          $game_temp.player_new_map_id, $game_temp.player_new_x, $game_temp.player_new_y, $game_temp.player_new_direction = home
          return pf_interlude_fence_transfer(*args)
        end
        $game_temp.player_transferring = false
        Prismfall::Interlude.fence_hit!
        return
      end
      return pf_interlude_fence_transfer(*args)
    end
  end
end

EventHandlers.add(:on_frame_update, :prismfall_interlude_fence, proc { Prismfall::Interlude.turn_back })

EventHandlers.add(:on_enter_map, :prismfall_interlude_repair,
  proc { |_old_map_id|
    Prismfall::Interlude.repair
  }
)

def pf_interlude_start(n, **overrides); return Prismfall::Interlude.start(n, **overrides); end
def pf_interlude_end;                   return Prismfall::Interlude.finish;                end
def pf_interlude?(n = nil);             return Prismfall::Interlude.active?(n);            end
def pf_interlude_heal;                  return Prismfall::Interlude.heal;                  end
def pf_interlude_title(n);              return Prismfall::Interlude.title(n);              end

# \PN in a side story of the new story (6 on) is still the player: the others are talking about you while you are Reid,
# Mila, Roman or Tessa, and whose turn it is says their own name in full. The engine puts $player.name there, which is the
# side character's for as long as it lasts ("Everybody keeps looking past me for Reid!"). (Claude, 2026-12-23)
module Prismfall
  module Interlude
    def self.with_pc_name(message)
      return message if !message.is_a?(String) || message !~ /\\pn/i || !active? || current.to_i < 6
      name = (stash || {})[:name].to_s
      return name.empty? ? message : message.gsub(/\\pn/i) { name }
    end
  end
end

if defined?(pbMessageDisplay)
  alias pf_interlude_name_pbMessageDisplay pbMessageDisplay unless defined?(pf_interlude_name_pbMessageDisplay)
  def pbMessageDisplay(msgwindow, message, *args, &block)
    return pf_interlude_name_pbMessageDisplay(msgwindow, Prismfall::Interlude.with_pc_name(message), *args, &block)
  end
end
