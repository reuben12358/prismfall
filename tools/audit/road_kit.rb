#===============================================================================
# Prismfall - the held items and TMs the game hands out, by chapter (Claude, 2026-12-22)
#   PRISM_RUN_DIR=<private run copy> ruby tools/audit/road_kit.rb [--write]
#
# What a reboot save can have in its Bag by each chapter's end: from the built maps, item balls (pbItemBall), items
# given (pbReceiveItem and the maps' pfm_item: gifts, rewards, the gyms' TMs; pf_mega_stone / pf_z_crystal), the Marts' stock
# (pbPokemonMart), and the berry plants (pbPickBerry, they grow back); and from the data, the side quests' rewards
# (every outcome's, and the items their scenes hand over), the Trials' rank rewards (at the soonest chapter a rank's
# points can be paid), the puzzle boxes' rewards and the gift Pokemon's held items (all optional: "all" only). The Mega Ring and
# the Z-Power Ring are kept as keys (when Mega Evolution and Z-Moves open). A page counts as
# boss_count.rb's does (an "RB " event, or one the reboot keeps whose page waits on nothing of the old story); its
# chapter is its map's (design/maps.json, segment + 1), or the chapter its page or branch waits for if later.
#   road   on a map the chapter's road takes you through (the walked road, the story's steps, the Main Quest's
#          named places: tools/audit/puzzles_by_chapter.py's rule), a Gym's rooms, a town, or a building whose door
#          opens on one of those (a town's Mart, its houses)
#   all    anywhere a reboot save can reach by then (side areas and optional dungeons too)
# Kept: battle items a Pokemon holds (KEEP_HELD, the type boosters, the Plates, the resist and pinch berries, Mega
# stones and Z-crystals), TMs (their moves), the rings, and the healing items (Potion to Full Restore, Revives). The count of each: item balls and gifts once each, a mart's without
# end (99).
# --write: design/benchmarks/road_kit.json (the win-rate harness's typical player takes "road", its prepared player
# "all": tools/harness/kit.rb). --check: fails when the file no longer matches (tools/run_checks.sh).
#===============================================================================
load File.join(__dir__, "..", "harness", "boot.rb")
require "json"
ROOT = File.expand_path("../..", __dir__)
OUT = File.join(ROOT, "design", "benchmarks", "road_kit.json")
maps = JSON.parse(File.read(File.join(ROOT, "design", "maps.json")))["maps"].map { |m| [m["id"], m] }.to_h
def s(x); x.is_a?(String) ? x.dup.force_encoding("UTF-8").scrub : x.to_s; end
def iv(o, n); o.instance_variable_get("@#{n}"); end

REBOOT_SW = 195
OLD_STEPS = (122..142).freeze
RETIRED = Prismfall::Reboot::RETIRED
def visible?(mid, name, pg)
  return true if name.start_with?("RB ")
  return false if (RETIRED[mid] || []).include?(name)
  c = iv(pg, :condition)
  [[iv(c, :switch1_valid), iv(c, :switch1_id)], [iv(c, :switch2_valid), iv(c, :switch2_id)]].each { |v, sid| return false if v && sid != REBOOT_SW }
  return false if iv(c, :variable_valid) && OLD_STEPS.include?(iv(c, :variable_id)) && iv(c, :variable_value).to_i > 0
  true
end
def page_ch(pg)
  c = iv(pg, :condition)
  return 0 if !iv(c, :variable_valid)
  v = iv(c, :variable_id)
  return iv(c, :variable_value).to_i if v == 102
  return v - 149 if (150..169).include?(v)
  0
end
def cond_ch(str)
  chs = []
  str.scan(/\$game_variables\[(\d+)\]/) { |(v)| chs << v.to_i - 149 if (150..169).include?(v.to_i) }
  str.scan(/\$game_variables\[102\](?:\.to_i)?\s*(?:>=|==)\s*(\d+)/) { |(n)| chs << n.to_i }
  str.scan(/badge_count\s*>=\s*(\d+)/) { |(n)| chs << n.to_i + 1 }     # n badges: chapter n + 1
  str.scan(/badge_count\s*>\s*(\d+)/) { |(n)| chs << n.to_i + 2 }
  chs.max
