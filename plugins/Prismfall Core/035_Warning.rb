#===============================================================================
# Prismfall Core - 035 the WARNING box
#-------------------------------------------------------------------------------
# The one narration box the game shows (Reuben, 2026-12-06): "WARNING: <reason>", in its own window, so it reads as a
# warning and never as somebody talking. Everything else a script puts in brackets is played, not printed.
# Art: Gemini (Graphics/Windowskins/speech pf warning, Graphics/Pictures/pf_warn_icon).
#   pf_warn("The armrests' fingers are twitching.")          event script; returns true
#   pf_warn(text, se: nil)        no sound          pf_warn(text, pulse: false)      no red pulse on the screen
# Off since 2026-12-19 (Reuben: "we should remove away warnings for game over, its more fun that way"): every use of
# pf_warn stands before a game over, so it says nothing now. The box itself is kept (Prismfall::Warning.show).
#===============================================================================
module Prismfall
  module Warning
    SKIN   = "Graphics/Windowskins/speech pf warning"
    ICON   = "Graphics/Pictures/pf_warn_icon"
    HEAD   = "FFBA42"      # hazard amber
    BODY   = "FFE0E0"      # pale rose
    SHADOW = "4A1420"
    ON     = false
    INDENT = 44            # the text starts to the right of the icon, on every line

    def self.show(reason, se: "GUI sel buzzer", pulse: true)
      pbSEPlay(se, 80, 90) if se
      $game_screen.start_flash(Color.new(200, 30, 40, 90), 14) if pulse && $game_screen
      skin = pbResolveBitmap(SKIN) ? SKIN : nil
      msgwindow = pbCreateMessageWindow(nil, skin)
      frame = icon = nil
      if skin
        # the frame is its own window, full width; the text window sits inside it, narrower, with no frame of its own
        frame = SpriteWindow_Base.new(msgwindow.x, msgwindow.y, msgwindow.width, msgwindow.height)
        frame.setSkin(skin)
        frame.viewport = msgwindow.viewport
        frame.z = msgwindow.z - 1
        msgwindow.opacity = 0
        msgwindow.x += INDENT
        msgwindow.width -= INDENT
        if pbResolveBitmap(ICON)
          icon = Sprite.new(msgwindow.viewport)
          icon.bitmap = Bitmap.new(ICON)
          icon.x = frame.x + 24
          icon.y = frame.y + ((frame.height - icon.bitmap.height) / 2)
          icon.z = msgwindow.z + 1
        end
      end
      text = _INTL("<c3={1},{2}>WARNING:</c3> <c3={3},{2}>{4}</c3>", HEAD, SHADOW, BODY, reason)
      pbMessageDisplay(msgwindow, text) do
        frame.y = msgwindow.y if frame && frame.y != msgwindow.y        # (a message set to the top or the middle)
      end
      return true
    ensure
      icon&.bitmap&.dispose
      icon&.dispose
      frame&.dispose
      pbDisposeMessageWindow(msgwindow) if msgwindow
      Input.update
    end
  end
end

def pf_warn(reason, se: "GUI sel buzzer", pulse: true)
  return true if !Prismfall::Warning::ON
  return Prismfall::Warning.show(reason, se: se, pulse: pulse)
end
