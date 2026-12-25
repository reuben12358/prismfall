#===============================================================================
# Pokémon Prismfall — Act I Trailer v3 BRAND-NEW 640x360 Widescreen World Captures
# Captures 10 NEVER-BEFORE-RECORDED Act I maps & story moments in true 16:9:
#   s01_harlan_zygarde   (Map 186 Crownhaven Gala Hall — Harlan & Zygarde 10%)
#   s02_larch_starters   (Map 103 Larch Research Station — Starter Poké Balls!)
#   s03_saltmere_sweep   (Map 140 Saltmere grand coastal city player-free glide)
#   s04_playhouse_stage  (Map 154 Pell Playhouse Grand Stage — Dorian's theatre)
#   s05_briarwick_sweep  (Map 120 Briarwick lush forest town player-free glide)
#   s06_loomhouse_canopy (Map 131 Loomhouse Weaving Hall — Tamsin's silk arena)
#   s07_tessa_shrine     (Map 529 Tessa POV sneaking/facing Ilana & Vex!)
#   s08_rimewood_dawn    (Map 578 Rimewood Path dawn snow ridge with Mila!)
#   s09_tidelock_pool    (Map 174 Tidelock Gym Warden's Pool — Marisol's arena)
#   s10_circuit_gym      (Map 193 Circuit Gym Switchroom — Rook's neon grid)
#===============================================================================
Object.send(:public, :pbShowCommands) rescue nil

def pbMessage(*_args); return 0; end
def pbMessageDisplay(*_args); return 0; end
def pbConfirmMessage(*_args); return false; end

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