end

KEEP_HELD = %i[LEFTOVERS LIFEORB CHOICEBAND CHOICESPECS CHOICESCARF FOCUSSASH ASSAULTVEST EXPERTBELT ROCKYHELMET
               EVIOLITE WEAKNESSPOLICY MUSCLEBAND WISEGLASSES SCOPELENS RAZORCLAW WHITEHERB MENTALHERB POWERHERB
               SHELLBELL BLACKSLUDGE LIGHTCLAY HEATROCK DAMPROCK SMOOTHROCK ICYROCK TERRAINEXTENDER LOADEDDICE
               HEAVYDUTYBOOTS COVERTCLOAK CLEARAMULET PROTECTIVEPADS THROATSPRAY BLUNDERPOLICY BRIGHTPOWDER QUICKCLAW
               KINGSROCK RAZORFANG METRONOME WIDELENS ZOOMLENS AIRBALLOON REDCARD EJECTBUTTON EJECTPACK FLAMEORB
               TOXICORB STICKYBARB SAFETYGOGGLES BOOSTERENERGY MIRRORHERB PUNCHINGGLOVE ABILITYSHIELD
               CHARCOAL MYSTICWATER MIRACLESEED MAGNET NEVERMELTICE BLACKBELT POISONBARB SOFTSAND SHARPBEAK
               TWISTEDSPOON SILVERPOWDER HARDSTONE SPELLTAG DRAGONFANG BLACKGLASSES METALCOAT SILKSCARF FAIRYFEATHER
               ORANBERRY SITRUSBERRY LUMBERRY CHESTOBERRY PECHABERRY RAWSTBERRY ASPEARBERRY CHERIBERRY PERSIMBERRY
               LIECHIBERRY PETAYABERRY SALACBERRY GANLONBERRY APICOTBERRY STARFBERRY CUSTAPBERRY].freeze
def held?(id)
  return false if !GameData::Item.exists?(id)
  it = GameData::Item.get(id)
  return true if KEEP_HELD.include?(it.id)
  return true if (it.flags & %w[MegaStone ZCrystal]).any?
  return true if it.id.to_s.end_with?("PLATE") || it.id.to_s.end_with?("GEM")
  return true if it.flags.include?("Berry") && it.id.to_s =~ /\A(OCCA|PASSHO|WACAN|RINDO|YACHE|CHOPLE|KEBIA|SHUCA|COBA|PAYAPA|TANGA|CHARTI|KASIB|HABAN|COLBUR|BABIRI|CHILAN|ROSELI)BERRY\z/
  false
end
def tm_move(id)
  return nil if !GameData::Item.exists?(id)
  it = GameData::Item.get(id)
  return nil if !it.move || it.id.to_s !~ /\A(TM|TR|HM)\d/
  it.move
end

