#===============================================================================
# Prismfall Trials - 126 The Beauty Contest (Zenith, Lumen City, Chapter 5)
#-------------------------------------------------------------------------------
# The King of Diamonds' number game from Alice in Borderland (Reuben,
# 2026-12-11), as a sidequest for a gift Pokemon. The game itself (rules,
# rivals, the round-by-round host lines) is 016_Trials_BeautyContest.rb; this
# file is only the quest and its prize, so tools/trials_docs.rb can read it.
# :stub until Gemini places the Assessor and the back room (brief:
# gemini_recommends/2026-12-11_claude-beauty-contest/NOTES.md). The lines here
# are functional placeholders for Gemini's voice.
#===============================================================================
tr = Prismfall::Trials
em = Prismfall::EventMons

# The prize: the Pokemon that only beauty evolves, holding the scale that does it.
em.register(:ZE_BEAUTY_FEEBAS, {
  :species => :FEEBAS, :level => 24, :ability => :ADAPTABILITY, :nature => :CALM, :ivs => 25,
  :moves => [:TACKLE, :MIRRORCOAT, :DRAGONBREATH, :CONFUSERAY], :item => :PRISMSCALE,
  :obtain_text => "the Exchange's back room, Lumen City",
  :kind => :gift, :badges => 12, :chapter => 5,   # Milotic is A: the contest opens at its line's floor :map => 194, :where => "the Prize Exchange floor, Lumen City",
  :quest => :ZE_BEAUTY_CONTEST, :stub => true,
  :why => "A beauty contest's prize: the Pokemon nobody rates until beauty turns it into Milotic, holding the Prism Scale " \
          "that does it in a trade. The joke is Keynes's: a beauty contest you win by guessing what everyone else will find beautiful."
})

tr.quest(:ZE_BEAUTY_CONTEST, {
  :trial => :ZENITH, :title => "The Beauty Contest", :giver => "the Assessor", :map => 194,
  :where => "the back room of the Prize Exchange floor (Lumen City, Council Ward)",
  :rank => 1, :points => 3, :rec_level => 70, :chapter => 5, :unlock => "badges >= 12", :board => false, :stub => true,
  :tags => [:minigame, :event_mon, :numbers],
  :summary => "The Exchange's regulars play a number game in the back room: guess 0.8 of everyone's average. " \
              "The Assessor keeps a prize for whoever outlasts them.",
  :steps => { :play => "Outlast the regulars in the Beauty Contest, in the Exchange's back room." },
  :reward => { :pokemon => :ZE_BEAUTY_FEEBAS },
  :touches => "Zenith Trial points; repeat games pay $5000 (count :wins)",
  :scenes => {
    :talk => [
      { :if => "quest_done(:SELF)", :then => [
        { :choice => [:BC_ASSESSOR, :neutral, "Back for another seating beneath the balance lamps? The floor pot stands at $5000, and the regulars already have their chalk poised."],
          :options => [
            ["Sit down", [
              { :beauty_contest => :ZE_EXCHANGE,
                :won  => [[:BC_ASSESSOR, :neutral, "Last lamp burning again. Three market veterans, and they still keep mispricing your nerve."],
                          { :money => 5000 }, { :count => [:wins, 1] }],
                :lost => [[:BC_ASSESSOR, :neutral, "The floor read your hand this round. No shame in it, your chair stays warm whenever you want a rematch."]] }]],
            ["Not now", [[:BC_ASSESSOR, :neutral, "The brass lamp stays lit whenever you're ready to read the room."]]]],
          :cancel => 1 }],
        :else => [
          [:BC_ASSESSOR, :neutral, "Out on the Concourse they price turbines and silver. Under these brass lamps, we price each other's minds."],
          { :choice => [:BC_ASSESSOR, :neutral, "One chair is open beside Dalia, Kerr, and Moll. Outlast all three and the rare prize on the velvet tray is yours. Care to take a seat?"],
            :options => [
              ["Sit down", [
                { :if => "!quest_active(:SELF)", :then => [{ :accept => true }] },
                { :beauty_contest => :ZE_EXCHANGE,
                  :won  => [[:BC_ASSESSOR, :neutral, "Well played! Every lamp on the table went dark except yours. The Exchange mispriced you, and this rare Feebas, Prism Scale and all, belongs to you."], { :complete => true }],
                  :lost => [[:BC_ASSESSOR, :neutral, "That's the balance scale for you: watching the crowd beats textbook maths every time. Pull the chair back in whenever you're ready."]] }]],
              ["Not now", [[:BC_ASSESSOR, :neutral, "The chair keeps. Listen to how the regulars talk before you sit down."]]]],
            :cancel => 1 }] }
    ]
  },
  :design => "The King of Diamonds' Beauty Contest (Alice in Borderland), the player against three Exchange regulars: everyone picks " \
             "0-100, 0.8 of the average is the target, closest wins, everyone else loses a point, out at -10; a new rule with each " \
             "player knocked out (duplicates invalid; an exact hit doubles the loss; with two left, 100 beats 0). Losing costs " \
             "nothing; the player can sit again at once. Dalia thinks two steps ahead and steps around crowded numbers; Vex one step; " \
             "Moll picks a nice number near 50 and keeps the average up, which is the whole lesson: watch the room, not the maths " \
             "(simulated: following the last target wins about 65%, the 'rational' 0 never). Casual: the player is out at -13."
})
