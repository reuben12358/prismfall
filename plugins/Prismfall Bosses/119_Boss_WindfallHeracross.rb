#===============================================================================
# The Windfall Row Heracross: the story reboot's Chapter 1 side quest #8 (story/50_REBOOT_SCRIPT_CH1.md, map 521,
# the battered honey tree). Claude, 2026-12-16.
#
# One Pokemon, so it may have a bar before Act I ends (Reuben: "no fights before ending of act 1 needs shields unless
# its a singular boss pokemon"): one bar on every difficulty. It can't be caught: Heracross's line is A (Act IV), so
# it is driven off here and comes back catchable with the 12th seal (the reboot's Act IV side quest).
# Level 10 sits in the first stretch before Dorian (the Strand Road's wilds are 8-12); moves are its level-up set.
# Casual: Attack x0.55 and HP x0.8 (2026-12-16: a team of three at 9 won 5 of 30 against the plain one).
#===============================================================================
Prismfall::Bosses.register(:WINDFALL_HERACROSS, {
  :name          => "the orchard bruiser",
  :species       => :HERACROSS,
  :level         => 10,
  :moves         => [:ARMTHRUST, :FURYATTACK, :LEER, :ENDURE],
  :ability       => :GUTS,
  :nature        => :ADAMANT,
  :bars          => { :CASUAL => 1, :STANDARD => 1, :HARD => 1 },
  :stat_mults    => { :CASUAL   => { :HP => 0.8, :ATTACK => 0.55 },
                      :STANDARD => { :HP => 1.2 },
                      :HARD     => { :HP => 1.3, :DEFENSE => 1.1 } },
  :catch         => false,
  :can_lose      => true,
  :field         => :MEADOW,
  :break_message => "{1} digs its horn into the bark and heaves!",
  :description   => "Windfall Row's honey-tree Heracross: optional, driven off before Gym 1, not catchable"
})
