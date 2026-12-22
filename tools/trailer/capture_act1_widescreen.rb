#===============================================================================
# Pokémon Prismfall — True 640x360 (16:9 Widescreen) Live Engine Cinematography v2
# Fixes ALL systemic widescreen bugs (@@viewport0/1/2/3 = 640x360, SCREEN_CENTER_X/Y,
# strict camera bounds clamping, WarmLights blackout/daylight toggle, official fogs
# & :Blizzard weather) and captures 12 full-length (3.0-4.5s @ 30fps) Act I scenes.
#===============================================================================
Object.send(:public, :pbShowCommands) rescue nil

if defined?(Settings)
  Settings.send(:remove_const, :SCREEN_WIDTH)  if Settings.const_defined?(:SCREEN_WIDTH)
  Settings.send(:remove_const, :SCREEN_HEIGHT) if Settings.const_defined?(:SCREEN_HEIGHT)
  Settings::SCREEN_WIDTH  = 640
  Settings::SCREEN_HEIGHT = 360
end

module Audio
  class << self
    %w[bgm_play bgm_stop bgm_fade bgs_play bgs_stop bgs_fade me_play me_stop me_fade se_play se_stop].each do |m|
      define_method(m) { |*_args| nil }
    end
    def bgm_pos; 0; end
    def bgs_pos; 0; end
  end
end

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

$wc_light_scale  = nil
$wc_clamp_camera = false
$wc_lock_cam_x   = nil
$wc_lock_cam_y   = nil
$wc_min_tile_x   = nil

