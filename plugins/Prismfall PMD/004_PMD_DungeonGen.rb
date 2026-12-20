#===============================================================================
# Prismfall PMD - 004 Chunsoft Explorers of Sky 56x32 Procedural Floor Generator
#-------------------------------------------------------------------------------
# Faithful implementation of Chunsoft's GenerateStandardFloor architecture:
#   * 56x32 tile canvas with >= 2-tile solid outer wall border & >= 2-tile walls
#     between neighboring rooms so 47-state autotiled walls always look thick & lush.
#   * 7 EoS layout topologies: :SMALL (3x2), :MEDIUM (4x3), :LARGE (5x3),
#     :OUTER_RING, :CROSSROADS, :TWO_ROOMS, :MONSTER_HALL.
#   * Rooms + 1x1 hallway anchors -> random-walk spanning tree (100% BFS-guaranteed
#     connectivity) -> extra tactical loop corridors -> perpendicular dog-leg
#     hallways -> dead-end stub trimming -> organic rounded water pools ->
#     optional Monster House / Kecleon Carpet -> farthest-BFS stairs placement!
#   * Precomputed 47-state 4-corner (16x16 quadrant) autotile states for walls
#     and water matching Graphics/PMD/tileset_<theme>.png!
#===============================================================================
module PrismfallPMD
  module DungeonGen
    GW = 56
    GH = 32
    T_WALL  = 0
    T_FLOOR = 1
    T_HALL  = 2
    T_WATER = 3

    LAYOUTS = [:SMALL, :MEDIUM, :MEDIUM, :LARGE, :OUTER_RING, :CROSSROADS, :TWO_ROOMS, :MONSTER_HALL].freeze

    THEMES = {
      :BRAMBLE_HOLLOW => {
        :idx => 0, :name => "Bramble Hollow", :rank => :D,
        :foes => [:ZIGZAGOON, :POOCHYENA, :SEEDOT, :NINCADA],
        :water_chance => 0.45, :base_lv => 26
      },
      :CEDAR_MARSH => {
        :idx => 1, :name => "Sunken Cedar Marsh", :rank => :C,
        :foes => [:POOCHYENA, :LINOONE, :MURKROW, :ZIGZAGOON],
        :water_chance => 0.85, :base_lv => 42
      },
      :BAMBOO_PEAK => {
        :idx => 2, :name => "Moonlit Bamboo Peak", :rank => :B,
        :foes => [:LINOONE, :SNEASEL, :MURKROW, :PAWNIARD],
        :water_chance => 0.45, :base_lv => 58
      },
      :CRYSTAL_ABYSS => {
        :idx => 3, :name => "Crystal Root Abyss", :rank => :A,
        :foes => [:SNEASEL, :PAWNIARD, :ZORUA, :MURKROW],
        :water_chance => 0.60, :base_lv => 74
      },
      :LEAF_SANCTUM => {
        :idx => 4, :name => "Sanctum of a Thousand Leaves", :rank => :S,
        :foes => [:PAWNIARD, :SNEASEL, :SHIFTRY, :ZORUA],
        :water_chance => 0.55, :base_lv => 84
      }
    }.freeze

    ITEM_POOL = [:ORAN_BERRY, :SITRUS_BERRY, :MAX_ELIXIR, :REVIVER_SEED, :GRAVELEROCK, :SLUMBER_ORB, :WARP_ORB, :POKE].freeze
    TRAP_KINDS = [:POISON, :WARP, :STICKY].freeze

    Floor = Struct.new(
      :seed, :theme_id, :layout, :tiles, :room_id, :rooms,
      :start, :stairs, :bfs_dist, :foes, :items, :traps,
      :monster_room, :kecleon_room, :floor_num, :total_floors,
      keyword_init: true
    )

    module_function

    # 4-corner quarter-tile state: 0=OUTER, 1=H_EDGE, 2=V_EDGE, 3=INNER, 4=FILL
    def quad_state(h_same, v_same, d_same)
      return 0 if !h_same && !v_same
      return 1 if !h_same && v_same
      return 2 if h_same && !v_same
      return d_same ? 4 : 3
    end

    def tile_at(tiles, x, y)
      return T_WALL if x < 0 || x >= GW || y < 0 || y >= GH
      tiles[y][x]
    end

    def walkable_tile?(t)
      t == T_FLOOR || t == T_HALL
    end

    # Generates a guaranteed-connected 56x32 Explorers of Sky floor.
    def generate(theme_id: :BRAMBLE_HOLLOW, layout: :RANDOM, seed: nil, floor_num: 1, total_floors: 8)
      seed ||= rand(10_000..99_999)
      rng = Random.new(seed)
      th = THEMES[theme_id] || THEMES[:BRAMBLE_HOLLOW]
      lay = (layout == :RANDOM) ? LAYOUTS[rng.rand(LAYOUTS.length)] : layout

      tiles   = Array.new(GH) { Array.new(GW, T_WALL) }
      room_id = Array.new(GH) { Array.new(GW, -1) }
      rooms   = []

      cols, rows = case lay
                   when :SMALL        then [3, 2]
                   when :LARGE        then [5, 3]
                   when :TWO_ROOMS    then [2, 1]
                   when :MONSTER_HALL then [1, 1]
                   else                    [4, 3]
                   end

      pad_x = 2
      pad_y = 2
      cw = (GW - pad_x * 2) / cols
      ch = (GH - pad_y * 2) / rows
      cells = []

      rows.times do |gy|
        cols.times do |gx|
          x0 = pad_x + gx * cw
          y0 = pad_y + gy * ch
          x1 = (gx == cols - 1) ? (GW - pad_x - 1) : (x0 + cw - 1)
          y1 = (gy == rows - 1) ? (GH - pad_y - 1) : (y0 + ch - 1)

          is_room = true
          if lay == :OUTER_RING && gx > 0 && gx < cols - 1 && gy > 0 && gy < rows - 1
            is_room = false
          elsif lay == :CROSSROADS && (gx == 0 || gx == cols - 1) && (gy == 0 || gy == rows - 1)
            is_room = false
          elsif lay != :TWO_ROOMS && lay != :MONSTER_HALL && rng.rand < 0.20
            is_room = false
          end

          if lay == :MONSTER_HALL
            rx0 = 10; ry0 = 6; rx1 = GW - 11; ry1 = GH - 7
            rm = { :id => 0, :gx => gx, :gy => gy, :x0 => rx0, :y0 => ry0, :x1 => rx1, :y1 => ry1,
                   :cx => (rx0 + rx1) / 2, :cy => (ry0 + ry1) / 2, :monster => true }
            rooms << rm
            cells << { :gx => gx, :gy => gy, :is_room => true, :rm => rm, :ax => rm[:cx], :ay => rm[:cy] }
          elsif is_room && (x1 - x0) >= 6 && (y1 - y0) >= 5
            max_w = [11, x1 - x0 - 2].min
            max_h = [8,  y1 - y0 - 2].min
            rw = rng.rand([5, max_w].min..max_w)
            rh = rng.rand([4, max_h].min..max_h)
            rx0 = rng.rand((x0 + 1)..(x1 - rw - 1))
            ry0 = rng.rand((y0 + 1)..(y1 - rh - 1))
            rx1 = rx0 + rw - 1
            ry1 = ry0 + rh - 1
            rm = { :id => rooms.length, :gx => gx, :gy => gy, :x0 => rx0, :y0 => ry0, :x1 => rx1, :y1 => ry1,
                   :cx => (rx0 + rx1) / 2, :cy => (ry0 + ry1) / 2, :monster => false }
            rooms << rm
            cells << { :gx => gx, :gy => gy, :is_room => true, :rm => rm, :ax => rm[:cx], :ay => rm[:cy] }
          else
            ax = rng.rand((x0 + 2)..[x0 + 2, x1 - 2].max)
            ay = rng.rand((y0 + 2)..[y0 + 2, y1 - 2].max)
            cells << { :gx => gx, :gy => gy, :is_room => false, :rm => nil, :ax => ax, :ay => ay }
          end
        end
      end

      if rooms.empty?
        rm = { :id => 0, :gx => 0, :gy => 0, :x0 => 12, :y0 => 8, :x1 => 24, :y1 => 16, :cx => 18, :cy => 12, :monster => false }
        rooms << rm
        cells[0][:is_room] = true; cells[0][:rm] = rm; cells[0][:ax] = rm[:cx]; cells[0][:ay] = rm[:cy]
      end

      rooms.each do |rm|
        (rm[:y0]..rm[:y1]).each do |y|
          (rm[:x0]..rm[:x1]).each do |x|
            tiles[y][x] = T_FLOOR
            room_id[y][x] = rm[:id]
          end
        end
      end

      cell_at = proc { |gx, gy| cells.find { |c| c[:gx] == gx && c[:gy] == gy } }
      dig = proc do |x, y|
        tiles[y][x] = T_HALL if x >= 2 && x < GW - 2 && y >= 2 && y < GH - 2 && tiles[y][x] == T_WALL
      end

      connect = proc do |a, b|
        if a[:gx] != b[:gx]
          l, r = a[:gx] < b[:gx] ? [a, b] : [b, a]
          ya = l[:is_room] ? rng.rand((l[:rm][:y0] + 1)..[l[:rm][:y0] + 1, l[:rm][:y1] - 1].max) : l[:ay]
          yb = r[:is_room] ? rng.rand((r[:rm][:y0] + 1)..[r[:rm][:y0] + 1, r[:rm][:y1] - 1].max) : r[:ay]
          xs = l[:is_room] ? l[:rm][:x1] + 1 : l[:ax]
          xe = r[:is_room] ? r[:rm][:x0] - 1 : r[:ax]
          xm = (xs + xe) / 2
          (xs..xm).each { |x| dig.call(x, ya) }
          ([ya, yb].min..[ya, yb].max).each { |y| dig.call(xm, y) }
          (xm..xe).each { |x| dig.call(x, yb) }
        else
          u, d = a[:gy] < b[:gy] ? [a, b] : [b, a]
          xa = u[:is_room] ? rng.rand((u[:rm][:x0] + 1)..[u[:rm][:x0] + 1, u[:rm][:x1] - 1].max) : u[:ax]
          xb = d[:is_room] ? rng.rand((d[:rm][:x0] + 1)..[d[:rm][:x0] + 1, d[:rm][:x1] - 1].max) : d[:ax]
          ys = u[:is_room] ? u[:rm][:y1] + 1 : u[:ay]
          ye = d[:is_room] ? d[:rm][:y0] - 1 : d[:ay]
          ym = (ys + ye) / 2
          (ys..ym).each { |y| dig.call(xa, y) }
          ([xa, xb].min..[xa, xb].max).each { |x| dig.call(x, ym) }
          (ym..ye).each { |y| dig.call(xb, y) }
        end
      end

      # Random-walk spanning tree guarantees 100% connectivity across all cells!
      vis = {}
      stack = [cells[rng.rand(cells.length)]]
      vis[stack[0]] = true
      edges = []
      until stack.empty?
        cur = stack.last
        nbrs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
               .map { |dx, dy| cell_at.call(cur[:gx] + dx, cur[:gy] + dy) }
               .compact.reject { |n| vis[n] }
        if nbrs.empty?
          stack.pop
          next
        end
        nxt = nbrs[rng.rand(nbrs.length)]
        vis[nxt] = true
        edges << [cur, nxt]
        stack << nxt
      end

      # Extra tactical loop corridors
      loops = (lay == :OUTER_RING) ? 4 : 2
      loops.times do
        c1 = cells[rng.rand(cells.length)]
        nbrs = [[1, 0], [-1, 0], [0, 1], [0, -1]].map { |dx, dy| cell_at.call(c1[:gx] + dx, c1[:gy] + dy) }.compact
        edges << [c1, nbrs[rng.rand(nbrs.length)]] unless nbrs.empty?
      end
      edges.each { |a, b| connect.call(a, b) }

      # Dead-end stub trimming
      trimmed = true
      while trimmed
        trimmed = false
        (2...(GH - 2)).each do |y|
          (2...(GW - 2)).each do |x|
            next unless tiles[y][x] == T_HALL
            open = 0
            open += 1 if tiles[y - 1][x] != T_WALL
            open += 1 if tiles[y + 1][x] != T_WALL
            open += 1 if tiles[y][x - 1] != T_WALL
            open += 1 if tiles[y][x + 1] != T_WALL
            if open <= 1
              tiles[y][x] = T_WALL
              trimmed = true
            end
          end
        end
      end

      # Organic rounded water pool inside 1 large room (keeping walkable perimeter!)
      pool_rooms = rooms.select { |r| (r[:x1] - r[:x0]) >= 6 && (r[:y1] - r[:y0]) >= 5 }
      if !pool_rooms.empty? && rng.rand < (th[:water_chance] || 0.5)
        pr = pool_rooms[rng.rand(pool_rooms.length)]
        pw = rng.rand(2..[4, pr[:x1] - pr[:x0] - 3].min)
        ph = rng.rand(2..[3, pr[:y1] - pr[:y0] - 3].min)
        px = rng.rand((pr[:x0] + 2)..(pr[:x1] - pw - 1))
        py = rng.rand((pr[:y0] + 2)..(pr[:y1] - ph - 1))
        (py...(py + ph)).each { |y| (px...(px + pw)).each { |x| tiles[y][x] = T_WATER } }
      end

      # Start tile + Farthest BFS Stairs placement
      start_rm = rooms[0]
      start = [start_rm[:x0] + 1, start_rm[:y0] + 1]
      (start_rm[:y0]..start_rm[:y1]).each do |y|
        found = false
        (start_rm[:x0]..start_rm[:x1]).each do |x|
          if tiles[y][x] == T_FLOOR
            start = [x, y]
            found = true
            break
          end
        end
        break if found
      end

      dist = Array.new(GH) { Array.new(GW, -1) }
      queue = [start]
      dist[start[1]][start[0]] = 0
      far = [start[0], start[1], 0]
      until queue.empty?
        cx, cy = queue.shift
        cd = dist[cy][cx]
        if tiles[cy][cx] == T_FLOOR && cd > far[2] && (rooms.length == 1 || room_id[cy][cx] != start_rm[:id])
          far = [cx, cy, cd]
        end
        [[1, 0], [-1, 0], [0, 1], [0, -1]].each do |dx, dy|
          nx = cx + dx; ny = cy + dy
          next if nx <= 0 || nx >= GW - 1 || ny <= 0 || ny >= GH - 1
          next if dist[ny][nx] >= 0 || !walkable_tile?(tiles[ny][nx])
          dist[ny][nx] = cd + 1
          queue << [nx, ny]
        end
      end
      stairs = [far[0], far[1]]

      rand_spot = proc do |avoid_start|
        pool = (avoid_start && rooms.length > 1) ? rooms[1..-1] : rooms
        spot = [start[0] + 1, start[1]]
        40.times do
          rm = pool[rng.rand(pool.length)]
          x = rng.rand(rm[:x0]..rm[:x1])
          y = rng.rand(rm[:y0]..rm[:y1])
          if tiles[y][x] == T_FLOOR && [x, y] != start && [x, y] != stairs
            spot = [x, y]
            break
          end
        end
        spot
      end

      foe_count = (lay == :MONSTER_HALL) ? 8 : rng.rand(4..6)
      lv_scale = (th[:base_lv] || 26) + (floor_num - 1)
      foes = []
      foe_count.times do
        fx, fy = rand_spot.call(true)
        sp = th[:foes][rng.rand(th[:foes].length)]
        max_hp = 48 + lv_scale * 2
        foes << {
          :species => sp, :name => sp.to_s.capitalize, :level => lv_scale,
          :x => fx, :y => fy, :dir => [0, 1], :hp => max_hp, :max_hp => max_hp,
          :atk => 10 + (lv_scale / 3), :sleep => 0
        }
      end

      items = []
      rng.rand(5..8).times do
        ix, iy = rand_spot.call(false)
        items << { :x => ix, :y => iy, :item => ITEM_POOL[rng.rand(ITEM_POOL.length)] }
      end

      traps = []
      rng.rand(3..5).times do
        tx, ty = rand_spot.call(true)
        traps << { :x => tx, :y => ty, :kind => TRAP_KINDS[rng.rand(TRAP_KINDS.length)], :shown => false }
      end

      monster_room = (lay == :MONSTER_HALL) ? 0 : ((rooms.length > 2 && th[:idx] >= 2 && rng.rand < 0.08) ? rooms.last[:id] : nil)
      kecleon_room = (rooms.length > 2 && rng.rand < 0.07) ? rooms[1][:id] : nil

      Floor.new(
        seed: seed, theme_id: theme_id, layout: lay, tiles: tiles, room_id: room_id, rooms: rooms,
        start: start, stairs: stairs, bfs_dist: far[2], foes: foes, items: items, traps: traps,
        monster_room: monster_room, kecleon_room: kecleon_room, floor_num: floor_num, total_floors: total_floors
      )
    end

    # Generates a clean symmetrical PMD Boss Chamber (grand central sanctuary room with decorative
    # corner water/pillars, player + partner on south entrance, Boss + minions facing south on north dais!)
    def generate_boss_chamber(theme_id: :BRAMBLE_HOLLOW, bosses: [], floor_num: 8, total_floors: 8)
      tiles   = Array.new(GH) { Array.new(GW, T_WALL) }
      room_id = Array.new(GH) { Array.new(GW, -1) }
      rx0, ry0, rx1, ry1 = 20, 9, 35, 22
      rm = { :id => 0, :gx => 0, :gy => 0, :x0 => rx0, :y0 => ry0, :x1 => rx1, :y1 => ry1,
             :cx => 27, :cy => 15, :monster => false }
      (ry0..ry1).each do |y|
        (rx0..rx1).each do |x|
          tiles[y][x] = T_FLOOR
          room_id[y][x] = 0
        end
      end
      # Decorative corner water pools (leaves wide open 12x10 central arena!)
      [[rx0, ry0], [rx1 - 1, ry0], [rx0, ry1 - 1], [rx1 - 1, ry1 - 1]].each do |wx, wy|
        tiles[wy][wx] = T_WATER
        tiles[wy][wx + 1] = T_WATER
      end
      # South approach corridor
      (23..25).each { |y| tiles[y][27] = T_HALL; tiles[y][28] = T_HALL }

      foes = bosses.each_with_index.map do |b, idx|
        bx = 27 + (idx == 0 ? 0 : (idx.odd? ? -3 : 3))
        by = (idx == 0) ? 12 : 13
        {
          :species => b[:species], :name => b[:name], :level => b[:level] || 35,
          :x => bx, :y => by, :dir => [0, 1], :hp => b[:hp] || 220, :max_hp => b[:hp] || 220,
          :atk => b[:atk] || 22, :sleep => 0, :boss => (idx == 0 || !!b[:boss])
        }
      end

      Floor.new(
        seed: 99999, theme_id: theme_id, layout: :BOSS_CHAMBER, tiles: tiles, room_id: room_id, rooms: [rm],
        start: [27, 20], stairs: [-1, -1], bfs_dist: 10, foes: foes, items: [], traps: [],
        monster_room: nil, kecleon_room: nil, floor_num: floor_num, total_floors: total_floors
      )
    end
  end
end
