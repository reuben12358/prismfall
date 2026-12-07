#===============================================================================
# DEV-ONLY (capture copy only, never shipped). Backdrop stills: one wild battle
# per field, held on the first command phase so the room's animated layers and
# the Bridge's particles run for a while, then Graphics.screenshot.
#   DEMO_PLAN=backdrops            all registered fields (+ every stage)
#   BD_FIELDS=VOLCANIC,FLOWER_GARDEN:3   only these
#   BD_TIME=day|night|eve          forces PBDayNight (default day)
#   BD_WAIT=150                    frames to run before the shot
#   BD_VECTORS=1                   also shoot the PLAYER / ENEMY / SENDOUT camera framings
#   BD_INTRO=1                     dump EVERY frame from the battle start (transition, EBDX intro
#                                  camera sweep, send-out) through the hold, to Captures/bd_<shot>/
#   BD_OUTDOOR=1                   treat the map as outdoor (EBDX day/night tint + *_night rooms)
#   BD_CAMLOG=1                    log the room camera (bg x/y/zoom) per frame to Captures/camlog_<shot>.tsv
#   BD_IMPACT=player               BD_TRANSITIONS: pretend the foe used the last move (staged transitions then
#                                  start at the player's base instead of the foe's)
#   BD_NOSTAGE=1                   staged transitions play their fallback colour fade instead (the old look: BEFORE
#                                  footage for before/after captures)
# Every field change is logged to demo.log with the dump index it starts at ("field change A -> B at dump N");
# with BD_MOVES, so is every battle message ("@N text").
# Output: Captures/backdrops/<field>[_s<stage>][_<time>].png (+ _clean = no databoxes)
#===============================================================================
module BackdropStills
  FOES = {
    :SILKWOOD => :GALVANTULA, :GRAND_STAGE => :MELOETTA, :WATER_SURFACE => :LAPRAS, :NEON_GRID => :ROTOM,
    :DESERT => :FLYGON, :CORROSIVE_MIRE => :MUK, :VOLCANIC => :TORKOAL, :COLOSSEUM => :MACHAMP,
    :FLOWER_GARDEN => :FLORGES, :FROZEN_LAKE => :WALREIN, :STORMFRONT => :TORNADUS, :MINDSCAPE => :GARDEVOIR,
    :CRYSTAL_CAVERN => :CARBINK, :HOLLOW_CATHEDRAL => :CHANDELURE, :FACTORY => :KLINKLANG, :NEW_MOON => :DARKRAI,
    :FAIRY_TALE => :SYLVEON, :DRAGONS_DEN => :HAXORUS, :CAVE => :GOLBAT, :MOUNTAIN => :SKARMORY,
    :SNOWY_MOUNTAIN => :ABOMASNOW, :BEACH => :KINGLER, :UNDERWATER => :LANTURN, :RAINBOW => :HOOH,
    :WASTELAND => :GARBODOR, :ASHEN_WASTE => :COALOSSAL, :DARK_CRYSTAL => :SABLEYE, :SCRAPYARD => :MAGNEZONE,
    :INVERSE => :GIRATINA, :BLEED => :PORYGONZ, :PRISM_ARENA => :ARCEUS, :WILDFIRE => :ARCANINE, :MEADOW => :TAUROS, :FLOODED_DUNES => :KYOGRE, :GLASS_DUNES => :RESHIRAM
  }
  module_function

  def time_mode; (ENV["BD_TIME"] || "day").downcase; end

  def targets
    list = []
    if ENV["BD_FIELDS"] && !ENV["BD_FIELDS"].empty?
      ENV["BD_FIELDS"].split(",").each do |t|
        id, st = t.split(":")
        list << [id.to_sym, (st || 1).to_i]
      end
    else
      FieldEffects.ids.sort_by(&:to_s).each do |id|
        n = (FieldEffects.respond_to?(:max_stage) ? FieldEffects.max_stage(id) : 1) || 1
        (1..n).each { |s| list << [id, s] }
      end
    end
    list
  end

  def shot_name(id, stage)
    n = id.to_s.downcase
    n += "_s#{stage}" if stage > 1
    n += "_#{time_mode}" if time_mode != "day"
    n
  end

  def run_all
    Dir.mkdir("Captures/backdrops") if !Dir.exist?("Captures/backdrops")
    targets.each do |id, stage|
      next if !FieldEffects.exists?(id)
      @current = [id, stage]
      @done = false
      foe = FOES[id] || :DITTO
      foe = :DITTO if !GameData::Species.exists?(foe)
      party = [DemoRun.mon(:LUCARIO, 50, [:AURASPHERE])]
      DemoRun.every = intro? ? 1 : 100000
      @camlog = (ENV["BD_CAMLOG"] == "1") ? "Captures/camlog_#{shot_name(id, stage)}.tsv" : nil
      File.write(@camlog, "frame\tbg_x\tbg_y\tzoom_x\tzoom_y\tox\toy\tsky_x\tsky_y\tsky_rigid_x\tsky_rigid_y\n") if @camlog
      DemoRun.battle("bd_#{shot_name(id, stage)}", party, :turns => 1) do
        $game_temp.clear_battle_rules
        setBattleRule("field", id)
        setBattleRule("fieldStage", stage) if stage > 1
        if ENV["BD_DOUBLE"] == "1"
          $player.party = [DemoRun.mon(:LUCARIO, 50, [:AURASPHERE]), DemoRun.mon(:GARDEVOIR, 50, [:PSYCHIC])]
          setBattleRule("double")
          WildBattle.start(foe, 50, foe, 50)
        else
          WildBattle.start(foe, 50)
        end
      end
      DemoRun.every = 100000
      @camlog = nil
      DemoRun.log("backdrop still #{id} stage #{stage}: #{@done ? 'ok' : 'NO SHOT'}")
    end
  end

  def intro?; ENV["BD_INTRO"] == "1"; end

  def camlog(room)
    return if !@camlog
    sprites = room.instance_variable_get(:@sprites) rescue nil
    bg = sprites && sprites["bg"]
    return if !bg || bg.disposed?
    # the first parallax layer (if any): where it is vs where EBDX's rigid placement would put it
    data = room.instance_variable_get(:@data) || {}
    k = data.keys.find { |key| data[key].is_a?(Hash) && data[key][:parallax] }
    sky = k && sprites[k]
    sk = sky ? [sky.x, sky.y, (bg.x - ((bg.ox - sky.ex) * bg.zoom_x)).round(1), (bg.y - ((bg.oy - sky.ey) * bg.zoom_y)).round(1)] : []
    File.open(@camlog, "a") do |f|
      f.puts(([DemoRun.frame, bg.x.round(2), bg.y.round(2), bg.zoom_x.round(4), bg.zoom_y.round(4), bg.ox.round(2),
               bg.oy.round(2)] + sk).join("\t"))
    end
  end

  # BD_TRANSITIONS="VOLCANIC>ASHEN_WASTE;MEADOW>WILDFIRE>WILDFIRE:2": live field changes through the
  # field plugin's own Battle#change_field / #set_field_stage, every 2nd frame dumped to Captures/tr_<chain>/.
  def transition_chains
    (ENV["BD_TRANSITIONS"] || "").split(";").map { |c| c.split(">").map { |t| a, b = t.split(":"); [a.to_sym, (b || 1).to_i] } }
  end

  def run_transitions
    transition_chains.each do |chain|
      @chain = chain
      @done = false
      @current = nil
      name = "tr_" + chain.map { |id, st| id.to_s.downcase + (st > 1 ? "_s#{st}" : "") }.join("_to_")
      party = [DemoRun.mon(:LUCARIO, 50, [:AURASPHERE])]
      DemoRun.battle(name, party, :turns => 1) do
        $game_temp.clear_battle_rules
        setBattleRule("field", chain[0][0])
        setBattleRule("fieldStage", chain[0][1]) if chain[0][1] > 1
        WildBattle.start(FOES[chain[0][0]] || :DITTO, 50)
      end
      DemoRun.every = 100000
      DemoRun.log("transition #{name}: #{@done ? 'ok' : 'NOT RUN'}")
    end
    @chain = nil
  end

  def play_chain(battle, scene)
    @done = true
    DemoRun.every = 2
    90.times { scene.pbUpdate }
    @chain[1..].each do |id, st|
      battle.lastMoveUser = 1 if ENV["BD_IMPACT"] == "player" && battle.respond_to?(:lastMoveUser=)
      if battle.field_effect == id
        battle.set_field_stage(st)
      else
        battle.change_field(id)
        battle.set_field_stage(st) if st > 1
      end
      DemoRun.log("  now #{battle.field_effect} stage #{FieldEffects.stage(battle)}")
      150.times { scene.pbUpdate }
    end
    DemoRun.every = 100000
  end

  def chain?; !@chain.nil?; end

  # BD_MOVES="VOLCANIC:VAPOREON:SURF;MEADOW:ARCANINE:FLAMETHROWER": real battles where the AI-controlled
  # player keeps using one move until the field's own transition rule fires; every 2nd frame dumped.
  def move_tests
    (ENV["BD_MOVES"] || "").split(";").map { |t| t.split(":").map(&:to_sym) }
  end

  def run_moves
    move_tests.each do |field, mon, move|
      @moves_mode = true
      name = "mv_#{field.to_s.downcase}_#{move.to_s.downcase}"
      party = [DemoRun.mon(mon, 60, [move])]
      DemoRun.every = 2
      DemoRun.battle(name, party, :turns => 4) do
        $game_temp.clear_battle_rules
        setBattleRule("field", field)
        WildBattle.start(:SHUCKLE, 70)
      end
      DemoRun.every = 100000
      @moves_mode = false
    end
  end

  def moves_mode?; @moves_mode; end

  def hold_and_shoot(scene)
    return if @done || !@current
    @done = true
    wait = (ENV["BD_WAIT"] || 150).to_i
    wait.times { scene.pbUpdate }
    DemoRun.every = 100000     # BD_INTRO: the frame dump ends with the hold
    name = shot_name(*@current)
    Graphics.screenshot("Captures/backdrops/#{name}.png")
    sprites = scene.sprites
    hidden = []
    sprites.each { |k, s| next if !k.to_s.start_with?("dataBox"); next if !s || s.disposed? || !s.visible; s.visible = false; hidden << s }
    3.times { scene.pbUpdate }
    Graphics.screenshot("Captures/backdrops/#{name}_clean.png")
    hidden.each { |s| s.visible = true }
    return if ENV["BD_VECTORS"] != "1"
    # other camera framings EBDX uses during a battle (move animations, send-out)
    [[:PLAYER, "player"], [:ENEMY, "enemy"], [:SENDOUT, "wide"]].each do |vec, tag|
      v = EliteBattle.get_vector(vec, scene.battle) rescue nil
      next if !v
      scene.vector.set(v)
      60.times { scene.pbUpdate }
      Graphics.screenshot("Captures/backdrops/#{name}_#{tag}.png")
    end
    scene.vector.reset
    20.times { scene.pbUpdate }
  end
