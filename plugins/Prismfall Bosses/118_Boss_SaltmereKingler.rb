#===============================================================================
# The Old Claw: the Kingler of Saltmere's deep pool (story reboot Rev 2.1, Act I side quest #11; map 155, the
# Sea-Cave Deep Pool, behind the low tide). Claude, 2026-12-15.
#
# An optional wild boss before Gym 1. Reuben: "no fights before ending of act 1 needs shields unless its a singular
# boss pokemon" - it is one Pokemon, so it may have bars: Casual 1, Standard and Hard 2.
# Level 25 is Dorian's cap, so a caught Kingler obeys on Standard and Hard (a Pokemon over the cap may disobey).
# Catchable once beaten down. The Kingler line opens in Act I (design/line_floors.json). Crabhammer is its one
# signature move; its stats are raised for bulk, not hitting power, because it comes before the first gym.
# The pool's Scope Lens and Rare Candy are item balls beside it (Gemini's map).
#===============================================================================
Prismfall::Bosses.register(:SALTMERE_KINGLER, {
  :name          => "the Old Claw",
  :species       => :KINGLER,
  :level         => 25,
  :moves         => [:CRABHAMMER, :METALCLAW, :MUDSHOT, :HARDEN],
  :ability       => :HYPERCUTTER,
  :nature        => :SERIOUS,
  :bars          => { :CASUAL => 1, :STANDARD => 2, :HARD => 2 },
  :stat_mults    => { :CASUAL   => { :HP => 1.1 },
                      :STANDARD => { :HP => 1.3, :DEFENSE => 1.1 },
                      :HARD     => { :HP => 1.4, :DEFENSE => 1.15, :SPEED => 1.1 } },
  :catch         => true,
  :field         => :CAVE,
  :break_message => "{1} snaps its great claw shut and digs in!",
  :description   => "Saltmere's deep-pool Kingler: optional, before Gym 1, catchable"
})
