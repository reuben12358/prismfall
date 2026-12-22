#===============================================================================
# Pokémon Prismfall — Act I Live Engine Clip Director v2 (DEV-ONLY CAPTURE TOOL)
# Captures crisp 30fps (every 2nd 60fps virtual-clock frame) 512x384 PNG
# sequences directly from live mkxp-z for the Act I Hybrid Story Trailer.
# All 9 overworld clips verified against Map*.rxdata passability & S195 Reboot.
#===============================================================================
Object.send(:public, :pbShowCommands) rescue nil

# Silence Audio cleanly in headless Xvfb (avoids float-pos mkxp-z quirk)
module Audio
  class << self
    %w[bgm_play bgm_stop bgm_fade bgs_play bgs_stop bgs_fade me_play me_stop me_fade se_play se_stop].each do |m|
      define_method(m) { |*_args| nil }
    end
    def bgm_pos; 0; end
    def bgs_pos; 0; end
  end
end

# Suppress map-name popup banner globally using prepend (LocationWindow wraps @window!)
if defined?(LocationWindow)
  LocationWindow.prepend(Module.new do
    def initialize(*a)
      super(*a)
      @window.visible = false if @window && !@window.disposed?
      dispose rescue nil
    end
    def update
      @window.visible = false if @window && !@window.disposed?
      super rescue nil
    end
  end)
end

