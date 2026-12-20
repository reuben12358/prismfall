#===============================================================================
# The story reboot's ACTS II-III (Chapters 5-12) in the real engine, from Act I's end save (Claude, 2026-12-17;
# story/54-61_REBOOT_SCRIPT_CH5-12.md, mapgen/layouts/story_reboot_ch5..12.py, story_reboot_gyms.py, _roads.py).
# Loaded by 010_RebootCh1Walk.rb; ACT1_FROM=act2 starts from /home/claude/prismfall_chain/rb_act1_end.rxdata.
#
# What is walked: the road between the scenes (the scripts' "Exact Built Route", map to map through live exits), each
# scene's trigger, every choice (option 0 unless RB_PICK says otherwise), every battle (auto-won), both side stories
# (Reid on the Ashmarch, Mila in the Stormwatch Spire), and each Warden's event.
# The eight gym puzzles are walked too, door to Warden (040_GymPuzzles.rb); RB_PUZZLES=0 sets the player down in the
# arena instead (logged "GYM n: arena entered directly"), which is how the branch walks save time.
# Branches: RB_PICK="Cover for Reid|Market Gates" (a regexp over the option text), RB_THIRD=1 (Mirefen's three filter
# towers and the Third Road), RB_NOSAVE=1 (leave the chain's leg saves alone), ACT1_FROM=rbN / ACT1_UNTIL=rbM.
#
# This walk does not stop at the first problem. A hop with no live exit, a trigger that cannot be reached or a step
# that does not move is logged as "RESULT BLOCKED ..." and the walk carries on from the next scene (set down beside it,
# or with the step moved by hand: "FORCED"), so one run lists every break. A clean run has no BLOCKED and no FORCED.
#   RUN_TIMEOUT=5400 ACT1_FROM=act2 ACT1_FAST=300 bash tools/harness/visual/intro/run_intro.sh --capture \
#     $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
#===============================================================================
module Act1
  class Soft < StandardError; end
  MORE_LEGS = %w[rb16 rb17 rb18 rb19 rb20 rb21 rb22 rb23]
  @blocked = []
  class << self; attr_accessor :blocked; end
end

