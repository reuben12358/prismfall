#===============================================================================
# Gym 1 Dorian's Meloetta, the "Act One Matinee" (Gemini proposal 2026-11-23
# gen6-9-sprites-postgame-legendaries-dorian-meloetta, Part C). The Prima Donna
# holds back to a Badge-1 stage: one bar (no boss pips), no status immunity, no
# boss databox, all stats scaled down. Full 600-BST power is saved for the
# post-game "Crownhaven Encore" (PG_MELOETTA) and the Festival Pageant Bout
# (v90/190/290), which this rule never touches.
# Grand Stage pairing: Relic Song gets the Normal boost only (102_Field_GrandStage.rb
# :not_moves), so a Standing Ovation Relic Song can't double-stack.
#
# 2026-12-11: a two-bar "Act Two" (Pirouette Forme at the break) was tried and taken out the same day: his gym is in
# Act I (Gym 1 again since 2026-12-14), and Reuben: "no fights before ending of act 1 needs shields unless its a singular boss pokemon, we need to
# ease people into the game". One bar on every difficulty, as Gemini designed it.
#===============================================================================
Prismfall::Bosses.register(:DORIAN_MELOETTA_MATINEE, {
  :bars            => 1,
  :status_immunity => false,
  :catch           => false,
  :ebdx            => { :databox => false },
  :stat_mults      => {
    :CASUAL   => { :HP => 0.82, :ATTACK => 0.82, :DEFENSE => 0.82, :SPECIAL_ATTACK => 0.82, :SPECIAL_DEFENSE => 0.82, :SPEED => 0.82 },
    :STANDARD => { :HP => 0.92, :ATTACK => 0.92, :DEFENSE => 0.92, :SPECIAL_ATTACK => 0.92, :SPECIAL_DEFENSE => 0.92, :SPEED => 0.92 },
    :HARD     => { :HP => 0.95, :ATTACK => 0.95, :DEFENSE => 0.95, :SPECIAL_ATTACK => 0.95, :SPECIAL_DEFENSE => 0.95, :SPEED => 0.95 }
  },
  :intro       => ["Dorian: \"Easy now, my dear - save the Grand Finale for Crownhaven!\"",
                   "Meloetta tempers her cadence for the Saltmere Matinee!"],
  :description => "Gym 1 Dorian's ace Meloetta tuned for Cap 25 (x0.92 / Hard x0.95 / Casual x0.82); never Festival or Pageant"
})

Prismfall::Bosses.register_trainer_boss(:DORIAN_GYM1_MELOETTA, {
  :trainer_type => :LEADER_DORIAN, :name => "Dorian",
  :versions     => [0, 100, 200],   # Gym 1 only: never Festival v50 or the Pageant Bout v90
  :species      => :MELOETTA,
  :boss         => :DORIAN_MELOETTA_MATINEE
})
