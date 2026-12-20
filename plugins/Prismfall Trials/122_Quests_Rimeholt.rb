#===============================================================================
# Prismfall Trials - 122 Rimeholt (Chapter 11) and the two post-game cards on Whalebone Keep
#-------------------------------------------------------------------------------
# Gemini built Rimeholt and Whalebone Keep on 2026-11-26/27 (300-308). These replace stubs of
# 120_Quests_Catalogue.rb and 115_Quests_Postgame.rb (this file loads after both; board order stays):
#   Eleven Years at One Hole   Old Torstein on the ice-fishing flats (300). Opens after the court
#                              (CH11_STEP >= 7): story/30_SCRIPT_CH11.md has Torstein talk only about fish
#                              before the Thaw, and no side content between Gym 10 and the court. The Super
#                              Rod is the harbour ice-fisher's (story layer, CH11_STEP >= 7).
#   The Harpoon Rite           Old Halla at the Great Tally (306) -> the rite-harpooner at the hole by
#                              Tower Two (300), at dusk: the Old Bull -> back to the Tally. The script puts
#                              it on the Tally after the court too; the catalogue's "before the Thaw only"
#                              predates it (the upper harbour ice still holds after the Thaw).
#   (Crystal Sleep, the Alexandra cameo, was removed on 2026-12-06 with the other Rejuvenation characters.)
#   Crown of the Hoarwood      (T2-5) Anja and Ysolde at the Great Tally (306). The steeds' grounds are the
#                              Hoarwood (701) and the Obsidian Barrows (760), and the king comes back to the
#                              Hoarwood: none built yet, so the card stays locked until both maps exist
#                              (map_built below), like the guarded exits that open when a map ships.
#   The Thawed Sea...          (T3-1) Anja in the Ice Vault (308): Kyogre in the Vault Depths' Abyssal Basin
#                              (318, where it sleeps after the Thaw).
#                              Groudon in the Undersands (783) and the Skyreach summit wait on their maps.
# Talk rows: 156_Talk_Rimeholt.rb. Event Pokemon: 135_EventMons_Rimeholt.rb. Map events:
# mapgen/trial_overlay.py (300, 306, 308) and design/TRIAL_EVENTS.yaml.
#===============================================================================
tr = Prismfall::Trials
tr::SPEAKERS.merge!({
  :TORSTEIN => "Old Torstein", :HALLA => "Old Halla", :ICE_FISHER => "Ice-Fisher", :SKEGGI => "Rite-Harpooner Skeggi"
})

# Two read-only condition functions for these cards (Core 014's whitelist; absent in tools/trials_docs.rb's stubs).
if defined?(Prismfall::Conditions::FUNCTIONS)
  {
    # the rite is at dusk (evening or night); without PBDayNight it counts as dusk
    "dusk"      => [0, proc { (defined?(PBDayNight)) ? (PBDayNight.isEvening? || PBDayNight.isNight?) : true }],
    # a card whose grounds are a map that isn't built yet stays locked until it ships
    "map_built" => [1, proc { |id| f = format("Data/Map%03d.rxdata", id.to_i)
                                   (defined?(pbRgssExists?)) ? pbRgssExists?(f) : File.exist?(f) }]
  }.each { |name, fn| Prismfall::Conditions::FUNCTIONS[name] = fn }
end