class << DemoRun
  alias w_fail_hard w_fail unless method_defined?(:w_fail_hard)
  def w_fail(msg)
    raise Act1::Soft, msg if @soft
    w_fail_hard(msg)
  end

  def w_state23
    return "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} ACT=#{$game_variables[101]} CH=#{$game_variables[102]} " \
           "RB5-12=#{(154..161).map { |v| $game_variables[v] }.join(',')} badges=#{$player.badge_count rescue '?'} " \
           "party=#{$player.party.length} t=#{(System.uptime - @t0).round}"
  end

  def w_note(kind, msg)
    Act1.blocked << "#{kind} #{msg}"
    log("RESULT #{kind} #{msg} | #{w_state23}")
  end

  # run a step; a failure is logged and the walk goes on
  def w_try(label, done = nil)
    @soft = true
    yield
    return true
  rescue Act1::Soft => e
    return true if done && done.call        # the scene ran and carried the player off before the walker got there
    w_note("BLOCKED", "#{label}: #{e.message}")
    it = $game_system.map_interpreter
    it.setup(nil, 0) if it.running? && !$game_temp.message_window_showing && !$game_temp.in_battle
    return false
  ensure
    @soft = false
  end

  # set the player down on (or beside) a tile of a map: only after a BLOCKED, or for a gym's arena
  def w_jump(map, x, y)
    $game_temp.player_new_map_id = map
    $game_temp.player_new_x = x
    $game_temp.player_new_y = y
    $game_temp.player_new_direction = 2
    $game_temp.player_transferring = true
    w_run(400, 5) { !$game_temp.player_transferring }
    if !$game_player.passable?(x, y, 2) && !$game_player.passable?(x, y, 8) && !$game_player.passable?(x, y, 4) && !$game_player.passable?(x, y, 6)
      spot = nil
      (1..8).each do |r|
        (-r..r).each do |dx|
          (-r..r).each do |dy|
            nx, ny = x + dx, y + dy
            next if spot || !$game_map.valid?(nx, ny)
            spot = [nx, ny] if [2, 4, 6, 8].any? { |d| $game_player.passable?(nx, ny, d) } && $game_map.events.values.none? { |e| e.x == nx && e.y == ny && !e.through }
          end
        end
        break if spot
      end
      $game_player.moveto(*spot) if spot
    end
    w_run(4000, 10) { !w_busy? }
  end

  # the static map graph (every page's transfers, whatever its condition): where a blocked hop would have led
  def w_graph
    return @w_graph if @w_graph
    @w_graph = Hash.new { |h, k| h[k] = {} }
    pbLoadMapInfos.each_key do |id|
      m = load_data(sprintf("Data/Map%03d.rxdata", id)) rescue next
      m.events.each_value do |e|
        e.pages.each do |pg|
          came = nil      # inside "if pfm?(:door_x_from_y)": a shared gate's way back, open only to who came that way
          pg.list.each do |c|
            if c.code == 111 && c.parameters[0] == 12 && c.parameters[1].to_s =~ /\Apfm\?\(:door_\w+_from_\w+\)\z/
              came = c.indent
            elsif came && [411, 412].include?(c.code) && c.indent == came
              came = nil
            end
            next if came && c.indent > came
            if c.code == 201 && c.parameters[0] == 0
              @w_graph[id][c.parameters[1]] ||= [c.parameters[2], c.parameters[3]]
            elsif c.code == 355 || c.code == 655
              s = c.parameters[0].to_s
              if s =~ /player_new_map_id\s*=\s*(\d+)/
                to = $1.to_i
                x = pg.list.map { |k| k.parameters[0].to_s[/player_new_x\s*=\s*(\d+)/, 1] }.compact.first
                y = pg.list.map { |k| k.parameters[0].to_s[/player_new_y\s*=\s*(\d+)/, 1] }.compact.first
                @w_graph[id][to] ||= [x.to_i, y.to_i] if x && y
              end
            end
          end
        end
      end
    end
    return @w_graph
  end

  # the shortest chain of maps from here to `to` (door-to-door transfers and map connections)
  def w_chain(to)
    g = w_graph
    conns = (MapFactoryHelper.getMapConnections rescue [])
    nb = proc do |a|
      out = g[a].keys
      (conns[a] || []).each { |c| out << (c[0] == a ? c[3] : c[0]) }
      out.uniq
    end
    prev = { $game_map.map_id => nil }
    q = [$game_map.map_id]
    until q.empty?
      a = q.shift
      break if a == to
      nb.call(a).each { |b| next if prev.key?(b); prev[b] = a; q << b }
    end
    return nil if !prev.key?(to)
    chain = []
    c = to
    while c && c != $game_map.map_id
      chain.unshift(c)
      c = prev[c]
    end
    return chain
  end

  # walk a chain of maps; a hop that cannot be walked is logged and stepped over
  def w_road(*chain, anchor: nil)
    chain.flatten.each do |to|
      next if $game_map.map_id == to
      from = $game_map.map_id
      next if w_try("road #{from} -> #{to}") { w_go(to) }
      dest = w_graph[from][to]
      if dest
        w_jump(to, dest[0], dest[1])
      elsif anchor && anchor[0] == to
        w_jump(*anchor)
      else
        w, h = (load_data(sprintf("Data/Map%03d.rxdata", to)).then { |m| [m.width, m.height] })
        w_jump(to, w / 2, h / 2)
      end
      log("RESULT set down on map #{$game_map.map_id} at #{$game_player.x},#{$game_player.y} after the blocked hop")
    end
  end

  def w_path(to, anchor: nil)
    return if $game_map.map_id == to
    chain = w_chain(to)
    if !chain
      w_note("BLOCKED", "no chain of maps from #{$game_map.map_id} to #{to}, even through shut doors")
      w_jump(*anchor) if anchor
      return
    end
    log("RESULT path #{$game_map.map_id} -> #{to}: #{chain.inspect}")
    w_road(*chain, anchor: anchor)
  end

  # the script's road: each waypoint in turn, by the shortest chain of maps between them (the shortest chain overall
  # can run through a barrier the story never opens, such as the Mainline's Mandate checkpoint)
  def w_via(*wps, anchor: nil)
    wps.flatten.each { |wp| w_path(wp, anchor: (anchor && anchor[0] == wp) ? anchor : nil) }
  end

  # a scene: walk onto its trigger tile (or use its event) and wait for the step
  def w_scene(label, at: nil, use: nil, anchor: nil, limit: 40000, force: nil, &done)
    ok = w_try(label, done) do
      if use
        w_do(use, :use, limit)
      elsif at
        w_drive(label, limit) { { at => [:here, nil] } }
        w_settle
      end
      w_wait(label, limit, &done)
    end
    if !ok && anchor && !done.call
      w_jump(*anchor)
      ok = w_try("#{label} (set down beside it)") do
        if use then w_do(use, :use, limit) else (w_drive(label, limit) { { at => [:here, nil] } }; w_settle) end
        w_wait(label, limit, &done)
      end
    end
    if !done.call
      w_note("FORCED", "#{label}: the step is moved by hand so the walk can go on")
      force&.call
    end
    log("RESULT #{label}: #{w_state23}")
    return ok
  end

  # a gym: through its puzzle rooms on the proofs' routes (040_GymPuzzles.rb), the Warden's event, and out again.
  # RB_PUZZLES=0, or a room that does not open, sets the player down in the arena instead (logged).
  def w_gym(n, arena, warden, at: [10, 9], &done)
    back = [$game_map.map_id, $game_player.x, $game_player.y]
    walked = false
    if ENV["RB_PUZZLES"] != "0" && respond_to?("g_gym#{n}", true)
      walked = w_try("Gym #{n}: the puzzle rooms, door to arena") do
        send("g_gym#{n}")
        w_fail("the rooms did not lead to the arena (on map #{$game_map.map_id}, not #{arena})") if $game_map.map_id != arena
      end
      Act1.queue = nil
      log("RESULT GYM #{n}: puzzle rooms walked, door to arena") if walked
    end
    if !walked
      log("RESULT GYM #{n}: arena #{arena} entered directly (the puzzle is not walked)")
      w_jump(arena, *at)
    end
    w_try("Gym #{n}: #{warden}") do
      w_do(warden, :use, 60000)
      w_wait("Gym #{n} won", 60000) { $player.badges[n - 1] && !w_busy? }
    end
    if !$player.badges[n - 1]
      w_note("FORCED", "Gym #{n}: the badge is awarded by hand so the walk can go on")
      Prismfall.award_badge(n, false)
    end
    w_settle
    if $game_map.map_id != back[0] && !pf_interlude?      # Brann's event walks you out itself (and the side story starts)
      out = walked && w_try("Gym #{n}: the way out to the town") { w_path(back[0]) }
      w_jump(*back) if !out
    end
    w_settle
    w_note("BLOCKED", "Gym #{n}: the chapter did not move on the badge") if !done.call
    log("RESULT Gym #{n} (#{warden}): #{w_state23} HM04=#{$bag.quantity(:HM04)} HM03=#{$bag.quantity(:HM03)} HM02=#{$bag.quantity(:HM02)}")
  end

  #--- Chapter 5: Lumen -> Sunbleach Flats (Roman) -> Duneholt: the Mural Gallery -> Gym 5 -> the Ossuary ---------------
  def w_rb16
    w_save("rb16")
    w_via(612, 602, 603, 600, 613, anchor: [613, 53, 9])
    w_scene("Ch5 Roman's wall (V154 1)", at: [53, 5], anchor: [613, 53, 9], force: proc { $game_variables[154] = 1 }) { $game_variables[154] >= 1 }
    w_path(200, anchor: [200, 20, 40])
    w_path(207, anchor: [207, 38, 8])
    w_scene("Ch5 Solis at Mural III (V154 2)", at: [25, 6], anchor: [207, 30, 8], force: proc { $game_variables[154] = 2 }) { $game_variables[154] >= 2 }
    w_path(200)
    w_gym(5, 213, "RB Sahar") { $game_variables[154] >= 3 }
    $game_variables[154] = 3 if $game_variables[154] < 3
    w_path(624, anchor: [624, 21, 36])                   # the Ossuary: its own puzzle (the Sundial Capstone, four turns)
    w_try("Ch5 the Ossuary's Sundial Capstone opens the Script Vault (S553)") do
      4.times { w_do("Ossuary Sundial Capstone", :use) if !$game_switches[553] }
      w_fail("four turns of the capstone did not open the vault (S553 off, V551 #{$game_variables[551]})") if !$game_switches[553]
    end
    w_path(625, anchor: [625, 16, 20])
    w_scene("Ch5 the Script Vault (V154 4, CH 6)", at: [16, 12], anchor: [625, 16, 16],
            force: proc { $game_variables[154] = 4; $game_variables[102] = 6 }) { $game_variables[154] >= 4 && $game_variables[102] >= 6 }
  end

  #--- Chapter 6: the Leach road -> Wormwood Lea (Juno) -> the Gutterfall -> Mirefen: the standoff, the choice, Gym 6 ---
  def w_rb17
    w_save("rb17")
    w_via(620, 632, 621, 634, anchor: [634, 24, 32])
    w_scene("Ch6 Juno on Wormwood Lea (V155 1)", at: [24, 28], anchor: [634, 24, 32], force: proc { $game_variables[155] = 1 }) { $game_variables[155] >= 1 }
    w_via(633, 220, anchor: [220, 15, 6])
    w_scene("Ch6 the Infirmary standoff, Vex (V155 2)", at: [31, 14], anchor: [220, 31, 17], force: proc { $game_variables[155] = 2 }) { $game_variables[155] >= 2 }
    if ENV["RB_THIRD"] == "1"          # the Third Road: the three Bone-Char Filter Towers first (two in Mirefen, one up the Gutterfall)
      w_scene("Ch6 Filter Tower 2 (Mirefen, west wharf)", use: "RB Filter Tower 2") { pfm_count(:sq_mirefen_filters) >= 1 }
      w_scene("Ch6 Filter Tower 3 (Mirefen, south wharf)", use: "RB Filter Tower 3") { pfm_count(:sq_mirefen_filters) >= 2 }
      w_path(633)
      w_scene("Ch6 Filter Tower 1 (the Gutterfall)", use: "RB Filter Tower 1") { pfm?(:sq_mirefen_filters_done) }
      w_path(220)
      w_note("BLOCKED", "Ch6: the three towers are cleared but the Third Road is not on offer") if !pfm?(:sq_mirefen_filters_done)
    end
    w_scene("Ch6 the strike choice (V155 3)", use: "RB Corvin (Infirmary)", force: proc { $game_variables[155] = 3 }) { $game_variables[155] >= 3 }
    log("RESULT Ch6 choice: #{(pf_choice(:ch6_mirefen_strike) rescue '?').inspect}")
    w_gym(6, 233, "RB Corvin") { $game_variables[155] >= 4 && $game_variables[102] >= 7 }
    $game_variables[155] = 4 if $game_variables[155] < 4
    $game_variables[102] = 7 if $game_variables[102] < 7
  end

  #--- Chapter 7: Leechman's Walk -> Lake Sallow -> the Pyre Road -> Cindervault: Daro -> Gym 7 -> Reid on the Ashmarch -
  def w_rb18
    w_save("rb18")
    w_via(640, 641, 652, 240, anchor: [240, 28, 39])
    w_scene("Ch7 Brann and Daro at the Forge gate (V156 1)", at: [28, 36], anchor: [240, 28, 39], force: proc { $game_variables[156] = 1 }) { $game_variables[156] >= 1 }
    w_gym(7, 253, "RB Brann") { pfm?(:rb_ch7_gym_won) }
    ok = w_try("Ch7 the cut to Reid (Interlude 7, map 660)") do
      w_wait("Reid's side story starts on the Ashmarch", 20000) { $game_map.map_id == 660 && pf_interlude? }
    end
    if ok
      log("RESULT Reid's party: #{$player.party.map { |pk| "#{pk.speciesName} #{pk.level}" }.join(', ')} | bag potions #{$bag.quantity(:SUPERPOTION)}/#{$bag.quantity(:HYPERPOTION)}")
      w_scene("Ch7 Daro's ambush, Ilana's hand (V156 2, CH 8, back in Cindervault)", at: [58, 35], limit: 60000,
              force: proc { (pf_interlude_end rescue nil); $game_variables[156] = 2; $game_variables[102] = 8 }) do
        $game_variables[156] >= 2 && $game_variables[102] >= 8 && !pf_interlude? && $game_map.map_id == 240
      end
    else
      w_note("FORCED", "Ch7: Reid's side story did not start; step moved by hand")
      $game_variables[156] = 2; $game_variables[102] = 8
    end
    log("RESULT after Reid: party #{$player.party.map { |pk| "#{pk.speciesName} #{pk.level}" }.join(', ')}")
  end

  #--- Chapter 8: the Ashmarch -> the Ironway -> the Ore-Bridge -> Ironreach: Kaito and Hollis -> Gym 8 -> the bridge ---
  def w_rb19
    w_save("rb19")
    w_jump(240, 21, 6) if $game_map.map_id != 240
    w_via(660, 661, 635, 260, anchor: [260, 33, 18])
    w_scene("Ch8 Kaito and Hollis at the Pit arch (V157 1)", at: [33, 14], anchor: [260, 33, 17], force: proc { $game_variables[157] = 1 }) { $game_variables[157] >= 1 }
    w_gym(8, 274, "RB Kaito") { $game_variables[157] >= 2 }
    $game_variables[157] = 2 if $game_variables[157] < 2
    # Odessa waits in the Pit's foyer with HM02 once Kaito is beaten (story_reboot_gyms.py); Chapter 18 flies with it
    if !$bag.has?(:HM02)
      w_try("Ch8 Odessa's HM02 in the Pit's foyer") do
        # leaving the Pit sets you down on its door (21,35): a player steps off it and back on to go in again
        [[4, -1, 0], [6, 1, 0], [2, 0, 1]].each do |d, dx, dy|
          next if !$game_player.passable?($game_player.x, $game_player.y, d)
          $game_player.send({ 4 => :move_left, 6 => :move_right, 2 => :move_down }[d])
          w_run(40, 8) { !$game_player.moving? }
          break
        end
        w_go(270)
        w_do("RB Odessa (HM02 Fly)")
        w_go(260)
      end
      log("RESULT Ch8 HM02 Fly: #{$bag.has?(:HM02) ? 'in the Bag' : 'NOT taken'}")
    end
    w_path(635, anchor: [635, 31, 15])
    w_scene("Ch8 Reid's bridge: END OF ACT II (V157 3, ACT 3, CH 9)", at: [27, 15], anchor: [635, 31, 15], limit: 60000,
            force: proc { $game_variables[157] = 3; $game_variables[101] = 3; $game_variables[102] = 9 }) do
      $game_variables[157] >= 3 && $game_variables[101] >= 3 && $game_variables[102] >= 9
    end
    log("RESULT :ch8_reids_bridge = #{Prismfall::Choices.get(:ch8_reids_bridge).inspect}")
  end

  #--- Chapter 9: the Tailings -> the Rootdeep (the Mandate) -> Prism Falls -> the Briarway -> Verdance: the siege, Gym 9
  def w_rb20
    w_save("rb20")
    w_via(692, 680, anchor: [680, 34, 3])
    w_scene("Ch9 the Mandate call in the Rootdeep (V158 1)", force: proc { $game_variables[158] = 1 }) { $game_variables[158] >= 1 }
    w_via(681, 693, 280, anchor: [280, 46, 54])
    w_scene("Ch9 the two-front siege (V158 2)", at: [46, 50], anchor: [280, 46, 54], limit: 60000, force: proc { $game_variables[158] = 2 }) { $game_variables[158] >= 2 }
    log("RESULT :ch9_siege = #{Prismfall::Choices.get(:ch9_siege).inspect}")
    w_try("Ch9 the Heartgarden Gym's doors open after the siege (283)") do
      w_path(283)
      e = w_ev("RB Gym 9 doors")
      w_fail("no RB Gym 9 doors on 283") if !e
      w_fail("the doors' open page is not live") if e.list && e.list.length > 1
    end
    w_gym(9, 293, "RB Juno") { $game_variables[158] >= 3 && $game_variables[102] >= 10 }
    $game_variables[158] = 3 if $game_variables[158] < 3
    $game_variables[102] = 10 if $game_variables[102] < 10
  end

  #--- Chapter 10: Hart's Run -> the Hoarwood -> the Whalebone Road: the standoff -> Rimeholt: Gym 10 -> the Ice Vault --
  def w_rb21
    w_save("rb21")
    w_via(700, 701, 712, anchor: [712, 35, 23])
    w_scene("Ch10 the border standoff (V159 1)", at: [35, 19], anchor: [712, 35, 23], limit: 60000, force: proc { $game_variables[159] = 1 }) { $game_variables[159] >= 1 }
    log("RESULT :ch10_standoff = #{Prismfall::Choices.get(:ch10_standoff).inspect} tessa_split=#{pfm?(:rb_tessa_split)}")
    w_path(300, anchor: [300, 37, 14])
    w_try("Ch10 the Lake Hall door (the way into Gym 10)") { w_path(310) }
    w_jump(300, 37, 12) if $game_map.map_id != 300
    w_gym(10, 313, "RB Anja") { $game_variables[159] >= 2 }
    $game_variables[159] = 2 if $game_variables[159] < 2
    w_path(308, anchor: [308, 16, 27])
    w_scene("Ch10 Kyogre in the Ice Vault (V159 3, CH 11)", at: [16, 22], anchor: [308, 16, 26], limit: 90000,
            force: proc { $game_variables[159] = 3; $game_variables[102] = 11 }) { $game_variables[159] >= 3 && $game_variables[102] >= 11 }
    log("RESULT :ch10_mila_split = #{Prismfall::Choices.get(:ch10_mila_split).inspect} party=#{$player.party.map(&:species).inspect}")
  end

  #--- Chapter 11: the Sled-Road -> Mast Glacier -> Anchorhold: the Windcutter (Solis) -> Skyreach: Mila's spire, Gym 11 -
  def w_rb22
    w_save("rb22")
    w_via(720, 721, 730, anchor: [730, 27, 16])
    w_scene("Ch11 boarding the Windcutter, Dr. Solis (V160 1, Skyreach)", use: "RB Windcutter Boarding", anchor: [730, 27, 15], limit: 60000,
            force: proc { $game_variables[160] = 1; w_jump(320, 20, 32) }) { $game_variables[160] >= 1 && $game_map.map_id == 320 }
    ok = w_try("Ch11 Odessa's evacuation and the cut to Mila (Interlude 8, map 744)") do
      w_drive("the Gym's door: Odessa's evacuation", 40000, want_map: [744]) { { [20, 13] => [:here, nil] } }
      w_wait("Mila's side story starts in the Spire", 20000) { $game_map.map_id == 744 && pf_interlude? }
    end
    if ok
      log("RESULT Mila's party: #{$player.party.map { |pk| "#{pk.speciesName} #{pk.level}" }.join(', ')}")
      w_path(745)                                      # the Spire's own puzzle: both capacitor breakers open the shutter
      w_try("Ch11 the Spire's relay shutter (both capacitor breakers)") do
        w_do("West Capacitor Breaker", :use)
        w_do("East Capacitor Breaker", :use)
        w_fail("the breakers did not come on") if !($game_switches[741] && $game_switches[742])
      end
      w_path(746, anchor: [746, 17, 26])
      w_scene("Ch11 Mila and Vex at the switchboard (V160 2, back in Skyreach)", at: [17, 22], anchor: [746, 17, 25], limit: 60000,
              force: proc { (pf_interlude_end rescue nil); $game_variables[160] = 2; w_jump(320, 20, 14) }) do
        $game_variables[160] >= 2 && !pf_interlude? && $game_map.map_id == 320
      end
    else
      w_note("FORCED", "Ch11: Mila's side story did not start; step moved by hand")
      (pf_interlude_end rescue nil) if (pf_interlude? rescue false)
      $game_variables[160] = 2
      w_jump(320, 20, 14) if $game_map.map_id != 320
    end
    w_gym(11, 333, "RB Odessa") { $game_variables[160] >= 3 && $game_variables[102] >= 12 }
    $game_variables[160] = 3 if $game_variables[160] < 3
    $game_variables[102] = 12 if $game_variables[102] < 12
  end

  #--- Chapter 12: the Causeway -> Wired Wood -> Looking-Glass Wood -> Widdershins Walk -> Lucent: Gym 12 -> the Palace --
  def w_rb23
    w_save("rb23")
    w_via(740, 741, 752, 755, 340, anchor: [340, 34, 22])
    w_gym(12, 354, "RB Ilsa") { $game_variables[161] >= 1 }
    $game_variables[161] = 1 if $game_variables[161] < 1
    w_path(349, anchor: [349, 13, 24])
    w_scene("Ch12 the Veiled Throne: END OF ACT III (V161 2, ACT 4, CH 13)", at: [13, 18], anchor: [349, 13, 23], limit: 90000,
            force: proc { $game_variables[161] = 2; $game_variables[101] = 4; $game_variables[102] = 13 }) do
      $game_variables[161] >= 2 && $game_variables[101] >= 4 && $game_variables[102] >= 13
    end
    log("RESULT :ch12_ruin_ponr = #{Prismfall::Choices.get(:ch12_ruin_ponr).inspect} ruin_route=#{Prismfall.ruin_route?}")
    log("RESULT choices: " + %i[ch6_mirefen_strike ch8_reids_bridge ch9_siege ch10_standoff ch10_mila_split ch12_ruin_ponr].map { |k| "#{k}=#{(pf_choice(k) rescue '?').inspect}" }.join(" ") +
        " tessa_split=#{pfm?(:rb_tessa_split)} ruin=#{(Prismfall.state.narrative[:ruin_route] rescue '?').inspect}")
    log("RESULT ACTS II-III WALKED: #{w_state23} battles=#{Act1.battles.length} choices=#{Act1.choices.length}")
    log("RESULT SUMMARY: #{Act1.blocked.length} problem(s)")
    Act1.blocked.each_with_index { |b, i| log("RESULT   #{i + 1}. #{b}") }
  end
end
