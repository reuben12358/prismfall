#===============================================================================
# The story reboot's ACTS IV-V (Chapters 13-20) in the real engine, from the end of Act III (Claude, 2026-12-19;
# story/62-69_REBOOT_SCRIPT_CH13-20.md, Gemini's mapgen/layouts/story_reboot_ch13..20.py and story_reboot_gyms45.py).
# Loaded by 010_RebootCh1Walk.rb after 030 and 040; legs rb24-rb31, one a chapter:
#   rb24 Ch13  Lucent -> Cragholm: Bastian at the lifts -> Gym 13 -> Darkglass Mine B1F: Ilana, Groudon
#   rb25 Ch14  Gravenmoor: the Hospice -> Gym 14 -> the Barrow Sanctum -> the Reverse Depths: the mirror trial, Giratina
#   rb26 Ch15  Cogsworth: Roman at the Strade gate -> Roman's side story in the Drafting Vault -> the Foundry floor:
#              Zekrom -> Gym 15
#   rb27 Ch16  Underveil: Maren and Nyx -> the Drowned Cathedral: Vex -> Gym 16 -> Brann's ring: Act V
#   rb28 Ch17  Gloaming: the Great Tree, Ilana with a partner -> Gym 17
#   rb29 Ch18  Wyrmrest: Gym 18 -> Wyrmscar Depths: Reshiram -> Tessa's side story on the Rimed Sands: the front
#   rb30 Ch19  the Coronation Road: Hollis at the Eighteen Gates -> Crownhaven: the Festival's four rounds, Harlan
#   rb31 Ch20  the Altar Stage: the Crucible, Orin, Arceus, the ending
# As 030: a hop or a scene that cannot be walked is logged BLOCKED (and the walk is set down past it), a step moved by
# hand FORCED, and a clean run has neither. The gyms' puzzle rooms (13-18) are not walked here: the player is set down
# in each arena ("GYM n: arena entered directly"); their proofs are in mapgen/puzzles.
# On only when asked: RB_ACTS45=1 with ACT1_FROM=act2 (Acts II-V in one go), or ACT1_FROM=rb24..rb31 (a leg's save).
#   RUN_TIMEOUT=7200 ACT1_FROM=rb24 ACT1_FAST=300 bash tools/harness/visual/intro/run_intro.sh --capture \
#     $PWD/tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb --plan rbch1walk
#===============================================================================
module Act1
  # the story ended the game (Prismfall.game_over): the walk stops there and says so, instead of walking the title screen
  class GameOverStop < StandardError; end
  class << self; attr_accessor :game_over; end
  LATE_LEGS = %w[rb24 rb25 rb26 rb27 rb28 rb29 rb30 rb31]
  if (ENV["RB_ACTS45"] == "1" || ENV["ACT1_FROM"].to_s =~ /\Arb(2[4-9]|3\d)\z/) && !MORE_LEGS.include?("rb24")
    MORE_LEGS.concat(LATE_LEGS)
  end
end

# The new game's password prompt (Core 020) is typed text. The walk closes it without asking, or enters the words of
# RB_PASSWORDS=fullivs,mintyfresh as a player would have.
if defined?(Prismfall::Passwords)
  class << Prismfall::Passwords
    alias act1_pw_prompt prompt unless method_defined?(:act1_pw_prompt)
    def prompt(force = false)
      words = ENV["RB_PASSWORDS"].to_s.split(",").map(&:strip).reject(&:empty?)
      got = words.map { |w| d = find(w); [w, d ? enable(d, false) : nil] }
      close!
      DemoRun.log("RESULT passwords at the new game: #{got.empty? ? 'none entered' : got.inspect}; active #{active_ids.inspect}")
      return active_ids
    end
  end
end