#===============================================================================
# Eleven Years at One Hole (Ch11, the ice-fishing flats on 300)
#===============================================================================
tr.quest(:IS_ELEVEN_YEARS, {
  :trial => :ISENMAR, :title => "Eleven Years at One Hole", :giver => "Old Torstein", :map => 300,
  :where => "the ice-fishing flats, Rimeholt", :rank => 1, :points => 2, :rec_level => 47, :chapter => 11,
  :unlock => "badges >= 9 && (var(132) >= 7 or (switch(195) and var(102) >= 11))", :board => true, :tags => [:comedy, :fishing, :event_mon],
  :summary => "Old Torstein has fished one ice-hole for eleven years waiting for a single bite. He has not noticed he is sitting on an Avalugg.",
  :steps => { :catch => "Fish Old Torstein's hole with the Super Rod." },
  :reward => { :pokemon => :IS_TATSUGIRI },
  :touches => "15_COMEDY Isenmar bit; opens after the court (story/30_SCRIPT_CH11.md)",
  :design => "You fish his hole; a Tatsugiri has been nibbling the bait for eleven years without ever taking the hook. When Torstein stands up to cheer, his 'seat' stands up too. Reward: the Tatsugiri.",
  :scenes => {
    :offer => [
      [:TORSTEIN, :neutral, "Something's moving under me. Fish, I expect."],
      [:TORSTEIN, :neutral, "Eleven years at this hole. Something's had my bait every morning of them, and never once the hook."],
      [:TORSTEIN, :sad, "My rod's older than the hole. Yours looks younger. You'd not lend an old man a go with it? Or take one yourself, and I'll watch."],
      { :choice => "Fish Old Torstein's hole?", :options => [
          ["I'll fish it.", [{ :accept => true },
                             [:TORSTEIN, :happy, "Good. Drop it straight down. It likes the dark side of the hole. Don't ask me how I know."]]],
          ["Not now.", [[:TORSTEIN, :neutral, "It's waited eleven years. It'll wait for you."]]]] }
    ],
    :catch => [
      "You drop the Super Rod's line into the old hole, on the dark side.",
      { :wait => 1.0 },
      "Something takes the hook at once, as if it had been waiting for a better rod.",
      { :se => "Anim/Water1" },
      "A Tatsugiri comes up out of the hole, very offended, holding the bait in its mouth like a bone.",
      [:TORSTEIN, :shocked, "THAT'S HIM! Eleven years! ELEVEN!", :bubble],
      { :map => "Torstein stands up to cheer. His seat stands up too: a great grey Avalugg, frost in its seams, blinking at the light." },
      { :se => "Anim/Ice2" },
      [:TORSTEIN, :shocked, "...How long has that been there?"],
      [:ICE_FISHER, :neutral, "About eleven years, sir."],
      [:TORSTEIN, :neutral, "Huh. I thought the ice had got lumpy."],
      [:TORSTEIN, :happy, "Take the little one. He's yours. He's eaten enough of my bait to be anybody's."],
      { :complete => true },
      [:TORSTEIN, :neutral, "I'll keep the big one. It's warm. I'd been wondering why the ice was warm."]
    ],
    :no_rod => [
      [:TORSTEIN, :neutral, "Not with that rod. It's had that rod's bait for eleven years. It wants to see something new."],
      [:TORSTEIN, :neutral, "Ask the fisher by the wharves. She's been handing out the good rods since the water opened."]
    ],
    :after => [
      [:TORSTEIN, :happy, "Eleven years. And now I sit on a Pokémon. I'm a Harpooner's tale now, they tell me."],
      { :flag => [:told, true] }
    ]
  }
})

#===============================================================================
# The Harpoon Rite (Ch11, the Great Tally on 306 -> the ice-hole by Tower Two on 300)
#===============================================================================
tr.quest(:IS_HARPOON_RITE, {
  :trial => :ISENMAR, :title => "The Harpoon Rite", :giver => "Old Halla Brinesdottir", :map => 306,
  :where => "the Great Tally, Rimeholt", :rank => 3, :points => 4, :rec_level => 50, :chapter => 11,
  :unlock => "badges >= 9 && (var(132) >= 7 or (switch(195) and var(102) >= 11))", :board => true, :tags => [:boss, :event_mon, :endurance],
  :summary => "Every Harpooner earns the rank by facing the Old Bull on the ice. The Old Bull is a Cetitan. It has never once been harpooned.",
  :steps => { :ask => "Walk out onto Lake Rime at dusk and face the Old Bull at the ice-hole by Tower Two.",
              :tally => "Tell Old Halla at the Great Tally that you stood your ground." },
  :reward => { :items => [[:NEVERMELTICE, 1]] },
  :touches => "Opens after the court (story/30_SCRIPT_CH11.md, the Tally board); the calf joins you (EVENT IS_CETODDLE)",
  :design => "Boss Cetitan (3 bars) on :FROZEN_LAKE; the field cracks to :WATER_SURFACE at bar 2. Nobody harpoons it: the rite is to stand your ground. Win and it slaps the ice twice and swims under you (no catch). The calf that follows it out joins you (EVENT IS_CETODDLE).",
  :scenes => {
    :offer => [
      [:HALLA, :neutral, "Every notch on these timbers is somebody who stood on the ice when it would have been easier to run."],
      [:HALLA, :neutral, "A Harpooner earns the rank one way. At dusk, at the hole by the second tower, the Old Bull comes up to look at you."],
      [:HALLA, :neutral, "He's a Cetitan. Older than me. Nobody has ever harpooned him, and nobody is meant to."],
      [:HALLA, :neutral, "The rite is to stand your ground. That's all. It's harder than it sounds."],
      { :choice => "Take the Harpoon Rite?", :options => [
          ["I'll face the Old Bull.", [{ :accept => true },
                                      [:HALLA, :neutral, "Skeggi keeps the hole. Go at dusk. Come back and tell me, and I'll cut your notch."]]],
          ["Not tonight.", [[:HALLA, :neutral, "He'll come up tomorrow. He always has."]]]] }
    ],
    :wait_dusk => [
      [:SKEGGI, :neutral, "Not yet. He comes up at dusk, when the light goes the colour of the ice."],
      [:SKEGGI, :neutral, "Come back then. I'll be here. I'm always here."]
    ],
    :bull => [
      [:SKEGGI, :neutral, "Dusk. Stand on the mark. Don't throw anything. Don't run."],
      { :map => "The black water in the hole goes still. Then it rises, and a white back the size of a sled comes up through it, and an eye opens and looks at you." },
      { :event_battle => :IS_OLD_BULL,
        :won => [
          { :map => "The Old Bull lifts a flipper and slaps the ice twice, so hard the whole flat rings, and rolls under you and away." },
          { :se => "Anim/Ice8" },
          [:SKEGGI, :happy, "Twice! He slapped it twice. He does that for the ones he likes."],
          { :map => "Something small and round climbs out of the hole after him and doesn't follow him down. It sits on your boot." },
          { :gift => :IS_CETODDLE },
          [:SKEGGI, :neutral, "His calf. They do that sometimes. It's decided you're the ice now. Go and tell Halla."],
          { :step => :tally }],
        :lost => [
          [:SKEGGI, :neutral, "You went down. Everybody does, the first time. He'll come up again tomorrow at dusk."]] }
    ],
    :tally => [
      [:HALLA, :happy, "He slapped the ice twice? Twice!"],
      { :map => "Halla takes a knife from her belt and cuts a new notch in the timber, low down, beside her own." },
      [:HALLA, :neutral, "There. Harpooner. You'll never hold a harpoon in my hall, and you'll never need to."],
      [:HALLA, :neutral, "Take this. It's ice that won't melt. We give it to the ones who didn't."],
      { :complete => true }
    ]
  }
})

