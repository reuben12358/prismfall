#===============================================================================
# The Gullcry Kilowattrel: the story reboot's Chapter 3 side quest #15, the cliffside nest
# (story/52_REBOOT_SCRIPT_CH3.md, map 561, the cliff ledge). Claude, 2026-12-16.
#
# One Pokemon, so one bar on every difficulty (Reuben: no shields before Act I ends "unless its a singular boss
# pokemon"). It can't be caught: it banks off over the water. Level 32 is the script's (the Gym 3 segment is 27-35);
# moves are its level-up set at 32. The script's field is the default: the cliffs' own.
# The young Wattrel that hops up afterwards is Electric, an answer to Marisol inside the gift horizon
# (design/warden_gates.json), so it is promised and arrives with the third seal (Trials 141).
#===============================================================================
Prismfall::Bosses.register(:GULLCRY_KILOWATTREL, {
  :name          => "the nest-bully Kilowattrel",
  :species       => :KILOWATTREL,
  :level         => 32,
  :moves         => [:ELECTROBALL, :SPARK, :DUALWINGBEAT, :ROOST],
  :ability       => :WINDPOWER,
  :nature        => :TIMID,
  :bars          => { :CASUAL => 1, :STANDARD => 1, :HARD => 1 },
  :stat_mults    => { :CASUAL   => { :HP => 1.0 },
                      :STANDARD => { :HP => 1.2 },
                      :HARD     => { :HP => 1.3, :SPEED => 1.1 } },
  :catch         => false,
  :can_lose      => true,
  :break_message => "{1} rides an updraft off the cliff face and dives again!",
  :description   => "Gullcry Cliffs' nest-bully Kilowattrel: optional, driven off before Gym 3, not catchable"
})
