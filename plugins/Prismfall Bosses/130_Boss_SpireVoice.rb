#===============================================================================
# Prismfall Bosses - 130 Concordance Spire Warden Ace Voice (Gemini, 2026-12-22)
#-------------------------------------------------------------------------------
# Loaded after 129_Boss_Spire.rb. Voices :SPIRE_WARDEN_ACE through
# Prismfall::Bosses.dress without touching Claude's boss definition.
#
# Harness contract preserved:
#   - :break_message retains "shield" (tools/harness/run_spire.rb line 191)
#   - Clean punctuation (no em-dashes)
#===============================================================================

return unless defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:dress)

Prismfall::Bosses.dress(:SPIRE_WARDEN_ACE, {
  :intro         => ["The Spire's crown light focuses on the Warden's ace!"],
  :break_message => "{1}'s shield shattered! The Concordance Spire rings like struck crystal!",
  :description   => "Concordance Spire seventh-floor Warden ace (2-bar boss)"
})
