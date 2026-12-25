#===============================================================================
# Pokémon Prismfall — Act I Trailer v3 BRAND-NEW 100% ACT-I-LEGAL EBDX BATTLES
# ZERO Garchomp! Uses REAL Gen 5 Starters + S-Tier Velmoran Regional Forms
# (Velmoran Seaking, Velmoran Drifblim, Velmoran Ledian, Velmoran Kricketune)
# against Act I's ACTUAL Canon Aces & Bosses on their signature Field Battlebacks!
#===============================================================================
Object.send(:public, :pbShowCommands) rescue nil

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

module BattleCapV3
  OUT_ROOT = "/tmp/pf_ebdx_v3"
  @rec_dir = nil
  @gframe  = 0
  @shot    = 0
  @every   = 2     # 60fps virtual clock -> crisp 30fps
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

    def make_mon(species, level, moves, form: 0)
      p = Pokemon.new(species, level)
      p.form = form if form && form > 0
      GameData::Stat.each_main { |s| p.iv[s.id] = 31 }
      p.forget_all_moves
      moves.each { |m| p.learn_move(m) }
      p.calc_stats
      p
    end

    def make_trainer(tr_type, name, party)
      tr = NPCTrainer.new(name, tr_type)
      tr.id = 12345
      tr.party = party
      tr
    end

    def run_battle(name, turns: 2)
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

    def want_battle?(name)
      only = ENV["ONLY_BATTLES"].to_s.strip
      return true if only.empty?
      only.split(",").map(&:strip).include?(name)
    end

    def run
      Dir.mkdir(OUT_ROOT) unless Dir.exist?(OUT_ROOT)
      File.write("#{OUT_ROOT}/capture.log", "BATTLE_CAP_V3_START ONLY=#{ENV['ONLY_BATTLES']}\n")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      $player.name = "Avery"
      $game_switches[195] = true
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 0
      $player.badges = Array.new(18) { true }
      Prismfall::LevelCap.unlock_finale! rescue nil
      enable_vclock
      step_frames(12)

      # 1. DORIAN (Grand Stage) — Player's PIGNITE & VELMORAN LEDIAN vs. Dorian's Ace MELOETTA!
      if want_battle?("b01_dorian_meloetta")
        $player.party = [
          make_mon(:PIGNITE, 26, [:FLAMECHARGE, :FLAMETHROWER, :ARMTHRUST]),
          make_mon(:LEDIAN, 26, [:BUGBUZZ, :MACHPUNCH, :AIRSLASH], form: 1)
        ]
        dorian = make_trainer(:LEADER_DORIAN, "Dorian", [
          make_mon(:MELOETTA, 25, [:HYPERVOICE, :RELICSONG, :PSYBEAM]),
          make_mon(:CHATOT, 24, [:CHATTER, :HYPERVOICE])
        ])
        run_battle("b01_dorian_meloetta", turns: 1) do
          setBattleRule("field", :GRAND_STAGE)
          setBattleRule("canLose")
          TrainerBattle.start_core(dorian)
        end
      end

      # 2. TAMSIN (Silkwood Doubles) — Player's PIGNITE + VELMORAN DRIFBLIM vs. Tamsin's LEAVANNY + ARAQUANID!
      if want_battle?("b02_tamsin_leavanny")
        $player.party = [
          make_mon(:PIGNITE, 30, [:FLAMETHROWER, :FLAMECHARGE]),
          make_mon(:DRIFBLIM, 30, [:DISCHARGE, :AIRSLASH, :THUNDERBOLT], form: 1)
        ]
        tamsin = make_trainer(:LEADER_TAMSIN, "Tamsin", [
          make_mon(:LEAVANNY, 30, [:LEAFBLADE, :XSCISSOR]),
          make_mon(:ARAQUANID, 29, [:LIQUIDATION, :BUGBUZZ])
        ])
        run_battle("b02_tamsin_leavanny", turns: 1) do
          setBattleRule("double")
          setBattleRule("field", :SILKWOOD)
          setBattleRule("canLose")
          TrainerBattle.start_core(tamsin)
        end
      end

      # 3. MARISOL (Water Surface) — Player's SERVINE & VELMORAN DRIFBLIM vs. Marisol's Ace GYARADOS!
      if want_battle?("b03_marisol_gyarados")
        $player.party = [
          make_mon(:SERVINE, 35, [:LEAFBLADE, :ENERGYBALL, :GIGADRAIN]),
          make_mon(:DRIFBLIM, 35, [:THUNDERBOLT, :DISCHARGE], form: 1)
        ]
        marisol = make_trainer(:LEADER_MARISOL, "Marisol", [
          make_mon(:GYARADOS, 35, [:WATERFALL, :HURRICANE, :ICEPUNCH]),
          make_mon(:LANTURN, 34, [:SURF, :DISCHARGE])
        ])
        run_battle("b03_marisol_gyarados", turns: 1) do
          setBattleRule("field", :WATER_SURFACE)
          setBattleRule("canLose")
          TrainerBattle.start_core(marisol)
        end
      end

      # 4. ROOK (Neon Grid) — Player's VELMORAN SEAKING (Water/Ice) & VELMORAN KRICKETUNE (Bug/Steel) vs. Rook's ROTOM & LUXRAY!
      if want_battle?("b04_rook_rotom")
        $player.party = [
          make_mon(:SEAKING, 40, [:ICEBEAM, :SURF, :BLIZZARD], form: 1),
          make_mon(:KRICKETUNE, 40, [:FLASHCANNON, :XSCISSOR, :IRONHEAD], form: 1)
        ]
        rook = make_trainer(:LEADER_ROOK, "Rook", [
          make_mon(:ROTOM, 40, [:THUNDERBOLT, :DISCHARGE, :SHADOWBALL]),
          make_mon(:LUXRAY, 39, [:WILDCHARGE, :CRUNCH])
        ])
        run_battle("b04_rook_rotom", turns: 1) do
          setBattleRule("field", :NEON_GRID)
          setBattleRule("canLose")
          TrainerBattle.start_core(rook)
        end
      end

      # 5. PLATE VAULT 952 CLIMAX 2v2 TAG — Player (DEWOTT + VELMORAN SEAKING) + Partner ROOK (ROTOM) vs. ILANA (GARDEVOIR + MILOTIC) + VEX (LIEPARD)!
      if want_battle?("b05_vault_tag_fresh")
        $player.party = [
          make_mon(:DEWOTT, 40, [:RAZORSHELL, :ICEBEAM, :SURF]),
          make_mon(:SEAKING, 40, [:BLIZZARD, :SURF, :ICEBEAM], form: 1)
        ]
        ilana = make_trainer(:FIXER_ILANA, "Ilana", [
          make_mon(:GARDEVOIR, 43, [:DAZZLINGGLEAM, :PSYCHIC, :MOONBLAST]),
          make_mon(:MILOTIC, 42, [:SURF, :ICEBEAM])
        ])
        vex = make_trainer(:FIXER_VEX, "Vex", [
          make_mon(:LIEPARD, 40, [:NIGHTSLASH, :DARKPULSE]),
          make_mon(:ARIADOS, 40, [:XSCISSOR, :POISONJAB])
        ])
        run_battle("b05_vault_tag_fresh", turns: 1) do
          pbRegisterPartner(:LEADER_ROOK, "Rook", 61)
          setBattleRule("field", :NEON_GRID)
          setBattleRule("canLose")
          TrainerBattle.start_core(ilana, vex)
        end
      end

      log("BATTLE_CAP_V3_ALL_COMPLETE")
    rescue Exception => e
      log("FATAL #{e.class}: #{e.message}\n" + (e.backtrace || []).first(20).join("\n"))
    ensure
      Kernel.exit!(0)
    end
  end
