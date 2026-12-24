#===============================================================================
# The Glass Matriarch: the Galvantula at the heart of Cocoonfall Hollow (map 548, mapgen/layouts/deepwood.py).
# Claude, 2026-12-24.
#
# The scene called for the boss :GLASS_MATRIARCH, which was never written, so it fell back to a plain wild Galvantula
# at Lv 21 in grass that is 29 to 32 now. The Hollow opens with Mother Loom's shuttle, which Tamsin gives after her
# badge: the cap is 35 there, so 33 (the layout's own rule, cap - 2).
#
# One Pokemon, so it may have bars before Act I ends (Reuben: "no fights before ending of act 1 needs shields unless
# its a singular boss pokemon"). It can't be caught or run from: the scene goes on with it (stay with it, or cut the
# thread). A loss is a loss; the scene only reads on after a win. Moves are its level-up set at 33.
# Field: the Hollow's own (Bleed), as the layout says.
#===============================================================================
Prismfall::Bosses.register(:GLASS_MATRIARCH, {
  :name          => "the Glass Matriarch",
  :species       => :GALVANTULA,
  :level         => 33,
  :moves         => [:ELECTROBALL, :BUGBITE, :SUCKERPUNCH, :THUNDERWAVE],
  :ability       => :COMPOUNDEYES,
  :nature        => :TIMID,
  :bars          => { :CASUAL => 1, :STANDARD => 2, :HARD => 2 },
  :stat_mults    => { :CASUAL   => { :HP => 1.0 },
                      :STANDARD => { :HP => 1.2 },
                      :HARD     => { :HP => 1.3, :SPEED => 1.1 } },
  :catch         => false,
  :can_run       => false,
  :field         => :BLEED,
  :break_message => "{1} sheds a skin of glass and winds itself tighter!",
  :description   => "The Glass Matriarch in Cocoonfall Hollow: after Gym 2, not catchable; the scene after it is the :ch2_matriarch choice"
})
