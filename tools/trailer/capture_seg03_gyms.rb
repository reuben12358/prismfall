#===============================================================================
# Pokémon Prismfall — Segment 3 (Four Act I Wardens) LIVE Gym Walk-Up Captures
# Built on the proven 640x360 widescreen engine harness (capture_act1_v3_world.rb):
#   - Live protagonist (Avery / PLAYER_A) walking up the center aisle to each
#     Warden inside their actual Gym interior
#   - V311 = 1 opens Pell Playhouse red curtain & places Dorian center-stage
#   - Map 131 camera clamped safely below top edge (0px black void)
#   - Zero Quest HUD, zero location banner, zero frozen tilemaps!
#===============================================================================
Object.send(:public, :pbShowCommands) rescue nil

def pbMessage(*_args); return 0; end
def pbMessageDisplay(*_args); return 0; end
def pbConfirmMessage(*_args); return false; end
def pbConfirmMessageSerious(*_args); return false; end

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

$s3_light_scale  = nil
$s3_clamp_camera = false
$s3_lock_cam_x   = nil
$s3_lock_cam_y   = nil
$s3_min_tile_y   = 0.0

module Seg03Gyms
  OUT_ROOT = "/tmp/pf_seg03_gyms"
  @rec_dir = nil
  @gframe  = 0
  @shot    = 0
  @every   = 2     # 60fps virtual clock -> crisp 30fps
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
            return $s3_light_scale.to_f unless $s3_light_scale.nil?
            super(map)
          end
        end)
      end

      if defined?(Game_Map)
        Game_Map.prepend(Module.new do
          def display_x=(value)
            if self == $game_map
              v = $s3_lock_cam_x.nil? ? value : $s3_lock_cam_x
              if $s3_clamp_camera
                max_x = [(self.width - (Graphics.width.to_f / Game_Map::TILE_WIDTH)) * Game_Map::REAL_RES_X, 0.0].max
                v = [0.0, [v, max_x].min].max
              end
              super(v.round)
            else
              super(value)
            end
          end

          def display_y=(value)
            if self == $game_map
              v = $s3_lock_cam_y.nil? ? value : $s3_lock_cam_y
              if $s3_clamp_camera
                min_y = ($s3_min_tile_y || 0.0) * Game_Map::REAL_RES_Y
                max_y = [(self.height - (Graphics.height.to_f / Game_Map::TILE_HEIGHT)) * Game_Map::REAL_RES_Y, min_y].max
                v = [min_y, [v, max_y].min].max
              end
              super(v.round)
            else
              super(value)
            end
          end
        end)
      end
      $s3_clamp_camera = true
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
      $s3_lock_cam_x = dx.round
      $s3_lock_cam_y = dy.round
      $game_map.display_x = $s3_lock_cam_x
      $game_map.display_y = $s3_lock_cam_y
    end

    def unlock_cam!
      $s3_lock_cam_x = nil
      $s3_lock_cam_y = nil
      $s3_min_tile_y = 0.0
    end

    def silence_ui!
      Prismfall::QuestPinHUD.pinned = false if defined?(Prismfall::QuestPinHUD)
      if defined?(Prismfall::MainQuest)
        Prismfall::MainQuest.define_singleton_method(:banner_blocked?) { true }
        Prismfall::MainQuest.dispose_banner rescue nil
      end
    end

    def find_exact_ev(names)
      arr = names.is_a?(Array) ? names : [names]
      arr.each do |want|
        $game_map.events.each_value do |ev|
          next if ev.instance_variable_get(:@erased)
          return ev if ev.name.to_s.downcase == want.downcase && !ev.character_name.to_s.empty?
        end
      end
      arr.each do |want|
        $game_map.events.each_value do |ev|
          next if ev.instance_variable_get(:@erased)
          return ev if ev.name.to_s.downcase.include?(want.downcase) && !ev.character_name.to_s.empty?
        end
      end
      nil
    end

    def capture_walkup(clip_name, map_id, warden_names, tone, lights: 0.8, start_dy: 4, steps_up: 2, min_tile_y: 0.0, cam_end_dy: 1.5, force_char: nil)
      unlock_cam!
      $s3_light_scale = lights
      $s3_min_tile_y  = min_tile_y
      $game_player.transparent = false
      $game_player.opacity     = 255
      $game_player.through     = false
      $game_temp.player_new_map_id    = map_id
      $game_temp.player_new_x         = 2
      $game_temp.player_new_y         = 2
      $game_temp.player_new_direction = 8
      $scene.transfer_player(false)
      $game_map.need_refresh = true
      $game_map.refresh
      $game_map.events.each_value do |ev|
        ev.clear_starting if ev.respond_to?(:clear_starting)
        if ev.character_name.to_s.empty? && ev.trigger && ev.trigger >= 1
          ev.erase
        elsif ev.trigger && ev.trigger >= 1
          ev.instance_variable_set(:@trigger, 0)
        end
      end
      $game_system.map_interpreter.clear if $game_system && $game_system.map_interpreter
      $game_screen.start_tone_change(tone, 0) if tone
      $game_screen.weather(:None, 0, 0)
      fix_all_viewports!
      silence_ui!
      step_frames(6)

      w = find_exact_ev(warden_names)
      wx = w ? w.x : ($game_map.width / 2)
      wy = w ? w.y : ($game_map.height / 2 - 2)
      if w
        w.turn_down
        if force_char && !force_char.empty?
          w.instance_variable_set(:@character_name, force_char)
        end
      end
      px = wx
      py = [wy + start_dy, $game_map.height - 2].min
      $game_player.moveto(px, py)
      $game_player.turn_up
      $game_player.transparent = false
      $game_player.opacity     = 255
      $game_player.through     = true
      $game_player.move_speed  = 3.4
      $game_player.refresh
      log("GYM #{clip_name} map=#{map_id} (#{$game_map.width}x#{$game_map.height}) warden=#{w ? "#{w.name}@(#{wx},#{wy}) chr=#{w.character_name}" : "NONE"} player=(#{px},#{py}) pchr=#{$game_player.character_name}")

      cam_y0 = wy + start_dy - 0.5
      cam_y1 = wy + cam_end_dy
      lock_cam_center(wx + 0.5, cam_y0)
      step_frames(12)

      start_rec(clip_name)
      total_f = 96   # 48 frames @ 30fps (1.60s)
      steps_done = 0
      total_f.times do |i|
        if (i == 8 || (steps_up >= 2 && i == 32) || (steps_up >= 3 && i == 56)) && !$game_player.moving? && steps_done < steps_up
          $game_player.move_up
          steps_done += 1
        end
        u = i.to_f / (total_f - 1)
        ease = 1.0 - (1.0 - u) ** 2.2
        cy = cam_y0 + (cam_y1 - cam_y0) * ease
        lock_cam_center(wx + 0.5, cy)
        Graphics.update
        $scene.miniupdate if $scene && $scene.respond_to?(:miniupdate)
      end
      stop_rec
    end

    def run
      Dir.mkdir(OUT_ROOT) unless Dir.exist?(OUT_ROOT)
      File.write("#{OUT_ROOT}/capture.log", "SEG03_GYMS_V2_START\n")
      install_runtime_hooks!
      Graphics.resize_screen(640, 360)
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      fix_all_viewports!
      pbChangePlayer(1) rescue nil
      $player.name = "Avery"
      $game_player.refresh
      $game_switches[195] = true
      silence_ui!
      enable_vclock
      step_frames(10)

      def want_clip?(name)
        only = ENV["ONLY_CLIPS"].to_s.strip
        return true if only.empty?
        only.split(",").map(&:strip).include?(name)
      end

      # 1. DORIAN — Map 154 Pell Playhouse Grand Stage (V311=1 opens red curtain & spawns Dorian at 12,7!)
      if want_clip?("g01_dorian_walk")
        $game_variables[101] = 1; $game_variables[102] = 1; $game_variables[150] = 8
        $game_variables[311] = 1
        capture_walkup("g01_dorian_walk", 154, ["Dorian"], Tone.new(10, 4, -6, 0),
                       lights: 0.9, start_dy: 4, steps_up: 2, min_tile_y: 1.2, cam_end_dy: 1.8)
      end

      # 2. TAMSIN — Map 131 Loomhouse Weaving Hall (start cleanly ON the red carpet dais — zero wall-clip!)
      if want_clip?("g02_tamsin_walk")
        $game_variables[102] = 2; $game_variables[151] = 4
        capture_walkup("g02_tamsin_walk", 131, ["Tamsin"], Tone.new(-8, 4, -4, 6),
                       lights: 0.8, start_dy: 2, steps_up: 1, min_tile_y: 1.5, cam_end_dy: 1.4)
      end

      # 3. MARISOL — Map 174 Tidelock Gym Warden's Pool (Marisol at 10,8)
      if want_clip?("g03_marisol_walk")
        $game_variables[102] = 3; $game_variables[152] = 3
        capture_walkup("g03_marisol_walk", 174, ["Marisol"], Tone.new(-2, 6, 14, 0),
                       lights: 0.6, start_dy: 3, steps_up: 2, min_tile_y: 0.5, cam_end_dy: 1.2)
      end

      # 4. ROOK — Map 193 Circuit Gym Core (RB Rook / Rook at 10,7; S422 opens arena door!)
      if want_clip?("g04_rook_walk")
        $game_variables[102] = 4; $game_variables[153] = 1
        $game_switches[422] = true
        capture_walkup("g04_rook_walk", 193, ["RB Rook", "Rook"], Tone.new(-16, -6, 14, 8),
                       lights: 1.0, start_dy: 4, steps_up: 2, min_tile_y: 0.5, cam_end_dy: 1.5)
      end

      log("SEG03_GYMS_V2_COMPLETE")
    rescue Exception => e
      log("FATAL #{e.class}: #{e.message}\n" + (e.backtrace || []).first(18).join("\n"))
    ensure
      Kernel.exit!(0)
    end
  end
end

module Graphics
  class << self
    alias _s03g_orig_update update unless method_defined?(:_s03g_orig_update)
    def update
      _s03g_orig_update
      Seg03Gyms.tick
    end
  end
end

module System
  class << self
    alias _s03g_orig_uptime uptime unless method_defined?(:_s03g_orig_uptime)
    def uptime
      return Seg03Gyms.virtual_uptime if Seg03Gyms.vclock
      _s03g_orig_uptime
    end
  end
end

class Scene_Seg03Gyms
  def main; Seg03Gyms.run; end
end

alias _s03g_orig_title pbCallTitle unless defined?(_s03g_orig_title)
def pbCallTitle
  return Scene_Seg03Gyms.new
end
