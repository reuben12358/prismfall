#===============================================================================
# Prismfall EBDX Bridge - 017 Z-Power surge
#-------------------------------------------------------------------------------
# No art here: this file gives a Z-move the build-up it never had, out of pieces Elite Battle DX already ships.
#
# Until 2026-12-10 a Z-move was two lines of text and then the animation of an ordinary move (Breakneck Blitz played
# Giga Impact, Bloom Doom played Frenzy Plant: 016_Bridge_MoveAnimWiring.rb). Nothing on screen said "this is the
# one big move of the battle".
#
# Now the Z-Power plugin plays the common animation "ZPower" between "surrounded itself with its Z-Power!" and
# "unleashed its full-force Z-Move!" (PrismfallZ.on_unleash), and this file defines it for Elite Battle DX:
#   1. the databoxes go, the camera closes on the user, the backdrop drops back;
#   2. light gathers into the user while an aura in the colour of the move's TYPE rises around it and the user
#      takes that colour;
#   3. rays break out of it, the screen flashes in the type's colour, the scene shakes and the user cries out;
#   4. the camera returns, and the Z-move's own animation plays as before.
# About 2.5 seconds. Without Elite Battle DX there is no common animation called "ZPower" and nothing plays.
#
# The sprites are the ones EBDX's Mega Evolution and Aura Flare animations use (ebMega001-006, Pictures/impact), and
# the sounds are ones it ships. What would make it better is art, which is Gemini's: see Z_SURGE_ART below, the
# hooks a later version can fill without touching the code (a symbol per type, a backdrop per type, a sound).
#===============================================================================
module PrismfallEBDX
  # The colour of each type's Z-Power (the Z-Crystals' own colours, close to the Prism Arena HUD's).
  Z_SURGE_COLORS = {
    :NORMAL   => [226, 222, 204], :FIRE    => [250, 112,  48], :WATER  => [ 64, 164, 252],
    :ELECTRIC => [252, 216,  48], :GRASS   => [ 84, 210,  90], :ICE    => [128, 232, 248],
    :FIGHTING => [224,  76,  60], :POISON  => [188,  82, 216], :GROUND => [226, 174,  88],
    :FLYING   => [152, 172, 252], :PSYCHIC => [250,  96, 156], :BUG    => [166, 206,  52],
    :ROCK     => [200, 172, 104], :GHOST   => [140, 104, 216], :DRAGON => [110,  96, 252],
    :DARK     => [118,  92, 132], :STEEL   => [178, 192, 214], :FAIRY  => [252, 150, 218]
  }.freeze
  Z_SURGE_DEFAULT = [240, 240, 255].freeze

  # Optional art, looked up by name and used when the file exists (none of them ship yet):
  #   Graphics/EBDX/Animations/Moves/zpower_symbol_<TYPE>   drawn over the user at the burst (e.g. the crystal's sigil)
  #   Graphics/EBDX/Animations/Moves/zpower_symbol          the same for every type, tinted
  #   Audio/SE/Anim/ZPower                                  played at the burst in place of the stock sound
  Z_SURGE_ART = "Graphics/EBDX/Animations/Moves/zpower_symbol".freeze

  def self.z_surge_color(type, alpha = 255)
    c = Z_SURGE_COLORS[type] || Z_SURGE_DEFAULT
    return Color.new(c[0], c[1], c[2], alpha)
  end

  # The type the surge is drawn in: the Z-move being unleashed (PrismfallZ.surge_info), else the user's first type.
  def self.z_surge_type(battle, battler)
    info = (defined?(PrismfallZ) && PrismfallZ.respond_to?(:surge_info)) ? PrismfallZ.surge_info(battle) : nil
    return info[:type] if info && info[:type]
    return (battler && battler.respond_to?(:types)) ? battler.types.first : nil
  end

  def self.z_surge_symbol(type)
    ["#{Z_SURGE_ART}_#{type}", Z_SURGE_ART].each do |name|
      return name if pbResolveBitmap(name)
    end
    return nil
  end
end

