#===============================================================================
# Pokémon Prismfall — Segment 3 (Four Act I Wardens) B2W2 MARLON-STYLE REVEALS
# Captures ALL FOUR Act I Wardens (Dorian, Tamsin, Marisol, Rook) in-engine:
#   1. Native B2W2 VS split-screen banner (PrismfallVS::Sequence)
#   2. Native EBDX 3D camera pullback & illumination into their real Gym Field
#   3. 100% HUD-FREE full-frame 16-frame entrance animation + heroic pose hold
#      (party-ball strips & battle textboxes hidden natively in Ruby!)
#   4. Cleanly aborts BEFORE pbSendOutBattlers — ZERO Pokémon ever spoiled!
#   5. Rook fix: skips blank f0 on pose start so he leaps cleanly from upper-right
#      into his full cyberpunk parkour crouch on the glowing NEON_GRID!
#===============================================================================
Object.send(:public, :pbShowCommands) rescue nil

class Seg03RevealDone < StandardError; end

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

module Seg03Wardens
  OUT_ROOT = "/tmp/pf_seg03_wardens"
  @rec_dir = nil
  @gframe  = 0
  @shot    = 0
  @every   = 2     # 60fps virtual clock -> crisp 30fps
  @vbase   = nil
  @vframe  = 0
  @vclock  = false
  @active_tag = nil
  @skip_f0 = false

  class << self
    attr_accessor :vclock, :gframe, :active_tag, :skip_f0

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
      @active_tag = name
      log("REC_START #{name}")
    end

    def stop_rec
      log("REC_STOP #{@rec_dir} shots=#{@shot}") if @rec_dir
      @rec_dir = nil
      @active_tag = nil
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

    def make_mon(species, level)
      p = Pokemon.new(species, level)
      p.calc_stats
      p
    end

    def make_trainer(tr_type, name, party)
      tr = NPCTrainer.new(name, tr_type)
      tr.id = 12345
      tr.party = party
      tr
    end

    def capture_warden(name, tr_type, tr_name, field_sym, skip_f0: false)
      self.skip_f0 = skip_f0
      log("WARDEN_START #{name} field=#{field_sym} skip_f0=#{skip_f0}")
      foe = make_trainer(tr_type, tr_name, [make_mon(:PIKACHU, 25)])
      start_rec(name)
      begin
        setBattleRule("field", field_sym)
        setBattleRule("canLose")
        TrainerBattle.start_core(foe)
      rescue Seg03RevealDone
        log("WARDEN_CLEAN_STOP #{name} at shot=#{@shot}")
      rescue Exception => e
        raise if e.is_a?(SystemExit)
        log("WARDEN_ERR #{name}: #{e.class}: #{e.message}\n" + (e.backtrace || []).first(12).join("\n"))
      ensure
        stop_rec
        self.skip_f0 = false
        PrismfallVS.hold_pose = false if defined?(PrismfallVS)
        PrismfallVS.input_block_until = 0 if defined?(PrismfallVS)
        $game_temp.clear_battle_rules rescue nil
        step_frames(6)
      end
    end

    def run
      Dir.mkdir(OUT_ROOT) unless Dir.exist?(OUT_ROOT)
      File.write("#{OUT_ROOT}/capture.log", "SEG03_WARDENS_START\n")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      $player.name = "Avery"
      $game_switches[195] = true
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 0
      $player.party = [make_mon(:PIGNITE, 25)]
      enable_vclock
      step_frames(10)

      capture_warden("w01_dorian",  :LEADER_DORIAN,  "Dorian",  :GRAND_STAGE,   skip_f0: false)
      capture_warden("w02_tamsin",  :LEADER_TAMSIN,  "Tamsin",  :SILKWOOD,      skip_f0: false)
      capture_warden("w03_marisol", :LEADER_MARISOL, "Marisol", :WATER_SURFACE, skip_f0: false)
      capture_warden("w04_rook",    :LEADER_ROOK,    "Rook",    :NEON_GRID,     skip_f0: true)

      log("SEG03_WARDENS_COMPLETE")
    rescue Exception => e
      log("FATAL #{e.class}: #{e.message}\n" + (e.backtrace || []).first(18).join("\n"))
    ensure
      Kernel.exit!(0)
    end
  end
end

