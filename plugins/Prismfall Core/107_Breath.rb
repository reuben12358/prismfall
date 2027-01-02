#===============================================================================
# Prismfall Core - 107 Breath: the drowned city counts your steps (Claude, 2027-01-02)
#-------------------------------------------------------------------------------
# Aurelia - Drowned Spires (824) is a puzzle about air: three bells, a shaft the Air Halls drain into, and
# thirty steps of breath.  The bells said "Breath 30/30" since they were hung, and nothing ever counted.
# Now it does.  Every step under water is one.  A full breath is 30 steps, 45 on Casual, and ten more for
# each floodgate opened upstairs (825: S572 to S574), because every one of them sends air down here.
# Air is wherever you can put your head in some: the dive bell on its cable, the cloister bell, the west
# bell until its air is let go, the middle bell once it has it, the shaft once anything's drained into it,
# the door of the Air Halls and the mouth of the aqueduct.
# Run out and you come to at the nearest of them.  Nothing else is lost: it's the swim you do again.
# Tested by tools/harness/run_breath.rb, on the map as it's built: everything in the city is inside one
# breath of some air you can have by then.
#===============================================================================
module Prismfall
  module Breath
    MAP     = 824
    VAR     = 571                       # the breath you have left
    STEPS   = 30
    CASUAL  = 45
    GATES   = [572, 573, 574]           # the sluices in the Air Halls
    MORE    = 10
    LOW     = 8                         # the number goes red, and you hear it
    # where the air is: [the square you come to on, the way you face, when it's there]
    AIR = {
      :dive_bell => [[24, 22], 2, proc { true }],
      :west      => [[18, 29], 8, proc { !$game_switches[571] }],
      :middle    => [[38, 30], 8, proc { $game_switches[571] }],
      :cloister  => [[16, 48], 8, proc { true }],
      :shaft     => [[39, 47], 8, proc { Breath.gates > 0 }],
      :halls     => [[38, 16], 2, proc { true }],
      :aqueduct  => [[70, 34], 4, proc { true }]
    }

    module_function

    def here?;   return $game_map && $game_map.map_id == MAP;            end
    def gates;   return GATES.count { |s| $game_switches[s] };           end
    def casual?; return Prismfall::Difficulty.casual?;                   end
    def full;    return (casual? ? CASUAL : STEPS) + MORE * gates;       end
    def left;    return $game_variables[VAR].to_i;                       end

    def fill
      $game_variables[VAR] = full
      @seen = full
    end

    # The bells call fill.  One that only writes its number, as they all used to, is a full breath as well.
    def note_bells
      fill if left <= 0 || (@seen && left != @seen)
    end

    def counting?
      return false if !here? || !$game_player || $game_player.move_route_forcing
      return !(defined?(pbMapInterpreterRunning?) && pbMapInterpreterRunning?)
    end

    def step
      return if !here?
      note_bells
      return if !counting?
      $game_variables[VAR] = @seen = left - 1
      pbSEPlay("Anim/Bubble1", 45 + 5 * (LOW - left), 100 + 4 * (LOW - left)) if left <= LOW && left > 0
      come_to if left <= 0
    end

    # the nearest air there is, as the crow flies
    def nearest(x, y)
      on = AIR.select { |_n, a| a[2].call }
      return on.min_by { |_n, a| (a[0][0] - x).abs + (a[0][1] - y).abs }[0]
    end

    def come_to
      at, dir, = AIR[nearest($game_player.x, $game_player.y)]
      pbSEPlay("Anim/Dive", 85, 80)
      pbFadeOutIn do
        $game_player.moveto(at[0], at[1])
        $game_player.direction = dir
        $game_player.straighten
        $game_map.update if $game_map.respond_to?(:update)
        fill
      end
    end
  end
end

EventHandlers.add(:on_player_step_taken, :prismfall_breath, proc { Prismfall::Breath.step })
EventHandlers.add(:on_enter_map, :prismfall_breath, proc { |_old| Prismfall::Breath.fill if Prismfall::Breath.here? })

#-------------------------------------------------------------------------------
# The line in the corner
#-------------------------------------------------------------------------------
class Spriteset_Global
  alias __pf_breath_initialize initialize unless method_defined?(:__pf_breath_initialize)
  def initialize
    @pf_breath_hud = Sprite.new(@@viewport2)
    @pf_breath_hud.bitmap = Bitmap.new(200, 28)
    @pf_breath_hud.z = 99_000
    @pf_breath_hud.y = Graphics.height - 32
    @pf_breath_key = nil
    __pf_breath_initialize
  end

  alias __pf_breath_dispose dispose unless method_defined?(:__pf_breath_dispose)
  def dispose
    if @pf_breath_hud
      @pf_breath_hud.bitmap&.dispose
      @pf_breath_hud.dispose
      @pf_breath_hud = nil
    end
    __pf_breath_dispose
  end

  alias __pf_breath_update update unless method_defined?(:__pf_breath_update)
  def update
    __pf_breath_update
    return if !@pf_breath_hud || @pf_breath_hud.disposed?
    b = Prismfall::Breath
    on = b.here? && !$game_temp.in_battle
    @pf_breath_hud.visible = on && !$game_temp.message_window_showing
    key = on ? [b.left, b.full] : nil
    return if key == @pf_breath_key
    @pf_breath_key = key
    bmp = @pf_breath_hud.bitmap
    bmp.clear
    return if !on
    text = _INTL("Breath {1}/{2}", [b.left, b.full].min, b.full)
    pbSetSmallFont(bmp)
    bmp.fill_rect(6, 0, bmp.text_size(text).width + 20, 24, Color.new(16, 16, 28, 190))
    low = b.left <= b::LOW
    pbDrawTextPositions(bmp, [[text, 16, 4, :left, low ? Color.new(255, 120, 110) : Color.new(206, 232, 248), Color.new(0, 0, 0)]])
  end
end