#===============================================================================
# T2-5 Crown of the Hoarwood (post-game, the Great Tally on 306; the Hoarwood 701, the Obsidian Barrows 760)
#===============================================================================
tr.quest(:PG_CALYREX, {
  :trial => :POSTGAME, :chapter => 22, :board => true,
  :title => "Crown of the Hoarwood", :giver => "Anja and Ysolde", :map => 306, :where => "the Great Tally (Rimeholt)", :rec_level => 93, :points => 4,
  :unlock => "switch(279) && map_built(701) && map_built(760)",
  :summary => "Anja and Ysolde's winter legend: two steeds and a king who lost his harvest.",
  :steps => { :steeds => "Tame both steeds: the white in the Hoarwood, the black in the Obsidian Barrows.",
              :king => "Bring the steeds' trail back to the Hoarwood's old harvest field, and unite the Harvest King." },
  :reward => { :items => [[:REINSOFUNITY, 1]] },
  :touches => "S284 PG_T2_CALYREX; the card waits until the Hoarwood (701) and the Obsidian Barrows (760) are built",
  :design => "Glastrier (the Hoarwood, :FROZEN_LAKE) and Spectrier (the Obsidian Barrows, :HOLLOW_CATHEDRAL), Lv 93 bar bosses caught on their last bar; then Calyrex at the Hoarwood's harvest field and the Reins of Unity.",
  :scenes => {
    :offer => [
      [:ANJA, :neutral, "There's a song older than the Whale song. Isenmar children don't learn it any more."],
      [:YSOLDE, :neutral, "Gravenmoor's children do. We sing it at the barrows. It's the same song with the other half."],
      [:ANJA, :neutral, "A king who fed the north, and two horses who carried him. One white as the Hoarwood in January."],
      [:YSOLDE, :neutral, "One black as the inside of a barrow. He lost them, and then he lost the harvest, and then he lost himself."],
      [:ANJA, :neutral, "The Glass is open. Things that went to sleep are waking. If the horses are back, he'll come looking."],
      { :choice => "Follow the winter legend?", :options => [
          ["I'll find the steeds.", [{ :accept => true },
                                    [:YSOLDE, :neutral, "The black one is in my barrows. Be kind to it. It's been alone a long time."],
                                    [:ANJA, :neutral, "The white one is in the Hoarwood. Be quick with it. It isn't."]]],
          ["Not yet.", [[:ANJA, :neutral, "Legends keep."]]]] }
    ],
    :glastrier => [
      { :map => "Frost runs out across the snow in a straight line, and a white horse the size of a sled-team stands at the end of it, breathing ice." },
      { :event_battle => :PG_GLASTRIER, :caught => [{ :flag => [:white, true] }, { :run => :steed_done }],
        :won => [{ :flag => [:white, true] }, { :run => :steed_done }],
        :lost => ["The white horse turns and walks away into the trees, leaving no prints. It'll be back."] }
    ],
    :spectrier => [
      { :map => "Something black moves between the barrow-stones without touching the ground. Its mane is a cold blue fire." },
      { :event_battle => :PG_SPECTRIER, :caught => [{ :flag => [:black, true] }, { :run => :steed_done }],
        :won => [{ :flag => [:black, true] }, { :run => :steed_done }],
        :lost => ["The black horse is gone. The barrow-stones hum where it stood."] }
    ],
    :steed_done => [
      { :if => "quest_flag(:SELF, :white) && quest_flag(:SELF, :black)", :then => [
          "Far off, north, something like a harvest bell rings once in the Hoarwood.",
          { :step => :king }] }
    ],
    :king => [
      { :map => "In the Hoarwood's old harvest field, under the snow, a small figure with a great head like a turnip-crown sits on a stone and looks at you." },
      { :event_battle => :PG_CALYREX,
        :caught => [{ :run => :crowned }], :won => [{ :run => :crowned }],
        :lost => ["The small king closes his eyes. He has waited centuries. He can wait for you."] }
    ],
    :crowned => [
      "Where the king sat, there's a bridle of old braided grass and silver, still warm.",
      { :complete => true }
    ]
  }
})