if defined?(EliteBattle)
  EliteBattle.defineCommonAnimation(:ZPOWER) do
    type  = PrismfallEBDX.z_surge_type(@battle, @battlers[@targetIndex])
    tint  = PrismfallEBDX.z_surge_color(type)
    #---------------------------------------------------------------------------
    #  the UI steps back and the camera closes on the user
    @scene.pbHideAllDataboxes
    fp = {}
    back = !@battle.opposes?(@targetIndex)
    @vector.set(@scene.getRealVector(@targetIndex, back))
    @scene.wait(16, true)
    factor = @targetSprite.zoom_x
    cx, cy = @targetSprite.getCenter(true)
    #---------------------------------------------------------------------------
    #  light that gathers into the user
    for i in 0...16
      fp["c#{i}"] = Sprite.new(@viewport)
      fp["c#{i}"].z = @targetSprite.z + 10
      fp["c#{i}"].bitmap = pbBitmap(sprintf("Graphics/EBDX/Animations/Moves/ebMega%03d", rand(4) + 1))
      fp["c#{i}"].center!
      fp["c#{i}"].color = PrismfallEBDX.z_surge_color(type, 160)
      fp["c#{i}"].opacity = 0
    end
    #  the aura: streaks of the type's colour rising around the user
    for j in 0...10
      fp["a#{j}"] = Sprite.new(@viewport)
      fp["a#{j}"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/ebMega005")
      fp["a#{j}"].ox = 0
      fp["a#{j}"].oy = fp["a#{j}"].bitmap.height / 2
      fp["a#{j}"].angle = 90
      fp["a#{j}"].color = PrismfallEBDX.z_surge_color(type)
      fp["a#{j}"].opacity = 0
      fp["a#{j}"].z = @targetSprite.z + ((j % 2 == 0) ? 3 : -1)
    end
    #  the rays of the burst
    rangle = []
    for i in 0...8; rangle.push((360 / 8) * i + 15); end
    for j in 0...8
      fp["r#{j}"] = Sprite.new(@viewport)
      fp["r#{j}"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/ebMega005")
      fp["r#{j}"].ox = 0
      fp["r#{j}"].oy = fp["r#{j}"].bitmap.height / 2
      fp["r#{j}"].color = PrismfallEBDX.z_surge_color(type)
      fp["r#{j}"].opacity = 0
      fp["r#{j}"].zoom_x = 0
      fp["r#{j}"].zoom_y = 0
      fp["r#{j}"].x = cx
      fp["r#{j}"].y = cy
      a = rand(rangle.length)
      fp["r#{j}"].angle = rangle[a]
      fp["r#{j}"].z = @targetSprite.z + 2
      rangle.delete_at(a)
    end
    #  rings closing on the user
    for j in 0...3
      fp["v#{j}"] = Sprite.new(@viewport)
      fp["v#{j}"].bitmap = pbBitmap("Graphics/EBDX/Animations/Moves/ebMega006")
      fp["v#{j}"].center!
      fp["v#{j}"].x = cx
      fp["v#{j}"].y = cy
      fp["v#{j}"].opacity = 0
      fp["v#{j}"].zoom_x = 2 * factor
      fp["v#{j}"].zoom_y = 2 * factor
      fp["v#{j}"].z = @targetSprite.z + 1
      fp["v#{j}"].toggle = 1
      fp["v#{j}"].color = PrismfallEBDX.z_surge_color(type)
    end
    #---------------------------------------------------------------------------
    #  the gathering (88 frames)
    @sprites["battlebg"].defocus
    pbSEPlay("Anim/Harden", 120)
    @targetSprite.color = PrismfallEBDX.z_surge_color(type, 0)
    for i in 0...88
      @targetSprite.color.alpha += 6 if @targetSprite.color.alpha < 200
      @targetSprite.anim = true
      for j in 0...16
        next if j > (i / 6)
        if fp["c#{j}"].opacity == 0 && i < 64
          fp["c#{j}"].opacity = 255
          x, y = randCircleCord(96 * factor)
          fp["c#{j}"].x = cx - 96 * factor + x
          fp["c#{j}"].y = cy - 96 * factor + y
        end
        fp["c#{j}"].x += (cx - fp["c#{j}"].x) * 0.1
        fp["c#{j}"].y += (cy - fp["c#{j}"].y) * 0.1
        fp["c#{j}"].opacity -= 16
      end
      for j in 0...10
        next if j > (i / 5)
        if fp["a#{j}"].opacity <= 0 && i < 72
          fp["a#{j}"].opacity = 200
          fp["a#{j}"].x = cx - 44 * factor + rand((88 * factor).to_i + 1)
          fp["a#{j}"].y = cy + 40 * factor
          fp["a#{j}"].zoom_x = 0.3 * factor
          fp["a#{j}"].zoom_y = (0.4 + rand(4) * 0.1) * factor
        end
        fp["a#{j}"].y -= 5 * factor
        fp["a#{j}"].zoom_x += 0.03 * factor
        fp["a#{j}"].opacity -= 10
      end
      if i >= 16
        for j in 0...3
          next if j > (i - 16) / 12
          next if fp["v#{j}"].zoom_x <= 0
          fp["v#{j}"].opacity += 16 * fp["v#{j}"].toggle
          fp["v#{j}"].zoom_x -= 0.05
          fp["v#{j}"].zoom_y -= 0.05
          fp["v#{j}"].toggle = -0.2 if fp["v#{j}"].zoom_x < 1.6 * factor
        end
      end
      if i >= 40
        for j in 0...8
          if fp["r#{j}"].opacity == 0 && j <= (i - 40) / 5 && i < 84
            fp["r#{j}"].opacity = 255
            fp["r#{j}"].zoom_x = 0
            fp["r#{j}"].zoom_y = 0
          end
          fp["r#{j}"].opacity -= 5
          fp["r#{j}"].zoom_x += 0.06
          fp["r#{j}"].zoom_y += 0.06
        end
      end
      pbSEPlay("Anim/Twine", 80) if i == 36
      pbSEPlay("Anim/Refresh") if i == 60
      @scene.wait(1, true)
    end
    #---------------------------------------------------------------------------
    #  the burst: a flash in the type's colour, the scene shakes, the user cries out
    @viewport.color = PrismfallEBDX.z_surge_color(type)
    @targetSprite.color.alpha = 0
    pbDisposeSpriteHash(fp)
    @sprites["battlebg"].focus
    symbol = PrismfallEBDX.z_surge_symbol(type)
    fp["impact"] = Sprite.new(@viewport)
    fp["impact"].bitmap = pbBitmap(symbol || "Graphics/EBDX/Pictures/impact")
    fp["impact"].center!(true)
    fp["impact"].color = PrismfallEBDX.z_surge_color(type, symbol ? 0 : 120)
    fp["impact"].z = 999
    fp["impact"].opacity = 0
    # (Aura Flare sets @targetSprite.charged here: a glow that stays for the rest of the battle. A Z-move is one moment.)
    if pbResolveAudioSE("Anim/ZPower")
      pbSEPlay("Anim/ZPower")
    else
      playBattlerCry(@battlers[@targetIndex])
    end
    k = -3
    for i in 0...24                       # six swings of four frames: the scene ends where it began
      fp["impact"].opacity += 64
      if !symbol
        fp["impact"].angle += 180 if i % 4 == 0
        fp["impact"].mirror = !fp["impact"].mirror if i % 4 == 2
      end
      k *= -1 if i % 4 == 0
      @viewport.color.alpha -= 8 if i > 1
      @scene.moveEntireScene(0, k, true, true)
      @scene.wait(1, false)
    end
    for i in 0...16
      fp["impact"].opacity -= 32
      @viewport.color.alpha -= 12 if @viewport.color.alpha > 0
      @scene.wait
    end
    @viewport.color.alpha = 0
    #---------------------------------------------------------------------------
    #  back to the battle
    fp["impact"].dispose
    @scene.pbShowAllDataboxes
    @vector.reset
    @scene.wait(8, true)
  end
end