# Suppress all battle intro HUD (party-ball strips + message box) & cleanly hold
# the full 16-frame entrance pose, aborting BEFORE any Pokémon is ever sent out!
if defined?(Battle::Scene)
  class Battle::Scene
    def s03_hide_sprite_obj(obj)
      return unless obj
      return if obj.is_a?(Viewport)
      if obj.is_a?(Sprite) || (defined?(SpriteWrapper) && obj.is_a?(SpriteWrapper)) || obj.is_a?(Window)
        obj.visible = false unless (obj.respond_to?(:disposed?) && obj.disposed?)
      end
    end

    def s03_hide_lineup(lu)
      return unless lu
      lu.toggle = false rescue nil
      lu.instance_variables.each do |iv|
        next if iv == :@viewport
        v = lu.instance_variable_get(iv)
        next if v.is_a?(Viewport)
        if v.is_a?(Hash)
          v.each_value { |sp| s03_hide_sprite_obj(sp) }
        elsif v.is_a?(Array)
          v.each { |sp| s03_hide_sprite_obj(sp) }
        else
          s03_hide_sprite_obj(v)
        end
      end rescue nil
    end

    def s03_hide_hud!
      return unless Seg03Wardens.active_tag
      @viewport.visible = true if @viewport && !@viewport.disposed?
      s03_hide_lineup(@opponentLineUp) if defined?(@opponentLineUp)
      s03_hide_lineup(@playerLineUp) if defined?(@playerLineUp)
      if @sprites
        %w[messageBox messageWindow helpwindow cmdWindow fightWindow partyBar_0 partyBar_1].each do |k|
          s03_hide_sprite_obj(@sprites[k])
        end
      end
    end

    alias s03_orig_animateScene animateScene unless method_defined?(:s03_orig_animateScene)
    def animateScene(align = false, smanim = false, &block)
      s03_hide_hud!
      s03_orig_animateScene(align, smanim, &block)
      s03_hide_hud!
    end

    alias s03_orig_update_pose pf_vs_update_pose unless method_defined?(:s03_orig_update_pose)
    def pf_vs_update_pose
      if Seg03Wardens.active_tag && Seg03Wardens.skip_f0 && @pf_pose_t0 && !@pf_pose_done
        u = (System.uptime - @pf_pose_t0) / PrismfallVS::POSE_SECONDS
        @battle.opponent.each_index do |i|
          sp = @sprites["trainer_#{i}"]
          next if !sp || sp.disposed? || !sp.respond_to?(:pf_strip_frames)
          n = sp.pf_strip_frames
          # Start cleanly at f1 (mid-air leap entry) -> f15 (parkour crouch), skipping blank f0!
          f = 1 + [(u * (n - 1)).floor, n - 2].min
          next if @pf_pose_last[i] == f
          @pf_pose_last[i] = f
          sp.setFrame(f)
        end
        @pf_pose_done = true if u >= 1
        return
      end
      s03_orig_update_pose
    end

    alias s03_orig_pbDisplayPausedMessage pbDisplayPausedMessage unless method_defined?(:s03_orig_pbDisplayPausedMessage)
    def pbDisplayPausedMessage(msg)
      if Seg03Wardens.active_tag && @battle.trainerBattle? && @battle.opponent && !@pf_pose_t0
        s03_hide_hud!
        pf_vs_start_pose
        # Drive full 16-frame pose (1.6s) + 0.85s heroic pose hold cleanly in-arena with ZERO HUD!
        t_end = System.uptime + PrismfallVS::POSE_SECONDS + 0.85
        while System.uptime < t_end
          animateScene(true)
          Graphics.update
        end
        raise Seg03RevealDone
      end
      s03_orig_pbDisplayPausedMessage(msg)
    end
  end
end

module Graphics
  class << self
    alias _s03w_orig_update update unless method_defined?(:_s03w_orig_update)
    def update
      _s03w_orig_update
      Seg03Wardens.tick
    end
  end
end

module System
  class << self
    alias _s03w_orig_uptime uptime unless method_defined?(:_s03w_orig_uptime)
    def uptime
      return Seg03Wardens.virtual_uptime if Seg03Wardens.vclock
      _s03w_orig_uptime
    end
  end
end

class Scene_Seg03Wardens
  def main; Seg03Wardens.run; end
end

alias _s03w_orig_title pbCallTitle unless defined?(_s03w_orig_title)
def pbCallTitle
  return Scene_Seg03Wardens.new
end
