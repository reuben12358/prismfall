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
# 2026-12-11 (Reuben: "get to it then!", the bosses left alone in design/BOSS_AUDIT.md): the Matinee gets its
# second act. Standard and Hard: two bars; at the break the curtain comes down on the Aria and Meloetta dances the
# rest as Pirouette Forme (Fighting, physical, quick). Hard adds Dorian's sigil (+1 Speed: "Act Two!"), which is
# why Dorian is not in 104's sigil list. Casual keeps the one-bar Matinee. The stats stay scaled as above.
#===============================================================================
Prismfall::Bosses.register(:DORIAN_MELOETTA_MATINEE, {
  :bars            => { :CASUAL => 1, :STANDARD => 2, :HARD => 2, :default => 2 },
  :break_message   => "The curtain falls on the Aria!",
  :breaks          => {
    1 => [{ :messages     => ["Dorian: \"Intermission's over, darling! Act Two!\""],
            :form         => 1,
            :form_message => "Meloetta changed into its Pirouette Forme!",
            :moves        => [:LOWSWEEP, :QUICKATTACK, :HEADBUTT, :AERIALACE],
            :cure_status  => true,
            :proc         => proc { |_battle, b, _st| b.instance_variable_set(:@prism_act_two, true) } },
          { :condition => proc { |_battle, _b, _st| Prismfall::Difficulty.hard? },
            :messages  => ["The spotlight swings onto the dancer!"],
            :stats     => { :SPEED => 1 } }]
  },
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
  :description => "Gym 2 Dorian's ace Meloetta tuned for Cap 30 (x0.92 / Hard x0.95 / Casual x0.82); never Festival or Pageant"
})

Prismfall::Bosses.register_trainer_boss(:DORIAN_GYM1_MELOETTA, {
  :trainer_type => :LEADER_DORIAN, :name => "Dorian",
  :versions     => [0, 100, 200],   # Gym 1 only: never Festival v50 or the Pageant Bout v90
  :species      => :MELOETTA,
  :boss         => :DORIAN_MELOETTA_MATINEE
})

# Act Two stays danced: a Relic Song chosen before the curtain fell (it still goes off that turn) doesn't turn the
# Matinee's Meloetta back into its Aria Forme.
class Battle::Move::SleepTargetChangeUserMeloettaForm
  alias __matinee_pbEndOfMoveUsageEffect pbEndOfMoveUsageEffect
  def pbEndOfMoveUsageEffect(user, targets, numHits, switchedBattlers)
    return if user && user.instance_variable_get(:@prism_act_two)
    __matinee_pbEndOfMoveUsageEffect(user, targets, numHits, switchedBattlers)
  end
end