end

if ENV["DEMO_PLAN"].to_s.start_with?("backdrops")
  class << DemoRun
    alias bd_orig_run run unless method_defined?(:bd_orig_run)
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("backdrop stills boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Tester"
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 0
      Prismfall.record_starter(:CHARMANDER) rescue nil
      $player.badges = Array.new(18) { true }
      Prismfall::LevelCap.unlock_finale! rescue nil
      self.every = 100000   # no frame dumps, stills only
      BackdropStills.run_all if ENV["BD_TRANSITIONS"].to_s.empty? && ENV["BD_MOVES"].to_s.empty?
      BackdropStills.run_transitions
      BackdropStills.run_moves
      log("done")
    end
  end

  module PBDayNight
    class << self
      alias bd_isNight isNight? unless method_defined?(:bd_isNight)
      alias bd_isDay isDay? unless method_defined?(:bd_isDay)
      alias bd_isEvening isEvening? unless method_defined?(:bd_isEvening)
      alias bd_isMorning isMorning? unless method_defined?(:bd_isMorning)
      def isNight?(*a);   BackdropStills.time_mode == "night"; end
      def isEvening?(*a); BackdropStills.time_mode == "eve"; end
      def isMorning?(*a); false; end
      def isDay?(*a);     BackdropStills.time_mode == "day"; end
    end
  end

  if defined?(PrismfallEBDX)
    class << PrismfallEBDX
      alias bd_on_field_changed on_field_changed unless method_defined?(:bd_on_field_changed)
      def on_field_changed(battle, old_id, new_id)
        if old_id != new_id || ENV["BD_LOGSTAGE"] == "1"
          DemoRun.log("  field change #{old_id} -> #{new_id} at dump #{DemoRun.instance_variable_get(:@shots)}")
        end
        bd_on_field_changed(battle, old_id, new_id)
      end
      if ENV["BD_NOSTAGE"] == "1"
        alias bd_transition_for transition_for unless method_defined?(:bd_transition_for)
        def transition_for(old_id, new_id)
          return PrismfallEBDX.staged_fallback(bd_transition_for(old_id, new_id))
        end
      end
    end
  end

  if ENV["BD_OUTDOOR"] == "1" && defined?(PrismfallEBDX)
    PrismfallEBDX.define_singleton_method(:ebdx_outdoor_now?) { true }
  end

  if ENV["BD_CAMLOG"] == "1" && defined?(BattleSceneRoom)
    class BattleSceneRoom
      alias bd_cam_update update unless method_defined?(:bd_cam_update)
      def update
        bd_cam_update
        BackdropStills.camlog(self)
      end
    end
  end

  class Battle
    # BD_MOVES: every battle message is logged with the dump index it appears at ("@N text"), to caption the GIFs.
    alias bd_pbDisplay pbDisplay unless method_defined?(:bd_pbDisplay)
    def pbDisplay(msg, &block)
      DemoRun.log("  @#{DemoRun.instance_variable_get(:@shots)} #{msg}") if BackdropStills.moves_mode?
      bd_pbDisplay(msg, &block)
    end

    alias bd_pbDisplayBrief pbDisplayBrief unless method_defined?(:bd_pbDisplayBrief)
    def pbDisplayBrief(msg)
      DemoRun.log("  @#{DemoRun.instance_variable_get(:@shots)} #{msg}") if BackdropStills.moves_mode?
      bd_pbDisplayBrief(msg)
    end

    alias bd_pbCommandPhase pbCommandPhase unless method_defined?(:bd_pbCommandPhase)
    def pbCommandPhase
      if DemoRun.auto && BackdropStills.moves_mode?
        if @turnCount >= 4
          @decision = 3
          return
        end
        DemoRun.log("turn #{@turnCount + 1}: field #{field_effect}")
        return bd_pbCommandPhase
      end
      if DemoRun.auto
        BackdropStills.chain? ? BackdropStills.play_chain(self, @scene) : BackdropStills.hold_and_shoot(@scene)
        @decision = 3
        return
      end
      bd_pbCommandPhase
    end
  end
end