# the road of each chapter: puzzles_by_chapter.py's (the walked road, the story's steps, the Main Quest's places)
road_json = IO.popen([ENV["PYTHON"] || "python3", "-I", "-c", <<~PY], &:read)
  import sys, json, re, os
  sys.path.insert(0, #{File.join(ROOT, 'tools', 'audit').inspect})
  import content_by_chapter as C
  by = C.maps_json(); adj = C.map_graph(by)
  src = open(#{File.join(ROOT, 'plugins', 'Prismfall Trials', '142_MainQuest_Reboot.rb').inspect}, encoding='utf-8').read()
  quest = ' '.join(re.findall(r'"([^"]*)"', src)).lower()
  out = {}
  for ch in range(1, 21):
      req = C.story_step_maps(ch) | {mid for mid, m in by.items() if m.get('segment') == ch - 1 and m['name'].lower() in quest}
      if ch in C.CHAPTERS:
          req |= C.walked(adj, 109 if ch == 1 else C.GYM_ROOM[ch - 1], C.GYM_ROOM[ch])
      out[ch] = sorted(req)
  print(json.dumps(out))
PY
ROAD = JSON.parse(road_json).transform_keys(&:to_i).transform_values { |v| v.map(&:to_i) }

found = []   # [chapter, kind (:held / :tm / :key), id or move, count, road?, where]
KEYS = %i[MEGARING ZPOWERRING EXPALL].freeze
HEALS = %i[POTION SUPERPOTION HYPERPOTION MAXPOTION FULLRESTORE REVIVE MAXREVIVE FULLHEAL].freeze
# counted for the item curve (tools/audit/item_curve.py), not part of anybody's kit: they are in "sources" only
USES = %i[ABILITYCAPSULE ABILITYPATCH PPUP PPMAX HEARTSCALE AMULETCOIN LUCKYEGG].freeze
def classify(id)
  return [:tm, tm_move(id)] if tm_move(id)
  return [:held, id] if held?(id)
  return [:key, id] if KEYS.include?(id)
  return [:heal, id] if HEALS.include?(id)
  return [:use, id] if USES.include?(id)
  nil
end
# every gym's rooms are on its chapter's road (the walked road stops at the first room; maps.json kind "gym")
GYM_MAPS = maps.select { |_mid, m| m["kind"] == "gym" && m["segment"] }.map { |mid, m| [mid, m["segment"] + 1] }.to_h
# a building's way out: the maps its doors lead to (a warp's "to", or the map holding the other end of its link),
# through other rooms, to the first that is not a room ("interior")
LINKS = Hash.new { |h, k| h[k] = [] }
maps.each { |mid, m| Array(m["connections"]).each { |c| LINKS[c["link"]] << mid if c.is_a?(Hash) && c["link"] } }
def outside(mid, maps)
  seen = { mid => true }; todo = [mid]; out = []
  while (cur = todo.shift)
    Array((maps[cur] || {})["connections"]).each do |c|
      next if !c.is_a?(Hash)
      nb = ([c["to"]] + (c["link"] ? LINKS[c["link"]] : [])).compact.map(&:to_i)
      nb.each do |n|
        next if seen[n] || !maps[n]
        seen[n] = true
        maps[n]["kind"] == "interior" ? todo << n : out << n
      end
    end
  end
  out
end
OUTSIDE = Hash.new { |h, mid| h[mid] = outside(mid, maps) }
def road?(mid, ch, maps)
  return true if (ROAD[ch] || []).include?(mid) || GYM_MAPS[mid] == ch
  return false if maps[mid]["kind"] != "interior" && maps[mid]["kind"] != "town"
  return true if maps[mid]["kind"] == "town"
  OUTSIDE[mid].any? { |o| (ROAD[ch] || []).include?(o) || maps[o]["kind"] == "town" }   # a shop or house in a town
end

Dir[File.join(ROOT, "maps_out", "Data", "Map[0-9][0-9][0-9].rxdata")].sort.each do |f|
  mid = f[/Map(\d+)/, 1].to_i
  m = maps[mid] or next
  seg = m["segment"] or next
  next if seg >= 19
  mp = Marshal.load(File.binread(f))
  iv(mp, :events).each_value do |ev|
    name = s(iv(ev, :name))
    iv(ev, :pages).each do |pg|
      next if !visible?(mid, name, pg)
      base = [seg + 1, page_ch(pg)].max
      ch_stack = [[-1, base]]
      scripts = []   # [text, chapter]: a Script command and the lines that continue it (655) are one script
      (iv(pg, :list) || []).each do |cmd|
        code = iv(cmd, :code); par = iv(cmd, :parameters); ind = iv(cmd, :indent).to_i
        ch_stack.pop while ch_stack.length > 1 && ch_stack.last[0] >= ind
        if code == 655 && !scripts.empty?
          scripts.last[0] << "\n" << s(par[0])
          next
        end
        str = if code == 355 then s(par[0])
              elsif code == 111 && par[0] == 12 then s(par[1])
              end
        next if !str
        if code == 111
          c = cond_ch(str)
          ch_stack << [ind, [ch_stack.last[1], c].max] if c
        end
        scripts << [str.dup, [ch_stack.last[1], 20].min]
      end
      scripts.each do |str, ch|
        gate = cond_ch(str)                      # a gate inside the script itself ("if $player.badge_count >= 16")
        ch = [[ch, gate].max, 20].min if gate
        road = road?(mid, ch, maps)
        str.scan(/(pbItemBall|pbReceiveItem|pfm_item|pf_mega_stone|pf_z_crystal)\(\s*:(\w+)(?:\s*,\s*(\d+))?/) do |call, id, n|
          k, v = classify(id.to_sym)
          next if !k
          how = call == "pbItemBall" ? " (item ball)" : ""
          found << [ch, k, v, %i[held heal use].include?(k) ? (n || 1).to_i : 1, road, "#{mid} #{m['name']}#{how}"]
        end
        str.scan(/pbPickBerry\(\s*:(\w+)/) do |(id)|                   # a berry plant grows back: as a mart's
          k, v = classify(id.to_sym)
          found << [ch, k, v, 99, road, "#{mid} #{m['name']} (berry plant)"] if k
        end
        str.scan(/pbPokemonMart\(\s*\[([^\]]*)\]/m) do |(list)|
          list.scan(/:(\w+)/).flatten.map(&:to_sym).each do |id|
            k, v = classify(id)
            found << [ch, k, v, 99, road, "#{mid} #{m['name']} (mart)"] if k
          end
        end
      end
    end
  end
end

# the optional rewards in the data: side quests (each outcome's items and their scenes' :item steps), the puzzle
# boxes, the gift Pokemon's held items
def items_in(x, out = [])
  case x
  when Hash
    out << [x[:item][0], x[:item][1] || 1] if x[:item].is_a?(Array) && x[:item][0].is_a?(Symbol)
    Array(x[:items]).each { |it, n| out << [it, n || 1] if it.is_a?(Symbol) } if x[:items].is_a?(Array)
    x.each_value { |v| items_in(v, out) if v.is_a?(Hash) || v.is_a?(Array) }
  when Array then x.each { |v| items_in(v, out) if v.is_a?(Hash) || v.is_a?(Array) }
  end
  out
end
seg_ch = ->(mid) { (maps[mid.to_i] && maps[mid.to_i]["segment"]) ? maps[mid.to_i]["segment"] + 1 : nil }
# a quest's chapter: the soonest its unlock lets it be taken. "badges >= N" alone opens it in chapter N + 1 (its
# :chapter is where it was written for, and can be later); with other conditions too (a switch, a quest), the later
# of the two
quest_ch = lambda do |q|
  u = q[:unlock].to_s.strip
  b = u[/badges\s*>=\s*(\d+)/, 1]
  base = q[:chapter] || seg_ch.(q[:map])
  next b.to_i + 1 if b && u =~ /\Abadges\s*>=\s*\d+\z/
  next nil if !b && !base
  [b ? b.to_i + 1 : 0, base || 0].max
end
Prismfall::Trials.quest_ids.each do |qid|
  q = Prismfall::Trials.get(qid)
  next if q[:trial] == :MAIN
  ch = quest_ch.(q) or next
  next if ch > 20
  items_in(q).each do |id, n|
    k, v = classify(id.to_sym)
    found << [ch, k, v, (k == :held || k == :use) ? n.to_i : 1, false, "quest #{qid}"] if k
  end
end
PrismfallPuzzles::BOXES.each do |bid, b|
  ch = b[:chapter] || seg_ch.(b[:map]) or next
  next if ch > 20
  items_in(b[:reward] || {}).each do |id, n|
    k, v = classify(id.to_sym)
    found << [ch, k, v, (k == :held || k == :use) ? n.to_i : 1, false, "box #{bid}"] if k
  end
end
em = Prismfall::EventMons
(em.instance_variable_get(:@mons) || {}).each do |mid_, e|
  next if e[:kind] != :gift || !e[:item]
  ch = e[:chapter] || seg_ch.(e[:map]) or next
  next if ch > 20
  k, v = classify(e[:item].to_sym)
  found << [ch, k, v, 1, false, "gift #{mid_}"] if k == :held
end
# the Trials' rank rewards (Trials 001 RANK_REWARDS): a rank comes when every quest of that trial up to a chapter has
# paid its points (the soonest it can), and not before the reward's own badge gate
tq = Prismfall::Trials
pts_by = Hash.new { |h, k| h[k] = Hash.new(0) }   # trial => chapter => points paid in that chapter
tq.quest_ids.each do |qid|
  q = tq.get(qid)
  ch = quest_ch.(q) or next
  pts_by[q[:trial]][ch] += q[:points].to_i
end
tq::RANK_REWARDS.each do |trial, ranks|
  ranks.each do |rank, rw|
    need = tq::RANK_POINTS[rank - 1] or next
    sum = 0
    ch = (1..20).find { |c| (sum += pts_by[trial][c]) >= need } or next
    ch = [ch, (rw[:badges] || 0) + 1].max
    items_in(rw).each do |id, n|
      k, v = classify(id.to_sym)
      found << [ch, k, v, (k == :held || k == :use) ? n.to_i : 1, false, "#{trial} rank #{rank}"] if k
    end
  end
end

kit = {}
(1..20).each do |ch|
  upto = found.select { |c, *_r| c <= ch }
  %w[road all].each do |scope|
    rows = scope == "road" ? upto.select { |r| r[4] } : upto
    held = Hash.new(0); rows.select { |r| r[1] == :held }.each { |r| held[r[2]] = [held[r[2]] + r[3], 99].min }
    tms = rows.select { |r| r[1] == :tm }.map { |r| r[2] }.uniq
    keys = rows.select { |r| r[1] == :key }.map { |r| r[2] }.uniq
    heal = Hash.new(0); rows.select { |r| r[1] == :heal }.each { |r| heal[r[2]] = [heal[r[2]] + r[3], 99].min }
    (kit[ch] ||= {})[scope] = { "held" => held.sort.to_h.transform_keys(&:to_s), "tms" => tms.map(&:to_s).sort,
                                "keys" => keys.map(&:to_s).sort, "heal" => heal.sort.to_h.transform_keys(&:to_s) }
  end
end
(1..20).each do |ch|
  r = kit[ch]["road"]; a = kit[ch]["all"]
  puts format("Ch%-2d road: %2d held kinds, %2d TMs, keys %-22s | all: %3d held kinds, %2d TMs, keys %s", ch,
              r["held"].size, r["tms"].size, r["keys"].join(","), a["held"].size, a["tms"].size, a["keys"].join(","))
end
doc = nil
if ARGV.include?("--write") || ARGV.include?("--check")
  doc = JSON.pretty_generate({
    "about" => "What a reboot save can hold by each chapter's end: battle held items (with how many: an item ball or gift " \
               "once, a mart 99) and TMs (their moves), on the chapter's road ('road') or anywhere it can reach ('all'). " \
               "Generated by tools/audit/road_kit.rb from the built maps.",
    "chapters" => kit.transform_keys(&:to_s),
    "sources" => found.map { |c, k, id, n, road, where|
      mid = where[/\A\d+/].to_i
      row = { "ch" => c, "kind" => k.to_s, "id" => id.to_s, "n" => n, "road" => road, "where" => where,
              "gym" => GYM_MAPS.key?(mid) }   # a Gym's rooms: its TM is the Leader's reward (after the fight)
      # a building's: the map outside its door (a town's Mart: the walker's RB_KIT run shops there from the street)
      row["outside"] = OUTSIDE[mid].first if mid > 0 && maps[mid] && maps[mid]["kind"] == "interior" && !OUTSIDE[mid].empty?
      row
    }
  }) + "\n"
end
if ARGV.include?("--write")
  File.write(OUT, doc)
  puts "wrote #{OUT.sub(ROOT + '/', '')}"
elsif ARGV.include?("--check")   # tools/run_checks.sh: the win-rate harness reads the file, so it must match the maps
  now = File.exist?(OUT) ? File.read(OUT) : ""
  if now == doc
    puts "road_kit.json matches the built maps and the quest data"
  else
    old_rows = (JSON.parse(now)["sources"] rescue []).map(&:to_a).map(&:sort)
    new_rows = JSON.parse(doc)["sources"].map(&:to_a).map(&:sort)
    puts "road_kit.json OUT OF DATE: #{(new_rows - old_rows).size} finds new or changed, #{(old_rows - new_rows).size} gone " \
         "(ruby tools/audit/road_kit.rb --write)"
    exit 1
  end
end
