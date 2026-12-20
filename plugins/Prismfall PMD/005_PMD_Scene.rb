#===============================================================================
# Prismfall PMD - 005 Scene_PMDDungeon (HP/PP-Only Authentic PMD Grid Scene)
#-------------------------------------------------------------------------------
# Renders 56x32 Explorers of Sky procedural floors using 47-state 4-corner
# (16x16 quadrant) autotile sheets (Graphics/PMD/tileset_<idx>.png) + real
# 8-direction PMDCollab sprites (Graphics/PMD/sprites/<SPECIES>_walk.png, with
# Followers/<SPECIES> fallback) and 40x40 portraits!
#
# Controls:
#   Arrows / WASD : Move / diagonal (hold Ctrl/R) / pivot (hold Shift/L)
#   Z / Enter     : Free 0-PP Basic Attack (reveals adjacent hidden traps)
#   X / 1-4       : Use one of the Leader's 4 real moves (Melee / Line / Room / Self)
#   A / Bag menu  : Open 8-item HP/PP-only PMD Dungeon Bag (Oran, Sitrus, Elixir...)
#   S / Swap      : Swap active Leader <-> Baby Ninja Partner
#   Y             : Toggle subtle tile grid overlay
#===============================================================================
module PrismfallPMD
  class DungeonScene
    TILE = 32
    HUD_H = 44
    LOG_H = 62

    # 8-direction PMDCollab row mapping (S, SE, E, NE, N, NW, W, SW)
    DIR_ROW = {
      [0, 1] => 0, [1, 1] => 1, [1, 0] => 2, [1, -1] => 3,
      [0, -1] => 4, [-1, -1] => 5, [-1, 0] => 6, [-1, 1] => 7
    }.freeze

    ROOM_MOVES = [:EARTHQUAKE, :SURF, :DISCHARGE, :HEATWAVE, :BLIZZARD, :SILVERWIND,
                  :SNARL, :STRUGGLEBUG, :LEAFSTORM, :HYPERVOICE, :OMINOUSWIND, :BULLDOZE].freeze
    LINE_MOVES = [:VACUUMWAVE, :AURASPHERE, :ENERGYBALL, :FLAMETHROWER, :THUNDERBOLT,
                  :DARKPULSE, :MUDSLAP, :BUGBUZZ, :ICESHARD, :RAZORLEAF, :AIRCUTTER,
                  :DRAGONPULSE, :PSYBEAM, :SWIFT, :BONEMERANG, :WATERPULSE].freeze
    SELF_MOVES = [:SWORDSDANCE, :DRAGONDANCE, :AGILITY, :ROOST, :WILLOWISP, :CALMMIND,
                  :NASTYPLOT, :HOWL, :WORKUP, :SING, :DEFENSECURL, :FOCUSENERGY,
                  :HONECLAWS, :ACIDARMOR, :GROWTH, :IRONDEFENSE].freeze

    def self.classify_move(move_id)
      sym = move_id.to_sym
      return :SELF if SELF_MOVES.include?(sym)
      return :ROOM if ROOM_MOVES.include?(sym)
      return :LINE if LINE_MOVES.include?(sym)
      return :MELEE
    end

    def initialize(theme_id: :BRAMBLE_HOLLOW, start_floor: 1, total_floors: 8, waypoint_floor: nil,
                   title: nil, bounty_target: nil, on_waypoint: nil, boss_specs: nil)
      @theme_id       = theme_id
      @theme          = DungeonGen::THEMES[theme_id] || DungeonGen::THEMES[:BRAMBLE_HOLLOW]
      @floor_num      = start_floor
      @total_floors   = total_floors
      @waypoint_floor = waypoint_floor
      @title          = title || @theme[:name]
      @bounty_target  = bounty_target
      @on_waypoint    = on_waypoint
      @boss_specs     = boss_specs
      @boss_mode      = !boss_specs.nil? && !boss_specs.empty?
      @monster_triggered = false
      @show_grid      = false
      @leader_is_hero = true
      @atk_buff       = 1.0
      @turn_num       = 0
      @tick           = 0
      @logs           = []
      @fx_list        = []
      @owned_bmps     = []
      @spr_cache      = {}
      @port_cache     = {}
      @result         = :cancelled
    end

    def build_actor(pkmn)
      raw_moves = []
      if pkmn.respond_to?(:moves) && pkmn.moves.is_a?(Array)
        pkmn.moves.each do |m|
          next if !m
          mid = m.respond_to?(:id) ? m.id : m.to_sym
          nm  = (GameData::Move.get(mid).name rescue mid.to_s.capitalize)
          pp  = m.respond_to?(:pp) ? m.pp : 12
          mpp = m.respond_to?(:total_pp) ? m.total_pp : 12
          pwr = (GameData::Move.get(mid).power rescue 40).to_i
          raw_moves << { :id => mid, :name => nm, :pp => [pp, 1].max, :max_pp => [mpp, 1].max,
                         :range => DungeonScene.classify_move(mid), :pwr => [pwr / 2, 24].max }
        end
      end
      if raw_moves.empty?
        raw_moves = [
          { :id => :TACKLE, :name => "Strike", :pp => 16, :max_pp => 16, :range => :MELEE, :pwr => 28 },
          { :id => :SWIFT,  :name => "Leaf Dart", :pp => 12, :max_pp => 12, :range => :LINE, :pwr => 30 }
        ]
      end
      max_hp = pkmn.respond_to?(:totalhp) ? [pkmn.totalhp, 60].max : 110
      hp     = pkmn.respond_to?(:hp) ? pkmn.hp.clamp(1, max_hp) : max_hp
      atk    = pkmn.respond_to?(:attack) ? [pkmn.attack / 3, 18].max : 30
      { :pkmn => pkmn, :species => pkmn.species.to_sym, :name => pkmn.name.to_s,
        :hp => hp, :max_hp => max_hp, :atk => atk, :x => 0, :y => 0, :dir => [0, 1],
        :moves => raw_moves.first(4) }
    end

    def active_lead; @leader_is_hero ? @lead : @part; end
    def active_part; @leader_is_hero ? @part : @lead; end

    def add_log(msg)
      @logs.unshift(msg.to_s)
      @logs.pop if @logs.length > 3
    end

    def load_tileset_sheet
      idx = @theme[:idx] || 0
      path = "Graphics/PMD/tileset_#{idx}"
      if defined?(pbResolveBitmap) && pbResolveBitmap(path)
        b = Bitmap.new(path)
        @owned_bmps << b
        return b
      end
      nil
    rescue StandardError
      nil
    end

    def measure_foot_y(bmp, fw, fh)
      fy = fh - 1
      while fy > 0
        (0...fw).step(2) do |x|
          return fy + 1 if bmp.get_pixel(x, fy).alpha > 40
        end
        fy -= 1
      end
      fh
    rescue StandardError
      fh
    end

    # Exact AnimData.xml [fw, fh, cols] for all 40 PMDCollab Walk-Anim sheets (verified 1:1 vs sprites_meta.json)
    SPRITE_CELLS = {
      :ACCELGOR => [32, 48, 6], :AUDINO => [32, 48, 4], :AXEW => [32, 40, 4], :CHATOT => [32, 48, 6],
      :CROAGUNK => [24, 32, 4], :CUBONE => [32, 32, 4], :DRAPION => [48, 40, 4], :DUSKULL => [24, 48, 8],
      :EEVEE => [40, 48, 7], :ELECTIVIRE => [40, 48, 4], :FENNEKIN => [40, 40, 7], :GRENINJA => [32, 48, 4],
      :HONCHKROW => [32, 56, 7], :KECLEON => [32, 40, 4], :LINOONE => [40, 40, 6], :MUDKIP => [32, 40, 6],
      :MURKROW => [32, 48, 6], :NINCADA => [24, 24, 4], :NINJASK => [40, 48, 4], :PAWNIARD => [24, 40, 4],
      :PHANPY => [32, 32, 4], :PIKACHU => [32, 40, 4], :POOCHYENA => [32, 48, 5], :RIOLU => [24, 40, 4],
      :ROWLET => [24, 32, 4], :SCOLIPEDE => [64, 72, 4], :SCORBUNNY => [24, 40, 4], :SEEDOT => [24, 40, 8],
      :SHEDINJA => [24, 56, 16], :SHIFTRY => [40, 48, 8], :SHINX => [40, 48, 7], :SHROOMISH => [24, 24, 4],
      :SKITTY => [40, 48, 7], :SNEASEL => [32, 48, 4], :SPINDA => [40, 48, 11], :TREECKO => [32, 32, 4],
      :VULPIX => [32, 40, 5], :WEAVILE => [32, 48, 4], :ZIGZAGOON => [40, 40, 7], :ZORUA => [32, 40, 5]
    }.freeze

    def load_pmd_sprite(species)
      sp = species.to_sym
      return @spr_cache[sp] if @spr_cache.key?(sp)
      path = "Graphics/PMD/sprites/#{sp}_walk"
      if defined?(pbResolveBitmap) && pbResolveBitmap(path)
        b = Bitmap.new(path)
        @owned_bmps << b
        if (spec = SPRITE_CELLS[sp]) && b.width == spec[0] * spec[2] && b.height == spec[1] * 8
          fw, fh, cols = spec
        else
          fh = b.height / 8
          cols = [b.width / [fh, 16].max, 1].max
          fw = b.width / cols
        end
        fy = measure_foot_y(b, fw, fh)
        @spr_cache[sp] = { :bmp => b, :fw => fw, :fh => fh, :cols => cols, :foot_y => fy, :eight_dir => true }
        return @spr_cache[sp]
      end
      fpath = "Graphics/Characters/Followers/#{sp}"
      if defined?(pbResolveBitmap) && pbResolveBitmap(fpath)
        b = Bitmap.new(fpath)
        @owned_bmps << b
        fw = b.width / 4; fh = b.height / 4
        fy = measure_foot_y(b, fw, fh)
        @spr_cache[sp] = { :bmp => b, :fw => fw, :fh => fh, :cols => 4, :foot_y => fy, :eight_dir => false }
        return @spr_cache[sp]
      end
      @spr_cache[sp] = nil
    rescue StandardError
      @spr_cache[sp] = nil
    end

    def load_portrait(species)
      sp = species.to_sym
      return @port_cache[sp] if @port_cache.key?(sp)
      path = "Graphics/PMD/portraits/#{sp}"
      if defined?(pbResolveBitmap) && pbResolveBitmap(path)
        b = Bitmap.new(path)
        @owned_bmps << b
        @port_cache[sp] = b
        return b
      end
      @port_cache[sp] = nil
    rescue StandardError
      @port_cache[sp] = nil
    end

    def start_floor(num)
      @floor_num = num
      @turn_num  = 0
      @atk_buff  = 1.0
      @monster_triggered = false
      @kecleon_visited   = false
      @fx_list           = []
      if @boss_mode
        @fl = DungeonGen.generate_boss_chamber(theme_id: @theme_id, bosses: @boss_specs, floor_num: num, total_floors: @total_floors)
      else
        @fl = DungeonGen.generate(theme_id: @theme_id, layout: :RANDOM, floor_num: num, total_floors: @total_floors)
      end
      @explored = Array.new(DungeonGen::GH) { Array.new(DungeonGen::GW, @boss_mode) }
      @lead[:x], @lead[:y] = @fl.start
      @lead[:dir] = @boss_mode ? [0, -1] : [0, 1]
      @part[:x], @part[:y] = @fl.start
      @part[:dir] = @lead[:dir]
      [[1, 0], [0, 1], [-1, 0], [0, -1]].each do |dx, dy|
        nx = @lead[:x] + dx; ny = @lead[:y] + dy
        if walkable?(nx, ny) && !foe_at(nx, ny)
          @part[:x] = nx; @part[:y] = ny
          break
        end
      end
      reveal_fog(@lead[:x], @lead[:y])
      if @boss_mode
        add_log("BOSS CHAMBER — #{@title}!")
      else
        add_log("#{@title} B#{@floor_num}F (#{@fl.layout} · #{@fl.rooms.length} rooms)")
      end
      @floor_bmp_dirty = true
    end

    def walkable?(x, y)
      return false if x < 0 || x >= DungeonGen::GW || y < 0 || y >= DungeonGen::GH
      DungeonGen.walkable_tile?(@fl.tiles[y][x])
    end

    def foe_at(x, y)
      @fl.foes.find { |f| f[:hp] > 0 && f[:x] == x && f[:y] == y }
    end

    def reveal_fog(px, py)
      rid = @fl.room_id[py][px]
      if rid >= 0
        rm = @fl.rooms[rid]
        ((rm[:y0] - 1)..(rm[:y1] + 1)).each do |y|
          next if y < 0 || y >= DungeonGen::GH
          ((rm[:x0] - 1)..(rm[:x1] + 1)).each do |x|
            @explored[y][x] = true if x >= 0 && x < DungeonGen::GW
          end
        end
      end
      (-2..2).each do |dy|
        (-2..2).each do |dx|
          ny = py + dy; nx = px + dx
          @explored[ny][nx] = true if ny >= 0 && ny < DungeonGen::GH && nx >= 0 && nx < DungeonGen::GW
        end
      end
    end

    def step_move(dx, dy)
      l = active_lead; p = active_part
      l[:dir] = [dx, dy]
      nx = l[:x] + dx; ny = l[:y] + dy
      return if !walkable?(nx, ny)
      if foe_at(nx, ny)
        do_basic_attack
        return
      end
      ox = l[:x]; oy = l[:y]
      if nx == p[:x] && ny == p[:y]
        p[:x] = ox; p[:y] = oy; p[:dir] = [-dx, -dy]
      end
      l[:x] = nx; l[:y] = ny
      reveal_fog(l[:x], l[:y])

      # Pick up floor items
      ii = @fl.items.index { |it| it[:x] == l[:x] && it[:y] == l[:y] }
      if ii
        it = @fl.items.delete_at(ii)
        if it[:item] == :POKE
          PrismfallPMD.state[:poke] += 75
          add_log("#{l[:name]} found 75 Poké!")
        elsif PrismfallPMD.add_toolbox_item(it[:item], 1)
          nm = PrismfallPMD::ITEM_META[it[:item]][:name]
          add_log("#{l[:name]} picked up #{nm}!")
        else
          add_log("Toolbox full! Left item on the ground.")
          @fl.items << it
        end
      end

      # Traps
      tr = @fl.traps.find { |t| t[:x] == l[:x] && t[:y] == l[:y] }
      if tr
        tr[:shown] = true
        case tr[:kind]
        when :POISON
          l[:hp] = [l[:hp] - 14, 1].max
          add_log("Poison Trap! #{l[:name]} took 14 damage!")
        when :STICKY
          add_log("Sticky Trap snapped underfoot!")
        when :WARP
          rm = @fl.rooms[rand(@fl.rooms.length)]
          l[:x] = rm[:cx]; l[:y] = rm[:cy]
          reveal_fog(l[:x], l[:y])
          add_log("Warp Trap! #{l[:name]} warped across the floor!")
        end
      end

      # Monster House live ambush!
      rid = @fl.room_id[l[:y]][l[:x]]
      if !@boss_mode && !@monster_triggered && @fl.monster_room && rid == @fl.monster_room
        @monster_triggered = true
        rm = @fl.rooms[rid]
        pool = @theme[:foes] || [:SEEDOT, :SHROOMISH]
        spawned = 0
        16.times do
          break if spawned >= 3
          fx = rand(rm[:x0]..rm[:x1]); fy = rand(rm[:y0]..rm[:y1])
          next if !walkable?(fx, fy) || foe_at(fx, fy) || (fx == l[:x] && fy == l[:y]) || (fx == p[:x] && fy == p[:y])
          sp = pool[rand(pool.length)]
          hp = 38 + (@theme[:idx] * 18) + (@floor_num * 3)
          atk = 10 + (@theme[:idx] * 4) + (@floor_num / 2)
          @fl.foes << { :species => sp, :name => sp.to_s.capitalize, :x => fx, :y => fy, :dir => [0, 1],
                        :hp => hp, :max_hp => hp, :atk => atk, :sleep => 0 }
          spawned += 1
        end
        pbSEPlay("Battle damage super", 85, 115) rescue nil
        add_log("MONSTER HOUSE!! #{spawned} wild Pokemon ambushed the room!")
      end

      # Kecleon Carpet live mid-dungeon shop!
      if !@boss_mode && @fl.kecleon_room && rid == @fl.kecleon_room && !@kecleon_visited
        @kecleon_visited = true
        add_log("Kecleon's Dungeon Carpet! Rare supplies available.")
        if defined?(pbMessage)
          shop = [
            [:ORAN_BERRY,   "Oran Berry (120P)",   120],
            [:MAX_ELIXIR,   "Max Elixir (250P)",   250],
            [:REVIVER_SEED, "Reviver Seed (400P)", 400]
          ]
          opts = shop.map { |s| s[1] } + ["Leave Carpet"]
          pick = pbMessage(_INTL("Kecleon: Welcome! Browse my Dungeon Carpet? (Poké: {1}P)", PrismfallPMD.state[:poke]), opts, opts.length) rescue opts.length
          if pick >= 0 && pick < shop.length
            sym, lbl, cost = shop[pick]
            if PrismfallPMD.state[:poke] >= cost && PrismfallPMD.add_toolbox_item(sym, 1)
              PrismfallPMD.state[:poke] -= cost
              add_log("Bought #{lbl} from Kecleon!")
            else
              add_log("Not enough Poké or Toolbox full!")
            end
          end
        end
      end

      # Stairs check (disabled in boss chambers until bosses fall)
      if !@boss_mode && [l[:x], l[:y]] == @fl.stairs
        on_reach_stairs
        return
      end
      end_turn(ox, oy)
    end

    def on_reach_stairs
      pbSEPlay("Door enter", 80, 115) rescue nil
      exp_gain = 140 + (@theme[:idx] * 90) + (@floor_num * 18)
      [@lead, @part].each { |u| PrismfallPMD.grant_rental_exp!(u[:pkmn], exp_gain) }
      if @floor_num >= @total_floors
        @result = :cleared
        return
      end
      if @waypoint_floor && @floor_num == @waypoint_floor
        PrismfallPMD.heal_rentals!
        @lead[:hp] = @lead[:max_hp]; @part[:hp] = @part[:max_hp]
        @lead[:moves].each { |m| m[:pp] = m[:max_pp] }
        @part[:moves].each { |m| m[:pp] = m[:max_pp] }
        if @on_waypoint
          ok = @on_waypoint.call(@floor_num)
          if ok == :escape
            @result = :escaped
            return
          end
        else
          pbMessage(_INTL("Audino Relay Waypoint! Your team's HP and PP were fully restored!")) rescue nil
        end
      end
      start_floor(@floor_num + 1)
    end

    def damage_foe(f, dmg, label)
      f[:hp] = [f[:hp] - dmg, 0].max
      @fx_list << { :x => f[:x], :y => f[:y], :text => "-#{dmg}", :col => Color.new(255, 224, 96), :ttl => 26 }
      pbSEPlay("Battle damage normal", 78, 110) rescue nil
      if f[:hp] <= 0
        PrismfallPMD.state[:poke] += (f[:is_boss] ? 180 : 35) + (@theme[:idx] * 15)
        exp = (f[:is_boss] ? 260 : 90) + (@theme[:idx] * 60)
        [@lead, @part].each { |u| PrismfallPMD.grant_rental_exp!(u[:pkmn], exp) }
        add_log("#{label} KO'd #{f[:name]}! (+#{exp} EXP)")
        if @boss_mode && @fl.foes.all? { |fo| fo[:hp] <= 0 }
          add_log("VICTORY! All bosses defeated!")
          @result = :cleared
        end
      else
        add_log("#{label} hit #{f[:name]} for #{dmg} (#{f[:hp]}/#{f[:max_hp]})")
      end
    end

    def do_basic_attack
      l = active_lead
      tx = l[:x] + l[:dir][0]; ty = l[:y] + l[:dir][1]
      tr = @fl.traps.find { |t| t[:x] == tx && t[:y] == ty }
      if tr && !tr[:shown]
        tr[:shown] = true
        add_log("Revealed hidden #{tr[:kind]} Trap!")
      end
      f = foe_at(tx, ty)
      if !f
        [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, -1], [1, -1], [-1, 1]].each do |dx, dy|
          c = foe_at(l[:x] + dx, l[:y] + dy)
          if c
            l[:dir] = [dx, dy]; f = c; break
          end
        end
      end
      if f
        damage_foe(f, (l[:atk] * 0.75 * @atk_buff).round, "#{l[:name]}'s Strike")
      else
        add_log("#{l[:name]} swung at the air (0 PP).")
      end
      end_turn(l[:x], l[:y])
    end

    def open_move_menu
      l = active_lead
      opts = l[:moves].map { |m| "#{m[:name]} [#{m[:range]}] (#{m[:pp]}/#{m[:max_pp]})" } + ["Cancel"]
      c = pbMessage(_INTL("{1}'s Moves:", l[:name]), opts, opts.length)
      return if c < 0 || c >= l[:moves].length
      use_move(c)
    end

    def use_move(idx)
      l = active_lead
      m = l[:moves][idx]
      return if !m
      if m[:pp] <= 0
        add_log("#{m[:name]} has 0 PP! Drink a Max Elixir.")
        return
      end
      m[:pp] -= 1
      case m[:range]
      when :SELF
        @atk_buff = [@atk_buff + 0.35, 2.0].min
        add_log("#{l[:name]} used #{m[:name]}! Power rose!")
      when :ROOM
        rid = @fl.room_id[l[:y]][l[:x]]
        hits = @fl.foes.select { |f| f[:hp] > 0 && ((rid >= 0 && @fl.room_id[f[:y]][f[:x]] == rid) || Math.hypot(f[:x] - l[:x], f[:y] - l[:y]) <= 3.5) }
        if hits.empty?
          add_log("#{l[:name]} used #{m[:name]} (Room) — no foes nearby.")
        else
          hits.each { |f| damage_foe(f, (m[:pwr] * @atk_buff).round, "#{l[:name]}'s #{m[:name]}") }
        end
      when :LINE
        hit = nil
        ([l[:dir]] + [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, -1], [1, -1], [-1, 1]]).each do |d|
          (1..4).each do |s|
            nx = l[:x] + d[0] * s; ny = l[:y] + d[1] * s
            break if !walkable?(nx, ny)
            fo = foe_at(nx, ny)
            if fo
              l[:dir] = d; hit = fo; break
            end
          end
          break if hit
        end
        if hit
          damage_foe(hit, (m[:pwr] * @atk_buff).round, "#{l[:name]}'s #{m[:name]}")
        else
          add_log("#{l[:name]} fired #{m[:name]} — missed!")
        end
      else
        f = foe_at(l[:x] + l[:dir][0], l[:y] + l[:dir][1])
        if !f
          [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, -1], [1, -1], [-1, 1]].each do |dx, dy|
            c = foe_at(l[:x] + dx, l[:y] + dy)
            if c
              l[:dir] = [dx, dy]; f = c; break
            end
          end
        end
        if f
          damage_foe(f, (m[:pwr] * @atk_buff).round, "#{l[:name]}'s #{m[:name]}")
        else
          add_log("#{l[:name]} used #{m[:name]} — no adjacent foe.")
        end
      end
      end_turn(l[:x], l[:y])
    end

    def open_bag_menu
      tb = PrismfallPMD.state[:toolbox]
      keys = tb.keys.select { |k| tb[k].to_i > 0 }
      if keys.empty?
        pbMessage(_INTL("Your Dungeon Toolbox is empty!"))
        return
      end
      opts = keys.map { |k| "#{PrismfallPMD::ITEM_META[k][:name]} x#{tb[k]}" } + ["Cancel"]
      c = pbMessage(_INTL("Dungeon Toolbox ({1}/{2}):", PrismfallPMD.toolbox_count, PrismfallPMD::TOOLBOX_CAPACITY), opts, opts.length)
      return if c < 0 || c >= keys.length
      use_item(keys[c])
    end

    def use_item(sym)
      l = active_lead
      if sym == :REVIVER_SEED
        add_log("Reviver Seed triggers automatically if anyone faints!")
        return
      end
      return if !PrismfallPMD.remove_toolbox_item(sym, 1)
      case sym
      when :ORAN_BERRY
        l[:hp] = [l[:hp] + 100, l[:max_hp]].min
        add_log("#{l[:name]} ate Oran Berry! (+100 HP)")
      when :SITRUS_BERRY
        l[:hp] = l[:max_hp]
        add_log("#{l[:name]} ate Sitrus Berry! Full HP!")
      when :MAX_ELIXIR
        l[:moves].each { |m| m[:pp] = m[:max_pp] }
        add_log("#{l[:name]} drank Max Elixir! All PP restored!")
      when :ESCAPE_ORB
        add_log("Escape Orb! Warping safely back to Fernveil!")
        @result = :escaped
        return
      when :SLUMBER_ORB
        cnt = 0
        @fl.foes.each do |f|
          if f[:hp] > 0 && Math.hypot(f[:x] - l[:x], f[:y] - l[:y]) <= 7
            f[:sleep] = 4; cnt += 1
          end
        end
        add_log("Slumber Orb put #{cnt} foe(s) to sleep!")
      when :WARP_ORB
        cnt = 0
        @fl.foes.each do |f|
          if f[:hp] > 0 && Math.hypot(f[:x] - l[:x], f[:y] - l[:y]) <= 7
            rm = @fl.rooms[rand(@fl.rooms.length)]
            f[:x] = rm[:cx]; f[:y] = rm[:cy]; cnt += 1
          end
        end
        add_log("Warp Orb scattered #{cnt} foe(s)!")
      when :GRAVELEROCK
        hit = nil
        ([l[:dir]] + [[1, 0], [-1, 0], [0, 1], [0, -1]]).each do |d|
          (1..6).each do |s|
            nx = l[:x] + d[0] * s; ny = l[:y] + d[1] * s
            break if !walkable?(nx, ny)
            fo = foe_at(nx, ny)
            if fo; hit = fo; break; end
          end
          break if hit
        end
        if hit
          damage_foe(hit, 25 + (@theme[:idx] * 5), "Gravelerock")
        else
          add_log("Threw Gravelerock — hit wall!")
        end
      end
      end_turn(l[:x], l[:y])
    end

    def end_turn(prev_lx, prev_ly)
      @turn_num += 1
      l = active_lead; p = active_part
      adj = @fl.foes.find { |f| f[:hp] > 0 && (f[:x] - p[:x]).abs <= 1 && (f[:y] - p[:y]).abs <= 1 }
      if adj
        p[:dir] = [adj[:x] <=> p[:x], adj[:y] <=> p[:y]]
        damage_foe(adj, (p[:atk] * 0.85).round, "Partner #{p[:name]}")
      elsif (p[:x] - l[:x]).abs > 1 || (p[:y] - l[:y]).abs > 1
        if walkable?(prev_lx, prev_ly) && !foe_at(prev_lx, prev_ly) && !(prev_lx == l[:x] && prev_ly == l[:y])
          p[:dir] = [prev_lx <=> p[:x], prev_ly <=> p[:y]]
          p[:x] = prev_lx; p[:y] = prev_ly
        else
          sx = l[:x] <=> p[:x]; sy = l[:y] <=> p[:y]
          if walkable?(p[:x] + sx, p[:y] + sy) && !foe_at(p[:x] + sx, p[:y] + sy) && !(p[:x] + sx == l[:x] && p[:y] + sy == l[:y])
            p[:dir] = [sx, sy]; p[:x] += sx; p[:y] += sy
          end
        end
      end

      @fl.foes.each do |f|
        next if f[:hp] <= 0
        if f[:sleep] > 0
          f[:sleep] -= 1
          next
        end
        dl = [(f[:x] - l[:x]).abs, (f[:y] - l[:y]).abs].max
        dp = [(f[:x] - p[:x]).abs, (f[:y] - p[:y]).abs].max
        tgt = (dl <= dp) ? l : p
        dist = [dl, dp].min
        f[:dir] = [tgt[:x] <=> f[:x], tgt[:y] <=> f[:y]]
        if dist <= 1
          dmg = [6, f[:atk] + rand(5)].max
          tgt[:hp] = [tgt[:hp] - dmg, 0].max
          add_log("#{f[:name]} hit #{tgt[:name]} for #{dmg}!")
          if tgt[:hp] <= 0
            if PrismfallPMD.remove_toolbox_item(:REVIVER_SEED, 1)
              tgt[:hp] = tgt[:max_hp]
              add_log("Reviver Seed revived #{tgt[:name]} at full HP!")
            else
              # Classic PMD blackout rule: lose half unbanked Poké, return safely to Audino's Hollow!
              lost = PrismfallPMD.state[:poke] / 2
              PrismfallPMD.state[:poke] -= lost
              PrismfallPMD.heal_rentals!
              @result = :fainted
              return
            end
          end
        elsif dist <= 7
          sx = tgt[:x] <=> f[:x]; sy = tgt[:y] <=> f[:y]
          [[sx, sy], [sx, 0], [0, sy]].each do |dx, dy|
            nx = f[:x] + dx; ny = f[:y] + dy
            if walkable?(nx, ny) && !foe_at(nx, ny) && !(nx == l[:x] && ny == l[:y]) && !(nx == p[:x] && ny == p[:y])
              f[:x] = nx; f[:y] = ny; break
            end
          end
        end
      end
    end

    # Pre-renders the entire 56x32 autotiled floor once per floor using 4-corner 16x16 quadrants!
    def rebuild_floor_bitmap
      @floor_bmp.dispose if @floor_bmp && !@floor_bmp.disposed?
      @floor_bmp = Bitmap.new(DungeonGen::GW * TILE, DungeonGen::GH * TILE)
      b = @floor_bmp
      ts = @tileset_bmp
      is_w = proc { |x, y| DungeonGen.tile_at(@fl.tiles, x, y) == DungeonGen::T_WALL }
      is_q = proc { |x, y| DungeonGen.tile_at(@fl.tiles, x, y) == DungeonGen::T_WATER }

      # Fallback crisp biome colors if tileset PNG not yet present
      col_fl = Color.new(118, 148, 86)
      col_hl = Color.new(128, 144, 88)
      col_wl = Color.new(34, 76, 42)
      col_wt = Color.new(44, 118, 168)

      DungeonGen::GH.times do |y|
        DungeonGen::GW.times do |x|
          sx = x * TILE; sy = y * TILE
          t = @fl.tiles[y][x]
          if ts
            # Tileset Atlas layout (generated by tools/pmd/bake_tilesets.py):
            #   Row 0 (y=0..31):  Room floors 0..3 (x=0..127) | Hall floors 0..1 (x=128..191)
            #   Row 1-4 (y=32..159): Wall quads q=0..3 (4 variants x 5 states of 16x16)
            #   Row 5 (y=160..223):  Water quads q=0..3 (5 states of 16x16)
            if t == DungeonGen::T_HALL
              hv = (x + y) & 1
              b.blt(sx, sy, ts, Rect.new(128 + hv * 32, 0, 32, 32))
            else
              rv = ((x * 7 + y * 13) & 3)
              b.blt(sx, sy, ts, Rect.new(rv * 32, 0, 32, 32))
            end
            if t == DungeonGen::T_WALL
              n = is_w.call(x, y - 1); s = is_w.call(x, y + 1); w = is_w.call(x - 1, y); e = is_w.call(x + 1, y)
              nw = is_w.call(x - 1, y - 1); ne = is_w.call(x + 1, y - 1); sw = is_w.call(x - 1, y + 1); se = is_w.call(x + 1, y + 1)
              vr = (x & 1) | ((y & 1) << 1)
              qs = [
                [0, DungeonGen.quad_state(w, n, nw), 0, 0],
                [1, DungeonGen.quad_state(e, n, ne), 16, 0],
                [2, DungeonGen.quad_state(w, s, sw), 0, 16],
                [3, DungeonGen.quad_state(e, s, se), 16, 16]
              ]
              qs.each do |q, st, ox, oy|
                src_x = (st * 4 + vr) * 16
                src_y = 32 + q * 16
                b.blt(sx + ox, sy + oy, ts, Rect.new(src_x, src_y, 16, 16))
              end
            elsif t == DungeonGen::T_WATER
              n = is_q.call(x, y - 1); s = is_q.call(x, y + 1); w = is_q.call(x - 1, y); e = is_q.call(x + 1, y)
              nw = is_q.call(x - 1, y - 1); ne = is_q.call(x + 1, y - 1); sw = is_q.call(x - 1, y + 1); se = is_q.call(x + 1, y + 1)
              [
                [0, DungeonGen.quad_state(w, n, nw), 0, 0],
                [1, DungeonGen.quad_state(e, n, ne), 16, 0],
                [2, DungeonGen.quad_state(w, s, sw), 0, 16],
                [3, DungeonGen.quad_state(e, s, se), 16, 16]
              ].each do |q, st, ox, oy|
                b.blt(sx + ox, sy + oy, ts, Rect.new(st * 16, 96 + q * 16, 16, 16))
              end
            elsif is_w.call(x, y - 1)
              b.fill_rect(sx, sy, TILE, 6, Color.new(6, 12, 10, 95))
            end
          else
            c = (t == DungeonGen::T_WALL) ? col_wl : (t == DungeonGen::T_WATER ? col_wt : (t == DungeonGen::T_HALL ? col_hl : col_fl))
            b.fill_rect(sx, sy, TILE, TILE, c)
          end
        end
      end

      # Draw glowing EoS stairs directly on the floor layer
      stx, sty = @fl.stairs
      b.fill_rect(stx * TILE + 4, sty * TILE + 4, 24, 24, Color.new(16, 40, 70))
      4.times { |i| b.fill_rect(stx * TILE + 7 + i * 3, sty * TILE + 7 + i * 4, 18 - i * 3, 3, Color.new(134, 239, 172)) }
      @floor_bmp_dirty = false
    end

    def draw_frame
      rebuild_floor_bitmap if @floor_bmp_dirty
      l = active_lead; p = active_part
      vw = @w; vh = @h - HUD_H - LOG_H
      cam_x = (l[:x] * TILE + 16 - vw / 2).clamp(0, DungeonGen::GW * TILE - vw)
      cam_y = (l[:y] * TILE + 16 - vh / 2).clamp(0, DungeonGen::GH * TILE - vh)

      cb = @canvas.bitmap
      cb.clear
      cb.blt(0, HUD_H, @floor_bmp, Rect.new(cam_x, cam_y, vw, vh))

      # Ground items & revealed traps
      @fl.items.each do |it|
        ix = it[:x] * TILE - cam_x + 11; iy = HUD_H + it[:y] * TILE - cam_y + 11
        next if ix < -16 || ix > vw + 16 || iy < HUD_H - 16 || iy > HUD_H + vh + 16
        col = (it[:item] == :POKE) ? Color.new(253, 224, 71) : Color.new(96, 165, 250)
        cb.fill_rect(ix, iy, 10, 10, Color.new(10, 16, 28))
        cb.fill_rect(ix + 1, iy + 1, 8, 8, col)
      end

      # Actors sorted by Y (anchored precisely on underfoot ring via measured :foot_y!)
      actors = (@fl.foes.select { |f| f[:hp] > 0 }.map { |f| f.merge(:kind => :foe) } +
                [p.merge(:kind => :part), l.merge(:kind => :lead)]).sort_by { |a| a[:y] }
      actors.each do |a|
        ax = a[:x] * TILE - cam_x + 16
        ay = HUD_H + a[:y] * TILE - cam_y + 22
        next if ax < -32 || ax > vw + 32 || ay < HUD_H - 32 || ay > HUD_H + vh + 32
        ring_col = if a[:kind] == :lead
                     Color.new(253, 224, 71, 225)
                   elsif a[:kind] == :part
                     Color.new(103, 232, 249, 225)
                   elsif a[:is_boss]
                     Color.new(248, 113, 113, 235)
                   else
                     Color.new(0, 0, 0, 115)
                   end
        cb.fill_rect(ax - 10, ay - 2, 20, 5, ring_col)
        sp = load_pmd_sprite(a[:species])
        if sp && sp[:bmp]
          row = sp[:eight_dir] ? (DIR_ROW[a[:dir]] || 0) : 0
          col = ((@tick / 8) % sp[:cols])
          fy = sp[:foot_y] || sp[:fh]
          cb.blt(ax - sp[:fw] / 2, ay + 1 - fy, sp[:bmp], Rect.new(col * sp[:fw], row * sp[:fh], sp[:fw], sp[:fh]))
        else
          cb.fill_rect(ax - 8, ay - 16, 16, 18, a[:kind] == :foe ? Color.new(239, 68, 68) : Color.new(92, 230, 154))
        end
      end

      # Floating damage popups
      @fx_list.each do |fx|
        fx[:ttl] -= 1
        fx_x = fx[:x] * TILE - cam_x + 4
        fx_y = HUD_H + fx[:y] * TILE - cam_y - (26 - fx[:ttl]) / 2
        next if fx_x < -24 || fx_x > vw + 24 || fx_y < HUD_H || fx_y > HUD_H + vh
        pbSetSystemFont(cb) if respond_to?(:pbSetSystemFont)
        cb.font.size = 16; cb.font.bold = true
        cb.font.color = Color.new(10, 12, 22)
        cb.draw_text(fx_x + 1, fx_y + 1, 44, 18, fx[:text], 1)
        cb.font.color = fx[:col] || Color.new(255, 224, 96)
        cb.draw_text(fx_x, fx_y, 44, 18, fx[:text], 1)
      end
      @fx_list.reject! { |fx| fx[:ttl] <= 0 }

      # Gold Boss HP Bar across top of viewport when in a Boss Chamber
      if @boss_mode
        bosses = @fl.foes.select { |f| f[:is_boss] }
        bosses = @fl.foes if bosses.empty?
        cur_b = bosses.sum { |f| [f[:hp], 0].max }
        max_b = [bosses.sum { |f| f[:max_hp] }, 1].max
        bw = 260; bx = (@w - bw) / 2; by = HUD_H + 6
        cb.fill_rect(bx - 4, by - 2, bw + 8, 26, Color.new(12, 22, 46, 220))
        cb.fill_rect(bx - 4, by - 2, bw + 8, 2, Color.new(245, 210, 107))
        cb.fill_rect(bx, by + 13, bw, 8, Color.new(38, 18, 28))
        cb.fill_rect(bx, by + 13, (bw * cur_b / max_b).round.clamp(0, bw), 8, Color.new(239, 68, 68))
        pbSetSystemFont(cb) if respond_to?(:pbSetSystemFont)
        cb.font.size = 14; cb.font.bold = true; cb.font.color = Color.new(253, 224, 71)
        cb.draw_text(bx, by - 1, bw, 15, "BOSS: #{@title} (#{cur_b}/#{max_b})", 1)
      end

      # Cobalt-blue Explorers of Sky Top HUD + Minimap + Bottom Log
      cb.fill_rect(0, 0, @w, HUD_H, Color.new(13, 30, 62, 245))
      cb.fill_rect(0, HUD_H - 2, @w, 2, Color.new(245, 210, 107))
      pbSetSystemFont(cb) if respond_to?(:pbSetSystemFont)
      cb.font.size = 18; cb.font.bold = true
      cb.font.color = Color.new(245, 210, 107)
      cb.draw_text(8, 4, 200, 22, "B#{@floor_num}F/#{@total_floors}F · #{@title}", 0)
      cb.font.color = Color.new(134, 239, 172)
      cb.draw_text(215, 4, 145, 22, "#{l[:name]} #{l[:hp]}/#{l[:max_hp]}", 0)
      cb.font.color = Color.new(103, 232, 249)
      cb.draw_text(365, 4, 140, 22, "#{p[:name]} #{p[:hp]}/#{p[:max_hp]}", 0)
      cb.font.size = 14; cb.font.color = Color.new(190, 210, 240)
      cb.draw_text(8, 24, @w - 16, 18, "Z:Strike  X:Moves  A:Bag  S:Swap  |  Poké: #{PrismfallPMD.state[:poke]}P  |  Act Cap Lv.#{PrismfallPMD.act_level_cap}", 0)

      # Translucent top-right EoS Minimap
      mx0 = @w - 118; my0 = HUD_H + 6
      cb.fill_rect(mx0 - 2, my0 - 2, 116, 68, Color.new(8, 18, 40, 185))
      DungeonGen::GH.times do |y|
        DungeonGen::GW.times do |x|
          next if !@explored[y][x]
          t = @fl.tiles[y][x]
          next if t == DungeonGen::T_WALL
          c = (t == DungeonGen::T_WATER) ? Color.new(56, 189, 248, 210) : Color.new(118, 186, 255, 190)
          cb.fill_rect(mx0 + x * 2, my0 + y * 2, 2, 2, c)
        end
      end
      stx, sty = @fl.stairs
      cb.fill_rect(mx0 + stx * 2 - 1, my0 + sty * 2 - 1, 4, 4, Color.new(77, 255, 136)) if @explored[sty][stx]
      cb.fill_rect(mx0 + l[:x] * 2, my0 + l[:y] * 2, 2, 2, Color.new(255, 255, 255))

      # Bottom 3-line EoS Combat Log + Leader Portrait
      ly0 = @h - LOG_H
      cb.fill_rect(0, ly0, @w, LOG_H, Color.new(12, 28, 58, 248))
      cb.fill_rect(0, ly0, @w, 2, Color.new(245, 210, 107))
      if (pt = load_portrait(l[:species]))
        cb.blt(8, ly0 + 10, pt, pt.rect)
      end
      cb.font.size = 16; cb.font.bold = false
      @logs.each_with_index do |line, i|
        cb.font.color = (i == 0) ? Color.new(255, 255, 255) : Color.new(180, 204, 236)
        cb.draw_text(58, ly0 + 6 + i * 18, @w - 66, 20, line, 0)
      end
    end

    def run
      return :no_rentals if !PrismfallPMD.has_rentals?
      @w = Graphics.width; @h = Graphics.height
      @lead = build_actor(PrismfallPMD.rental_party[0])
      @part = build_actor(PrismfallPMD.rental_party[1])
      @tileset_bmp = load_tileset_sheet

      @vp = Viewport.new(0, 0, @w, @h)
      @vp.z = 99_999
      @canvas = Sprite.new(@vp)
      @canvas.bitmap = Bitmap.new(@w, @h)
      @owned_bmps << @canvas.bitmap

      start_floor(@floor_num)
      @result = nil
      begin
        loop do
          Graphics.update
          Input.update
          @tick += 1
          dir = Input.dir8
          if dir != 0
            dx = [1, 4, 7].include?(dir) ? -1 : ([3, 6, 9].include?(dir) ? 1 : 0)
            dy = [7, 8, 9].include?(dir) ? -1 : ([1, 2, 3].include?(dir) ? 1 : 0)
            if Input.press?(Input::AUX1) # Pivot in place
              active_lead[:dir] = [dx, dy]
            else
              step_move(dx, dy)
            end
          elsif Input.trigger?(Input::USE)
            do_basic_attack
          elsif Input.trigger?(Input::BACK)
            open_move_menu
          elsif Input.trigger?(Input::ACTION)
            open_bag_menu
          elsif Input.trigger?(Input::SPECIAL)
            @leader_is_hero = !@leader_is_hero
            add_log("Swapped leader to #{active_lead[:name]}!")
          end
          break if @result
          draw_frame
        end
      ensure
        @floor_bmp.dispose if @floor_bmp && !@floor_bmp.disposed?
        @canvas.dispose if @canvas && !@canvas.disposed?
        @owned_bmps.each { |b| b.dispose if b && !b.disposed? }
        @vp.dispose if @vp && !@vp.disposed?
      end
      return @result
    end
  end
end
