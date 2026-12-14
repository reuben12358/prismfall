#===============================================================================
# Prismfall Core - a blackout ends the event that started the battle
#
# Essentials blacks the player out (pbStartOver: heal, warp to the last Pokémon
# Center) from the :on_end_battle handler, but the event that ran the battle
# keeps going on the new map: every command after the battle still runs. A story
# fight with no canLose and no result check therefore moved the story on even
# when the player lost - the switch after the battle went on, the reward came,
# the boss was gone. (Break hunt, 2026-12-14: the Glass Matriarch, the Shatter,
# Reshiram on Wyrmscar, the White Stag, the Elder Glass Tree.)
#
# Now a loss or draw in a battle the player can't lose ends every interpreter
# that was running it (the event, and the common event or event that called it)
# before its next command, the way the player's eyes already see it: you blacked
# out, the scene is over, talk to them again. Battles the player may lose
# (canLose), wins, escapes and battles outside events are untouched, and so is
# the rest of the script command the battle was in (a reward written on the same
# line as the battle is guarded by its map's story layer instead).
#===============================================================================
module Prismfall
  module BlackoutGuard
    @running = []      # interpreters inside update, outermost first
    @doomed  = {}      # interpreter object_id => true: end before the next command

    module_function

    def running;   @running; end
    def doomed;    @doomed;  end

    def doom_running!
      @doomed.clear if @doomed.size > 32     # left by interpreters that never ran again (a map left behind)
      @running.each { |i| @doomed[i.object_id] = true }
    end

    def doomed?(interp)
      return @doomed.delete(interp.object_id) ? true : false
    end

    def clear!
      @running.clear
      @doomed.clear
    end
  end
end

class Interpreter
  alias __pf_bg_update update unless method_defined?(:__pf_bg_update)
  def update
    Prismfall::BlackoutGuard.running.push(self)
    begin
      __pf_bg_update
    ensure
      Prismfall::BlackoutGuard.running.pop
    end
  end

  alias __pf_bg_execute_command execute_command unless method_defined?(:__pf_bg_execute_command)
  def execute_command
    if @list && Prismfall::BlackoutGuard.doomed?(self)
      @child_interpreter = nil
      command_end
      return true
    end
    return __pf_bg_execute_command
  end
end

# Registered before Essentials' blackout handler runs (handlers run in the order
# they were added and this file loads after the base scripts, so order doesn't
# matter: pbStartOver doesn't run any event commands).
EventHandlers.add(:on_end_battle, :prismfall_blackout_ends_event,
  proc { |decision, can_lose|
    next if can_lose || ![2, 5].include?(decision)
    Prismfall::BlackoutGuard.doom_running!
  }
)