#===============================================================================
# T3-1 The Thawed Sea and the Deep Seams (post-game, the Ice Vault on 308; the Undersands 783; Skyreach)
#===============================================================================
tr.quest(:PG_WEATHER_TRIO, {
  :trial => :POSTGAME, :chapter => 22, :board => true,
  :title => "The Thawed Sea and the Deep Seams", :giver => "Anja and Sahar", :map => 308, :where => "the Whalebone Keep ice vault", :rec_level => 98, :points => 5,
  :unlock => "switch(160) && switch(285)",
  :summary => "Kyogre and Groudon, awake and unbound. Anja and Sahar were there the first time.",
  :steps => { :sea => "Kyogre, in the Vault Depths below the ice vault.", :seams => "Groudon, in the Undersands.", :sky => "The Skyreach summit." },
  :touches => "S286 PG_T3_WEATHER; Kyogre in the Vault Depths (318); Groudon (783) and the summit wait on their maps",
  :design => "3-bar rematches, :catch => :last_bar; both open Rayquaza.",
  :scenes => {
    :offer => [
      [:ANJA, :neutral, "It came back. Not to the harbour. Here, under my brother's floor, in the meltwater."],
      [:ANJA, :sad, "I hear it breathing at night. The whole Keep does. Nobody says so."],
      [:ANJA, :neutral, "It isn't anybody's now. Not the Plate's, not the lake's. If it's going to be anybody's, I'd rather it was yours."],
      { :choice => "Go down to the meltwater?", :options => [
          ["I'll go down.", [{ :accept => true }, [:ANJA, :neutral, "Through the south arch, all the way down. Don't walk on the grey."]]],
          ["Not yet.", [[:ANJA, :neutral, "It's not going anywhere. That's rather the problem."]]]] }
    ],
    :sea => [
      { :map => "The Abyssal Basin under the Vault Depths is black and warm. Then an eye opens in it, blue and gold, and it knows you." },
      { :event_battle => :PG_KYOGRE,
        :caught => [{ :run => :sea_done }], :won => [{ :run => :sea_done }],
        :lost => ["The water closes over the eye like a lid. It'll come up again."] }
    ],
    :sea_done => [
      { :step => :seams },
      [:ANJA, :neutral, "Sahar will want to know. She was in the sand when the other one woke. The Undersands, she said."]
    ],
    :seams => [
      [:SAHAR, :neutral, "The Undersands are warm again. Not warm. Hot. Something is turning over down there."],
      { :event_battle => :PG_GROUDON,
        :caught => [{ :step => :sky }], :won => [{ :step => :sky }],
        :lost => ["The sand goes still. Sahar says it always does, just before."] }
    ],
    :sky => [
      { :map => "The top of Skyreach. The wind stops, all at once, and something long and green comes down out of a clear sky to see who woke the other two." },
      { :event_battle => :PG_RAYQUAZA,
        :caught => [{ :complete => true }], :won => [{ :complete => true }],
        :lost => ["It goes back up. The wind comes back. It'll come down again."] }
    ]
  }
})