module TrailerCap
  OUT_ROOT = "/tmp/pf_live_clips"
  @rec_dir = nil
  @gframe  = 0
  @shot    = 0
  @every   = 2     # 60fps virtual clock -> exact 30fps crisp capture
  @auto_battle = false
  @turn_limit  = 2
  @vbase   = nil
  @vframe  = 0
  @vclock  = false

  class << self
    attr_accessor :auto_battle, :turn_limit, :vclock, :gframe

    def log(msg)
      Dir.mkdir(OUT_ROOT) unless Dir.exist?(OUT_ROOT)
      File.open("#{OUT_ROOT}/capture.log", "a") { |f| f.puts(msg) }
    end

    def enable_vclock
      return if @vbase
      @vbase  = System.uptime
      @vframe = @gframe
      @vclock = true
    end

    def virtual_uptime
      @vbase + (@gframe - @vframe) / 60.0
    end

    def start_rec(name)
      Dir.mkdir(OUT_ROOT) unless Dir.exist?(OUT_ROOT)
      d = "#{OUT_ROOT}/#{name}"
      Dir.mkdir(d) unless Dir.exist?(d)
      Dir.glob("#{d}/*.png").each { |p| File.delete(p) }
      @rec_dir = d
      @shot    = 0
      log("REC_START #{name}")
    end

    def stop_rec
      log("REC_STOP #{@rec_dir} shots=#{@shot}") if @rec_dir
      @rec_dir = nil
    end

    def tick
      @gframe += 1
      return unless @rec_dir && (@gframe % @every == 0)
      Graphics.screenshot(format("%s/f_%05d.png", @rec_dir, @shot))
      @shot += 1
    end

    def step_frames(n)
      n.times do
        Graphics.update
        $scene.miniupdate if $scene && $scene.respond_to?(:miniupdate)
      end
    end

    def silence_ui!
      Prismfall::QuestPinHUD.pinned = false if defined?(Prismfall::QuestPinHUD)
      if defined?(Prismfall::MainQuest)
        Prismfall::MainQuest.define_singleton_method(:banner_blocked?) { true }
        Prismfall::MainQuest.dispose_banner rescue nil
      end
    end

    # Warp cleanly to any map/coords, refresh S195 Reboot events, and disarm autorun/parallel/touch triggers
    def warp_to(map_id, x, y, dir = 8, tone = Tone.new(0, 0, 0, 0), weather: [:None, 0], erase_names: [])
      $game_temp.player_new_map_id    = map_id
      $game_temp.player_new_x         = x
      $game_temp.player_new_y         = y
      $game_temp.player_new_direction = dir
      $scene.transfer_player(false)
      $game_map.need_refresh = true
      $game_map.refresh
      # Disarm invisible controller events (autorun/parallel/touch) & named triggers so camera choreography never stalls!
      $game_map.events.each_value do |ev|
        ev.clear_starting if ev.respond_to?(:clear_starting)
        nm = ev.name.to_s.downcase
        if erase_names.any? { |k| nm.include?(k.downcase) }
          ev.erase
          next
        end
        # Erase invisible autorun/parallel/touch controller events
        if ev.character_name.to_s.empty? && ev.trigger && ev.trigger >= 1
          ev.erase
        elsif ev.trigger == 3 || ev.trigger == 4
          # Visible autorun/parallel event: neutralize trigger without hiding sprite
          ev.instance_variable_set(:@trigger, 0)
        end
      end
      $game_system.map_interpreter.clear if $game_system && $game_system.map_interpreter
      $game_screen.start_tone_change(tone, 0)
      $game_screen.weather(weather[0], weather[1], 0)
      silence_ui!
      # Log visible RB events on this map for zero-guess verification
      vis = $game_map.events.values.select { |e| !e.instance_variable_get(:@erased) && !e.character_name.to_s.empty? && e.name.to_s.start_with?("RB ") }
      log("WARP map=#{map_id} pos=(#{x},#{y}) rb_visible=#{vis.map { |e| "#{e.name}@(#{e.x},#{e.y})" }.join(', ')}")
      14.times do
        Graphics.update
        $scene.miniupdate if $scene && $scene.respond_to?(:miniupdate)
      end
    end

    def find_ev(substr)
      $game_map.events.each_value do |ev|
        return ev if !ev.instance_variable_get(:@erased) && !ev.character_name.to_s.empty? && ev.name.to_s.downcase.include?(substr.downcase)
      end
      nil
    end

    def walk_player(dirs, pause_each: 0)
      dirs.each do |d|
        case d
        when :up    then $game_player.move_up
        when :down  then $game_player.move_down
        when :left  then $game_player.move_left
        when :right then $game_player.move_right
        end
        while $game_player.moving?
          Graphics.update
          $scene.miniupdate
        end
        step_frames(pause_each) if pause_each > 0
      end
    end

    def make_mon(species, level, moves = nil)
      p = Pokemon.new(species, level)
      GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
      if moves
        p.forget_all_moves
        moves.each { |m| p.learn_move(m) }
      end
      p.calc_stats
      p
    end

    def run_overworld_batch
      log("=== OVERWORLD BATCH v2 START ===")
      # CRITICAL: Enable Story Reboot Rev 2.1 globally so ALL RB NPCs spawn and retired NPCs are pruned!
      $game_switches[195] = true
      silence_ui!

      # 1. CLIP 01: FERROW'S LANDING PIER (Map 100) — Bright pier walk up to RB Reid (34,50) & RB Mina (33,50)!
      $game_variables[101] = 1
      $game_variables[102] = 1
      $game_variables[150] = 3
      warp_to(100, 34, 54, 8, Tone.new(0, 0, 0, 0), erase_names: ["rb pier arrival", "rb pier steps"])
      start_rec("clip01_ferrow_pier")
      step_frames(24)
      walk_player([:up, :up, :up])
      reid = find_ev("rb reid")
      mina = find_ev("rb mina")
      reid.turn_down if reid
      mina.turn_down if mina
      step_frames(88)
      stop_rec

      # 2. CLIP 02: SALTMERE HARBOUR & BREAKWATER (Map 146) — Smooth promenade walk clearing lamppost (47,12) to RB Orin (47,8)!
      $game_variables[102] = 1
      $game_variables[150] = 5
      warp_to(146, 46, 13, 8, Tone.new(6, 4, -8, 0), erase_names: ["rb orin on the harbour"])
      start_rec("clip02_orin_breakwater")
      step_frames(20)
      walk_player([:up, :up, :up, :up, :right])
      $game_player.turn_up
      orin = find_ev("rb orin")
      orin.turn_down if orin
      step_frames(72)
      stop_rec

      # 3. CLIP 03: FROSTWICK SPRING HAILSTORM (Map 570) — Verified 100% open snow road y=26 (x=38..52), zero lamppost/seam!
      $game_variables[102] = 3
      $game_variables[152] = 0
      warp_to(570, 45, 26, 6, Tone.new(-10, -6, 14, 14), weather: [:Snow, 8], erase_names: ["rb hail on the pass", "forester"])
      mila = find_ev("rb mila")
      if mila
        mila.moveto(51, 26)
        mila.turn_left
      end
      step_frames(12)
      start_rec("clip03_frostwick_hail")
      step_frames(10)
      walk_player([:right, :right, :right, :right, :right])
      mila.turn_left if mila
      step_frames(26)
      stop_rec

      # 4. CLIP 04: GOSSAMER WOODLAND SHRINE (Map 529) — Clean Tessa POV framing Ilana & Vex from frame 0!
      $game_variables[102] = 2
      $game_variables[151] = 3
      pf_interlude_start(6) rescue nil
      warp_to(529, 18, 12, 8, Tone.new(-26, -8, -24, 20), erase_names: ["rb shrine surveillance"])
      vex = find_ev("vex")
      vex.instance_variable_set(:@trigger, 0) if vex
      ilana_s = find_ev("rb ilana")
      start_rec("clip04_gossamer_shrine")
      step_frames(14)
      walk_player([:up, :up])
      vex.turn_down if vex
      ilana_s.turn_down if ilana_s
      step_frames(34)
      stop_rec
      pf_interlude_end rescue nil

      # 6. CLIP 06: LUMEN CITY CONCOURSE BLACKOUT (Map 180) — Verified 100% open grand plaza x=43..48, y=20..26 (zero statue/lamppost/clones)!
      $game_variables[102] = 4
      $game_variables[153] = 2
      warp_to(180, 46, 26, 8, Tone.new(6, 4, 0, 0), erase_names: ["rb blackout", "rb night tone", "field medic", "rotom drone", "cheer captain"])
      find_ev("rb mina")&.tap  { |e| e.moveto(44, 24); e.turn_up }
      find_ev("rb reid")&.tap  { |e| e.moveto(45, 24); e.turn_up }
      find_ev("rb tessa")&.tap { |e| e.moveto(47, 24); e.turn_up }
      find_ev("rb mila")&.tap  { |e| e.moveto(48, 24); e.turn_up }
      rook = find_ev("rb rook")
      rook.tap { |e| e.moveto(46, 20); e.turn_down } if rook
      step_frames(12)
      start_rec("clip06_lumen_blackout")
      step_frames(14)
      walk_player([:up, :up])
      # Breaker Snap 1!
      $game_screen.start_flash(Color.new(255, 255, 255, 225), 6)
      $game_screen.start_tone_change(Tone.new(-50, -50, -38, 20), 6)
      step_frames(20)
      # Breaker Snap 2 — full blackout blue + rain + screen shake + Rook charging down open plaza!
      $game_screen.start_flash(Color.new(200, 235, 255, 220), 6)
      $game_screen.start_tone_change(Tone.new(-82, -82, -60, 28), 8)
      $game_screen.start_shake(5, 8, 18)
      $game_screen.weather(:Rain, 7, 10)
      if rook
        3.times do
          rook.move_down
          step_frames(14)
        end
      end
      step_frames(32)
      stop_rec

      # 7. CLIP 10_OW: PLATE VAULT 952 STANDOFF (Map 952) — Clean symmetrical side-by-side advance on wide white stairs (x=11 & x=13, y=12->11)!
      $game_variables[102] = 4
      $game_variables[153] = 3
      warp_to(952, 13, 12, 8, Tone.new(-12, -16, 16, 28), erase_names: ["rb plate vault"])
      rook_v = find_ev("rb rook")
      if rook_v
        rook_v.moveto(11, 12)
        rook_v.turn_up
      end
      step_frames(12)
      start_rec("clip10_vault_ow")
      step_frames(12)
      # Both step forward symmetrically onto y=11 directly facing Ilana (12,9), Gardevoir (11,9), and Vex (13,10)!
      $game_player.move_up
      rook_v.move_up if rook_v
      while $game_player.moving?
        Graphics.update
        $scene.miniupdate
      end
      $game_player.turn_up
      rook_v.turn_up if rook_v
      step_frames(16)
      # Crisp electric white-cyan vault surge (never muddy yellow-brown!)
      $game_screen.start_flash(Color.new(235, 248, 255, 175), 8)
      $game_screen.start_shake(4, 7, 12)
      step_frames(34)
      stop_rec

      # 8. CLIP 11A: REID SWEPT IN THE SQUARE (Map 180) — Open plaza y=20..26, dark rain settled on f0, Ilana strides calmly past Reid & Mina!
      $game_variables[102] = 4
      $game_variables[153] = 3
      pf_choose(:ch4_lumen_split, :rush_vault) rescue nil
      pfm_set(:rb_ch4_vault) rescue nil
      warp_to(180, 46, 26, 8, Tone.new(-82, -82, -60, 28), weather: [:Rain, 8], erase_names: ["rb reid swept", "rb night tone", "field medic", "rotom drone", "cheer captain"])
      find_ev("rb mina")&.tap { |e| e.moveto(44, 23); e.turn_right }
      find_ev("rb reid")&.tap { |e| e.moveto(45, 23); e.turn_right }
      ilana_sq = find_ev("rb ilana")
      ilana_sq.tap { |e| e.moveto(46, 20); e.turn_down } if ilana_sq
      # Pre-settle rain & blackout tone completely before frame 0!
      step_frames(30)
      start_rec("clip11a_reid_square")
      walk_player([:up])
      $game_screen.start_flash(Color.new(255, 70, 80, 195), 8)
      step_frames(16)
      $game_screen.start_flash(Color.new(255, 70, 80, 195), 8)
      if ilana_sq
        4.times do
          ilana_sq.move_down
          step_frames(14)
        end
      end
      step_frames(24)
      stop_rec

      # 9. CLIP 11B: MORNING AFTER — ORIN, TESSA, MILA & ROMAN ON OPEN PLAZA y=20..25 (visible from f0, continuous motion!)
      $game_variables[102] = 4
      $game_variables[153] = 3
      pfm_set(:rb_ch4_night_over) rescue nil
      pfm_set(:rb_ch4_reid_bench) rescue nil
      warp_to(180, 46, 25, 8, Tone.new(6, 2, -8, 0), weather: [:None, 0], erase_names: ["rb morning after", "rb dark doors", "field medic", "rotom drone", "cheer captain", "rb reid", "rb mina", "rb ilana"])
      orin_m  = find_ev("rb orin")
      roman_m = find_ev("rb roman")
      tessa_m = find_ev("rb tessa")
      mila_m  = find_ev("rb mila")
      if orin_m
        orin_m.instance_variable_set(:@opacity, 255)
        orin_m.moveto(46, 20)
        orin_m.turn_down
      end
      tessa_m.tap { |e| e.moveto(45, 24); e.turn_up } if tessa_m
      mila_m.tap  { |e| e.moveto(47, 24); e.turn_up } if mila_m
      roman_m.tap { |e| e.moveto(50, 22); e.turn_left } if roman_m
      # Pre-tick opacity & lighting so ZERO frame-1 pop-in occurs!
      step_frames(14)
      start_rec("clip11b_morning_orin")
      step_frames(8)
      # Continuous multi-actor motion from start through end!
      if orin_m
        orin_m.move_down
        roman_m.move_left if roman_m
        step_frames(16)
      end
      $game_player.move_up
      orin_m.move_down if orin_m
      roman_m.move_left if roman_m
      while $game_player.moving?
        Graphics.update
        $scene.miniupdate
      end
      if orin_m
        orin_m.move_down
        roman_m.move_left if roman_m
        step_frames(16)
      end
      tessa_m.turn_up if tessa_m
      step_frames(18)
      stop_rec

      log("=== OVERWORLD BATCH v4 DONE ===")
    end

    def run_vault_tag_only
      log("=== VAULT TAG BATTLE START ===")
      $game_switches[195] = true
      silence_ui!
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 0
      Prismfall.record_starter(:CHARMANDER) rescue nil
      $player.badges = Array.new(18) { true }
      Prismfall::LevelCap.unlock_finale! rescue nil
      warp_to(952, 12, 13, 8, Tone.new(-12, -16, 16, 28), erase_names: ["rb plate vault"])
      $player.party = [
        make_mon(:CHARIZARD, 44, [:FLAMETHROWER, :AIRSLASH]),
        make_mon(:STOUTLAND, 44, [:CRUNCH, :PLAYROUGH])
      ]
      run_one_battle("clip10_ebdx_vault_tag", turns: 2) do
        pbRegisterPartner(:LEADER_ROOK, "Rook", 61)
        setBattleRule("field", :NEON_GRID)
        setBattleRule("canLose")
        TrainerBattle.start(:FIXER_ILANA, "Ilana", 1, :FIXER_VEX, "Vex", 2)
      end
      log("=== VAULT TAG BATTLE DONE ===")
    end

    def run_one_battle(name, turns: 2)
      log("BATTLE_START #{name}")
      self.turn_limit = turns
      self.auto_battle = true
      start_rec(name)
      begin
        yield
      rescue Exception => e
        raise if e.is_a?(SystemExit)
        log("BATTLE_ERR #{name}: #{e.class}: #{e.message}\n" + (e.backtrace || []).first(12).join("\n"))
      ensure
        self.auto_battle = false
        stop_rec
        $game_temp.clear_battle_rules rescue nil
        pbDeregisterPartner rescue nil
      end
    end

    def run
      Dir.mkdir(OUT_ROOT) unless Dir.exist?(OUT_ROOT)
      File.write("#{OUT_ROOT}/capture.log", "TRAILER_CAP_BOOT mode=#{ENV['CAP_MODE']}\n")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      $player.name = "Avery"
      enable_vclock
      step_frames(15)

      mode = ENV["CAP_MODE"] || "overworld"
      run_overworld_batch if mode == "overworld" || mode == "all"
      run_vault_tag_only  if mode == "vault_tag"
      log("ALL_COMPLETE")
    rescue Exception => e
      raise if e.is_a?(SystemExit)
      log("FATAL #{e.class}: #{e.message}\n" + (e.backtrace || []).first(20).join("\n"))
    ensure
      Kernel.exit!(0)
    end
  end
end

module Graphics
  class << self
    alias _tc_orig_update update unless method_defined?(:_tc_orig_update)
    def update
      _tc_orig_update
      TrailerCap.tick
    end
  end
end

module System
  class << self
    alias _tc_orig_uptime uptime unless method_defined?(:_tc_orig_uptime)
    def uptime
      return TrailerCap.virtual_uptime if TrailerCap.vclock
      _tc_orig_uptime
    end
  end
end

module Input
  class << self
    alias _tc_orig_trigger? trigger? unless method_defined?(:_tc_orig_trigger?)
    def trigger?(button)
      if TrailerCap.auto_battle && button == Input::USE && (TrailerCap.gframe % 18 == 0)
        return true
      end
      _tc_orig_trigger?(button)
    end
  end
end

module BattleCreationHelperMethods
  class << self
    alias _tc_orig_prep prepare_battle unless method_defined?(:_tc_orig_prep)
    def prepare_battle(battle)
      _tc_orig_prep(battle)
      battle.controlPlayer = true if TrailerCap.auto_battle
    end
  end
end

class Battle
  alias _tc_orig_cmd pbCommandPhase unless method_defined?(:_tc_orig_cmd)
  def pbCommandPhase
    if TrailerCap.auto_battle && @turnCount >= TrailerCap.turn_limit
      @decision = 3
      return
    end
    _tc_orig_cmd
  end
end

class Scene_TrailerCap
  def main; TrailerCap.run; end
end

alias _tc_orig_title pbCallTitle unless defined?(_tc_orig_title)
def pbCallTitle
  return Scene_TrailerCap.new
end
