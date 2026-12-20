#===============================================================================
# Gyms 13-18 solved in the engine, every room, no Puzzle Skip (Claude, 2026-12-19).
# Loaded by 010_RebootCh1Walk.rb after 040 (which has g_step, g_touch and the one-gym mode ACT1_GYM=n).
#
# Reuben, 2026-12-19: "ensure all the puzzles work without skips". Each room's route is its proof's shortest solution
# (mapgen/puzzles/lamps.py, cathedral.py, late_gyms.py) or the design's intended one (design/GYM_PUZZLES.md),
# walked and used here as a player would: nothing is set by hand, and S301 (the 'puzzleskip' password) is refused.
# With RB_BLIND_GYMS=1 (070) the blind explorer is used instead.
#===============================================================================
class << DemoRun
  # stand behind (bx, by) facing d and use: a push, a turn of a wheel from one side
  def s_push(label, map, bx, by, d, picks = [])   # not g_push: 040 has its own (Gym 11), and this one replaced it
    w_fail("#{label}: on map #{$game_map.map_id}, not #{map}") if $game_map.map_id != map
    dx, dy = W_DIRS[d]
    Act1.queue = picks.dup
    w_drive(label, 20000) { { [bx - dx, by - dy] => [:use, d] } }
    w_settle
    Act1.queue = nil
    log("RESULT gym #{label}: #{g_state}")
  end

  def g_noskip
    if $game_switches[301]
      $game_switches[301] = false
      log("RESULT the Puzzle Skip (S301) was on: turned off for the solved walk")
    end
  end

  def g_ev_at(name)
    e = w_ev(name)
    w_fail("no event #{name.inspect} on map #{$game_map.map_id}") if !e
    return e
  end

  #--- Gym 13, the Lamp Galleries -----------------------------------------------------------------------------------
  def g_gym13
    g_noskip
    w_go(370)
    g_step("13 370 Mirror T1", 370, 9, 11, :use)
    g_step("13 370 Mirror T2", 370, 9, 8, :use)
    log("RESULT gym 13 370: S#{(360..369).map { |i| $game_switches[i] ? 1 : 0 }.join}")
    g_step("13 370 north gate", 370, 12, 5, :touch, [], 371)
    %w[M2 M3 M4].each { |m| e = g_ev_at("Mirror #{m}"); g_step("13 371 Mirror #{m}", 371, e.x, e.y, :use) }
    g_step("13 371 north gate", 371, 15, 5, :touch, [], 372)
    q = g_ev_at("Mirror Q1")
    2.times { |i| g_step("13 372 Mirror Q1 (#{i + 1})", 372, q.x, q.y, :use) }
    b1 = g_ev_at("Boulder 1")
    s_push("13 372 Boulder 1 up (1)", 372, b1.x, b1.y, 8)
    s_push("13 372 Boulder 1 up (2)", 372, b1.x, b1.y, 8)
    lv = g_ev_at("Reset Quarry Boulders")
    g_step("13 372 the winch (boulders back)", 372, lv.x, lv.y, :use)
    b3 = g_ev_at("Boulder 3")
    s_push("13 372 Boulder 3 up (1)", 372, b3.x, b3.y, 8)
    s_push("13 372 Boulder 3 up (2)", 372, b3.x, b3.y, 8)
    g_step("13 372 north gate", 372, 15, 5, :touch, [], 373)
  end

  # push the named thing (its live position) n times in direction d
  def g_shove(label, map, name, d, n = 1, picks = [])
    n.times do |i|
      e = g_ev_at(name)
      s_push("#{label} #{name} #{{ 2 => 'down', 4 => 'left', 6 => 'right', 8 => 'up' }[d]} (#{i + 1}/#{n})", map, e.x, e.y, d, picks)
    end
  end

  #--- Gym 14, the Hollow Cathedral ---------------------------------------------------------------------------------
  def g_gym14
    g_noskip
    w_go(390)
    g_shove("14 390", 390, "Pew_Teach", 6)                              # onto the stone plate (12, 10)
    log("RESULT gym 14 390: S373=#{$game_switches[373]}")
    g_step("14 390 the Grand Nave arch", 390, 12, 6, :touch, [], 391)
    # the intended route, not Bell 1's short cut: bridges over both crypt rows from the Living Nave
    g_shove("14 391", 391, "Pew1L", 8, 2)                                # over the south crypt row (17)
    g_shove("14 391", 391, "Pew2L", 8, 3)                                # out of the row-14 gap, over the north crypt row (11)
    b2 = g_ev_at("Nave Bell 2 (to Dead Nave)")
    g_step("14 391 Bell 2 to the Dead Nave", 391, b2.x, b2.y, :use, [], 392)
    g_step("14 392 over the bridges to the crypt door", 392, 14, 5, :touch, [], 393)
    # the Requiem Crypt, as its Acolyte says: west pew onto B, centre pew onto the crack, the echo onto C, then A dead
    g_shove("14 393", 393, "CryptPew1", 8, 3)
    g_shove("14 393", 393, "CryptPew1", 4, 2)
    g_shove("14 393", 393, "CryptPew2", 6, 2)
    g_shove("14 393", 393, "CryptPew2", 8, 2)
    log("RESULT gym 14 393 pews: #{%w[CryptPew1 CryptPew2].map { |n| e = w_ev(n); "#{n}@#{e.x},#{e.y}" }.join(' ')}")
    hb = g_ev_at("Hand-Bell Plinth (Echo)")
    w_drive("14 393 to the hand-bell's south side", 20000) { { [hb.x, hb.y + 1] => [:use, 8] } }
    w_settle
    log("RESULT gym 14 393 the hand-bell rung: #{g_state}")
    c = g_ev_at("Plate C")
    # straight through the coffin alcove's ghost wall (passable in the Living Phase; g_step's touch walk avoids it)
    Act1.queue = [0]                                                   # "Stop recording here?" -> yes
    w_drive("14 393 walk the echo's path onto Plate C", 20000) { { [c.x, c.y] => [:here, nil] } }
    w_settle
    Act1.queue = nil
    log("RESULT gym 14 393 on Plate C: #{g_state} V370=#{$game_variables[370]}")
    sb = g_ev_at("Sanctum Bell (Phase Toggle)")
    g_step("14 393 the Sanctum Bell (Dead Phase)", 393, sb.x, sb.y, :use)
    log("RESULT gym 14 393 phase: S374=#{$game_switches[374]}")
    a = g_ev_at("Plate A")
    w_drive("14 393 over the pew bridge onto Plate A", 20000) { { [a.x, a.y] => [:here, nil] } }
    w_settle
    log("RESULT gym 14 393: S371=#{$game_switches[371]}")
    g_step("14 393 the door to the arena", 393, 14, 5, :touch, [], 394)
  end

  #--- Gym 15, Strade Works ----------------------------------------------------------------------------------------
  def g_gym15
    g_noskip
    w_go(410)
    g_step("15 410 the portal", 410, 11, 4, :touch, [], 411)
    # late_gyms.py: A, B, C, A, then the clock twice (beat 2); the walk between is over whatever bridges are out
    %w[A B C A].each_with_index do |v, i|
      e = g_ev_at("Steam-Valve #{v}")
      g_step("15 411 Steam-Valve #{v} (#{i + 1})", 411, e.x, e.y, :use)
    end
    ck = g_ev_at("Tolerance Time-Clock 411")
    2.times { |i| g_step("15 411 the Tolerance Clock (#{i + 1})", 411, ck.x, ck.y, :use) }
    log("RESULT gym 15 411: V=#{(376..380).map { |i| $game_variables[i] }.inspect} S=#{(376..380).map { |i| $game_switches[i] ? 1 : 0 }.join}")
    g_step("15 411 over G6 to the portal", 411, 14, 4, :touch, [], 412)
    # X on, clock to beat 1, crate 1 jams P2, through segment 1; Y on, clock to beat 2, crate 2 jams P4, segment 2
    x = g_ev_at("Conveyor Valve X"); g_step("15 412 Valve X", 412, x.x, x.y, :use)
    c1 = g_ev_at("Time-Clock South 412"); g_step("15 412 the south clock", 412, c1.x, c1.y, :use)
    k1 = g_ev_at("Crane Console South"); g_step("15 412 crate 1 (P2)", 412, k1.x, k1.y, :use, [0])
    y = g_ev_at("Conveyor Valve Y"); g_step("15 412 Valve Y", 412, y.x, y.y, :use)
    c2 = g_ev_at("Time-Clock Mid 412"); g_step("15 412 the mid clock", 412, c2.x, c2.y, :use)
    k2 = g_ev_at("Crane Relay Mid"); g_step("15 412 crate 2 (P4)", 412, k2.x, k2.y, :use, [1])
    g_step("15 412 through the presses to the portal", 412, 14, 4, :touch, [], 413)
  end

  #--- Gym 16, the Hall of Whispers ---------------------------------------------------------------------------------
  def g_gym16
    g_noskip
    w_go(430)
    t = g_ev_at("Teach Shuttered Lantern"); g_step("16 430 the shuttered lantern", 430, t.x, t.y, :use)
    g_step("16 430 the portal", 430, 11, 4, :touch, [], 431)
    # underveil_gym.py: L1, L2, L1, L3, L4, L2 (open and close), crossing the gates each one lets you through
    { 1 => "Lantern 1 (South Entry)", 2 => "Lantern 2 (West Cloister)", 3 => "Lantern 3 (Central Alcove)",
      4 => "Lantern 4 (East Gallery)" }.then do |names|
      [1, 2, 1, 3, 4, 2].each_with_index do |n, i|
        e = g_ev_at(names[n])
        g_step("16 431 Lantern #{n} (#{i + 1})", 431, e.x, e.y, :use)
      end
    end
    g_step("16 431 the portal to the Vault", 431, 14, 4, :touch, [], 432)
    # take B, then A, then C, each through the doors the last one moved
    %w[B A C].each do |d|
      e = $game_map.events.values.find { |ev| ev.name.to_s.start_with?("Dossier #{d}") } or w_fail("no Dossier #{d}")
      g_step("16 432 Dossier #{d}", 432, e.x, e.y, :use)
    end
    g_step("16 432 the portal to Nyx", 432, 14, 4, :touch, [], 433)
  end

  #--- Gym 17, the Storybook Gym ------------------------------------------------------------------------------------
  def g_gym17
    g_noskip
    w_go(450)
    g_step("17 450 the right door (the left plaque is true)", 450, 14, 6, :touch, [], 451)
    # the Red Path: right at Fork 1, north-east at Fork 2, the honest pair at the pedestal, the unpainted stone
    pd = g_ev_at("Knight & Dragon Role Pedestal") rescue nil
    pd ||= $game_map.events.values.find { |e| e.name.to_s.start_with?("Knight & Dragon") }
    g_step("17 451 the Chapter Pedestal (the honest pair)", 451, pd.x, pd.y, :use, [0])
    log("RESULT gym 17 451: S=#{(380..389).map { |i| $game_switches[i] ? 1 : 0 }.join}")
    # the honest stone is the east archway (18, 8): up through it, then west along the top of the page to the arch
    w_drive("17 451 through the unpainted stone (18, 8)", 20000) { { [18, 7] => [:here, nil] } }
    w_settle
    w_drive("17 451 along the top to the north arch", 20000) { { [14, 7] => [:here, nil] } }
    w_settle
    g_step("17 451 the north arch", 451, 14, 6, :touch, [], 452)
    # the Ballroom: the silver stair, west, within 40 steps, round the dancers
    g_step("17 452 the silver stair", 452, 6, 6, :touch, [], 453)
    # the Eight Princesses: every one beaten, then the alcove their eight true statements leave (Glaceon's)
    %w[Lyra Aria Cadence Sona Forte Noct Lento Carol].each do |nm|
      e = $game_map.events.values.find { |ev| ev.name.to_s.start_with?("Princess #{nm}") } or w_fail("no Princess #{nm}")
      g_step("17 453 Princess #{nm}", 453, e.x, e.y, :use)
    end
    al = $game_map.events.values.find { |ev| ev.name.to_s.start_with?("Alcove 7 Plinth") }
    g_step("17 453 the Glaceon alcove", 453, al.x, al.y, :use)
    log("RESULT gym 17 453: S=#{(380..389).map { |i| $game_switches[i] ? 1 : 0 }.join}")
    w_fail("17 453 the Glaceon alcove: the Sylveon Key is not given (S387 off)") unless $game_switches[387]
    g_step("17 453 the door to Celestine", 453, 14, 6, :touch, [], 454)
  end

  # the magma tide turns every 10 steps walked (15 on Casual): pace on the spot until it is low (V390 0)
  def g_lowtide(label)
    40.times do
      break if $game_variables[390].to_i == 0
      x, y = $game_player.x, $game_player.y
      d = [4, 6, 2, 8].find { |dd| dx, dy = W_DIRS[dd]; $game_player.passable?(x, y, dd) && $game_map.valid?(x + dx, y + dy) }
      break if !d
      dx, dy = W_DIRS[d]
      w_try("#{label}: pace for low tide") do
        w_drive("#{label}: a step", 600) { { [x + dx, y + dy] => [:here, nil] } }
        w_drive("#{label}: and back", 600) { { [x, y] => [:here, nil] } }
      end
    end
    log("RESULT gym #{label}: tide #{$game_variables[390].to_i == 0 ? 'low' : 'STILL HIGH'}")
  end

  def g_haul(label, name, picks)
    e = $game_map.events.values.find { |ev| ev.name.to_s.start_with?(name) } or w_fail("no #{name}")
    # stand beside it without pressing (the press is g_step's, once the tide is low)
    w_drive("#{label}: to #{name}", 20000) { w_around(e.x, e.y, :here) }
    g_lowtide(label)
    g_step(label, 473, e.x, e.y, :use, picks)
    log("RESULT gym #{label}: A=#{$game_variables[391]} B=#{$game_variables[392]}")
  end

  #--- Gym 18, the Weighing Hall ------------------------------------------------------------------------------------
  def g_gym18
    g_noskip
    w_go(470)
    %w[2 3].each do |t|
      e = $game_map.events.values.find { |ev| ev.name.to_s.start_with?("Hoard Weight (#{t}-Ton)") }
      g_step("18 470 the #{t}-ton weight onto the pan", 470, e.x, e.y, :use)
    end
    g_step("18 470 over the drawbridge", 470, 12, 6, :touch, [], 471)
    # the Spine: Rock Smash, the west crust at low tide, Strength, the sluice bridge, Rock Climb, Waterfall
    rs = $game_map.events.values.find { |ev| ev.name.to_s.start_with?("Cracked Basalt") }
    g_step("18 471 Rock Smash", 471, rs.x, rs.y, :use, [0])
    # every crossing of a magma crust waits for low tide (it surges every 10 steps and throws you back)
    tide_step = lambda do |label, *args|
      3.times do |k|
        g_lowtide(label)
        before = Act1.blocked.length
        break if w_try(label) { g_step(label, *args) }
        Act1.blocked.slice!(before..-1) if k < 2          # a try the tide spoiled is not a fault; the last one is
        log("RESULT gym #{label}: retry #{k + 1} after the tide")
      end
    end
    sb = $game_map.events.values.find { |ev| ev.name.to_s.start_with?("Strength Counterweight") }
    tide_step.call("18 471 the counterweight (Strength)", 471, sb.x, sb.y, :use, [0])
    rc = $game_map.events.values.find { |ev| ev.name.to_s.start_with?("RockClimb(3) Up") }
    tide_step.call("18 471 Rock Climb", 471, rc.x, rc.y, :use, [0]) if rc
    wf = $game_map.events.values.find { |ev| ev.name.to_s.start_with?("Dragon-Spring Waterfall") }
    tide_step.call("18 471 Waterfall", 471, wf.x, wf.y, :use, [0]) if wf
    tide_step.call("18 471 the north arch", 471, 14, 6, :touch, [], 472)
    # the Statue Court: S1 x2, S3 x2, S4 x2, S5 x3 (wyrmrest_gym.py)
    [["S1", 2], ["S3", 2], ["S4", 2], ["S5", 3]].each do |st, n|
      e = $game_map.events.values.find { |ev| ev.name.to_s.start_with?("Statue #{st} ") }
      n.times { |i| g_step("18 472 Statue #{st} (#{i + 1}/#{n})", 472, e.x, e.y, :use) }
    end
    log("RESULT gym 18 472: S390=#{$game_switches[390]}")
    g_step("18 472 the north gate", 472, 14, 6, :touch, [], 473)
    # the Hoard Scales: A = 1 + 3 + 5 = 9, B = 2 + 8 = 10, every haul at low tide
    g_haul("18 473 1-ton to A", "Hoard Pile (1-Ton)", [0])
    g_haul("18 473 3-ton to A", "Hoard Pile (3-Ton)", [0])
    g_haul("18 473 5-ton to A", "Hoard Pile (5-Ton)", [0])
    g_haul("18 473 2-ton to B", "Hoard Pile (2-Ton)", [1])
    g_haul("18 473 8-ton chest, stage 1", "Hoard Pile (8-Ton", [0])
    g_haul("18 473 8-ton chest, stage 2", "Hoard Pile (8-Ton", [0])
    w_fail("18 473 the scales: the drawbridge is not down (S391 off)") unless $game_switches[391]
    g_step("18 473 the door to Sigrun", 473, 14, 6, :touch, [], 474)
  end
end
