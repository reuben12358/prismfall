#===============================================================================
# The six protagonists, checked in the real engine (dev tool).
#   bash tools/harness/visual/intro/run_intro.sh --capture "$PWD/tools/harness/visual/looks/012_LookPicker.rb" --plan lookpicker
# 1. Opens the reflection picker (Prismfall.choose_look, Core 026) and drives it with scheduled key presses: Right
#    through all six looks (a still of each), round the wrap, Left twice, "That's me." -> "Is this you?" -> No, Left,
#    "That's me." -> Yes. Logs the id it returns.
# 2. For each look 1-6 (pbChangePlayer): the trainer type, gender, and whether every sheet the game will ask for is
#    installed (walk, run, bike, surf, dive, fish, surf-fish, battle front and back, Town Map icon, the 12 portraits,
#    the acting-pose strip, the versus bust and its theme), a still of the player standing on the map, and what a
#    map event drawn as "PLAYER_A" (the protagonist's likeness) shows for that look.
# Stills in frames/looks/; RESULT lines in demo.log.
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("lookpicker")
  module LookCap
    class << self; attr_accessor :on, :frame, :keys, :shots; end
    self.on = false; self.frame = 0; self.keys = []; self.shots = {}
    DIR = "#{DemoRun::ROOT}/looks"
    def self.take(button)
      return false if !on
      k = keys.first
      return false if !k || k[0] != button || k[1] > frame
      keys.shift
      return true
    end
  end

  module Graphics
    class << self
      alias lookcap_update update unless method_defined?(:lookcap_update)
      def update
        lookcap_update
        return if !LookCap.on
        LookCap.frame += 1
        name = LookCap.shots.delete(LookCap.frame)
        Graphics.screenshot("#{LookCap::DIR}/#{name}.png") if name
      end
    end
  end

  module Input
    class << self
      alias lookcap_trigger? trigger? unless method_defined?(:lookcap_trigger?)
      def trigger?(button)
        return LookCap.take(button) if LookCap.on      # only the scheduled presses while the picker is driven
        return lookcap_trigger?(button)
      end
      alias lookcap_repeat? repeat? unless method_defined?(:lookcap_repeat?)
      def repeat?(button)
        return LookCap.take(button) if LookCap.on
        return lookcap_repeat?(button)
      end
    end
  end

  class << DemoRun
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("lookpicker boot ok")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      Dir.mkdir(LookCap::DIR) if !Dir.exist?(LookCap::DIR)
      $PokemonSystem.textspeed = 3
      begin
        log("RESULT slots: player metadata ids #{GameData::PlayerMetadata::DATA.keys.sort.inspect}; " \
            "looks installed #{Prismfall::PLAYER_LOOKS.keys.sort.select { |i| Prismfall.player_look(i) }.inspect}")
        # --- 1. the picker, driven
        r = Input::RIGHT; l = Input::LEFT; u = Input::USE; d = Input::DOWN
        LookCap.keys = [[r, 40], [r, 80], [r, 120], [r, 160], [r, 200],      # looks 2..6
                        [r, 240],                                            # wraps to 1
                        [l, 270], [l, 300],                                  # 6, then 5
                        [u, 340],                                            # "That's me." -> "Is this you?"
                        [d, 400], [u, 440],                                  # No
                        [l, 480],                                            # 4
                        [u, 520], [u, 580]]                                  # "That's me." -> Yes
        LookCap.shots = { 30 => "pick_1", 70 => "pick_2", 110 => "pick_3", 150 => "pick_4", 190 => "pick_5",
                          230 => "pick_6", 262 => "pick_wrap_to_1", 325 => "pick_back_to_5", 385 => "pick_is_this_you",
                          470 => "pick_after_no", 505 => "pick_4_again" }
        LookCap.frame = 0
        LookCap.on = true
        id = Prismfall.choose_look
        LookCap.on = false
        log("RESULT picker: returned #{id.inspect} after #{LookCap.frame} frames; keys left #{LookCap.keys.length}; " \
            "character_ID=#{$player.character_ID} trainer_type=#{$player.trainer_type}")
        # --- 2. every look
        have = lambda { |path| pbResolveBitmap(path) ? true : false }
        (1..6).each do |i|
          ok = pbChangePlayer(i)
          meta = GameData::PlayerMetadata.get(i)
          tt = $player.trainer_type
          sheets = { :walk => meta.walk_charset, :run => meta.run_charset, :cycle => meta.cycle_charset,
                     :surf => meta.surf_charset, :dive => meta.dive_charset, :fish => meta.fish_charset,
                     :surf_fish => meta.surf_fish_charset }
          missing = sheets.reject { |_k, v| v && have.call("Graphics/Characters/#{v}") }.keys
          own = sheets.values.compact.all? { |v| v.include?("PLAYER_#{'ABCDEF'[i - 1]}") }
          front = have.call("Graphics/Trainers/#{tt}")
          back  = have.call("Graphics/Trainers/#{tt}_back")
          icon  = have.call("Graphics/UI/Town Map/player_#{tt}")
          art   = Prismfall::Portrait.art_id(:PLAYER)
          faces = %w[neutral happy sad angry shocked surprised panic smug deadpan blush crying].count { |e| Prismfall::Portrait.face_file(:PLAYER, e).to_s.include?("#{art}_#{e}") }
          pose  = have.call("Graphics/Characters/pose_#{art}")
          kneel = have.call("Graphics/Characters/kneel_#{art}")
          vs    = PrismfallVS.player_id
          theme = PrismfallVS::THEMES[vs]
          key17 = Prismfall::AdvancedAnimations.player_key
          log("RESULT look #{i}: changed=#{ok ? true : false} id=#{meta.id} type=#{tt} gender=#{$player.gender} " \
              "sheets own=#{own} missing=#{missing.inspect} front=#{front} back=#{back} map_icon=#{icon} " \
              "portrait=#{art} faces=#{faces}/11 pose=#{pose} kneel=#{kneel} vs=#{vs} bust=#{PrismfallVS.bust(vs) ? true : false} " \
              "theme=#{theme.inspect} cutscene_key=#{key17} art_key=#{Prismfall.player_art_key}")
          $game_player.refresh_charset
          8.times { Graphics.update; $scene.miniupdate }
          Graphics.screenshot("#{LookCap::DIR}/map_look_#{i}.png")
          rpg = RPG::Event.new(1, 1)
          rpg.id = 9990 + i
          rpg.pages[0].graphic.character_name = "PLAYER_A"       # "the protagonist", as on Yesterday's Road (772)
          likeness = Game_Event.new($game_map.map_id, rpg, $game_map).character_name
          log("RESULT look #{i} on the map: character_name=#{$game_player.character_name}; an event drawn as PLAYER_A shows #{likeness}")
        end
      rescue Exception => e
        raise if e.is_a?(SystemExit)
        LookCap.on = false
        log("RESULT lookpicker FAIL #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(8).join("\n  "))
      end
      log("RESULT lookpicker done")
      log("done")
    end
  end
end