end

module Graphics
  class << self
    alias _bcv3_orig_update update unless method_defined?(:_bcv3_orig_update)
    def update
      _bcv3_orig_update
      BattleCapV3.tick
    end
  end
end

module System
  class << self
    alias _bcv3_orig_uptime uptime unless method_defined?(:_bcv3_orig_uptime)
    def uptime
      return BattleCapV3.virtual_uptime if BattleCapV3.vclock
      _bcv3_orig_uptime
    end
  end
end

module Input
  class << self
    alias _bcv3_orig_trigger? trigger? unless method_defined?(:_bcv3_orig_trigger?)
    def trigger?(button)
      if BattleCapV3.auto_battle && button == Input::USE && (BattleCapV3.gframe % 16 == 0)
        return true
      end
      _bcv3_orig_trigger?(button)
    end
  end
end

module BattleCreationHelperMethods
  class << self
    alias _bcv3_orig_prep prepare_battle unless method_defined?(:_bcv3_orig_prep)
    def prepare_battle(battle)
      _bcv3_orig_prep(battle)
      battle.controlPlayer = true if BattleCapV3.auto_battle
    end
  end
end

class Battle
  alias _bcv3_orig_cmd pbCommandPhase unless method_defined?(:_bcv3_orig_cmd)
  def pbCommandPhase
    if BattleCapV3.auto_battle && @turnCount >= BattleCapV3.turn_limit
      @decision = 3
      return
    end
    _bcv3_orig_cmd
  end
end

class Scene_BattleCapV3
  def main; BattleCapV3.run; end
end

alias _bcv3_orig_title pbCallTitle unless defined?(_bcv3_orig_title)
def pbCallTitle
  return Scene_BattleCapV3.new
end
