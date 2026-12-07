#===============================================================================
# Prismfall Trials - 137 Event Pokemon of Chapter 16 "Clear Air" (story/35_SCRIPT_CH16.md, Density)
#-------------------------------------------------------------------------------
# The map events are mapgen/layouts/story_ch16.py:
#   CH16_LUGNUT       Varoom "Lugnut", the Nadir mechanic's gift in the Workers' Canteen (407)
#   CH16_TORCH        Heatmor "Torch", at the Durant mound in the Slagglass (801)
#   CH16_CLEAR_AIR    Galarian Weezing "Clear Air", in the mouth of the tallest chimney of the Smokestack Parade
#                     (811; Gemini built the chimney crown and its service ladder on 2026-12-06)
#===============================================================================
em = Prismfall::EventMons

em.register(:CH16_LUGNUT, { :species => :VAROOM, :level => 40, :ability => :OVERCOAT, :kind => :gift, :chapter => 16,
  :nickname => "Lugnut", :obtain_text => "a Nadir mechanic's lunch-tin",
  :map => 407, :where => "the Workers' Canteen, Cogsworth", :trigger => "Hear Rook out at the back table, then talk to the mechanic at the next one",
  :why => "\"It's outgrown the lunch-tin. You look like someone with a bigger lunch-tin.\"" })
em.register(:CH16_TORCH, { :species => :HEATMOR, :level => 67, :ability => :FLASHFIRE, :kind => :battle, :chapter => 16,
  :nickname => "Torch", :field => :WASTELAND, :can_run => true, :catchable => true,
  :map => 801, :where => "the Slagglass, on the Slag Mesa", :trigger => "Interrupt it at the Durant mound",
  :why => "It is eating the colony one at a time, very politely" })
em.register(:CH16_CLEAR_AIR, { :species => :WEEZING, :form => 1, :level => 67, :ability => :NEUTRALIZINGGAS, :kind => :battle, :chapter => 16,
  :nickname => "Clear Air", :can_run => true, :catchable => true,
  :map => 811, :where => "the tallest chimney of the Smokestack Parade", :trigger => "Climb the service ladder to the chimney's mouth",
  :why => "It breathes the smoke in and breathes clean air out. Nobody in Cogsworth has noticed" })
