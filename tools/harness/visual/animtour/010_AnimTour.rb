#===============================================================================
# Move animation tour in the real engine, dev tool: mkxp-z + Elite Battle: DX + every Prismfall plugin.
# One battle; at the first command phase it plays the animation of every move through the battle scene's own
# Battle::Scene#pbAnimation (the call the battle makes), and logs for each what was actually played and whether
# anything went wrong. The static half of this check is tools/audit_move_anims.py.
#   RUN_TIMEOUT=6000 bash tools/harness/visual/intro/run_intro.sh \
#     --capture $PWD/tools/harness/visual/animtour/010_AnimTour.rb --plan animtour
#   ANIM_ONLY=KINGSSHIELD,PAINSPLIT   only these moves;  ANIM_ONLY=wired   only the moves without their own animation
#   ANIM_DIR=player,foe               who uses the move (default: player; "foe" plays it from the other side)
#   ANIM_FOE=wired                    with ANIM_DIR=player,foe: the foe's side only for moves without their own animation
#   ANIM_SHOTS=KINGSSHIELD,THUNDER    keep every 4th frame of these in Captures/anim_<MOVE>
#   ANIM_FROM=BATONPASS               start at that move, in PBS order (to resume a tour)
#   ANIM_Z=1                          Z-moves get their Z-Power surge first (the common animation "ZPower", as in a
#                                     battle), so a tour of ANIM_ONLY=<the Z-moves> shows what the player sees
# One line per move and direction in demo.log:
#   ANIM <MOVE> <player|foe> <own|alias|generic|tackle>:<ANIMATION> <seconds> [flags]
# Flags:  EXCEPTION <class: message>   the scene raised
#         FAILED <ID>                  EBDX caught an error inside that animation (it then plays the next fallback)
#         LEFTOVER <sprite: what>      a battler's sprite was not put back where it was (position, zoom, opacity...)
#         PLAYED <ID>                  what ran in the end, when it is not what the wiring says
# and at the end "RESULT anim tour: <n> moves, <k> with a flag".
#===============================================================================
if ENV["DEMO_PLAN"].to_s.start_with?("animtour")
  module AnimTour
    class << self
      attr_accessor :active, :calls, :warns, :depth
    end
    @calls = []; @warns = []; @depth = 0

    def self.sprite_state(scene, index)
      s = scene.sprites["pokemon_#{index}"]
      return nil if !s
      spr = (s.respond_to?(:sprite) && s.sprite) ? s.sprite : s
      return { :x => s.x.round, :y => s.y.round, :zoom_x => (s.zoom_x.to_f * 100).round, :zoom_y => (s.zoom_y.to_f * 100).round,
               :opacity => s.opacity.to_i, :visible => s.visible, :angle => (spr.angle.to_f rescue 0).round,
               :tone => (spr.tone ? [spr.tone.red, spr.tone.green, spr.tone.blue].map(&:round) : nil),
               :color_alpha => (spr.color ? spr.color.alpha.round : 0) }
    rescue StandardError
      return nil
    end

    # The camera eases back after an animation (the battle resets the vector before its next message); a sprite is
    # only "left over" if it is still somewhere else once the camera has come to rest.
    def self.settle(scene)
      (scene.vector.reset rescue nil)
      last = nil; still = 0
      90.times do
        (scene.wait(1, true) rescue Graphics.update)
        now = [sprite_state(scene, 0), sprite_state(scene, 1)]
        still = (now == last) ? still + 1 : 0
        last = now
        break if still >= 6
      end
      return last
    end

    # Animations that end with a Pokemon gone from the field, and whose it is.
    LEAVES_FIELD = { :BATONPASS => :user, :WHIRLWIND => :target }.freeze
    # Animations that end with the user wearing another sprite.
    CHANGES_SPRITE = [:TRANSFORM].freeze

    def self.restore(scene, index, base)
      s = scene.sprites["pokemon_#{index}"]
      return if !s || !base
      (s.hidden = false) if s.respond_to?(:hidden=)   # Baton Pass, Whirlwind... flag the sprite as off the field
      s.visible = base[:visible]
      s.opacity = base[:opacity]
      spr = (s.respond_to?(:sprite) && s.sprite) ? s.sprite : s
      (spr.angle = 0) rescue nil
      (spr.color.alpha = 0) rescue nil
      (spr.tone.set(0, 0, 0, 0)) rescue nil
    end

    def self.run(battle)
      scene = battle.scene
      base = settle(scene)
      PrismfallEBDX.wire_move_animations if defined?(PrismfallEBDX) && PrismfallEBDX.respond_to?(:wire_move_animations)
      anims = EliteBattle.class_variable_get(:@@moveAnimations)
      ids = GameData::Move.keys
      only = ENV["ANIM_ONLY"].to_s
      if only == "wired"
        ids = ids.reject { |id| anims[id].is_a?(Proc) }
      elsif !only.empty?
        ids &= only.split(",").map { |x| x.strip.to_sym }
      end
      from = ENV["ANIM_FROM"].to_s.strip.to_sym            # resume a tour: start at this move (PBS order)
      ids = ids.drop(ids.index(from)) if ids.include?(from)
      dirs = (ENV["ANIM_DIR"] || "player").split(",")
      foe_only_wired = (ENV["ANIM_FOE"] == "wired")           # the foe's side only for moves without their own animation
      shots = ENV["ANIM_SHOTS"].to_s.split(",").map { |x| x.strip.to_sym }
      zids  = (ENV["ANIM_Z"] == "1" && defined?(PrismfallZ)) ? PrismfallZ.zmove_ids : []
      DemoRun.log("anim tour: #{ids.length} moves, directions #{dirs.inspect}, #{anims.count { |_k, v| v.is_a?(Proc) }} animations, " \
                  "#{anims.count { |_k, v| v.is_a?(Symbol) }} aliases")
      flagged = 0
      done = 0
      ids.each do |id|
        data = GameData::Move.get(id)
        kind, want = (PrismfallEBDX.move_animation_for(id) rescue [:unknown, id])
        no_target = (GameData::Target.get(data.target).num_targets == 0)
        stages = data.function_code.to_s.start_with?("TwoTurnAttack") ? [1, 0] : [0]
        dirs.each do |dir|
          next if dir == "foe" && foe_only_wired && anims[id].is_a?(Proc)
          user, foe = (dir == "foe") ? [battle.battlers[1], battle.battlers[0]] : [battle.battlers[0], battle.battlers[1]]
          AnimTour.calls = []; AnimTour.warns = []
          flags = []
          t0 = System.uptime
          if shots.include?(id)
            DemoRun.record("anim_#{id}#{dir == 'foe' ? '_foe' : ''}")
            DemoRun.every = 4
          end
          if zids.include?(id)
            battle.instance_variable_set(:@prismfall_z_surge, { :type => data.type, :move => id, :user => user.index })
            begin
              scene.pbCommonAnimation("ZPower", user, nil)
            rescue Exception => e
              raise if e.is_a?(SystemExit)
              flags << "EXCEPTION in the surge #{e.class}: #{e.message.to_s[0, 160]} @ #{(e.backtrace || []).first(2).join(' < ')[0, 200]}"
            end
          end
          stages.each do |hit|
            begin
              scene.pbAnimation(id, user, no_target ? [] : [foe], hit)
            rescue Exception => e
              raise if e.is_a?(SystemExit)
              flags << "EXCEPTION #{e.class}: #{e.message.to_s[0, 160]} @ #{(e.backtrace || []).first(2).join(' < ')[0, 200]}"
            end
          end
          dt = System.uptime - t0
          if shots.include?(id)
            DemoRun.stop
            DemoRun.every = 1_000_000
          end
          after = settle(scene)
          failed = AnimTour.calls.select { |_i, ok| !ok }.map(&:first).uniq
          # a false from the first lookup only means "no animation under that name"; an error inside one is logged by EBDX
          AnimTour.warns.each { |w| flags << "FAILED #{w.to_s[/Unable to play animation for: (\S+)/, 1] || w.to_s[0, 80]}" }
          played = AnimTour.calls.select { |_i, ok| ok }.map(&:first).last
          # an alias resolves inside EBDX, so the call that succeeds carries the move's own ID
          flags << "PLAYED #{played || 'nothing'}" if played != want && !([:own, :alias].include?(kind) && played == id)
          # Transform turns the user's sprite into the target's, as it should; the tour puts the user's own back
          changes_sprite = CHANGES_SPRITE.include?(want)
          if changes_sprite
            spr = scene.sprites["pokemon_#{user.index}"]
            (spr.setPokemonBitmap(user.pokemon, user.index.even?) rescue nil) if spr
          end
          rebase = changes_sprite
          2.times do |i|
            next if !base[i] || !after[i]
            diff = base[i].keys.select do |k|
              a, b = base[i][k], after[i][k]
              (a.is_a?(Numeric) && b.is_a?(Numeric)) ? (a - b).abs > 3 : a != b
            end
            next if diff.empty?
            # these send a Pokemon off the field, so its sprite is meant to stay gone: put it back and say nothing
            if (diff - [:visible, :opacity]).empty? && LEAVES_FIELD[want] == ((i == user.index) ? :user : :target)
              restore(scene, i, base[i])
              next
            end
            flags << "LEFTOVER #{i == 0 ? 'player' : 'foe'}: " + diff.map { |k| "#{k} #{base[i][k].inspect}->#{after[i][k].inspect}" }.join(", ") if !changes_sprite
            restore(scene, i, base[i])              # so the next animation starts from a clean sprite
            rebase = true
          end
          base = settle(scene) if rebase            # one animation's leftover must not be charged to the next ones
          flagged += 1 if !flags.empty?
          done += 1
          DemoRun.log(format("ANIM %s %s %s:%s %.1f%s", id, dir, kind, want, dt, flags.empty? ? "" : "  " + flags.join(" | ")))
        end
      end
      DemoRun.log("RESULT anim tour: #{done} animations of #{ids.length} moves, #{flagged} with a flag")
    end
  end

  module EliteBattle
    class << self
      alias animtour_playMoveAnimation playMoveAnimation unless method_defined?(:animtour_playMoveAnimation)
      def playMoveAnimation(id, *args)
        AnimTour.depth += 1
        ret = animtour_playMoveAnimation(id, *args)
        AnimTour.depth -= 1
        AnimTour.calls << [id, ret ? true : false] if AnimTour.calls
        return ret
      end
    end
  end

  class Battle
    alias animtour_pbCommandPhase pbCommandPhase unless method_defined?(:animtour_pbCommandPhase)
    def pbCommandPhase
      if AnimTour.active
        AnimTour.active = false
        lg = EliteBattle.log
        if lg && !lg.respond_to?(:animtour_warn)
          lg.singleton_class.send(:alias_method, :animtour_warn, :warn)
          lg.define_singleton_method(:warn) { |msg| AnimTour.warns << msg; animtour_warn(msg) }
        end
        begin
          AnimTour.run(self)
        rescue Exception => e
          raise if e.is_a?(SystemExit)
          DemoRun.log("EXCEPTION in the tour itself #{e.class}: #{e.message}\n  " + (e.backtrace || []).first(12).join("\n  "))
        end
        @decision = 3
        return
      end
      animtour_pbCommandPhase
    end
  end

  class << DemoRun
    def run
      self.started = true
      File.write("#{DemoRun::ROOT}/demo.log", "") rescue Dir.mkdir(DemoRun::ROOT)
      log("anim tour boot ok: plugins #{PluginManager.plugins.inspect}")
      Graphics.transition(0)
      PrismfallMaps.define_singleton_method(:apply_start_position) { false } if defined?(PrismfallMaps)
      Game.start_new
      $scene.createSpritesets
      30.times { Graphics.update; $scene.miniupdate }
      $player.name = "Tester"
      $PokemonSystem.textspeed = 2
      $PokemonSystem.battlescene = 0
      Prismfall.record_starter(:CHARMANDER)
      $player.badges = Array.new(18) { true }
      self.every = 1_000_000 if respond_to?(:every=)          # no frames unless ANIM_SHOTS asks
      AnimTour.active = true
      battle("anim_tour", [mon(:AEGISLASH, 80, [:KINGSSHIELD, :IRONHEAD, :SHADOWSNEAK, :SACREDSWORD])], :turns => 2) do
        setBattleRule("canLose")
        WildBattle.start(:SNORLAX, 80)
      end
      log("done")
    end
  end
end
