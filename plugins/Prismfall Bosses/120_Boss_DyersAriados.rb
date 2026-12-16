#===============================================================================
# The Dyers' Ford Ariados: the story reboot's Chapter 2 side quest #13, the snagged wagon
# (story/51_REBOOT_SCRIPT_CH2.md, map 552, the ford bridge). Claude, 2026-12-16.
#
# One Pokemon, so it may have a bar before Act I ends (Reuben: "no fights before ending of act 1 needs shields unless
# its a singular boss pokemon"): one bar on every difficulty. It can't be caught: it cuts its dragline and goes back
# into the willows. Level 27 is the script's (the Gym 2 segment's band is 22-30); moves are its level-up set at 27.
# Field: the ford's own, Meadow (552's spec), as the script says.
#===============================================================================
Prismfall::Bosses.register(:DYERS_ARIADOS, {
  :name          => "the willow-drop Ariados",
  :species       => :ARIADOS,
  :level         => 27,
  :moves         => [:BUGBITE, :NIGHTSHADE, :SHADOWSNEAK, :INFESTATION],
  :ability       => :SWARM,
  :nature        => :ADAMANT,
  :bars          => { :CASUAL => 1, :STANDARD => 1, :HARD => 1 },
  :stat_mults    => { :CASUAL   => { :HP => 1.0 },
                      :STANDARD => { :HP => 1.2 },
                      :HARD     => { :HP => 1.3, :SPEED => 1.1 } },
  :catch         => false,
  :can_lose      => true,
  :field         => :MEADOW,
  :break_message => "{1} hauls itself up its dragline and drops again!",
  :description   => "The Dyers' Ford Ariados on the merchant's wagon: optional, driven off before Gym 2, not catchable"
})
