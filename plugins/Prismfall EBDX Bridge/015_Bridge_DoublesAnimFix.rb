#===============================================================================
# Prismfall EBDX Bridge - 015 Global 2v2 / Multi-Battle Move Animation Fix
#-------------------------------------------------------------------------------
# Fixes four systemic EBDX double-battle move animation defects globally across
# every 2v2, 2v1, 1v2, and 3v3 fight in Prismfall (without modifying base EBDX):
#
# 1. Battle::Scene#getRealVector(targetindex, player):
#    Stock EBDX divided by @battle.pbParty(side).length (which is 6 in a 6v6!)
#    instead of the active side size / actual room anchor ex, shifting camera X
#    by up to -96 px in the wrong direction and shoving battlers off-screen!
#    Now computes the exact screen-X shift from battlebg.battler(targetindex).ex
#    relative to the single-battle room center (116 ally / 234 foe) scaled by
#    the target vector's room zoom.
#
# 2. DynamicPokemonSprite#getCenter(zoom) & #getAnchor(zoom):
#    Uses the cached visible opaque pixel bounding-box center [vis_cx, vis_cy]
#    (from 012_Bridge_BattlePresentation.rb) relative to grounded @ox/@oy and
#    live zoom_x/zoom_y so every projectile, beam, slash, and impact locks onto
#    the Pokémon's actual body center rather than empty canvas margins!
#
# 3. Move Animation Start/End State Hygiene + Legacy Animation Scaling:
#    - Wraps Battle::Scene#pbAnimation to settle sprite alignment cleanly at
#      start and guarantee full origin/tone/color/angle/zoom restoration in
#      `ensure` after every move animation completes.
#    - Fixes Battle::Scene#pbAnimationCore to align legacy move trajectories to
#      exact visual centers (getCenter(true)), and respects pf_scale_mult inside
#      pbSpriteSetAnimFrame so legacy animations never blow up player sprites.
#
# 4. 2v2-Accurate Projectile, Beam & Psychic Move Animations:
#    Replaces stock EBDX animations that hardcoded single-battle defaultvector
#    trajectories, overshot into the sky without stopping at the target, or
#    added unscaled zoom (+0.04 * 2) that blew up sprites mid-move:
#      - :DARKPULSE, :AURASPHERE, :VACUUMWAVE, :FORCEPALM
#      - :ECHOEDVOICE / :BUGBUZZ
#      - :PSYCHIC
#      - :FOCUSBLAST
#      - :SHADOWBALL
#===============================================================================
module PrismfallEBDX
  DOUBLES_ANIM_FIX = true

  module_function

  # Exact horizontal room-to-screen zoom factor at a target camera vector.
  def room_bg_zoom_x_at_vector(scene, vector)
    return 2.0 if !scene || !vector
    bg_room = scene.sprites ? scene.sprites["battlebg"] : nil
    defvec = EliteBattle.get_vector(:MAIN, scene.battle) rescue [102, 408, 32, 342, 1, 1]
    base_scale = (bg_room ? bg_room.instance_variable_get(:@scale) : nil).to_f
    base_scale = 2.0 if base_scale <= 0.0
    vec_obj = scene.respond_to?(:vector) ? scene.vector : nil
    if vec_obj && vec_obj.respond_to?(:spoof)
      sx, _sy = vec_obj.spoof(defvec)
      vx2, _vy2 = vec_obj.spoof(vector)
      denom = (sx - defvec[0]).to_f
      numer = (vx2 - vector[0]).to_f
      if denom.abs > 1.0 && numer > 0.0
        ratio = (numer / denom).abs
        return base_scale * (ratio ** 0.6)
      end
    end
    # Analytic fallback using angle & scale directly (vector[2]=deg, vector[3]=len)
    ang0 = defvec[2].to_f * Math::PI / 180.0
    ang1 = vector[2].to_f * Math::PI / 180.0
    denom = defvec[3].to_f * Math.cos(ang0)
    numer = vector[3].to_f * Math.cos(ang1)
    return base_scale if denom.abs < 1.0 || numer.abs < 1.0
    return base_scale * ((numer / denom).abs ** 0.6)
  end

  # Exact getRealVector calculation (unit-testable cleanly in headless harness!).
  def compute_real_vector(scene, targetindex, player)
    vector = EliteBattle.get_vector(:BATTLER, player).clone
    battle = scene ? scene.battle : nil
    return vector if !battle || !targetindex.is_a?(Integer)
    side = targetindex % 2
    side_size = battle.respond_to?(:pbSideSize) ? battle.pbSideSize(side) : 1
    return vector if side_size <= 1

    single_ex = (side == 0) ? 116.0 : 234.0
    target_ex = nil
    bg_room = (scene && scene.sprites) ? scene.sprites["battlebg"] : nil
    if bg_room && bg_room.respond_to?(:battler)
      pt = bg_room.battler(targetindex)
      target_ex = pt.ex.to_f if pt && pt.respond_to?(:ex) && pt.ex
    end
    if target_ex.nil?
      if side == 0 && PrismfallEBDX::DOUBLE_ALLY.key?(targetindex)
        target_ex = PrismfallEBDX::DOUBLE_ALLY[targetindex][0].to_f
      elsif side == 1 && PrismfallEBDX::DOUBLE_FOE.key?(targetindex)
        target_ex = PrismfallEBDX::DOUBLE_FOE[targetindex][0].to_f
      else
        target_ex = single_ex
      end
    end

    zoom_x = room_bg_zoom_x_at_vector(scene, vector)
    shift_x = ((target_ex - single_ex) * zoom_x).round
    # Clamp shift so the camera focuses cleanly without exposing backdrop edge voids
    shift_x = [[-110, shift_x].max, 110].min
    vector[0] = vector[0] - shift_x
    return vector
  end