module WideCapV3
  OUT_ROOT = "/tmp/pf_wide_v3"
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

    def silence_ui!
      Prismfall::QuestPinHUD.pinned = false if defined?(Prismfall::QuestPinHUD)
      if defined?(Prismfall::MainQuest)
        Prismfall::MainQuest.define_singleton_method(:banner_blocked?) { true }
        Prismfall::MainQuest.dispose_banner rescue nil
      end
    end

    def warp_to(map_id, x, y, dir = 8, tone = Tone.new(0, 0, 0, 0), weather: [:None, 0], lights: nil, hide_player: false, erase_names: [])
      unlock_cam!
      $wc_light_scale = lights
      $game_player.opacity = hide_player ? 0 : 255
      $game_player.through = false
      $game_temp.player_new_map_id    = map_id
      $game_temp.player_new_x         = x
      $game_temp.player_new_y         = y
      $game_temp.player_new_direction = dir
      $scene.transfer_player(false)
      $game_map.need_refresh = true
      $game_map.refresh
      $game_map.events.each_value do |ev|
        ev.clear_starting if ev.respond_to?(:clear_starting)
        nm = ev.name.to_s.downcase
        if erase_names.any? { |k| nm.include?(k.downcase) }
          ev.erase
          next
        end
        if ev.character_name.to_s.empty? && ev.trigger && ev.trigger >= 1
          ev.erase
        elsif ev.trigger && ev.trigger >= 1
          ev.instance_variable_set(:@trigger, 0)
        end
      end
      $game_system.map_interpreter.clear if $game_system && $game_system.map_interpreter
      $game_screen.start_tone_change(tone, 0)
      $game_screen.weather(weather[0], weather[1], 0)
      fix_all_viewports!
      silence_ui!
      vis = $game_map.events.values.select { |e| !e.instance_variable_get(:@erased) && !e.character_name.to_s.empty? }
      log("WARP map=#{map_id} (#{$game_map.width}x#{$game_map.height}) pos=(#{x},#{y}) vis=#{vis.first(12).map { |e| "#{e.name}@(#{e.x},#{e.y})" }.join(', ')}")
      14.times do
        Graphics.update
        $scene.miniupdate if $scene && $scene.respond_to?(:miniupdate)
      end
    end

    def want_clip?(name)
      only = ENV["ONLY_CLIPS"].to_s.strip
      return true if only.empty?
      only.split(",").map(&:strip).include?(name)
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

    def run
      Dir.mkdir(OUT_ROOT) unless Dir.exist?(OUT_ROOT)
      File.write("#{OUT_ROOT}/capture.log", "WIDE_V3_START\n")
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
      step_frames(10)

      # s01: Map 186 Crownhaven Gala Hall — Champion Harlan & Zygarde 10% backstage!
      if want_clip?("s01_harlan_zygarde")
        $game_variables[101] = 1; $game_variables[102] = 4; $game_variables[153] = 0
        warp_to(186, 20, 12, 8, Tone.new(8, 2, -10, 0), lights: 0.9, hide_player: true)
        harlan = find_ev("harlan")
        hx = harlan ? harlan.x : 20
        hy = harlan ? harlan.y : 8
        lock_cam_center(hx + 0.5, hy + 2.2)
        step_frames(10)
        start_rec("s01_harlan_zygarde")
        pan_cam_step(hx + 0.5, hy + 2.2, hx + 0.5, hy + 0.5, 96)
        $game_screen.start_flash(Color.new(80, 255, 165, 125), 10)
        pan_cam_step(hx + 0.5, hy + 0.5, hx + 0.5, hy + 0.3, 44)
        stop_rec
      end

      # s02: Map 103 Larch Research Station — Starter Poké Balls on table!
      if want_clip?("s02_larch_starters")
        $game_variables[102] = 1; $game_variables[150] = 2
        warp_to(103, 8, 12, 8, Tone.new(8, 6, -2, 0), lights: 0.2)
        larch = find_ev("larch")
        lx = larch ? larch.x : 8
        ly = larch ? larch.y : 7
        $game_player.moveto(lx, ly + 4) rescue nil
        $game_player.turn_up
        lock_cam_center(lx, ly + 1.5)
        step_frames(10)
        start_rec("s02_larch_starters")
        pan_cam_step(lx, ly + 1.8, lx, ly + 0.8, 30)
        walk_player([:up, :up])
        pan_cam_step(lx, ly + 0.8, lx, ly + 0.4, 70)
        stop_rec
      end

      # s03: Map 140 Saltmere grand coastal city — sweeping player-free camera glide!
      if want_clip?("s03_saltmere_sweep")
        $game_variables[102] = 1; $game_variables[150] = 6
        warp_to(140, 36, 36, 8, Tone.new(8, 4, -6, 0), lights: 0.0, hide_player: true)
        cx = [$game_map.width / 2.0, 28.0].min
        cy = [$game_map.height / 2.0, 36.0].min
        lock_cam_center(cx - 4.0, cy + 3.0)
        step_frames(10)
        start_rec("s03_saltmere_sweep")
        pan_cam_step(cx - 4.0, cy + 3.0, cx + 4.0, cy - 2.0, 120)
        stop_rec
      end

      # s04: Map 154 Pell Playhouse Grand Stage — Dorian's theatrical arena!
      if want_clip?("s04_playhouse_stage")
        $game_variables[102] = 1; $game_variables[150] = 8
        warp_to(154, 15, 16, 8, Tone.new(10, 4, -6, 0), lights: 0.9, hide_player: true)
        dorian = find_ev("dorian")
        dx = dorian ? dorian.x : ($game_map.width / 2)
        dy = dorian ? dorian.y : ($game_map.height / 2 - 2)
        lock_cam_center(dx, dy + 3.2)
        step_frames(10)
        start_rec("s04_playhouse_stage")
        pan_cam_step(dx, dy + 3.2, dx, dy + 0.4, 110)
        stop_rec
      end

      # s05: Map 120 Briarwick lush forest town — sweeping player-free camera glide!
      $game_variables[102] = 2; $game_variables[151] = 1
      warp_to(120, 32, 24, 8, Tone.new(4, 8, -4, 0), lights: 0.0, hide_player: true)
      bx = [$game_map.width / 2.0, 34.0].min
      by = [$game_map.height / 2.0, 24.0].min
      lock_cam_center(bx - 4.5, by + 3.5)
      step_frames(10)
      start_rec("s05_briarwick_sweep")
      pan_cam_step(bx - 4.5, by + 3.5, bx + 3.5, by - 2.5, 120)
      stop_rec

      # s06: Map 131 Loomhouse Weaving Hall — Tamsin's glowing silk arena!
      $game_variables[102] = 2; $game_variables[151] = 4
      warp_to(131, 12, 14, 8, Tone.new(-8, 4, -4, 6), lights: 0.8, hide_player: true)
      tamsin = find_ev("tamsin")
      tx = tamsin ? tamsin.x : ($game_map.width / 2)
      ty = tamsin ? tamsin.y : 10
      lock_cam_center(tx, ty + 3.5)
      step_frames(10)
      start_rec("s06_loomhouse_canopy")
      pan_cam_step(tx, ty + 3.5, tx, ty + 0.5, 110)
      stop_rec

      # s07: Map 529 Tessa POV — Gossamer Woodland Shrine confronting Ilana & Vex!
      $game_variables[102] = 2; $game_variables[151] = 3
      pf_interlude_start(6) rescue nil
      warp_to(529, 18, 12, 8, Tone.new(-24, -6, -18, 18), lights: 0.7, erase_names: ["rb shrine surveillance"])
      vex = find_ev("vex")
      ilana = find_ev("ilana")
      lock_cam_center(18.0, 10.5)
      step_frames(10)
      start_rec("s07_tessa_shrine")
      pan_cam_step(18.0, 10.8, 18.0, 9.6, 28)
      walk_player([:up, :up])
      vex.turn_down if vex
      ilana.turn_down if ilana
      pan_cam_step(18.0, 9.6, 18.0, 8.8, 66)
      stop_rec
      pf_interlude_end rescue nil

      # s08: Map 578 Rimewood Path — Dawn snow ridge with Mila!
      $game_variables[102] = 3; $game_variables[152] = 1
      warp_to(578, 22, 22, 8, Tone.new(12, -4, -6, 10), weather: [:Snow, 6], lights: 0.0, hide_player: false)
      mila = find_ev("mila")
      mx = mila ? mila.x : ($game_map.width / 2)
      my = mila ? mila.y : ($game_map.height / 2)
      $game_player.moveto(mx - 1, my + 2) rescue nil
      $game_player.turn_up
      mila.turn_up if mila
      lock_cam_center(mx, my + 1.0)
      step_frames(20)
      start_rec("s08_rimewood_dawn")
      pan_cam_step(mx, my + 1.4, mx, my - 0.6, 36)
      walk_player([:up, :up])
      pan_cam_step(mx, my - 0.6, mx, my - 1.2, 64)
      stop_rec

      # s09: Map 174 Tidelock Gym Warden's Pool — Marisol's sunlit water arena!
      $game_variables[102] = 3; $game_variables[152] = 3
      warp_to(174, 10, 14, 8, Tone.new(-2, 6, 14, 0), lights: 0.6, hide_player: true)
      marisol = find_ev("marisol")
      mrx = marisol ? marisol.x : ($game_map.width / 2)
      mry = marisol ? marisol.y : ($game_map.height / 2)
      lock_cam_center(mrx, mry + 3.0)
      step_frames(10)
      start_rec("s09_tidelock_pool")
      pan_cam_step(mrx, mry + 3.0, mrx, mry + 0.5, 110)
      stop_rec

      # s10: Map 193 Circuit Gym Switchroom — Rook's electric neon gym!
      $game_variables[102] = 4; $game_variables[153] = 1
      warp_to(193, 12, 16, 8, Tone.new(-16, -6, 14, 8), lights: 1.0, hide_player: true)
      rook = find_ev("rook")
      rkx = rook ? rook.x : ($game_map.width / 2)
      rky = rook ? rook.y : ($game_map.height / 2)
      lock_cam_center(rkx, rky + 3.0)
      step_frames(10)
      start_rec("s10_circuit_gym")
      pan_cam_step(rkx, rky + 3.0, rkx, rky + 0.5, 110)
      stop_rec

      log("WIDE_V3_ALL_COMPLETE")
    rescue Exception => e
      log("FATAL #{e.class}: #{e.message}\n" + (e.backtrace || []).first(18).join("\n"))
    ensure
      Kernel.exit!(0)
    end
  end
end

module Graphics
  class << self
    alias _wcv3_orig_update update unless method_defined?(:_wcv3_orig_update)
    def update
      _wcv3_orig_update
      WideCapV3.tick
    end
  end
end

module System
  class << self
    alias _wcv3_orig_uptime uptime unless method_defined?(:_wcv3_orig_uptime)
    def uptime
      return WideCapV3.virtual_uptime if WideCapV3.vclock
      _wcv3_orig_uptime
    end
  end
end

class Scene_WideCapV3
  def main; WideCapV3.run; end
end

alias _wcv3_orig_title pbCallTitle unless defined?(_wcv3_orig_title)
def pbCallTitle
  return Scene_WideCapV3.new
end
