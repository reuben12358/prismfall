#===============================================================================
# Prismfall Trials - 156 Talk rows for Rimeholt and Whalebone Keep (122_Quests_Rimeholt.rb)
#-------------------------------------------------------------------------------
# Same rules as 150. Map events (mapgen/trial_overlay.py, design/TRIAL_EVENTS.yaml):
#   300 Thane's Harbour: "Old Torstein" (patch TORSTEIN: Eleven Years; his pages are the Ch11 story layer's,
#       so he only offers it from CH11_STEP 7), the rite-harpooner Skeggi by the hole at Tower Two (new, OLD_BULL,
#       while the Harpoon Rite is open), Torstein's Avalugg beside him once the quest is done (new, no talk)
#   306 the Mead Hall: "Old Halla Brinesdottir" (patch HALLA: the Harpoon Rite, Crystal Sleep's pointer; her own
#       lines still open the Isenmar keeper)
#   309 the Sinking Quarter: "Alexandra" (patch ALEXANDRA; her pages are the Ch11 layer's, from CH11_STEP 7) and
#       three half-Fixed fishers on the broken ice (new, FIXED_FISHER_1..3, while Crystal Sleep is on :fishers), Anja at the Great Tally in the post-game (new, ANJA_TALLY: Crown of the Hoarwood)
#   308 the Ice Vault: Anja by the vault stair in the post-game (new, ANJA_VAULT); 318 the Vault Depths: Kyogre in
#       the Abyssal Basin while T3-1 is on its first step (new, PG_VAULT_KYOGRE)
#   Not built: the steeds and the king (701 the Hoarwood, 760 the Obsidian Barrows: PG_GLASTRIER_GROUND,
#       PG_SPECTRIER_GROUND, PG_HARVEST_KING), Sahar in the Undersands (783, PG_UNDERSANDS) and the Skyreach
#       summit (PG_SKYREACH_SUMMIT): their rows are here; their events wait for the maps (TRIAL_EVENTS.yaml).
#===============================================================================
Prismfall::Trials::TALK.merge!({
  #--- Thane's Harbour (300) -----------------------------------------------------------------------
  :TORSTEIN => { :rows => [
    [:IS_ELEVEN_YEARS, "quest_state(:SELF) == :available", :offer],
    [:IS_ELEVEN_YEARS, "quest_step(:SELF) == :catch && has_item(:SUPERROD)", :catch],
    [:IS_ELEVEN_YEARS, "quest_step(:SELF) == :catch", :no_rod],
    [:IS_ELEVEN_YEARS, "quest_done(:SELF) && !quest_flag(:SELF, :told)", :after]] },
  :OLD_BULL => { :rows => [
    [:IS_HARPOON_RITE, "quest_step(:SELF) == :ask && dusk", :bull],
    [:IS_HARPOON_RITE, "quest_step(:SELF) == :ask", :wait_dusk]],
    :idle => "Rite-Harpooner Skeggi: The Old Bull's hole. Mind your feet." },
  #--- Whalebone Keep, the Mead Hall (306) -----------------------------------------------------------
  :HALLA => { :rows => [
    [:IS_HARPOON_RITE, "quest_state(:SELF) == :available", :offer],
    [:IS_HARPOON_RITE, "quest_step(:SELF) == :tally", :tally],
    [:IS_ALEXANDRA, "quest_state(:SELF) == :available", :offer]] },
  #--- the Sinking Quarter (309): Crystal Sleep ---------------------------------------------------------
  :ALEXANDRA => { :rows => [
    [:IS_ALEXANDRA, "quest_state(:SELF) == :available || quest_step(:SELF) == :find", :meet],
    [:IS_ALEXANDRA, "quest_step(:SELF) == :fishers", :waiting],
    [:IS_ALEXANDRA, "quest_step(:SELF) == :fight", :fight]] },
  :FIXED_FISHER_1 => { :rows => [[:IS_ALEXANDRA, "quest_step(:SELF) == :fishers && !quest_flag(:SELF, :f1)", :fisher1]],
                       :idle => "The fisher sits very still, frost in the creases of their coat." },
  :FIXED_FISHER_2 => { :rows => [[:IS_ALEXANDRA, "quest_step(:SELF) == :fishers && !quest_flag(:SELF, :f2)", :fisher2]],
                       :idle => "The fisher sits very still, frost in the creases of their coat." },
  :FIXED_FISHER_3 => { :rows => [[:IS_ALEXANDRA, "quest_step(:SELF) == :fishers && !quest_flag(:SELF, :f3)", :fisher3]],
                       :idle => "The fisher sits very still, frost in the creases of their coat." },
  :ANJA_TALLY => { :rows => [
    [:PG_CALYREX, "quest_state(:SELF) == :available", :offer]],
    :idle => "Anja: Legends keep. So do I." },
  #--- Whalebone Keep, the Ice Vault (308) -----------------------------------------------------------
  :ANJA_VAULT => { :rows => [
    [:PG_WEATHER_TRIO, "quest_state(:SELF) == :available", :offer]],
    :idle => "Anja: It breathes at night. You can hear it from here." },
  :PG_VAULT_KYOGRE => { :rows => [[:PG_WEATHER_TRIO, "quest_step(:SELF) == :sea", :sea]] },
  #--- Not built yet (701, 760, 783, the Skyreach summit) --------------------------------------------
  :PG_GLASTRIER_GROUND => { :rows => [[:PG_CALYREX, "quest_step(:SELF) == :steeds && !quest_flag(:SELF, :white)", :glastrier]] },
  :PG_SPECTRIER_GROUND => { :rows => [[:PG_CALYREX, "quest_step(:SELF) == :steeds && !quest_flag(:SELF, :black)", :spectrier]] },
  :PG_HARVEST_KING     => { :rows => [[:PG_CALYREX, "quest_step(:SELF) == :king", :king]] },
  :PG_UNDERSANDS       => { :rows => [[:PG_WEATHER_TRIO, "quest_step(:SELF) == :seams", :seams]] },
  :PG_SKYREACH_SUMMIT  => { :rows => [[:PG_WEATHER_TRIO, "quest_step(:SELF) == :sky", :sky]] }
})