end

if defined?(EliteBattle) && defined?(DynamicPokemonSprite)
  class DynamicPokemonSprite
    alias pf_anim_getCenter getCenter unless method_defined?(:pf_anim_getCenter)
    def getCenter(zoom = true)
      if PrismfallEBDX::DOUBLES_ANIM_FIX && !is_a?(DynamicTrainerSprite) && @bitmap && @sprite && !@sprite.disposed?
        bbox = PrismfallEBDX.sprite_visible_bbox(@bitmap)
        if bbox
          zx = zoom ? self.zoom_x.to_f : 1.0
          zy = zoom ? self.zoom_y.to_f : 1.0
          zx = 1.0 if zx <= 0.01
          zy = 1.0 if zy <= 0.01
          cx = self.x + (bbox[6] - self.ox) * zx
          cy = self.y + (bbox[7] - self.oy) * zy
          return cx.round, cy.round
        end
      end
      return pf_anim_getCenter(zoom)
    end

    alias pf_anim_getAnchor getAnchor unless method_defined?(:pf_anim_getAnchor)
    def getAnchor(zoom = true)
      return getCenter(zoom) if PrismfallEBDX::DOUBLES_ANIM_FIX && !is_a?(DynamicTrainerSprite)
      return pf_anim_getAnchor(zoom)
    end
  end
end

if defined?(pbSpriteSetAnimFrame) && !defined?(pf_anim_pbSpriteSetAnimFrame)
  alias pf_anim_pbSpriteSetAnimFrame pbSpriteSetAnimFrame
  def pbSpriteSetAnimFrame(sprite, frame, user = nil, target = nil, inEditor = false)
    return if !sprite
    pf_anim_pbSpriteSetAnimFrame(sprite, frame, user, target, inEditor)
    if PrismfallEBDX::DOUBLES_ANIM_FIX && !inEditor && sprite.respond_to?(:pf_scale_mult) &&
       !sprite.is_a?(DynamicTrainerSprite) && sprite.respond_to?(:pf_set_raw_zoom)
      m = sprite.pf_scale_mult.to_f
      if m > 0.0 && m < 0.999
        sprite.pf_set_raw_zoom(sprite.zoom_x * m, sprite.zoom_y * m)
      end
    end
  end
end