if defined?(Prismfall::GameOver)
  class << Prismfall::GameOver
    alias act1_go_trigger trigger unless method_defined?(:act1_go_trigger)
    def trigger(id, can_reload = true, again = false)
      DemoRun.log("RESULT GAME OVER #{id.inspect} on map #{$game_map&.map_id}: CH=#{$game_variables[102]} " \
                  "plates lost=#{(Prismfall::Tallies.plates_lost rescue []).inspect} choices=#{Act1.choices.last(3).inspect}")
      r = act1_go_trigger(id, can_reload, again)       # the Game Over screen itself runs
      Act1.game_over = id if r != :retry               # "Stand again" (Core 058): the fight goes on, and so does the walk
      return r
    end
  end
end

class << DemoRun
  def w_state45
    return "map=#{$game_map.map_id} pos=#{$game_player.x},#{$game_player.y} ACT=#{$game_variables[101]} CH=#{$game_variables[102]} " \
           "RB13-20=#{(162..169).map { |v| $game_variables[v] }.join(',')} side=#{$game_variables[119]} " \
           "badges=#{$player.badge_count rescue '?'} lv=#{($player.party.map(&:level).max rescue '?')} t=#{(System.uptime - @t0).round}"
  end

  # a scene that starts by itself on arrival (an autorun): arrive, then wait for the step
  def w_arrive(label, map, anchor:, limit: 60000, force: nil, &done)
    w_path(map, anchor: anchor) if map && $game_map.map_id != map
    ok = w_try(label, done) { w_wait(label, limit, &done) }
    if !done.call
      w_note("FORCED", "#{label}: the step is moved by hand so the walk can go on")
      force&.call
    end
    w_settle
    log("RESULT #{label}: #{w_state45}")
    return ok
  end

  def w_late(label)
    log("RESULT #{label}: #{w_state45}")
  end

  #--- Chapter 13: Lucent -> Cragholm: the Lift Galleries -> Gym 13 -> Darkglass Mine B1F ------------------------------
  # throw a floor's breakers by hand, as the player does (Darkglass Mine: two per floor, each opens a door further in)
  def w_levers(map, *names)
    return if $game_map.map_id != map
    names.each { |n| w_try("map #{map}: #{n}") { w_do(n, :use, 60000); w_settle } }
  end

  def w_rb24
    w_save("rb24")
    # the script's road (story/62): the Coachway, Vigil, the Barrows, Spinefall Gorge, the Vertebrae. The shortest
    # chain of maps is Odessa's skiff from Vigil, which is a menu
    w_via(340, 772, 770, 760, 761, 773, 360, 363, anchor: [363, 24, 14])
    # the scene's touch strip (23..25, 11) lies in the rock under the landing: Bastian himself is who a player meets
    w_scene("Ch13 Bastian at the lifts (V162 1)", use: "RB Bastian (Lifts)", anchor: [363, 24, 8], force: proc { $game_variables[162] = 1 }) { $game_variables[162] >= 1 }
    w_path(360, anchor: [360, 64, 17])
    w_gym(13, 373, "RB Bastian", at: [13, 10]) { $game_variables[162] >= 2 }
    $game_variables[162] = 2 if $game_variables[162] < 2
    w_via(363, 784, anchor: [784, 15, 37])
    w_levers(784, "Mine Junction Breaker A (West)", "Deep-Shaft Hoist Lever B (East)")
    w_path(785, anchor: [785, 27, 45])
    w_levers(785, "Directorate Relay Circuit A (West)", "Darkglass Vault Fuse Box B (East)")
    w_scene("Ch13 Darkglass: Ilana and Groudon (V162 3, CH 14)", at: [26, 18], anchor: [785, 26, 20], limit: 90000,
            force: proc { $game_variables[162] = 3; $game_variables[102] = 14 }) { $game_variables[162] >= 3 && $game_variables[102] >= 14 }
    w_late("Chapter 13 done")
  end

  #--- Chapter 14: Gravenmoor: the Hospice -> Gym 14 -> the Barrow Sanctum -> the Reverse Depths ---------------------
  def w_rb25
    w_save("rb25")
    w_path(380, anchor: [380, 65, 40])
    w_arrive("Ch14 Ysolde at the Hospice (V163 1)", 384, anchor: [384, 14, 14], force: proc { $game_variables[163] = 1 }) { $game_variables[163] >= 1 }
    w_path(380, anchor: [380, 43, 18])
    w_gym(14, 394, "RB Ysolde", at: [12, 10]) { $game_variables[163] >= 2 }
    $game_variables[163] = 2 if $game_variables[163] < 2
    w_path(804, anchor: [804, 24, 40])
    w_levers(804, "West Vigil Brazier", "East Vigil Brazier")      # both lit unseals the Sanctum stair
    w_path(805, anchor: [805, 19, 22])
    w_scene("Ch14 the Barrow-Door down (map 806)", at: [19, 19], anchor: [805, 19, 21],
            force: proc { w_jump(806, 27, 46) }) { $game_map.map_id == 806 }
    w_scene("Ch14 the mirror trial: Giratina (V163 3, CH 15)", at: [26, 24], anchor: [806, 26, 27], limit: 90000,
            force: proc { $game_variables[163] = 3; $game_variables[102] = 15 }) { $game_variables[163] >= 3 && $game_variables[102] >= 15 }
    w_late("Chapter 14 done")
  end

  #--- Chapter 15: Cogsworth: the Strade gate -> Roman's side story -> the Foundry floor -> Gym 15 -------------------
  def w_rb26
    w_save("rb26")
    w_path(400, anchor: [400, 65, 40])
    w_scene("Ch15 Roman at the Strade gate (V164 1, the side story)", at: [65, 36], anchor: [400, 65, 39], limit: 90000,
            force: proc { $game_variables[164] = 1 }) { $game_variables[164] >= 1 }
    w_settle
    w_late("Ch15 after the gate")
    if $game_map.map_id != 405 && $game_variables[164] == 1
      w_note("BLOCKED", "Ch15: the gate scene did not carry the player into the Drafting Vault (405)")
      w_jump(405, 12, 16)
    end
    w_scene("Ch15 the Drafting Vault (V164 2)", at: [12, 10], anchor: [405, 12, 13], limit: 90000,
            force: proc { $game_variables[164] = 2 }) { $game_variables[164] >= 2 }
    w_settle
    w_late("Ch15 after the vault")
    w_note("BLOCKED", "Ch15: Roman's side story is still on after the vault (V119 #{$game_variables[119]})") if $game_variables[119].to_i != 0
    w_jump(403, 22, 31) if $game_map.map_id != 403
    w_scene("Ch15 the Foundry floor: Zekrom (V164 3)", at: [22, 29], anchor: [403, 22, 31], limit: 90000,
            force: proc { $game_variables[164] = 3 }) { $game_variables[164] >= 3 }
    w_path(400, anchor: [400, 40, 30])
    w_gym(15, 413, "RB Magnus", at: [11, 9]) { $game_variables[164] >= 4 && $game_variables[102] >= 16 }
    if $game_variables[164] < 4 then $game_variables[164] = 4; $game_variables[102] = 16 if $game_variables[102] < 16 end
    w_late("Chapter 15 done")
  end

  #--- Chapter 16: Underveil: the Lantern Tiers -> the Drowned Cathedral -> Gym 16 -> Brann's ring -------------------
  def w_rb27
    w_save("rb27")
    w_path(420, anchor: [420, 21, 22])
    w_scene("Ch16 Maren and Nyx at the Lantern Tiers (V165 1)", at: [21, 18], anchor: [420, 21, 21], force: proc { $game_variables[165] = 1 }) { $game_variables[165] >= 1 }
    w_path(429, anchor: [429, 16, 20])
    w_scene("Ch16 the Drowned Cathedral: Vex (V165 2)", at: [16, 16], anchor: [429, 16, 19], limit: 90000,
            force: proc { $game_variables[165] = 2 }) { $game_variables[165] >= 2 }
    w_path(420, anchor: [420, 21, 22])
    w_gym(16, 433, "RB Nyx", at: [11, 8]) { $game_variables[165] >= 3 }
    $game_variables[165] = 3 if $game_variables[165] < 3
    # Brann's forge is an autorun in the arena (step 3): the ring, Act V, Chapter 17
    if $game_variables[165] < 4
      w_jump(433, 11, 12)
      w_arrive("Ch16 Brann's ring in the arena (V165 4, ACT 5, CH 17)", nil, anchor: [433, 11, 12],
               force: proc { $game_variables[165] = 4; $game_variables[101] = 5; $game_variables[102] = 17 }) { $game_variables[165] >= 4 && $game_variables[102] >= 17 }
    end
    log("RESULT Mega Ring: #{$bag.has?(:MEGARING)} ignition=#{(Prismfall::Tallies.ignition? rescue '?')}")
    w_late("Chapter 16 done: END OF ACT IV")
  end

  #--- Chapter 17: Gloaming: the Great Tree -> Gym 17 ------------------------------------------------------------------
  def w_rb28
    w_save("rb28")
    w_path(440, anchor: [440, 23, 22])
    w_scene("Ch17 the Great Tree: Ilana, with a partner (V166 1)", at: [23, 18], anchor: [440, 23, 21], limit: 90000,
            force: proc { $game_variables[166] = 1 }) { $game_variables[166] >= 1 }
    w_gym(17, 454, "RB Celestine", at: [12, 10]) { $game_variables[166] >= 2 && $game_variables[102] >= 18 }
    if $game_variables[166] < 2 then $game_variables[166] = 2; $game_variables[102] = 18 if $game_variables[102] < 18 end
    w_late("Chapter 17 done")
  end

  #--- Chapter 18: Wyrmrest: Gym 18 -> Wyrmscar Depths: Reshiram -> Tessa on the Rimed Sands: the front ---------------
  def w_rb29
    w_save("rb29")
    w_path(460, anchor: [460, 30, 30])
    w_gym(18, 474, "RB Sigrun", at: [12, 10]) { $game_variables[167] >= 1 }
    $game_variables[167] = 1 if $game_variables[167] < 1
    w_path(865, anchor: [865, 17, 18])
    w_scene("Ch18 the White-Flame altar: Reshiram (V167 2, to the Rimed Sands)", at: [17, 14], anchor: [865, 17, 17], limit: 90000,
            force: proc { $game_variables[167] = 2 }) { $game_variables[167] >= 2 }
    w_settle
    w_late("Ch18 after Reshiram")
    w_jump(920, 20, 24) if $game_map.map_id != 920
    w_arrive("Ch18 Tessa's side story: the Vanguard (V167 3)", nil, anchor: [920, 20, 24], limit: 90000,
             force: proc { $game_variables[167] = 3 }) { $game_variables[167] >= 3 }
    if $game_variables[167] < 4
      w_scene("Ch18 the Glass Dunes front (V167 4, CH 19)", at: [20, 22], anchor: [920, 20, 24], limit: 120000,
              force: proc { $game_variables[167] = 4; $game_variables[102] = 19 }) { $game_variables[167] >= 4 && $game_variables[102] >= 19 }
    end
    w_settle
    w_note("BLOCKED", "Ch18: Tessa's side story is still on after the front (V119 #{$game_variables[119]})") if $game_variables[119].to_i != 0
    w_late("Chapter 18 done")
  end

  #--- Chapter 19: the Coronation Road: Hollis -> Crownhaven: the Festival ---------------------------------------------
  # Fly, as a player with HM02 does after a scene leaves them far from the next one. This walk's save never took
  # Odessa's HM02 (she waits in the Pit's foyer after Gym 8 and the walker does not stop for her), so it says so.
  def w_fly(map, x, y, why)
    if $bag.has?(:HM02) then log("RESULT FLY to map #{map} (#{why})")
    else w_note("FORCED", "flew to map #{map} with no HM02 in the Bag (#{why}); the walker never fetched Odessa's gift after Gym 8") end
    w_jump(map, x, y)
  end

  def w_rb30
    w_save("rb30")
    # Chapter 18 ends on the Rimed Sands, in the far north; Chapter 19 starts beyond Wyrmrest. The script's road
    # (story/68): Wyrmrest's north-west arch, the Rainbow Scar, Dominar's Toll, the Pilgrim Pass, Pilgrim's Rest, the
    # Sovereign's Ascent, the Coronation Road. (The shortest chain of maps runs through Giratina's rift into Upper
    # Crownhaven and comes at the Eighteen Gates from inside the city.)
    w_fly(460, 15, 35, "from the Rimed Sands back to Wyrmrest") if $game_map.map_id == 920
    w_via(868, 892, 880, 890, 884, 885, 886, 893, anchor: [893, 52, 48])
    r_rooms_here                                             # the Crown of Lanterns (R7) stands before the Gates
    w_scene("Ch19 Hollis at the Eighteen Gates (V168 1)", at: [51, 16], anchor: [893, 51, 19], limit: 90000,
            force: proc { $game_variables[168] = 1; $game_map.need_refresh = true }) { $game_variables[168] >= 1 }
    w_path(480, anchor: [480, 45, 72])
    w_via(499, 495, 490, 491, anchor: [491, 12, 17])
    # the ring strip (11..13, 16) sends the player back to (12, 17) after each round: step up onto it from there
    [["Round of 16", 2, 19], ["Quarterfinal", 3, 19], ["Semifinal", 4, 19], ["the Grand Final, Harlan", 5, 20]].each do |name, to, ch|
      label = "Ch19 the Festival: #{name} (V168 #{to}#{ch == 20 ? ', CH 20' : ''})"
      done = proc { $game_variables[168] >= to && $game_variables[102] >= ch }
      w_try(label, done) do
        w_drive(label, 120000) { { [12, 17] => [:touch, 8] } }
        w_settle
        w_wait(label, 120000, &done)
      end
      if !done.call
        w_note("FORCED", "#{label}: the step is moved by hand so the walk can go on")
        $game_variables[168] = to; $game_variables[102] = ch if $game_variables[102] < ch
        $game_map.need_refresh = true
      end
      w_settle
      log("RESULT #{label}: #{w_state45}")
    end
    w_late("Chapter 19 done")
  end

  #--- Chapter 20: the Altar Stage: the Crucible, Orin, Arceus, the ending ----------------------------------------------
  def w_rb31
    w_save("rb31")
    w_jump(491, 12, 18) if $game_map.map_id != 491
    w_arrive("Ch20 the Crucible finale (V169 1)", nil, anchor: [491, 12, 18], limit: 240000,
             force: proc { $game_variables[169] = 1; $game_map.need_refresh = true }) { $game_variables[169] >= 1 }
    ending = %i[rb_ending_open_sky rb_ending_quiet_vigil rb_ending_seven_hearths].select { |k| pfm?(k) }
    log("RESULT ending: #{ending.inspect} finale_clear=#{pfm?(:rb_finale_clear)} seat=#{(pf_choice(:ch20_seat) rescue '?').inspect} " \
        "roman=#{(pf_choice(:ch15_roman_deal) rescue '?').inspect} front=#{(pf_choice(:ch18_front) rescue '?').inspect}")
    log("RESULT ACTS IV-V WALKED: #{w_state45} battles=#{Act1.battles.length} choices=#{Act1.choices.length}")
    w_done45
  end

  def w_done45
    log("RESULT SUMMARY: #{Act1.blocked.length} problem(s)")
    Act1.blocked.each_with_index { |b, i| log("RESULT   #{i + 1}. #{b}") }
  end
end