module WideCap
  OUT_ROOT = "/tmp/pf_wide_clips"
  @rec_dir = nil
  @gframe  = 0
  @shot    = 0
  @every   = 2   # 60fps virtual clock -> crisp 30fps
  @vbase   = nil
  @vframe  = 0
  @vclock  = false
  @hooks_installed = false

  class << self
    attr_accessor :vclock, :gframe

    def log(msg)
      Dir.mkdir(OUT_ROOT) unless Dir.exist?(OUT_ROOT)
      File.open("#{OUT_ROOT}/capture.log", "a") { |f| f.puts(msg) }
    end

    def install_runtime_hooks!
      return if @hooks_installed
      @hooks_installed = true

      if defined?(Game_Player) && defined?(Game_Map)
        Game_Player.send(:remove_const, :SCREEN_CENTER_X) if Game_Player.const_defined?(:SCREEN_CENTER_X)
        Game_Player.send(:remove_const, :SCREEN_CENTER_Y) if Game_Player.const_defined?(:SCREEN_CENTER_Y)
        Game_Player.const_set(:SCREEN_CENTER_X, ((640 / 2) - (Game_Map::TILE_WIDTH / 2)) * Game_Map::X_SUBPIXELS)
        Game_Player.const_set(:SCREEN_CENTER_Y, ((360 / 2) - (Game_Map::TILE_HEIGHT / 2)) * Game_Map::Y_SUBPIXELS)
      end

      if defined?(Prismfall::WarmLights)
        Prismfall::WarmLights.singleton_class.prepend(Module.new do
          def intensity_factor(map)
            return $wc_light_scale.to_f unless $wc_light_scale.nil?
            super(map)
          end
        end)
      end

      if defined?(Game_Map)
        Game_Map.prepend(Module.new do
          def display_x=(value)
            if self == $game_map
              v = $wc_lock_cam_x.nil? ? value : $wc_lock_cam_x
              if $wc_clamp_camera
                min_x = ($wc_min_tile_x || 0.0) * Game_Map::REAL_RES_X
                max_x = [(self.width - (Graphics.width.to_f / Game_Map::TILE_WIDTH)) * Game_Map::REAL_RES_X, min_x].max
                v = [min_x, [v, max_x].min].max
              end
              super(v.round)
            else
              super(value)
            end
          end

          def display_y=(value)
            if self == $game_map
              v = $wc_lock_cam_y.nil? ? value : $wc_lock_cam_y
              if $wc_clamp_camera
                max_y = [(self.height - (Graphics.height.to_f / Game_Map::TILE_HEIGHT)) * Game_Map::REAL_RES_Y, 0].max
                v = [0, [v, max_y].min].max
              end
              super(v.round)
            else
              super(value)
            end
          end
        end)
      end
      $wc_clamp_camera = true
    end

    def fix_all_viewports!
      w = Graphics.width
      h = Graphics.height
      if defined?(Spriteset_Map)
        [:@@viewport0, :@@viewport1, :@@viewport1a, :@@viewport3].each do |cv|
          if Spriteset_Map.class_variable_defined?(cv)
            vp = Spriteset_Map.class_variable_get(cv)
            vp.rect.set(0, 0, w, h) if vp && !vp.disposed?
          end
        end
      end
      if defined?(Spriteset_Global)
        [:@@viewport2].each do |cv|
          if Spriteset_Global.class_variable_defined?(cv)
            vp = Spriteset_Global.class_variable_get(cv)
            vp.rect.set(0, 0, w, h) if vp && !vp.disposed?
          end
        end
      end
      if $scene && $scene.respond_to?(:spritesetGlobal) && $scene.spritesetGlobal
        sg = $scene.spritesetGlobal
        sg.instance_variables.each do |iv|
          obj = sg.instance_variable_get(iv)
          if obj.is_a?(Viewport) && !obj.disposed?
            obj.rect.set(0, 0, w, h)
          elsif obj && obj.instance_variable_defined?(:@viewport)
            vp = obj.instance_variable_get(:@viewport)
            vp.rect.set(0, 0, w, h) if vp.is_a?(Viewport) && !vp.disposed?
          end
        end
      end
    rescue Exception
      nil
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
      fix_all_viewports! if @hooks_installed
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

    def lock_cam_center(tile_x, tile_y)
      dx = (tile_x - 9.5) * Game_Map::REAL_RES_X
      dy = (tile_y - 5.125) * Game_Map::REAL_RES_Y
      $wc_lock_cam_x = dx.round
      $wc_lock_cam_y = dy.round
      $game_map.display_x = $wc_lock_cam_x
      $game_map.display_y = $wc_lock_cam_y
    end

    def unlock_cam!
      $wc_lock_cam_x = nil
      $wc_lock_cam_y = nil
      $wc_min_tile_x = nil
    end

    def pan_cam_step(start_tx, start_ty, end_tx, end_ty, total_frames)
      total_frames.times do |i|
        t = (i + 1).to_f / total_frames.to_f
        tx = start_tx + (end_tx - start_tx) * t
        ty = start_ty + (end_ty - start_ty) * t
        lock_cam_center(tx, ty)
        Graphics.update
        $scene.miniupdate if $scene && $scene.respond_to?(:miniupdate)
      end
    end

    def set_fog(name, opacity: 140, sx: -2, sy: 1, blend: 0, zoom: 100)
      $game_map.instance_variable_set(:@fog_name, name.to_s)
      $game_map.instance_variable_set(:@fog_hue, 0)
      $game_map.instance_variable_set(:@fog_opacity, opacity)
      $game_map.instance_variable_set(:@fog_sx, sx)
      $game_map.instance_variable_set(:@fog_sy, sy)
      $game_map.instance_variable_set(:@fog_blend_type, blend)
      $game_map.instance_variable_set(:@fog_zoom, zoom)
    end

    def clear_fog!
      set_fog("", opacity: 0, sx: 0, sy: 0)
    end

    def silence_ui!
      Prismfall::QuestPinHUD.pinned = false if defined?(Prismfall::QuestPinHUD)
      if defined?(Prismfall::MainQuest)
        Prismfall::MainQuest.define_singleton_method(:banner_blocked?) { true }
        Prismfall::MainQuest.dispose_banner rescue nil
      end
    end

    def warp_to(map_id, x, y, dir = 8, tone = Tone.new(0, 0, 0, 0), weather: [:None, 0], lights: nil, erase_names: [])
      unlock_cam!
      $wc_light_scale = lights
      $game_player.opacity = 255
      $game_player.through = false
      $game_temp.player_new_map_id    = map_id
      $game_temp.player_new_x         = x
      $game_temp.player_new_y         = y
      $game_temp.player_new_direction = dir
      $scene.transfer_player(false)
      $game_map.need_refresh = true
      $game_map.refresh
      clear_fog!
      $game_map.events.each_value do |ev|
        ev.clear_starting if ev.respond_to?(:clear_starting)
        nm = ev.name.to_s.downcase
        if erase_names.any? { |k| nm.include?(k.downcase) }
          ev.erase
          next
        end
        if ev.character_name.to_s.empty? && ev.trigger && ev.trigger >= 1
          ev.erase
        elsif ev.trigger == 3 || ev.trigger == 4
          ev.instance_variable_set(:@trigger, 0)
        end
      end
      $game_system.map_interpreter.clear if $game_system && $game_system.map_interpreter
      $game_screen.start_tone_change(tone, 0)
      $game_screen.weather(weather[0], weather[1], 0)
      fix_all_viewports!
      silence_ui!
      vis = $game_map.events.values.select { |e| !e.instance_variable_get(:@erased) && !e.character_name.to_s.empty? && e.name.to_s.start_with?("RB ") }
      log("WARP map=#{map_id} pos=(#{x},#{y}) size=#{Graphics.width}x#{Graphics.height} rb=#{vis.map { |e| "#{e.name}@(#{e.x},#{e.y})" }.join(', ')}")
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

    def walk_player(dirs)
      dirs.each do |d|
        case d
        when :up    then $game_player.move_up
        when :down  then $game_player.move_down
        when :left  then $game_player.move_left
        when :right then $game_player.move_right
        end
        guard = 0
        while $game_player.moving? && guard < 45
          guard += 1
          Graphics.update
          $scene.miniupdate
        end
      end
    end

    def want_clip?(name)
      only = ENV["ONLY_CLIPS"].to_s.strip
      return true if only.empty?
      only.split(",").map(&:strip).include?(name)
    end

    def run
      Dir.mkdir(OUT_ROOT) unless Dir.exist?(OUT_ROOT)
      File.write("#{OUT_ROOT}/capture.log", "WIDE_CAP_V3_START ONLY=#{ENV['ONLY_CLIPS']}\n")
      install_runtime_hooks!
      Graphics.resize_screen(640, 360)
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      fix_all_viewports!
      $player.name = "Avery"
      $game_switches[195] = true
      silence_ui!
      enable_vclock
      step_frames(12)

      # 1. w01_dovetail (LOCKED 9/10)
      if want_clip?("w01_dovetail")
        $game_variables[101] = 1; $game_variables[102] = 1; $game_variables[150] = 1
        warp_to(109, 16, 10, 4, Tone.new(10, 6, -4, 0), lights: 0.85, erase_names: ["rb opening", "aurelian", "seasick"])
        edda = find_ev("edda")
        if edda
          edda.moveto(10, 9)
          edda.turn_right
        end
        $wc_min_tile_x = 3.5
        lock_cam_center(14.2, 10.0)
        step_frames(10)
        start_rec("w01_dovetail")
        pan_cam_step(14.2, 10.0, 13.6, 10.0, 24)
        walk_player([:left, :left, :left, :left, :left])
        $game_player.turn_up
        edda.turn_down if edda
        pan_cam_step(13.6, 10.0, 13.1, 9.8, 76)
        stop_rec
      end

      # 2. w02_ferrow_pier (Fixed connected-map superimposition -> genuine sunlit Ferrow wooden pier!)
      if want_clip?("w02_ferrow_pier")
        $game_variables[102] = 1; $game_variables[150] = 3
        warp_to(100, 34, 55, 8, Tone.new(6, 4, -4, 0), lights: 0.0, erase_names: [
          "rb pier arrival", "rb pier steps", "lantern rope", "boy (pier)", "boy's mother",
          "woman with crate", "rb harbor guide", "captain edda", "aurelian", "odo"
        ])
        lock_cam_center(34.0, 53.6)
        step_frames(10)
        start_rec("w02_ferrow_pier")
        pan_cam_step(34.0, 53.6, 34.0, 53.0, 22)
        walk_player([:up, :up, :up, :up])
        find_ev("rb reid")&.turn_down
        find_ev("rb mina")&.turn_down
        pan_cam_step(34.0, 53.0, 34.0, 52.2, 92)
        stop_rec
      end

      # 3. w03_saltmere_orin (LOCKED 9/10)
      if want_clip?("w03_saltmere_orin")
        $game_variables[102] = 1; $game_variables[150] = 5
        warp_to(146, 44, 13, 8, Tone.new(12, 6, -10, 0), lights: 0.0, erase_names: ["rb orin on the harbour", "packet skipper"])
        orin = find_ev("rb orin")
        if orin
          orin.moveto(45, 8)
          orin.turn_down
        end
        lock_cam_center(42.5, 11.2)
        step_frames(10)
        start_rec("w03_saltmere_orin")
        pan_cam_step(42.5, 11.2, 42.3, 10.6, 20)
        walk_player([:up, :up, :up, :right])
        $game_player.turn_up
        orin.turn_down if orin
        pan_cam_step(42.3, 10.6, 42.1, 10.0, 94)
        stop_rec
      end

      # 4. w04_frostwick_blizzard (True deep storm-blue overcast + driving :Blizzard + zero floating glow blobs!)
      if want_clip?("w04_frostwick_blizzard")
        $game_variables[102] = 3; $game_variables[152] = 0
        warp_to(570, 36, 26, 6, Tone.new(-78, -64, -18, 28), weather: [:Blizzard, 9], lights: 0.0, erase_names: ["rb hail on the pass", "forester"])
        mila = find_ev("rb mila")
        if mila
          mila.moveto(43, 26)
          mila.turn_left
        end
        lock_cam_center(38.5, 25.5)
        step_frames(36)
        start_rec("w04_frostwick_blizzard")
        pan_cam_step(38.5, 25.5, 39.0, 25.5, 16)
        walk_player([:right, :right, :right, :right, :right, :right])
        mila.turn_left if mila
        pan_cam_step(39.0, 25.5, 40.0, 25.5, 68)
        stop_rec
      end

      # 5. w05_ebbmouth_fog (Fixed connected-map shards! Crisp drifting sea-mist over real Ebbmouth harbor!)
      if want_clip?("w05_ebbmouth_fog")
        $game_variables[102] = 3; $game_variables[152] = 2
        warp_to(160, 24, 42, 6, Tone.new(-36, -24, -10, 26), weather: [:None, 0], lights: 0.0, erase_names: ["rb pier dispute", "meridian", "grant kiosk"])
        set_fog("prismfall_seamist", opacity: 92, sx: -3, sy: 1, blend: 0, zoom: 100)
        find_ev("rb northern factor")&.tap { |e| e.moveto(28, 41); e.turn_right }
        find_ev("rb ebbmouth skipper")&.tap { |e| e.moveto(28, 43); e.turn_right }
        find_ev("rb marisol")&.tap { |e| e.moveto(30, 42); e.turn_left }
        lock_cam_center(27.0, 42.0)
        step_frames(20)
        start_rec("w05_ebbmouth_fog")
        pan_cam_step(27.0, 42.0, 27.5, 42.0, 18)
        walk_player([:right, :right, :right])
        find_ev("rb marisol")&.turn_left
        pan_cam_step(27.5, 42.0, 28.2, 42.0, 108)
        stop_rec
      end

      # 6. w06_gossamer_shrine (LOCKED 9/10)
      if want_clip?("w06_gossamer_shrine")
        $game_variables[102] = 2; $game_variables[151] = 3
        pf_interlude_start(6) rescue nil
        warp_to(529, 18, 13, 8, Tone.new(-42, -20, -34, 24), lights: 0.6, erase_names: ["rb shrine surveillance"])
        set_fog("prismfall_spores", opacity: 90, sx: -1, sy: 1, blend: 1, zoom: 100)
        vex = find_ev("vex")
        if vex
          vex.instance_variable_set(:@trigger, 0)
          vex.moveto(20, 9)
          vex.turn_left
        end
        ilana_s = find_ev("rb ilana")
        ilana_s.tap { |e| e.moveto(17, 8); e.turn_up } if ilana_s
        lock_cam_center(17.5, 9.5)
        step_frames(18)
        start_rec("w06_gossamer_shrine")
        pan_cam_step(17.5, 9.5, 17.5, 9.2, 18)
        walk_player([:up, :up, :up])
        step_frames(18)
        ilana_s.turn_down if ilana_s
        if vex
          vex.move_left
          step_frames(16)
          vex.turn_down
        end
        pan_cam_step(17.5, 9.2, 17.5, 8.8, 76)
        stop_rec
        pf_interlude_end rescue nil
      end

      # 7. w07_lumen_blackout (LOCKED 8.5/10)
      if want_clip?("w07_lumen_blackout")
        $game_variables[102] = 4; $game_variables[153] = 2
        warp_to(180, 46, 26, 8, Tone.new(4, 2, -2, 0), lights: 1.0, erase_names: ["rb blackout", "rb night tone", "field medic", "rotom drone", "cheer captain"])
        find_ev("rb mina")&.tap  { |e| e.moveto(44, 24); e.turn_up }
        find_ev("rb reid")&.tap  { |e| e.moveto(45, 24); e.turn_up }
        find_ev("rb tessa")&.tap { |e| e.moveto(47, 24); e.turn_up }
        find_ev("rb mila")&.tap  { |e| e.moveto(48, 24); e.turn_up }
        rook = find_ev("rb rook")
        rook.tap { |e| e.moveto(46, 19); e.turn_down } if rook
        lock_cam_center(46.0, 23.0)
        step_frames(16)
        start_rec("w07_lumen_blackout")
        step_frames(20)
        walk_player([:up])
        step_frames(16)
        $wc_light_scale = 0.25
        $game_screen.start_flash(Color.new(255, 255, 255, 220), 6)
        $game_screen.start_tone_change(Tone.new(-30, -28, -18, 14), 6)
        step_frames(26)
        $wc_light_scale = 0.0
        $game_screen.start_flash(Color.new(195, 235, 255, 225), 6)
        $game_screen.start_tone_change(Tone.new(-54, -50, -28, 22), 8)
        $game_screen.start_shake(5, 8, 20)
        $game_screen.weather(:Rain, 7, 6)
        if rook
          4.times do
            rook.move_down
            step_frames(15)
          end
        end
        step_frames(52)
        stop_rec
      end

      # 8. w08_vault_standoff (LOCKED 10/10 MONEY SHOT!)
      if want_clip?("w08_vault_standoff")
        $game_variables[102] = 4; $game_variables[153] = 3
        warp_to(952, 13, 13, 8, Tone.new(-10, -14, 14, 24), lights: 0.8, erase_names: ["rb plate vault"])
        find_ev("rb gardevoir")&.tap { |e| e.moveto(11, 9); e.turn_down }
        find_ev("rb ilana")&.tap     { |e| e.moveto(12, 9); e.turn_down }
        find_ev("rb vex")&.tap       { |e| e.moveto(13, 9); e.turn_down }
        rook_v = find_ev("rb rook")
        rook_v.tap { |e| e.moveto(11, 13); e.turn_up } if rook_v
        lock_cam_center(12.0, 10.6)
        step_frames(14)
        start_rec("w08_vault_standoff")
        pan_cam_step(12.0, 10.6, 12.0, 10.2, 24)
        2.times do
          $game_player.move_up
          rook_v.move_up if rook_v
          guard = 0
          while $game_player.moving? && guard < 45
            guard += 1
            Graphics.update
            $scene.miniupdate
          end
          step_frames(8)
        end
        $game_player.turn_up
        rook_v.turn_up if rook_v
        step_frames(22)
        $game_screen.start_flash(Color.new(225, 246, 255, 190), 10)
        $game_screen.start_shake(4, 7, 14)
        pan_cam_step(12.0, 10.2, 12.0, 9.7, 82)
        stop_rec
      end

      # 9. w09_reid_rain (Lifted +12 RGB so brick planters & Ilana read cleanly in midnight rain!)
      if want_clip?("w09_reid_rain")
        $game_variables[102] = 4; $game_variables[153] = 3
        pf_choose(:ch4_lumen_split, :rush_vault) rescue nil
        pfm_set(:rb_ch4_vault) rescue nil
        warp_to(180, 46, 25, 8, Tone.new(-40, -36, -18, 18), weather: [:Rain, 8], lights: 0.0, erase_names: ["rb reid swept", "rb night tone", "field medic", "rotom drone", "cheer captain"])
        $game_player.opacity = 0
        $game_player.through = true
        $game_player.moveto(41, 20)
        find_ev("rb mina")&.tap { |e| e.moveto(44, 23); e.turn_right }
        find_ev("rb reid")&.tap { |e| e.moveto(45, 23); e.turn_right }
        ilana_sq = find_ev("rb ilana")
        ilana_sq.tap { |e| e.moveto(47, 19); e.turn_down; e.through = true } if ilana_sq
        lock_cam_center(46.0, 23.0)
        step_frames(36)
        start_rec("w09_reid_rain")
        step_frames(18)
        $game_screen.start_flash(Color.new(255, 58, 72, 195), 8)
        step_frames(26)
        $game_screen.start_flash(Color.new(255, 58, 72, 195), 8)
        step_frames(14)
        if ilana_sq
          6.times do
            ilana_sq.move_down
            step_frames(16)
          end
        end
        step_frames(38)
        stop_rec
        $game_player.through = false
        $game_player.opacity = 255
      end

      # 10. w10_reid_bench (Panned +1.5E, -1.2N so Map 182's 16px left & 8px bottom interior borders are 100% OFF-SCREEN!)
      if want_clip?("w10_reid_bench")
        $game_variables[102] = 4; $game_variables[153] = 3
        pfm_set(:rb_ch4_night_over) rescue nil
        warp_to(182, 11, 12, 4, Tone.new(-36, -30, -10, 26), lights: 0.35, erase_names: ["rb morning in the center", "commuter", "kaito"])
        find_ev("rb reid")&.tap { |e| e.through = true; e.moveto(3, 11); e.turn_down }
        find_ev("rb mina")&.tap { |e| e.through = true; e.moveto(5, 11); e.turn_down }
        lock_cam_center(11.0, 9.8)
        step_frames(14)
        start_rec("w10_reid_bench")
        step_frames(24)
        walk_player([:left, :left, :left, :left, :left])
        $game_player.turn_left
        step_frames(88)
        stop_rec
      end

      # 11. w11_morning_orin (Fixed Roman off streetlamp -> (49,21)-(48,21) & Mila out of hedge planter -> (47,24)!)
      if want_clip?("w11_morning_orin")
        $game_variables[102] = 4; $game_variables[153] = 3
        pfm_set(:rb_ch4_night_over) rescue nil
        pfm_set(:rb_ch4_reid_bench) rescue nil
        warp_to(180, 46, 25, 8, Tone.new(8, 4, -6, 0), weather: [:None, 0], lights: 0.0, erase_names: [
          "rb morning after", "rb dark doors", "field medic", "rotom drone", "cheer captain",
          "rb reid", "rb mina", "rb ilana"
        ])
        orin_m  = find_ev("rb orin")
        roman_m = find_ev("rb roman")
        tessa_m = find_ev("rb tessa")
        mila_m  = find_ev("rb mila")
        if orin_m
          orin_m.instance_variable_set(:@opacity, 255)
          orin_m.moveto(46, 18)
          orin_m.turn_down
        end
        tessa_m.tap { |e| e.moveto(44, 24); e.turn_up } if tessa_m
        mila_m.tap  { |e| e.moveto(47, 24); e.turn_up } if mila_m
        roman_m.tap { |e| e.moveto(49, 21); e.turn_left } if roman_m
        lock_cam_center(46.0, 23.0)
        step_frames(16)
        start_rec("w11_morning_orin")
        step_frames(14)
        4.times do |k|
          orin_m.move_down if orin_m
          roman_m.move_left if roman_m && k == 1
          step_frames(16)
        end
        if tessa_m
          tessa_m.move_up
          step_frames(16)
          tessa_m.turn_right
        end
        step_frames(94)
        stop_rec
      end

      # 12. w12_dusk_coast (Fixed connected-map bleed! Genuine Ferrow twilight headland & wide rippling ocean!)
      if want_clip?("w12_dusk_coast")
        $game_variables[102] = 1; $game_variables[150] = 3
        warp_to(100, 12, 51, 2, Tone.new(-58, -46, -10, 20), lights: 0.85, erase_names: [
          "rb pier arrival", "rb pier steps", "harbor guide", "wingull", "nickit", "rb reid", "rb mina", "odo", "lantern rope"
        ])
        $game_player.opacity = 0
        lock_cam_center(11.5, 51.2)
        step_frames(14)
        start_rec("w12_dusk_coast")
        pan_cam_step(11.5, 51.2, 13.0, 51.2, 270)
        stop_rec
        $game_player.opacity = 255
      end

      # 13. w14_ferrow_glide (Map 100 — Pure sweeping sunlit waterfront glide, ZERO robotic player walking!)
      if want_clip?("w14_ferrow_glide")
        $game_variables[102] = 1; $game_variables[150] = 3
        warp_to(100, 34, 52, 8, Tone.new(6, 4, -4, 0), lights: 0.0, erase_names: [
          "rb pier arrival", "rb pier steps", "lantern rope", "boy (pier)", "boy's mother",
          "woman with crate", "rb harbor guide", "captain edda", "aurelian", "odo"
        ])
        $game_player.opacity = 0
        find_ev("rb reid")&.turn_down
        find_ev("rb mina")&.turn_down
        lock_cam_center(31.0, 52.8)
        step_frames(12)
        start_rec("w14_ferrow_glide")
        pan_cam_step(31.0, 52.8, 35.2, 51.6, 220) # 110f = 3.67s smooth sunlit waterfront glide!
        stop_rec
        $game_player.opacity = 255
      end

      # 14. w15_lumen_dusk_glide (Map 180 — Sweeping warm-lamp dusk glide up grand Lumen Plaza before blackout!)
      if want_clip?("w15_lumen_dusk_glide")
        $game_variables[102] = 4; $game_variables[153] = 2
        warp_to(180, 46, 24, 8, Tone.new(-16, -14, -4, 10), lights: 1.15, erase_names: [
          "rb blackout", "rb night tone", "field medic", "rotom drone", "cheer captain",
          "rb reid", "rb mina", "rb tessa", "rb mila", "rb rook"
        ])
        $game_player.opacity = 0
        lock_cam_center(46.0, 27.5)
        step_frames(14)
        start_rec("w15_lumen_dusk_glide")
        pan_cam_step(46.0, 27.5, 46.0, 21.5, 210) # 105f = 3.50s slow upward glide past glowing lamps & plaza!
        stop_rec
        $game_player.opacity = 255
      end

      log("WIDE_CAP_V3_ALL_DONE")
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
    alias _wc_orig_update update unless method_defined?(:_wc_orig_update)
    def update
      _wc_orig_update
      WideCap.tick
    end
  end
end

module System
  class << self
    alias _wc_orig_uptime uptime unless method_defined?(:_wc_orig_uptime)
    def uptime
      return WideCap.virtual_uptime if WideCap.vclock
      _wc_orig_uptime
    end
  end
end

class Scene_WideCap
  def main; WideCap.run; end
end

alias _wc_orig_title pbCallTitle unless defined?(_wc_orig_title)
def pbCallTitle; Scene_WideCap.new; end
