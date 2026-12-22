#===============================================================================
# Prismfall Core - 083 The web's people, ties, deeds and words (Claude, 2026-12-23; the engine is 082, design/FESTIVAL_WEB.md)
#-------------------------------------------------------------------------------
# To add a deed: one line in DEEDS (what it is, who feels what). To add a person: PEOPLE, TIES, WORDS, and a team at version 95.
# WORDS: lines marked G are Gemini's from the old Festival, word for word where the match-up still allows it. Everything else is
# a stand-in in voice, for Gemini to rewrite. Nobody says what the player should have done. The people Vex's offers hurt don't
# know it was the player, and nothing here tells them.
#===============================================================================
module Prismfall
  module FestivalWeb
    module_function

    # A line as the portraits read it. Kael and Yrsa have no portrait yet.
    def say(who, expr, text)
      pe = PEOPLE[who]
      return (pe[:tag]) ? "\\pf[#{pe[:tag]},#{expr}]#{pe[:says]}: #{text}" : "#{pe[:says]}: #{text}"
    end

    # type: what their team is made of. plate: the one their town lived on. strength: how good they are, before anything else.
    warden = lambda { |tag, name, gym, type, plate, card|
      { :name => name.upcase, :says => name, :tag => tag, :trainer => ["LEADER_#{tag}".to_sym, name, 95], :type => type, :plate => plate,
        :strength => 8.0 + gym * 0.15, :gym => gym, :card => "Stadium Announcer: #{card}" }
    }
    PEOPLE = {
      :DORIAN    => warden.call("DORIAN", "Dorian", 1, :NORMAL, :SPLASH, "From the Pell Playhouse in Saltmere, and he's brought his own spotlight: DORIAN PELL!"),
      :TAMSIN    => warden.call("TAMSIN", "Tamsin", 2, :BUG, :INSECT, "From the Loomhouse in Briarwick, and please don't stamp on the thread: TAMSIN!"),
      :MARISOL   => warden.call("MARISOL", "Marisol", 3, :WATER, nil, "From the Tidelock in Ebbmouth, still dripping: MARISOL!"),
      :ROOK      => warden.call("ROOK", "Rook", 4, :ELECTRIC, :ZAP, "You know him, you've lost coins to him: from Lumen City, ROOK CALDER!"),
      :SAHAR     => warden.call("SAHAR", "Sahar", 5, :GROUND, :EARTH, "From the Dig at Duneholt, and she's asked for quiet: SAHAR!"),
      :CORVIN    => warden.call("CORVIN", "Corvin", 6, :POISON, :TOXIC, "From the clinic at Mirefen, on his first day off in nine years: CORVIN!"),
      :BRANN     => warden.call("BRANN", "Brann", 7, :FIRE, nil, "From the Foundry at Cindervault: BRANN!"),
      :KAITO     => warden.call("KAITO", "Kaito", 8, :FIGHTING, :FIST, "From the Iron Pit at Ironreach: KAITO REN!"),
      :ANJA      => warden.call("ANJA", "Anja", 10, :ICE, :ICICLE, "From Lake Hall in Rimeholt, and somebody get her some ice: ANJA!"),
      :ODESSA    => warden.call("ODESSA", "Odessa", 11, :FLYING, nil, "From Skyreach, and yes, she did fly here: ODESSA!"),
      :ILSA      => warden.call("ILSA", "Ilsa", 12, :PSYCHIC, :MIND, "From the Athenaeum at Lucent, Provost ILSA MARR!"),
      :BASTIAN   => warden.call("BASTIAN", "Bastian", 13, :ROCK, nil, "From Cragholm, mind the step, sir: BASTIAN!"),
      :YSOLDE    => warden.call("YSOLDE", "Ysolde", 14, :GHOST, nil, "From Gravenmoor... could we have the lights back up, please? YSOLDE!"),
      :MAGNUS    => warden.call("MAGNUS", "Magnus", 15, :STEEL, :IRON, "From Cogsworth, four seconds early: MAGNUS!"),
      :NYX       => warden.call("NYX", "Nyx", 16, :DARK, nil, "From Underveil, under her own banner, for the first time in three hundred years: NYX!"),
      :CELESTINE => warden.call("CELESTINE", "Celestine", 17, :FAIRY, nil, "From the Cloister at Gloaming: CELESTINE!"),
      :SIGRUN    => warden.call("SIGRUN", "Sigrun", 18, :DRAGON, nil, "From Wyrmrest, and would the front row kindly move back a little: SIGRUN!"),
      :JUNO      => { :name => "JUNO", :says => "Juno", :tag => "JUNO", :trainer => [:RIVAL_JUNO, "Juno", 95], :companion => true, :type => :GRASS, :plate => :MEADOW,
                      :strength => 9.5, :card => "Stadium Announcer: Entering the south ring—Verdance's own Warden, JUNO HALE!" },                                    # G
      :REID      => { :name => "REID", :says => "Reid", :tag => "REID", :trainer => [:RIVAL_REID, "Reid", 95], :companion => true, :strength => 10.0,
                      :card => "Stadium Announcer: From Ferrow's Landing—challenger REID!" },                                                                        # G
      :TESSA     => { :name => "TESSA", :says => "Tessa", :tag => "TESSA", :trainer => [:RIVAL_TESSA, "Tessa", 95], :companion => true, :strength => 10.0,
                      :card => "Stadium Announcer: From Ferrow's Landing, with a pencil behind her ear—challenger TESSA!" },
      :MILA      => { :name => "MILA", :says => "Mila", :tag => "MILA", :trainer => [:RIVAL_MILA, "Mila", 95], :companion => true, :type => :ICE, :strength => 9.8,
                      :card => "Stadium Announcer: From Frostwick's snow-tracks—challenger MILA!" },                                                                 # G
      :ROMAN     => { :name => "ROMAN", :says => "Roman", :tag => "ROMAN", :trainer => [:RIVAL_ROMAN, "Roman", 95], :companion => true, :strength => 10.8,
                      :card => "Stadium Announcer: Undefeated across eighteen Gyms—challenger ROMAN!" },                                                             # G
      :MAREN     => { :name => "MAREN", :says => "Maren", :tag => "MAREN", :trainer => [:BROKER_MAREN, "Maren", 95], :type => :DARK, :strength => 9.6,
                      :card => "Stadium Announcer: No kingdom, no sponsor, and she's asked me to read out who paid for her ferry. There are forty of them. From the docks: MAREN!" },
      :DARO      => { :name => "DARO", :says => "Daro", :tag => "DARO", :trainer => [:RADICAL_DARO, "Daro", 95], :type => :FIRE, :strength => 9.6,
                      :card => "Stadium Announcer: And... sorry, is this right? From the Cindervault radicals: DARO?" },
      :ASTRID    => { :name => "CAPTAIN ASTRID", :says => "Captain Astrid", :tag => "ASTRID", :trainer => [:CAPTAIN_ASTRID, "Astrid", 1], :type => :ICE, :strength => 10.4,
                      :card => "Stadium Announcer: Entering under the Northern Charter—CAPTAIN ASTRID of Isenmar!" },
      :KAEL      => { :name => "EMBER-MARSHAL KAEL", :says => "Ember-Marshal Kael", :trainer => [:ASHKAAR_OFFICER, "Ember-Marshal Kael", 95], :type => :FIRE, :strength => 10.0,
                      :card => "Stadium Announcer: Out of uniform, by order of the stewards: Ashkaar's KAEL!" },
      :YRSA      => { :name => "FLOOD-MARSHAL YRSA", :says => "Flood-Marshal Yrsa", :trainer => [:ISENMAR_OFFICER, "Flood-Marshal Yrsa", 95], :type => :WATER, :strength => 10.0,
                      :card => "Stadium Announcer: Out of uniform, and she'd like it known she's not happy about it: Isenmar's YRSA!" },
      :LARCH     => { :name => "PROFESSOR LARCH", :says => "Prof. Larch", :tag => "LARCH", :trainer => [:LARCH, "Larch", 95], :strength => 9.4,
                      :card => "Stadium Announcer: I'm told this isn't a clerical error. From the Ferrow's Landing laboratory: PROFESSOR LARCH!" },
      :HARLAN    => { :name => "CHAMPION HARLAN", :says => "Champion Harlan", :tag => "HARLAN", :trainer => [:CHAMPION_HARLAN, "Harlan", 1], :strength => 13.0,
                      :card => "Stadium Announcer: He didn't have to play the early rounds. He asked to. Your Champion, HARLAN!" }
    }.freeze

    # Who listens to whom, and who can't stand whom (below zero). Both ways.
    ties = {
      [:MAREN, :CORVIN] => 0.5, [:MAREN, :NYX] => 0.6, [:MAREN, :MARISOL] => 0.3, [:MAREN, :DARO] => 0.3, [:MAREN, :ODESSA] => -0.3,
      [:CORVIN, :YSOLDE] => 0.4, [:CORVIN, :ILSA] => 0.2, [:NYX, :MAGNUS] => 0.5, [:NYX, :ROMAN] => 0.4, [:MAGNUS, :BRANN] => 0.5,
      [:MAGNUS, :ROMAN] => 0.3, [:BRANN, :KAITO] => 0.4, [:BRANN, :SIGRUN] => 0.4, [:BRANN, :DARO] => -0.5, [:KAITO, :BASTIAN] => 0.5,
      [:KAITO, :REID] => 0.3, [:BASTIAN, :SAHAR] => 0.4, [:BASTIAN, :YSOLDE] => 0.3, [:SAHAR, :LARCH] => 0.5, [:SAHAR, :TESSA] => 0.4,
      [:SAHAR, :ILSA] => 0.3, [:ROOK, :TAMSIN] => 0.5, [:ROOK, :REID] => 0.4, [:ROOK, :ODESSA] => 0.3, [:ROOK, :DORIAN] => 0.3,
      [:TAMSIN, :JUNO] => 0.4, [:TAMSIN, :CELESTINE] => 0.4, [:DORIAN, :CELESTINE] => 0.5, [:DORIAN, :MARISOL] => 0.4, [:MARISOL, :YRSA] => 0.2,
      [:JUNO, :MILA] => 0.4, [:JUNO, :CELESTINE] => 0.3, [:JUNO, :REID] => 0.3, [:ANJA, :ASTRID] => 0.5, [:ANJA, :MILA] => 0.5, [:ANJA, :SIGRUN] => 0.3,
      [:ODESSA, :ROMAN] => 0.3, [:ILSA, :YSOLDE] => 0.3, [:ILSA, :TESSA] => 0.3, [:SIGRUN, :KAEL] => 0.4, [:SIGRUN, :ASTRID] => -0.4,
      [:ASTRID, :YRSA] => 0.6, [:ASTRID, :MILA] => 0.3, [:ASTRID, :KAEL] => -0.6, [:KAEL, :YRSA] => -0.7, [:KAEL, :DARO] => 0.3,
      [:REID, :TESSA] => 0.5, [:REID, :MILA] => 0.5, [:REID, :ROMAN] => 0.3, [:TESSA, :MILA] => 0.4, [:TESSA, :ROMAN] => -0.3, [:LARCH, :TESSA] => 0.3,
      [:LARCH, :REID] => 0.3, [:HARLAN, :KAITO] => 0.4, [:HARLAN, :BASTIAN] => 0.3, [:HARLAN, :LARCH] => 0.3, [:HARLAN, :ILSA] => 0.3, [:HARLAN, :ROMAN] => 0.2
    }
    TIES = PEOPLE.keys.to_h { |w| [w, ties.each_with_object({}) { |((a, b), t), h| h[b] = t if a == w; h[a] = t if b == w }] }.freeze

    b = lambda { |n| { :bond => n } }
    g = lambda { |n| { :grudge => n } }
    r = lambda { |n| { :respect => n } }
    early = lambda { |id, *results| proc { defined?(Prismfall::EarlyFaces) && results.include?(Prismfall::EarlyFaces.result(id)) } }
    met = lambda { |id| proc { defined?(Prismfall::FamiliarFaces) && Prismfall::FamiliarFaces.met?(id) } }
    octave = lambda { (1..8).count { |i| did?((i == 1) ? :octave_1_done : "rb_octave#{i}_done".to_sym) } }
    # What you did => who feels what about it, before word gets round
    DEEDS = {
      # the story's choices
      :turned_in   => { :if => [:ch1_tide_stone, :turned_in], :to => { :MAREN => g.(3), :MARISOL => g.(2), :DORIAN => r.(2), :TESSA => g.(1) } },
      :deal        => { :if => [:ch1_tide_stone, :deal], :to => { :MAREN => b.(2), :MARISOL => b.(2), :DORIAN => g.(1), :DARO => r.(1) } },
      :hold_square => { :if => [:ch4_lumen_split, :hold_square], :to => { :ROOK => b.(3), :REID => g.(2), :MILA => b.(1) } },
      :rush_vault  => { :if => [:ch4_lumen_split, :rush_vault], :to => { :ROOK => r.(1), :REID => g.(1), :MILA => g.(2), :DARO => g.(3), :ILSA => r.(1) } },
      :strike      => { :if => [:ch6_mirefen_strike, :strike], :to => { :MAREN => b.(3), :CORVIN => g.(1), :ODESSA => g.(2), :DARO => r.(2) } },
      :convoy      => { :if => [:ch6_mirefen_strike, :convoy], :to => { :MAREN => g.(4), :CORVIN => b.(1), :ODESSA => b.(1), :TESSA => g.(2) } },
      :third_road  => { :if => [:ch6_mirefen_strike, :third_road], :to => { :CORVIN => r.(3), :MAREN => r.(1), :JUNO => r.(2) } },
      :turn_in     => { :if => [:ch8_reids_bridge, :turn_in], :to => { :REID => g.(4), :KAITO => r.(2), :ROMAN => r.(2), :TESSA => b.(1) } },
      :cover       => { :if => [:ch8_reids_bridge, :cover], :to => { :REID => b.(3), :TESSA => g.(4), :NYX => r.(2) } },
      :let_cross   => { :if => [:ch8_reids_bridge, :let_cross], :to => { :REID => r.(2), :TESSA => g.(3), :MILA => g.(2), :YSOLDE => r.(1) } },
      :vault       => { :if => [:ch9_siege, :vault], :to => { :JUNO => g.(3), :TAMSIN => r.(2), :BASTIAN => r.(1), :DARO => g.(1) } },
      :gates       => { :if => [:ch9_siege, :gates], :to => { :JUNO => b.(2), :ROMAN => g.(2), :CELESTINE => b.(2), :DARO => r.(2) } },
      :astrid      => { :if => [:ch10_standoff, :astrid], :to => { :ASTRID => b.(3), :KAEL => g.(1), :ANJA => b.(2) } },
      :hollis      => { :if => [:ch10_standoff, :hollis], :to => { :ASTRID => g.(4), :YRSA => g.(2), :ANJA => g.(2), :KAEL => r.(2) } },
      :mediate     => { :if => [:ch10_standoff, :mediate], :to => { :ASTRID => r.(1), :SAHAR => r.(3), :TESSA => r.(1) } },
      :stop_solis  => { :if => [:ch10_mila_split, :stop_solis], :to => { :MILA => g.(4), :ANJA => g.(1), :ILSA => r.(2), :YSOLDE => r.(1) } },
      :frostwick   => { :if => [:ch10_mila_split, :save_frostwick], :to => { :MILA => b.(3), :ANJA => b.(2), :ILSA => g.(1), :CELESTINE => b.(1) } },
      :reid_back   => { :if => [:ch10_mila_split, :reid_returns], :to => { :REID => r.(3), :MILA => b.(2), :BRANN => r.(2), :ANJA => b.(1) } },
      :roman_clean => { :if => [:ch15_roman_deal, :clean], :to => { :ROMAN => r.(4), :MAGNUS => r.(2), :NYX => r.(1) } },
      :roman_gone  => { :if => [:ch15_roman_deal, :backs_orin], :to => { :NYX => g.(1), :REID => b.(1), :ODESSA => g.(1) } },
      :held_line   => { :if => [:ch18_front, :hold_line], :to => { :KAEL => g.(3), :YRSA => g.(3), :SIGRUN => r.(3), :TESSA => b.(1) } },
      :ceasefire   => { :if => proc { $game_variables[102] >= 19 && Prismfall::Choices.get(:ch18_front).nil? }, :to => { :KAEL => r.(2), :YRSA => r.(3), :ASTRID => b.(1), :SIGRUN => b.(1) } },
      # Vex's offers. They feel what it did to them; they don't know who.
      :vex_lumen   => { :if => [:vex_lumen, :took], :to => { :ROOK => g.(2), :CORVIN => g.(1) } },
      :vex_mirefen => { :if => [:vex_mirefen, :took], :to => { :CORVIN => g.(3), :YSOLDE => g.(1) } },
      :vex_cinder  => { :if => [:vex_cindervault, :took], :to => { :DARO => g.(2), :BRANN => g.(3) } },
      :vex_verdance => { :if => [:vex_verdance, :took], :to => { :JUNO => g.(2), :CELESTINE => g.(1) } },
      :vex_skyreach => { :if => [:vex_skyreach, :took], :to => { :ODESSA => g.(3), :ANJA => g.(1) } },
      :vex_no      => { :if => proc { %i[vex_lumen vex_mirefen vex_cindervault vex_verdance vex_skyreach].count { |k| Prismfall::Choices.get(k) == :left } >= 3 },
                        :to => { :LARCH => b.(3), :NYX => r.(1), :HARLAN => r.(1) } },
      # the side roads
      :storm_logs  => { :if => :sq03_storm_logs_done, :to => { :MARISOL => r.(1), :LARCH => r.(1) } },
      :wooloo      => { :if => :sq05_wooloo_done, :to => { :JUNO => b.(1) } },
      :nickit      => { :if => :sq10_nickit_done, :to => { :TESSA => b.(1), :DORIAN => b.(1) } },
      :salt_pans   => { :if => :sq09_salt_pans_done, :to => { :MARISOL => b.(1), :DORIAN => b.(1) } },
      :moth_nests  => { :if => :sq12_moth_nests_done, :to => { :TAMSIN => b.(2) } },
      :wagon       => { :if => :sq13_snagged_wagon_done, :to => { :TAMSIN => b.(1), :SAHAR => b.(1) } },
      :cache       => { :if => :sq_wreckers_cache_opened, :to => { :MARISOL => g.(1), :NYX => r.(1) } },
      :poachers    => { :if => :sq04_poaching_pt1_done, :to => { :CELESTINE => b.(1), :TAMSIN => r.(1) } },
      :sled_pack   => { :if => :sq14_sled_pack_done, :to => { :MILA => b.(2), :ANJA => b.(1) } },
      :cliff_nest  => { :if => :sq15_cliff_nest_done, :to => { :SIGRUN => r.(2), :ODESSA => b.(1) } },
      :cable       => { :if => :sq16_harbor_cable_done, :to => { :MARISOL => b.(1), :ROOK => r.(1) } },
      :maren_scout => { :if => :sq17_maren_scout_done, :to => { :MAREN => b.(2) } },
      :arcade      => { :if => :sq18_arcade_rotom_done, :to => { :ROOK => b.(2) } },
      :filters     => { :if => :sq_mirefen_filters_done, :to => { :CORVIN => b.(2), :MAREN => r.(1) } },
      :signal_box  => { :if => :rb_ch8_sigbox_done, :to => { :KAITO => r.(1), :BRANN => b.(1) } },
      :mina        => { :if => :sq_mina_lucky_charm, :to => { :REID => b.(2) } },
      :banner      => { :if => :sq_bone_carters_banner_done, :to => { :ASTRID => b.(1), :SAHAR => b.(2), :KAEL => r.(1), :YRSA => r.(1) } },
      :octave_four => { :if => proc { octave.call >= 4 }, :to => { :DORIAN => r.(2) } },
      :octave_all  => { :if => proc { octave.call >= 8 }, :to => { :DORIAN => r.(1), :CELESTINE => r.(2) } },
      # met before their time
      :sigrun_won  => { :if => early.(:sigrun, :won, :marked), :to => { :SIGRUN => r.(3) } },
      :sigrun_lost => { :if => early.(:sigrun, :lost), :to => { :SIGRUN => b.(2) } },
      :anja_won    => { :if => early.(:anja, :won), :to => { :ANJA => g.(2) } },
      :anja_lost   => { :if => early.(:anja, :lost), :to => { :ANJA => b.(2) } },
      :nyx_won     => { :if => early.(:nyx, :won), :to => { :NYX => r.(3) } },
      :nyx_lost    => { :if => early.(:nyx, :lost), :to => { :NYX => b.(1) } },
      :stone_won   => { :if => early.(:stonework, :won), :to => { :MAGNUS => g.(2), :BASTIAN => r.(3), :KAITO => b.(2) } },
      :stone_lost  => { :if => early.(:stonework, :lost), :to => { :MAGNUS => r.(1), :BASTIAN => b.(1), :KAITO => g.(1) } },
      :fair_won    => { :if => early.(:celestine, :won), :to => { :CELESTINE => r.(3) } },
      :fair_lost   => { :if => early.(:celestine, :lost), :to => { :CELESTINE => b.(3) } },
      :zygarde_won => { :if => early.(:harlan, :won), :to => { :HARLAN => r.(3), :ODESSA => r.(1) } },
      :met_ysolde  => { :if => met.(:ysolde), :to => { :YSOLDE => b.(2) } },
      :met_bastian => { :if => met.(:bastian), :to => { :BASTIAN => b.(2) } },
      :met_odessa  => { :if => met.(:odessa), :to => { :ODESSA => b.(2) } },
      :met_sahar   => { :if => met.(:sahar), :to => { :SAHAR => b.(1) } },
      :met_ilsa    => { :if => met.(:ilsa), :to => { :ILSA => b.(2) } },
      :met_magnus  => { :if => met.(:magnus), :to => { :MAGNUS => b.(1) } }
    }.freeze

    # Together they mean something else.
    PATTERNS = {
      :towns_first  => { :all => [:strike, :astrid, :gates], :to => { :MAREN => r.(2), :SAHAR => r.(2), :KAEL => g.(1) } },
      :plates_first => { :all => [:rush_vault, :vault, :stop_solis], :to => { :ILSA => r.(3), :BASTIAN => r.(2), :DARO => g.(2), :HARLAN => r.(2) } },
      :by_the_book  => { :all => [:turned_in, :turn_in], :to => { :KAITO => r.(2), :NYX => g.(2), :MAREN => g.(1) } },
      :sold_twice   => { :all => [:deal, :convoy], :to => { :MAREN => g.(3), :MARISOL => g.(2) } },
      :for_reid_not_us => { :all => [:cover, :convoy], :to => { :MAREN => g.(1), :CORVIN => g.(2) } },
      :stayed_put   => { :all => [:hold_square, :frostwick], :to => { :ROOK => r.(2), :CELESTINE => r.(1) } },
      :no_side      => { :all => [:mediate, :third_road], :to => { :SAHAR => r.(1), :CORVIN => r.(1), :SIGRUN => g.(2) } },
      :both_faces   => { :all => [:strike, :hollis], :to => { :MAREN => g.(2), :ASTRID => g.(1), :NYX => r.(2) } },
      :two_masters  => { :all => [:hollis, :gates], :to => { :JUNO => g.(2), :ROMAN => r.(1) } },
      :easy_money   => { :all => [:vex_lumen, :vex_cinder], :to => { :ROMAN => r.(2), :TESSA => g.(2) } },
      :light_fingers => { :all => [:vex_mirefen, :vex_skyreach], :to => { :NYX => r.(2), :TESSA => r.(2) } },
      :second_chances => { :all => [:reid_back, :ceasefire], :to => { :BRANN => b.(2), :YSOLDE => b.(2) } },
      :filters_and_docks => { :all => [:filters, :strike], :to => { :CORVIN => b.(2), :MAREN => b.(1) } },
      :let_them_go  => { :all => [:let_cross, :stop_solis], :to => { :MILA => g.(1), :YSOLDE => r.(3) } },
      :six_early    => { :all => [:sigrun_won, :anja_won, :nyx_won, :stone_won, :fair_won, :zygarde_won], :to => { :HARLAN => r.(2), :SIGRUN => r.(1), :LARCH => r.(2) } },
      :good_neighbour => { :all => [:wooloo, :nickit, :salt_pans, :moth_nests], :to => { :DORIAN => b.(2), :LARCH => b.(1) } }
    }.freeze
  end
end