if defined?(Battle::Scene) && defined?(EliteBattle)
  class Battle::Scene
    alias pf_anim_getRealVector getRealVector unless method_defined?(:pf_anim_getRealVector)
    def getRealVector(targetindex, player)
      return pf_anim_getRealVector(targetindex, player) if !PrismfallEBDX::DOUBLES_ANIM_FIX
      return PrismfallEBDX.compute_real_vector(self, targetindex, player)
    end

    # Legacy animation player: map user & target straight onto exact visual centers!
    if method_defined?(:pbAnimationCore)
      alias pf_anim_pbAnimationCore pbAnimationCore unless method_defined?(:pf_anim_pbAnimationCore)
      def pbAnimationCore(animation, user, target, oppMove = false)
        return pf_anim_pbAnimationCore(animation, user, target, oppMove) if !PrismfallEBDX::DOUBLES_ANIM_FIX || !animation
        @briefMessage = false
        pbHideAllDataboxes
        userSprite   = user   ? @sprites["pokemon_#{user.index}"]   : nil
        targetSprite = target ? @sprites["pokemon_#{target.index}"] : nil
        oldUserX   = userSprite   ? userSprite.x   : 0
        oldUserY   = userSprite   ? userSprite.y   : 0
        oldTargetX = targetSprite ? targetSprite.x : oldUserX
        oldTargetY = targetSprite ? targetSprite.y : oldUserY
        ucx, ucy = (userSprite && userSprite.respond_to?(:getCenter)) ? userSprite.getCenter(true) : [oldUserX, oldUserY - 48]
        tcx, tcy = (targetSprite && targetSprite.respond_to?(:getCenter)) ? targetSprite.getCenter(true) : [ucx, ucy]
        userSprite.legacy_anim = true if userSprite
        targetSprite.legacy_anim = true if targetSprite
        animPlayer = PBAnimationPlayerX.new(animation, user, target, self, oppMove)
        animPlayer.setLineTransform(
          Battle::Scene::FOCUSUSER_X,   Battle::Scene::FOCUSUSER_Y,
          Battle::Scene::FOCUSTARGET_X, Battle::Scene::FOCUSTARGET_Y,
          ucx, ucy, tcx, tcy
        )
        @sprites["battlebg"].defocus if @sprites["battlebg"]
        begin
          animPlayer.start
          i = 0
          loop do
            animPlayer.update
            pbGraphicsUpdate
            pbInputUpdate
            animateScene
            i += 1
            clearMessageWindow if i == 16
            break if animPlayer.animDone?
          end
        ensure
          animPlayer.dispose if animPlayer
          @sprites["battlebg"].focus if @sprites["battlebg"]
          if userSprite && !userSprite.disposed?
            userSprite.x = oldUserX
            userSprite.y = oldUserY
            userSprite.pbSetOrigin
            userSprite.legacy_anim = false
          end
          if targetSprite && !targetSprite.disposed?
            targetSprite.x = oldTargetX
            targetSprite.y = oldTargetY
            targetSprite.pbSetOrigin
            targetSprite.legacy_anim = false
          end
          animateScene(true)
          pbShowAllDataboxes
          clearMessageWindow
        end
      end
    end

    # Move start/end hygiene: clean alignment at start & guaranteed full sprite/camera recovery at end!
    if method_defined?(:pbAnimation)
      alias pf_anim_pbAnimation pbAnimation unless method_defined?(:pf_anim_pbAnimation)
      def pbAnimation(moveid, user, targets, hitnum = 0)
        return pf_anim_pbAnimation(moveid, user, targets, hitnum) if !PrismfallEBDX::DOUBLES_ANIM_FIX
        if @battle && @battle.battlescene && @sprites
          animateScene(true)
        end
        begin
          return pf_anim_pbAnimation(moveid, user, targets, hitnum)
        ensure
          if @battle && @sprites
            @sprites["battlebg"].focus if @sprites["battlebg"] && @sprites["battlebg"].respond_to?(:focus)
            @vector.inc = 0.2 if @vector && @vector.respond_to?(:inc=)
            @battle.battlers.each_with_index do |b, idx|
              next if !b || b.fainted?
              sp = @sprites["pokemon_#{idx}"]
              next if !sp || sp.disposed? || sp.is_a?(DynamicTrainerSprite)
              sp.pbSetOrigin if sp.respond_to?(:pbSetOrigin)
              sp.angle = 0 if sp.respond_to?(:angle=)
              sp.tone = Tone.new(0, 0, 0, 0) if sp.respond_to?(:tone=)
              sp.color = Color.new(0, 0, 0, 0) if sp.respond_to?(:color=)
            end
            animateScene(true)
          end
        end
      end
    end
  end
end

