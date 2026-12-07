#===============================================================================
# Prismfall Trials - 123 Later quests wired on Gemini's maps (Chapters 13-17)
#-------------------------------------------------------------------------------
# These replace stubs of 120_Quests_Catalogue.rb (this file loads after it; board order stays):
#   It Keeps the Rain In     the man with the umbrella on the Antumbra Threshold (743). One event; Gemini's map asks
#                            Prismfall::Trials::Talk.exists?(:AN_UMBRELLA) and hands the scene over to the rows in
#                            157_Talk_Late.rb. The reward is the Hatenna (131_EventMons_Later.rb), as designed.
#                            Switch 773 is the map's own "umbrella fixed" flag: the scene sets it too. The Hatenna
#                            beside him is the map's event, shown from the flag :out until it joins you
#                            (mapgen/layouts/story_trials_late.py).
#   Mother Gutter's Ledger   Mother Gutter in the Moon Market, Underveil (423). The whole quest is Gemini's map
#                            script (three debtors on V962, her fight, V961): it calls pf_quest_start and
#                            pf_quest_complete itself, so this card has no scenes. The map pays the reward
#                            ($8000 and Black Sludge), so the card carries none: paying here too would pay twice.
#                            Rank 1, not the catalogue's 3: a card's rank is also a gate, and she gives this one in
#                            person to anyone who reaches the market. A locked card would never be logged.
# Still stubs, with their talk keys registered in 157 (no rows yet): Nine Hundred and Ninety-Nine (AN_GIMMIGHOUL_COINS, 380: needs
# the coin trail and the chest on maps) and The Twilight Cloister (EL_TWILIGHT_CLOISTER, the Abbess on 440: needs
# seven chapels to walk). Until then Gemini's own lines play for both.
#===============================================================================
tr = Prismfall::Trials
tr::SPEAKERS.merge!({ :UMBRELLA_MAN => "Man with Umbrella" })

#===============================================================================
# It Keeps the Rain In (Ch13, the Antumbra Threshold, 743)
#===============================================================================
tr.quest(:AN_UMBRELLA, {
  :trial => :ANTUMBRA, :title => "It Keeps the Rain In", :giver => "a man with an umbrella", :map => 743,
  :where => "the Antumbra Threshold", :rank => 1, :points => 2, :rec_level => 55, :chapter => 13,
  :unlock => "badges >= 11", :board => true, :tags => [:comedy, :puzzle, :event_mon],
  :summary => "His umbrella keeps the rain in. He'd like it to keep the rain out. He's tried holding it the other way up. That keeps the rain up.",
  :steps => { :fix => "Work out how to fix an umbrella on the Antumbra Threshold." },
  :reward => { :pokemon => :AN_HATENNA }, :touches => "15_COMEDY Antumbra bit",
  :design => "The answer is to open it indoors (which is outdoors here). The tiny storm inside it was a Hatenna that hates noise and was hiding from the Threshold's echoes; it comes with you.",
  :scenes => {
    :offer => [
      [:UMBRELLA_MAN, :neutral, "My umbrella keeps the rain IN."],
      [:UMBRELLA_MAN, :sad, "I tried holding it the other way up. That kept the rain UP."],
      [:UMBRELLA_MAN, :neutral, "You've the look of someone who has walked through a few backwards places. Any ideas?"],
      { :accept => true },
      { :run => :fix }
    ],
    :fix => [
      { :choice => [:UMBRELLA_MAN, :neutral, "How do you fix an umbrella on the Antumbra Threshold?"], :cancel => 3, :options => [
          ["Open it indoors.", [
            [:UMBRELLA_MAN, :neutral, "Indoors? There's no indoors. We're standing in the..."],
            [:UMBRELLA_MAN, :shocked, "...Oh. Out here IS indoors. Hold this.", :bubble],
            { :map => "He steps under the pavilion eaves and opens the umbrella. The little raincloud inside it blinks out." },
            { :se => "Anim/Water1" },
            { :wait => 0.4 },
            { :flag => [:out, true] },
            { :map => "A Hatenna is standing by the pavilion post, brim down (743's 'Umbrella Hatenna' shows on this flag)." },
            { :script => proc { |_ctx| Pokemon.play_cry(:HATENNA, 0) rescue nil } },
            { :wait => 0.6 },
            [:UMBRELLA_MAN, :shocked, "THAT was the weather? It's been sat in my ribs since the Threshold started echoing!"],
            [:UMBRELLA_MAN, :happy, "It doesn't like noise. I am mostly noise. It had better go with you."],
            { :script => proc { |_ctx| $game_switches[773] = true if $game_switches } },
            { :complete => true },
            [:UMBRELLA_MAN, :happy, "Dry as a bone. Closed in the rain, open indoors. This place makes sense once you stop trying."]]],
          ["Turn it inside out.", [
            { :se => "Anim/Water1" },
            [:UMBRELLA_MAN, :shocked, "Now it's raining SIDEWAYS!"],
            [:UMBRELLA_MAN, :neutral, "Think backwards. Everything here is the wrong way round. Even the doors."]]],
          ["Close it.", [
            [:UMBRELLA_MAN, :sad, "Then where does the rain go? Into ME, that's where. I've tried."]]],
          ["I'll think about it.", [
            [:UMBRELLA_MAN, :neutral, "Think about it backwards. That's how thinking works here."]]]] }
    ],
    :after => [
      [:UMBRELLA_MAN, :happy, "Dry as a bone, now I keep it closed in the rain and open indoors!"],
      { :if => "event_mon(:AN_HATENNA) == :gifted", :then => [
        [:UMBRELLA_MAN, :neutral, "How's my weather getting on? Keep your voice down around it."]] }
    ]
  }
})

#===============================================================================
# Mother Gutter's Ledger (Ch17, the Moon Market, Underveil, 423): driven by the map's own script
#===============================================================================
tr.quest(:NA_GUTTER_DEBTS, {
  :trial => :NADIR, :title => "Mother Gutter's Ledger", :giver => "Mother Gutter", :map => 423,
  :where => "the Moon Market, Underveil", :rank => 1, :points => 4, :rec_level => 72, :chapter => 17,
  :unlock => "badges >= 15", :board => false, :tags => [:moral, :battle],
  :summary => "Three debtors in the Moon Market owe the oldest sump-baron in Nadir. Collect, pay it yourself, or forgive it. She'll know either way.",
  :steps => { :ask => "Settle with the Bandage Peddler, the Lantern Smith and the Sump Broker in the Moon Market. Then square up with Mother Gutter." },
  :reward => {}, :touches => "Nadir independence arc (S149); Nyx bond flavour. Mother Gutter pays in person: $8000 and Black Sludge.",
  :design => "Each debtor has a reason (a sick Pokemon, a Mandate fine, a lie). You can pay one debt yourself, forgive one, fight one. Mother Gutter rewards whatever you did, as long as you did it on purpose. Then she fights you (Corrosive Mire)."
})
