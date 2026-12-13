#===============================================================================
# Prismfall Trials - 009b Quest Log: "Pin to Screen" toggle on the Main tab (Gemini v16, 046_QuestPinHUD.rb)
#-------------------------------------------------------------------------------
# [Claude 2026-12-13] moved here from Prismfall Core/046_QuestPinHUD.rb unchanged. Core loads before Trials
# (Trials' meta.txt: Requires = Prismfall Core), so in 046 the `defined?(PrismfallQuestLogScene)` guard was always
# false and the hook never applied. This file loads right after 009_Trials_QuestLog.rb.
#===============================================================================
# Also hook PrismfallQuestLogScene (009_Trials_QuestLog.rb) so pressing USE (Z/Enter)
# on the Main tab toggles the on-screen Quest Pin directly, with a crisp footer prompt!
if defined?(PrismfallQuestLogScene)
  class PrismfallQuestLogScene
    alias __pf_pin_refresh_main refresh_main unless method_defined?(:__pf_pin_refresh_main)
    def refresh_main(bmp, w)
      __pf_pin_refresh_main(bmp, w)
      return if !defined?(Prismfall::QuestPinHUD)
      pinned = Prismfall::QuestPinHUD.pinned?
      badge_txt = pinned ? _INTL("[Z] Pinned to Screen: ON") : _INTL("[Z] Pin to Screen: OFF")
      col = pinned ? GOLD : GREYED
      pbSetSmallFont(bmp)
      pbDrawTextPositions(bmp, [[badge_txt, w - 28, HEAD_TOP + 5, :right, col, SHADOW]])
    end

    alias __pf_pin_main main unless method_defined?(:__pf_pin_main)
    def main
      start
      loop do
        Graphics.update
        Input.update
        count = rows_for(@tab).length
        if Input.trigger?(Input::BACK)
          pbPlayCloseMenuSE
          break
        elsif Input.trigger?(Input::LEFT) || Input.trigger?(Input::RIGHT)
          @tab = (@tab + ((Input.trigger?(Input::LEFT)) ? TABS.length - 1 : 1)) % TABS.length
          pbPlayCursorSE
          refresh
        elsif @tab == MAIN_TAB
          if Input.trigger?(Input::USE) && defined?(Prismfall::QuestPinHUD)
            Prismfall::QuestPinHUD.toggle!
            pbPlayDecisionSE
            refresh
          else
            move = (Input.repeat?(Input::UP)) ? -1 : (Input.repeat?(Input::DOWN)) ? 1 : 0
            new_top = [[@top[@tab] + move, count - MAIN_ROWS].min, 0].max
            if move != 0 && new_top != @top[@tab]
              @top[@tab] = new_top
              pbPlayCursorSE
              refresh
            end
          end
        elsif (Input.repeat?(Input::UP) || Input.repeat?(Input::DOWN)) && count > 0
          @index[@tab] = (@index[@tab] + ((Input.repeat?(Input::UP)) ? -1 : 1)) % count
          @top[@tab] = @index[@tab] if @index[@tab] < @top[@tab]
          @top[@tab] = @index[@tab] - ROWS + 1 if @index[@tab] >= @top[@tab] + ROWS
          pbPlayCursorSE
          refresh
        end
      end
      finish
    end
  end
end