#===============================================================================
# 2v2-Accurate Replacements for Hardcoded Single-Vector EBDX Move Animations
#===============================================================================
if defined?(EliteBattle) && EliteBattle.respond_to?(:defineMoveAnimation)
  module PrismfallEBDX
    # Unified accurate pulse-projectile animation for :DARKPULSE, :AURASPHERE,
    # :VACUUMWAVE, :FORCEPALM (replaces hardcoded defaultvector off-target drift!)
    def self.define_pulse_shot_anim(move_sym, bg_path, cir_path, spark_path, shot_path, se_charge, se_fire, hit_color)
      EliteBattle.defineMoveAnimation(move_sym) do
        vector_u = @scene.getRealVector(@userIndex, @userIsPlayer)
        fp = {}
        fp["bg"] = ScrollingSprite.new(@viewport)
        fp["bg"].speed = 64
        fp["bg"].setBitmap(bg_path)
        fp["bg"].color = Color.new(0, 0, 0, 255)
        fp["bg"].opacity = 0

        fp["cir"] = Sprite.new(@viewport)
        fp["cir"].bitmap = pbBitmap(cir_path)
        fp["cir"].ox = fp["cir"].bitmap.width / 2
        fp["cir"].oy = fp["cir"].bitmap.height / 2
        fp["cir"].z = @userSprite.z + 1
        fp["cir"].mirror = @userIsPlayer
        fp["cir"].zoom_x = @userIsPlayer ? 0.85 : 0.75
        fp["cir"].zoom_y = @userIsPlayer ? 0.85 : 0.75
        fp["cir"].opacity = 0

        @sprites["battlebg"].defocus
        @vector.set(vector_u)
        for i in 0...28
          if i < 8
            fp["bg"].opacity += 32
          else
            fp["bg"].color.alpha = [fp["bg"].color.alpha - 32, 0].max
            ux, uy = @userSprite.getCenter(true)
            fp["cir"].x = ux
            fp["cir"].y = uy
            fp["cir"].angle += 24 * (@userIsPlayer ? -1 : 1)
            fp["cir"].opacity = [fp["cir"].opacity + 28, 255].min
          end
          pbSEPlay(se_charge, 80) if i == 8
          fp["bg"].update
          @scene.wait(1, true)
        end

        # Reset cleanly to :MAIN so BOTH user & target are visible in 2v2 before firing!
        @vector.reset
        8.times do
          ux, uy = @userSprite.getCenter(true)
          fp["cir"].x = ux
          fp["cir"].y = uy
          fp["cir"].angle += 24 * (@userIsPlayer ? -1 : 1)
          fp["bg"].update
          @scene.wait(1, true)
        end

        ux, uy = @userSprite.getCenter(true)
        tx, ty = @targetSprite.getCenter(true)

        # Burst particles radiating around user on launch
        dx = []; dy = []
        for j in 0...8
          fp["#{j}s"] = Sprite.new(@viewport)
          fp["#{j}s"].bitmap = pbBitmap(spark_path)
          fp["#{j}s"].src_rect.set(rand(3) * 36, 0, 36, 36)
          fp["#{j}s"].ox = 18
          fp["#{j}s"].oy = 18
          r = 68
          rx, ry = randCircleCord(r)
          fp["#{j}s"].x = ux
          fp["#{j}s"].y = uy
          fp["#{j}s"].z = @userSprite.z + 2
          fp["#{j}s"].zoom_x = 0.65
          fp["#{j}s"].zoom_y = 0.65
          dx.push(ux - r + rx)
          dy.push(uy - r + ry)
        end

        # Shot sprite starts DEAD-CENTER on user and tracks exact t=0..1 to target!
        fp["shot"] = Sprite.new(@viewport)
        fp["shot"].bitmap = pbBitmap(shot_path)
        fp["shot"].ox = fp["shot"].bitmap.width / 2
        fp["shot"].oy = fp["shot"].bitmap.height / 2
        fp["shot"].z = [@userSprite.z, @targetSprite.z].max + 2
        fp["shot"].x = ux
        fp["shot"].y = uy
        fp["shot"].zoom_x = @userIsPlayer ? 0.9 : 0.7
        fp["shot"].zoom_y = @userIsPlayer ? 0.9 : 0.7
        fp["shot"].opacity = 255
        pbSEPlay(se_fire, 85)

        flight = 14
        for i in 0...flight
          t = (i + 1).to_f / flight
          ux, uy = @userSprite.getCenter(true)
          tx, ty = @targetSprite.getCenter(true)
          ang = -Math.atan2(ty - uy, tx - ux) * (180.0 / Math::PI)
          fp["shot"].angle = ang
          fp["shot"].x = (ux + (tx - ux) * t).round
          fp["shot"].y = (uy + (ty - uy) * t).round
          sz = (@userIsPlayer ? (0.9 - 0.25 * t) : (0.7 + 0.25 * t))
          fp["shot"].zoom_x = sz
          fp["shot"].zoom_y = sz
          fp["cir"].opacity = [fp["cir"].opacity - 24, 0].max
          fp["cir"].x = ux
          fp["cir"].y = uy
          for j in 0...8
            fp["#{j}s"].x += (dx[j] - fp["#{j}s"].x) * 0.25
            fp["#{j}s"].y += (dy[j] - fp["#{j}s"].y) * 0.25
            fp["#{j}s"].opacity = [fp["#{j}s"].opacity - 22, 0].max
          end
          fp["bg"].update
          @scene.wait(1, true)
        end

        # Impact burst DEAD-CENTER on target + clean stop & dissipate (ZERO off-screen overshoot!)
        pbSEPlay("EBDX/Anim/normal2", 80)
        tx, ty = @targetSprite.getCenter(true)
        fp["shot"].x = tx
        fp["shot"].y = ty
        @targetSprite.color = hit_color.clone
        base_ox = @targetSprite.ox
        14.times do |i|
          t = (i + 1) / 14.0
          tx, ty = @targetSprite.getCenter(true)
          fp["shot"].x = tx
          fp["shot"].y = ty
          fp["shot"].zoom_x += 0.08
          fp["shot"].zoom_y += 0.08
          fp["shot"].opacity = [(255 * (1.0 - t)).round, 0].max
          @targetSprite.ox = base_ox + ((i % 2 == 0) ? 4 : -4) * (i < 10 ? 1 : 0)
          @targetSprite.color.alpha = [(190 * (1.0 - t)).round, 0].max
          @targetSprite.still
          fp["bg"].color.alpha = [fp["bg"].color.alpha + 18, 255].min
          fp["bg"].update
          @scene.wait(1, true)
        end
        @targetSprite.ox = base_ox
        @targetSprite.color = Color.new(0, 0, 0, 0)
        10.times do
          fp["bg"].opacity = [fp["bg"].opacity - 26, 0].max
          fp["bg"].update
          @scene.wait(1, true)
        end
        @sprites["battlebg"].focus
        pbDisposeSpriteHash(fp)
      end
    end
  end

  PrismfallEBDX.define_pulse_shot_anim(
    :DARKPULSE,
    "Graphics/EBDX/Animations/Moves/eb093_bg_2",
    "Graphics/EBDX/Animations/Moves/eb093_1_2",
    "Graphics/EBDX/Animations/Moves/eb093_2_2",
    "Graphics/EBDX/Animations/Moves/eb093_3_2",
    "EBDX/Anim/ghost3", "Anim/Nightshade",
    Color.new(112, 48, 152, 190)
  )
  PrismfallEBDX.define_pulse_shot_anim(
    :AURASPHERE,
    "Graphics/EBDX/Animations/Moves/eb093_bg",
    "Graphics/EBDX/Animations/Moves/eb093",
    "Graphics/EBDX/Animations/Moves/eb093_2",
    "Graphics/EBDX/Animations/Moves/eb093_3",
    "Anim/eb_grass2", "EBDX/Anim/normal5",
    Color.new(86, 178, 255, 190)
  )
  PrismfallEBDX.define_pulse_shot_anim(
    :VACUUMWAVE,
    "Graphics/EBDX/Animations/Moves/eb536_bg",
    "Graphics/EBDX/Animations/Moves/eb093_1_3",
    "Graphics/EBDX/Animations/Moves/eb093_2_3",
    "Graphics/EBDX/Animations/Moves/eb093_3_3",
    "Anim/grass2", "EBDX/Anim/normal5",
    Color.new(150, 210, 255, 190)
  )
  PrismfallEBDX.define_pulse_shot_anim(
    :FORCEPALM,
    "Graphics/EBDX/Animations/Moves/eb536_bg",
    "Graphics/EBDX/Animations/Moves/eb093_1_3",
    "Graphics/EBDX/Animations/Moves/eb093_2_3",
    "Graphics/EBDX/Animations/Moves/eb093_3_3",
    "Anim/grass2", "EBDX/Anim/normal5",
    Color.new(255, 168, 96, 190)
  )

  #-----------------------------------------------------------------------------
  # :ECHOEDVOICE / :BUGBUZZ — Crisp acoustic wave stream from exact user center
  # straight into exact target center (stops & bursts ON target; ZERO sky drift!)
  #-----------------------------------------------------------------------------
  EliteBattle.defineMoveAnimation(:BUGBUZZ) do
    EliteBattle.playMoveAnimation(:ECHOEDVOICE, @scene, @userIndex, @targetIndex, @hitNum, @multiHit, nil, false)
  end

  EliteBattle.defineMoveAnimation(:ECHOEDVOICE) do
    fp = {}
    fp["bg"] = Sprite.new(@viewport)
    fp["bg"].bitmap = Bitmap.new(@viewport.width, @viewport.height)
    fp["bg"].bitmap.fill_rect(0, 0, @viewport.width, @viewport.height, Color.new(10, 14, 24, 255))
    fp["bg"].opacity = 0

    wave_n = 18
    wave_bmp = pbBitmap("Graphics/EBDX/Animations/Moves/eb612_4")
    wave_n.times do |j|
      sp = Sprite.new(@viewport)
      sp.bitmap = wave_bmp
      sp.ox = wave_bmp.width / 2
      sp.oy = wave_bmp.height / 2
      sp.opacity = 0
      sp.z = [@userSprite.z, @targetSprite.z].max + 2
      fp["w#{j}"] = sp
    end

    @sprites["battlebg"].defocus
    @vector.reset
    8.times do
      fp["bg"].opacity = [fp["bg"].opacity + 18, 130].min
      @scene.wait(1, true)
    end

    pbSEPlay("Anim/Psych Up", 85)
    pbSEPlay("Cries/#{@userSprite.species}", 90) rescue nil
    base_ox = @targetSprite.ox
    flight = 16
    total = wave_n * 2 + flight + 10

    total.times do |i|
      ux, uy = @userSprite.getCenter(true)
      tx, ty = @targetSprite.getCenter(true)
      ang = -Math.atan2(ty - uy, tx - ux) * (180.0 / Math::PI)
      hit_now = false

      wave_n.times do |j|
        age = i - j * 2
        sp = fp["w#{j}"]
        if age < 0 || age > flight + 5
          sp.opacity = 0
          next
        end
        if age <= flight
          t = age.to_f / flight
          sp.x = (ux + (tx - ux) * t).round
          sp.y = (uy + (ty - uy) * t).round
          sp.angle = ang + ((j.even?) ? 0 : 180)
          sc = 0.45 + 0.55 * t
          sp.zoom_x = sc
          sp.zoom_y = sc
          sp.opacity = (age < 3) ? (age + 1) * 85 : 235
          hit_now = true if age == flight
        else
          # Expand & fade cleanly RIGHT ON the target!
          et = (age - flight) / 5.0
          sp.x = tx
          sp.y = ty
          sp.zoom_x = 1.0 + 0.45 * et
          sp.zoom_y = 1.0 + 0.45 * et
          sp.opacity = [(235 * (1.0 - et)).round, 0].max
        end
      end

      if hit_now
        pbSEPlay("EBDX/Anim/normal2", 65) if i % 6 == 0
      end
      if i >= flight && i < wave_n * 2 + flight
        @targetSprite.ox = base_ox + ((i % 2 == 0) ? 3 : -3)
        @targetSprite.still
      else
        @targetSprite.ox = base_ox
      end
      @scene.wait(1, true)
    end

    @targetSprite.ox = base_ox
    8.times do
      fp["bg"].opacity = [fp["bg"].opacity - 18, 0].max
      @scene.wait(1, true)
    end
    @sprites["battlebg"].focus
    pbDisposeSpriteHash(fp)
  end

  #-----------------------------------------------------------------------------
  # :PSYCHIC — Keeps iconic EBDX warp backdrop & camera focus, but scales the
  # telekinetic distortion relative to live zoom (NEVER blows up 2v2 sprites!).
  #-----------------------------------------------------------------------------
  EliteBattle.defineMoveAnimation(:PSYCHIC) do
    vector = @scene.getRealVector(@targetIndex, @targetIsPlayer)
    fp = {}
    fp["bg"] = ScrollingSprite.new(@viewport)
    fp["bg"].speed = 6
    fp["bg"].setBitmap("Graphics/EBDX/Animations/Moves/eb452", true)
    fp["bg"].color = Color.new(0, 0, 0, 255)
    fp["bg"].opacity = 0
    fp["bg"].oy = fp["bg"].src_rect.height / 2
    fp["bg"].y = @viewport.height / 2

    @vector.set(vector)
    @sprites["battlebg"].defocus
    base_ox = @targetSprite.ox
    base_zx = nil
    base_zy = nil
    zoom_dir = -1

    for i in 0...68
      pbSEPlay("EBDX/Anim/psychic1", 80) if i == 34
      pbSEPlay("EBDX/Anim/psychic2", 80) if i == 56
      if i < 10
        fp["bg"].opacity = [fp["bg"].opacity + 26, 255].min
      elsif i < 20
        fp["bg"].color.alpha = [fp["bg"].color.alpha - 26, 0].max
      elsif i >= 56
        base_zx ||= @targetSprite.zoom_x
        base_zy ||= @targetSprite.zoom_y
        k = (i - 55) / 12.0
        fp["bg"].color.alpha = [fp["bg"].color.alpha + 22, 255].min
        @targetSprite.tone = Tone.new((165 * k).round, (125 * k).round, (185 * k).round, 0)
        pulse = 1.0 + 0.16 * k
        if @targetSprite.respond_to?(:pf_set_raw_zoom)
          @targetSprite.pf_set_raw_zoom(base_zx * pulse, base_zy * pulse)
        else
          @targetSprite.zoom_x = base_zx * pulse
          @targetSprite.zoom_y = base_zy * pulse
        end
      elsif i >= 34
        @targetSprite.ox = base_ox + ((i % 2 == 0) ? 5 : -5)
        @targetSprite.still
      end
      zoom_dir *= -1 if i % 2 == 0
      fp["bg"].update
      fp["bg"].zoom_y += 0.04 * zoom_dir
      @scene.wait(1, i < 56)
    end

    @targetSprite.ox = base_ox
    base_zx ||= @targetSprite.zoom_x
    base_zy ||= @targetSprite.zoom_y
    10.times do |i|
      k = 1.0 - (i + 1) / 10.0
      @targetSprite.tone = Tone.new((165 * k).round, (125 * k).round, (185 * k).round, 0)
      pulse = 1.0 + 0.16 * k
      if @targetSprite.respond_to?(:pf_set_raw_zoom)
        @targetSprite.pf_set_raw_zoom(base_zx * pulse, base_zy * pulse)
      else
        @targetSprite.zoom_x = base_zx * pulse
        @targetSprite.zoom_y = base_zy * pulse
      end
      @targetSprite.still
      @scene.wait(1, false)
    end
    @targetSprite.tone = Tone.new(0, 0, 0, 0)
    @vector.reset if !@multiHit
    10.times do
      fp["bg"].opacity = [fp["bg"].opacity - 26, 0].max
      @targetSprite.still
      @scene.wait(1, true)
    end
    @sprites["battlebg"].focus
    pbDisposeSpriteHash(fp)
  end

  #-----------------------------------------------------------------------------
  # :FOCUSBLAST — Settles on user, charges dead-center on user, fires clean
  # 0..100% trajectory straight into target center, and detonates ON target!
  #-----------------------------------------------------------------------------
  EliteBattle.defineMoveAnimation(:FOCUSBLAST) do
    @vector.set(@scene.getRealVector(@userIndex, @userIsPlayer))
    fp = {}
    fp["bg"] = Sprite.new(@viewport)
    fp["bg"].create_rect(@viewport.width, @viewport.height, Color.black)
    fp["bg"].opacity = 0
    @sprites["battlebg"].defocus
    16.times do
      fp["bg"].opacity = [fp["bg"].opacity + 11, 175].min
      @scene.wait(1, true)
    end

    ux, uy = @userSprite.getCenter(true)
    fp["glow"] = Sprite.new(@viewport)
    fp["glow"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/eb633_3")
    fp["glow"].center!
    fp["glow"].x = ux; fp["glow"].y = uy
    fp["glow"].opacity = 0; fp["glow"].z = @userSprite.z + 1

    fp["circle"] = Sprite.new(@viewport)
    fp["circle"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/eb633_4")
    fp["circle"].center!
    fp["circle"].x = ux; fp["circle"].y = uy
    fp["circle"].zoom_x = 0.1; fp["circle"].zoom_y = 0.1
    fp["circle"].opacity = 0; fp["circle"].z = @userSprite.z + 2

    8.times do |j|
      fp["s#{j}"] = Sprite.new(@viewport)
      fp["s#{j}"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/eb633_2")
      fp["s#{j}"].center!
      r = 72
      rx, ry = randCircleCord(r)
      fp["s#{j}"].x = ux - r + rx
      fp["s#{j}"].y = uy - r + ry
      fp["s#{j}"].opacity = 0
      fp["s#{j}"].z = @userSprite.z + 1
    end

    pbSEPlay("Anim/Harden", 80)
    for i in 0...44
      pbSEPlay("Anim/Saint8", 80) if i == 22
      ux, uy = @userSprite.getCenter(true)
      fp["glow"].x = ux; fp["glow"].y = uy
      fp["circle"].x = ux; fp["circle"].y = uy
      t = (i + 1) / 44.0
      fp["circle"].zoom_x = 0.15 + 0.85 * t
      fp["circle"].zoom_y = 0.15 + 0.85 * t
      fp["circle"].opacity = [(t * 320).round, 255].min
      fp["glow"].opacity = [(t * 210).round, 180].min
      fp["glow"].angle += 10
      8.times do |j|
        fp["s#{j}"].opacity = [fp["s#{j}"].opacity + 28, 220].min if i < 30
        fp["s#{j}"].opacity = [fp["s#{j}"].opacity - 24, 0].max if i >= 30
        fp["s#{j}"].x += (ux - fp["s#{j}"].x) * 0.14
        fp["s#{j}"].y += (uy - fp["s#{j}"].y) * 0.14
      end
      @scene.wait(1, true)
    end

    # Pull back to :MAIN so trajectory from user -> target is crisp and unobstructed in 2v2!
    @vector.reset
    fp["glow"].visible = false
    fp["circle"].z = [@userSprite.z, @targetSprite.z].max + 2
    pbSEPlay("EBDX/Anim/move2", 85)
    pbSEPlay("EBDX/Anim/normal5", 80)

    flight = 14
    for i in 0...flight
      t = (i + 1).to_f / flight
      ux, uy = @userSprite.getCenter(true)
      tx, ty = @targetSprite.getCenter(true)
      fp["circle"].x = (ux + (tx - ux) * t).round
      fp["circle"].y = (uy + (ty - uy) * t).round
      sc = 0.95 - 0.15 * t
      fp["circle"].zoom_x = sc
      fp["circle"].zoom_y = sc
      @scene.wait(1, true)
    end
    fp["circle"].visible = false

    # Impact explosion DEAD-CENTER on @targetSprite!
    pbSEPlay("EBDX/Anim/iron4", 85)
    pbSEPlay("EBDX/Anim/iron1", 80)
    tx, ty = @targetSprite.getCenter(true)
    base_ox = @targetSprite.ox
    20.times do |j|
      fp["r#{j}"] = Sprite.new(@viewport)
      fp["r#{j}"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/eb633_9")
      fp["r#{j}"].center!
      fp["r#{j}"].x = tx; fp["r#{j}"].y = ty
      r = 38 + rand(44)
      rx, ry = randCircleCord(r)
      fp["r#{j}"].end_x = tx - r + rx
      fp["r#{j}"].end_y = ty - r + ry
      fp["r#{j}"].z = @targetSprite.z + 2
      fp["r#{j}"].zoom_x = 0.75; fp["r#{j}"].zoom_y = 0.75
    end
    24.times do |i|
      t = (i + 1) / 24.0
      20.times do |j|
        fp["r#{j}"].x += (fp["r#{j}"].end_x - fp["r#{j}"].x) * 0.16
        fp["r#{j}"].y += (fp["r#{j}"].end_y - fp["r#{j}"].y) * 0.16
        fp["r#{j}"].opacity = [(255 * (1.0 - t)).round, 0].max
      end
      @targetSprite.ox = base_ox + ((i % 2 == 0) ? 4 : -4) * (i < 16 ? 1 : 0)
      @targetSprite.still
      @scene.wait(1, true)
    end
    @targetSprite.ox = base_ox
    10.times do
      fp["bg"].opacity = [fp["bg"].opacity - 20, 0].max
      @scene.wait(1, true)
    end
    @sprites["battlebg"].focus
    pbDisposeSpriteHash(fp)
  end

  #-----------------------------------------------------------------------------
  # :SHADOWBALL — Charges cleanly at user center (NOT mid-screen in 2v2!),
  # shoots straight to target center, and bursts ON target!
  #-----------------------------------------------------------------------------
  EliteBattle.defineMoveAnimation(:SHADOWBALL) do
    @vector.reset
    ux, uy = @userSprite.getCenter(true)
    fp = {}
    14.times do |j|
      fp["p#{j}"] = Sprite.new(@viewport)
      fp["p#{j}"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/eb175_2")
      fp["p#{j}"].oy = fp["p#{j}"].bitmap.height / 2
      fp["p#{j}"].x = ux; fp["p#{j}"].y = uy
      fp["p#{j}"].ox = -96; fp["p#{j}"].angle = rand(360)
      fp["p#{j}"].opacity = 0; fp["p#{j}"].z = @userSprite.z + 2
    end
    fp["circle"] = Sprite.new(@viewport)
    fp["circle"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/eb175")
    fp["circle"].center!
    fp["circle"].x = ux; fp["circle"].y = uy
    fp["circle"].zoom_x = 0.0; fp["circle"].zoom_y = 0.0
    fp["circle"].z = [@userSprite.z, @targetSprite.z].max + 2

    pbSEPlay("Anim/Heal4", 80)
    32.times do |i|
      ux, uy = @userSprite.getCenter(true)
      fp["circle"].x = ux; fp["circle"].y = uy
      fp["circle"].zoom_x = [fp["circle"].zoom_x + 0.05, 0.9].min
      fp["circle"].zoom_y = [fp["circle"].zoom_y + 0.05, 0.9].min
      fp["circle"].angle += 10
      14.times do |j|
        next if j > i / 2
        fp["p#{j}"].x = ux; fp["p#{j}"].y = uy
        if fp["p#{j}"].ox >= -12
          fp["p#{j}"].ox = -96
          fp["p#{j}"].angle = rand(360)
          fp["p#{j}"].opacity = 0
        end
        fp["p#{j}"].opacity = [fp["p#{j}"].opacity + 36, 235].min
        fp["p#{j}"].ox += 14
      end
      @scene.wait(1, true)
    end
    14.times { |j| fp["p#{j}"].visible = false }

    fp["circle2"] = Sprite.new(@viewport)
    fp["circle2"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/eb175_3")
    fp["circle2"].center!
    fp["circle2"].x = ux; fp["circle2"].y = uy
    fp["circle2"].z = [@userSprite.z, @targetSprite.z].max + 2
    fp["circle"].visible = false

    pbSEPlay("Anim/Flash", 85)
    flight = 12
    flight.times do |i|
      t = (i + 1).to_f / flight
      ux, uy = @userSprite.getCenter(true)
      tx, ty = @targetSprite.getCenter(true)
      fp["circle2"].x = (ux + (tx - ux) * t).round
      fp["circle2"].y = (uy + (ty - uy) * t).round
      fp["circle2"].angle += 14
      @scene.wait(1, true)
    end
    fp["circle2"].visible = false

    tx, ty = @targetSprite.getCenter(true)
    @targetSprite.color = Color.new(122, 71, 109, 200)
    base_ox = @targetSprite.ox
    16.times do |j|
      fp["i#{j}"] = Sprite.new(@viewport)
      fp["i#{j}"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/eb175_4")
      fp["i#{j}"].ox = fp["i#{j}"].bitmap.width / 2
      fp["i#{j}"].oy = fp["i#{j}"].bitmap.height
      fp["i#{j}"].angle = j * (360 / 16) + rand(12)
      fp["i#{j}"].z = @targetSprite.z + 2
      fp["i#{j}"].x = tx; fp["i#{j}"].y = ty
    end
    20.times do |i|
      t = (i + 1) / 20.0
      16.times do |j|
        fp["i#{j}"].oy += 6
        fp["i#{j}"].opacity = [(255 * (1.0 - t)).round, 0].max
      end
      @targetSprite.color.alpha = [(200 * (1.0 - t)).round, 0].max
      @targetSprite.ox = base_ox + ((i % 2 == 0) ? 3 : -3) * (i < 12 ? 1 : 0)
      @targetSprite.still
      @scene.wait(1, true)
    end
    @targetSprite.ox = base_ox
    @targetSprite.color = Color.new(0, 0, 0, 0)
    pbDisposeSpriteHash(fp)
  end
end
