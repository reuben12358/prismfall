#===============================================================================
# Prismfall Core - 083 The web's people, ties, deeds and patterns (Claude, 2026-12-23; the engine is 082, their words 084)
#-------------------------------------------------------------------------------
# To add a deed: one line in DEEDS (what it is, who feels what), what each of them says about it in 084 (WORDS), and how it's
# told by somebody who only heard (HEARD). To add a person: PEOPLE, ties, WORDS, HEARSAY, and a team at version 95.
# Every deed here is something a scene really asks or a flag a map really sets (run_festival_web.rb looks). Who feels what
# follows what those people already say about it: the scenes of story_reboot_ch1-18 and story_zzz_who_you_become.py.
# Not here on purpose: Vex (Nyx has him locked up since Ch16), Hollis (you fought him at the gates that morning), and
# :tessa_ch2, which is her decision and not yours.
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
        :strength => 9.5 + gym * 0.05, :gym => gym, :card => "Stadium Announcer: #{card}" }
    }
    PEOPLE = {
      :DORIAN    => warden.call("DORIAN", "Dorian", 1, :NORMAL, nil, "From the Pell Playhouse in Saltmere, and he's brought his own spotlight: DORIAN PELL!"),
      :TAMSIN    => warden.call("TAMSIN", "Tamsin", 2, :BUG, :INSECT, "From the Loomhouse in Briarwick, and please don't stamp on the thread: TAMSIN!"),
      :MARISOL   => warden.call("MARISOL", "Marisol", 3, :WATER, :SPLASH, "From the Tidelock in Ebbmouth, still dripping: MARISOL!"),
      :ROOK      => warden.call("ROOK", "Rook", 4, :ELECTRIC, :ZAP, "You know him, you've lost coins to him: from Lumen City, ROOK CALDER!"),
      :SAHAR     => warden.call("SAHAR", "Sahar", 5, :GROUND, :EARTH, "From the Dig at Duneholt, and she's asked for quiet: SAHAR!"),
      :CORVIN    => warden.call("CORVIN", "Corvin", 6, :POISON, :TOXIC, "From the clinic at Mirefen, on what he tells me is his holiday: CORVIN!"),
      :BRANN     => warden.call("BRANN", "Brann", 7, :FIRE, nil, "From the Foundry at Cindervault: BRANN!"),
      :KAITO     => warden.call("KAITO", "Kaito", 8, :FIGHTING, :FIST, "From the Iron Pit at Ironreach: KAITO REN!"),
      :ANJA      => warden.call("ANJA", "Anja", 10, :ICE, :ICICLE, "From Lake Hall in Rimeholt, and somebody get her some ice: ANJA!"),
      :ODESSA    => warden.call("ODESSA", "Odessa", 11, :FLYING, nil, "From Skyreach, and yes, she did fly here: ODESSA!"),
      :ILSA      => warden.call("ILSA", "Ilsa", 12, :PSYCHIC, :MIND, "From the Athenaeum at Lucent, Provost ILSA MARR!"),
      :BASTIAN   => warden.call("BASTIAN", "Bastian", 13, :ROCK, nil, "From Cragholm, mind the step, sir: BASTIAN!"),
      :YSOLDE    => warden.call("YSOLDE", "Ysolde", 14, :GHOST, nil, "From Gravenmoor... could we have the lights back up, please? YSOLDE!"),
      :MAGNUS    => warden.call("MAGNUS", "Magnus", 15, :STEEL, :IRON, "From Cogsworth, four seconds early: MAGNUS!"),
      :NYX       => warden.call("NYX", "Nyx", 16, :DARK, nil, "From Underveil, and I'm told that's all I'm allowed to say: NYX!"),
      :CELESTINE => warden.call("CELESTINE", "Celestine", 17, :FAIRY, nil, "From the Cloister at Gloaming: CELESTINE!"),
      :SIGRUN    => warden.call("SIGRUN", "Sigrun", 18, :DRAGON, nil, "From Wyrmrest, and would the front row kindly move back a little: SIGRUN!"),
      :JUNO      => { :name => "JUNO", :says => "Juno", :tag => "JUNO", :trainer => [:RIVAL_JUNO, "Juno", 95], :companion => true, :type => :GRASS, :plate => :MEADOW,
                      :strength => 10.5, :card => "Stadium Announcer: Entering the south ring, Verdance's own Warden, JUNO HALE!" },
      :REID      => { :name => "REID", :says => "Reid", :tag => "REID", :trainer => [:RIVAL_REID, "Reid", 95], :companion => true, :strength => 10.4,
                      :card => "Stadium Announcer: From Ferrow's Landing, challenger REID!" },
      :TESSA     => { :name => "TESSA", :says => "Tessa", :tag => "TESSA", :trainer => [:RIVAL_TESSA, "Tessa", 95], :companion => true, :strength => 10.6,
                      :card => proc { Prismfall::Tallies.tessa_splits? ? "Stadium Announcer: From Ferrow's Landing, and the outer resistance, challenger TESSA!" :
                                                                         "Stadium Announcer: From Ferrow's Landing, with a pencil behind her ear, challenger TESSA!" } },
      :MILA      => { :name => "MILA", :says => "Mila", :tag => "MILA", :trainer => [:RIVAL_MILA, "Mila", 95], :companion => true, :type => :ICE, :strength => 10.6,
                      :card => "Stadium Announcer: From Frostwick, and I can hear the cowbells from here, challenger MILA!" },
      :ROMAN     => { :name => "ROMAN", :says => "Roman", :tag => "ROMAN", :trainer => [:RIVAL_ROMAN, "Roman", 95], :companion => true, :strength => 11.0,
                      :card => "Stadium Announcer: Undefeated across eighteen Gyms, challenger ROMAN!" },
      :MAREN     => { :name => "MAREN", :says => "Maren", :tag => "MAREN", :trainer => [:BROKER_MAREN, "Maren", 95], :type => :DARK, :strength => 9.8,
                      :card => "Stadium Announcer: No kingdom, no sponsor, and forty dockers paid for her ferry: MAREN!" },
      :DARO      => { :name => "DARO", :says => "Daro", :tag => "DARO", :trainer => [:RADICAL_DARO, "Daro", 95], :type => :FIRE, :strength => 9.8,
                      :card => "Stadium Announcer: And... sorry, is this right? From the Cindervault radicals: DARO?" },
      :ASTRID    => { :name => "CAPTAIN ASTRID", :says => "Captain Astrid", :tag => "ASTRID", :trainer => [:CAPTAIN_ASTRID, "Astrid", 1], :type => :ICE, :strength => 10.6,
                      :card => "Stadium Announcer: Entering under the Northern Charter, CAPTAIN ASTRID of Isenmar!" },
      :KAEL      => { :name => "EMBER-MARSHAL KAEL", :says => "Ember-Marshal Kael", :sprite => "trainer_ASHKAAR_OFFICER", :trainer => [:ASHKAAR_OFFICER, "Ember-Marshal Kael", 95],
                      :type => :FIRE, :strength => 10.2, :card => "Stadium Announcer: Out of uniform, by order of the stewards, Ashkaar's KAEL!" },
      :YRSA      => { :name => "FLOOD-MARSHAL YRSA", :says => "Flood-Marshal Yrsa", :sprite => "trainer_ISENMAR_OFFICER", :trainer => [:ISENMAR_OFFICER, "Flood-Marshal Yrsa", 95],
                      :type => :WATER, :strength => 10.2, :card => "Stadium Announcer: Out of uniform, and not happy about it, Isenmar's YRSA!" },
      :LARCH     => { :name => "PROFESSOR LARCH", :says => "Prof. Larch", :tag => "LARCH", :trainer => [:LARCH, "Larch", 95], :strength => 9.6,
                      :card => "Stadium Announcer: I'm told this isn't a clerical error. From the Ferrow's Landing field station, PROFESSOR LARCH!" },
      :HARLAN    => { :name => "CHAMPION HARLAN", :says => "Champion Harlan", :tag => "HARLAN", :trainer => [:CHAMPION_HARLAN, "Harlan", 1], :strength => 13.0,
                      :card => "Stadium Announcer: He didn't have to play. He asked to. Your Champion, HARLAN!" }
    }.freeze

    # Who listens to whom, and who can't stand whom (below zero). Both ways.
    ties = {
      [:MAREN, :CORVIN] => 0.5, [:MAREN, :NYX] => 0.6, [:MAREN, :MARISOL] => 0.3, [:MAREN, :DARO] => 0.3, [:MAREN, :ODESSA] => -0.3,
      [:CORVIN, :YSOLDE] => 0.4, [:CORVIN, :ILSA] => 0.2, [:NYX, :MAGNUS] => 0.5, [:NYX, :ROMAN] => 0.4, [:MAGNUS, :BRANN] => 0.5,
      [:MAGNUS, :ROMAN] => 0.3, [:BRANN, :KAITO] => 0.4, [:BRANN, :SIGRUN] => 0.4, [:BRANN, :DARO] => -0.5, [:KAITO, :BASTIAN] => 0.5,
      [:KAITO, :REID] => 0.3, [:BASTIAN, :SAHAR] => 0.4, [:BASTIAN, :YSOLDE] => 0.3, [:SAHAR, :LARCH] => 0.5, [:SAHAR, :TESSA] => 0.4,
      [:SAHAR, :ILSA] => 0.3, [:ROOK, :TAMSIN] => 0.5, [:ROOK, :REID] => 0.4, [:ROOK, :ODESSA] => 0.4, [:ROOK, :DORIAN] => 0.3,
      [:TAMSIN, :JUNO] => 0.4, [:TAMSIN, :CELESTINE] => 0.4, [:DORIAN, :CELESTINE] => 0.5, [:DORIAN, :MARISOL] => 0.4, [:MARISOL, :YRSA] => 0.2,
      [:MARISOL, :ASTRID] => 0.3, [:JUNO, :MILA] => 0.4, [:JUNO, :CELESTINE] => 0.3, [:JUNO, :REID] => 0.3, [:ANJA, :ASTRID] => 0.5, [:ANJA, :MILA] => 0.5,
      [:ANJA, :BASTIAN] => 0.3, [:ODESSA, :ROMAN] => 0.4, [:ODESSA, :MILA] => 0.3, [:ILSA, :YSOLDE] => 0.3, [:ILSA, :TESSA] => 0.3, [:SIGRUN, :KAEL] => 0.4,
      [:SIGRUN, :ASTRID] => -0.4, [:ASTRID, :YRSA] => 0.6, [:ASTRID, :MILA] => 0.3, [:ASTRID, :KAEL] => -0.6, [:ASTRID, :TESSA] => 0.3, [:KAEL, :YRSA] => -0.7,
      [:KAEL, :DARO] => 0.3, [:REID, :TESSA] => 0.5, [:REID, :MILA] => 0.5, [:REID, :ROMAN] => 0.3, [:TESSA, :MILA] => 0.4, [:TESSA, :ROMAN] => -0.3,
      [:LARCH, :TESSA] => 0.3, [:LARCH, :REID] => 0.3, [:LARCH, :JUNO] => 0.4, [:HARLAN, :KAITO] => 0.4, [:HARLAN, :BASTIAN] => 0.4, [:HARLAN, :LARCH] => 0.3,
      [:HARLAN, :ILSA] => 0.4, [:HARLAN, :ROMAN] => 0.2
    }
    TIES = PEOPLE.keys.to_h { |w| [w, ties.each_with_object({}) { |((a, b), t), h| h[b] = t if a == w; h[a] = t if b == w }] }.freeze

    b = lambda { |n| { :bond => n } }
    g = lambda { |n| { :grudge => n } }
    r = lambda { |n| { :respect => n } }
    d = lambda { |n| { :need => n } }
    early = lambda { |id, *results| proc { defined?(Prismfall::EarlyFaces) && results.include?(Prismfall::EarlyFaces.result(id)) } }
    met = lambda { |id| proc { defined?(Prismfall::FamiliarFaces) && Prismfall::FamiliarFaces.met?(id) } }
    octave = lambda { (1..8).count { |i| did?((i == 1) ? :octave_1_done : "rb_octave#{i}_done".to_sym) } }
    vex_no = proc { Prismfall::Tipping::OFFERS.keys.count { |k| Prismfall::Choices.get(k) == :left } >= 3 }
    # What you did => who feels what about it, before word gets round. In the order it happens. :secret: nobody knows it was
    # you, so it isn't passed on; the people it hurt come for the purse.
    DEEDS = {
      #--- the story's decisions
      :turned_in    => { :if => [:ch1_tide_stone, :turned_in], :to => { :MARISOL => g.(4), :MAREN => g.(3), :DORIAN => r.(2), :TESSA => g.(2) } },
      :deal         => { :if => [:ch1_tide_stone, :deal], :to => { :MARISOL => b.(3), :MAREN => b.(3), :DORIAN => r.(2), :TESSA => b.(2) } },
      :moths_them   => { :if => [:ch2_moths, :them], :to => { :TAMSIN => b.(4), :TESSA => b.(3), :CELESTINE => b.(2) } },
      :moths_proof  => { :if => [:ch2_moths, :proof], :to => { :TAMSIN => g.(4), :TESSA => r.(3), :ROOK => r.(1) } },
      :moths_told   => { :if => [:ch2_moths, :tamsin], :to => { :TAMSIN => r.(4), :TESSA => r.(3), :JUNO => b.(2) } },
      :hold_square  => { :if => [:ch4_lumen_split, :hold_square], :to => { :ROOK => b.(4), :REID => g.(2), :MILA => b.(3) } },
      :rush_vault   => { :if => [:ch4_lumen_split, :rush_vault], :to => { :ROOK => r.(3), :REID => g.(2), :MILA => g.(3), :DARO => g.(3), :ILSA => r.(2) } },
      :strike       => { :if => [:ch6_mirefen_strike, :strike], :to => { :MAREN => b.(4), :CORVIN => g.(2), :DARO => r.(3), :ROOK => g.(3), :ODESSA => g.(2), :REID => g.(2) } },
      :convoy       => { :if => [:ch6_mirefen_strike, :convoy], :to => { :MAREN => g.(5), :CORVIN => g.(3), :TESSA => g.(3), :ROOK => b.(3), :NYX => g.(2) } },
      :third_road   => { :if => [:ch6_mirefen_strike, :third_road], :to => { :CORVIN => r.(4), :MAREN => r.(3), :JUNO => r.(3), :ROOK => g.(3), :ODESSA => g.(2), :REID => g.(2) } },
      :turn_in      => { :if => [:ch8_reids_bridge, :turn_in], :to => { :REID => g.(5), :KAITO => r.(3), :TESSA => b.(4), :ROMAN => r.(2) } },
      :cover        => { :if => [:ch8_reids_bridge, :cover], :to => { :REID => b.(5), :TESSA => g.(5), :NYX => r.(3) } },
      :let_cross    => { :if => [:ch8_reids_bridge, :let_cross], :to => { :REID => g.(4), :KAITO => g.(4), :TESSA => g.(4), :MILA => g.(3), :YSOLDE => r.(2) } },
      :vault        => { :if => [:ch9_siege, :vault], :to => { :JUNO => g.(5), :TAMSIN => r.(2), :BASTIAN => r.(3), :DARO => g.(1) } },
      :gates        => { :if => [:ch9_siege, :gates], :to => { :JUNO => b.(4), :ROMAN => r.(3), :CELESTINE => b.(2), :DARO => r.(3) } },
      :juno_call    => { :if => [:ch9_siege, :juno], :to => { :JUNO => r.(4), :CELESTINE => r.(3), :ROMAN => r.(3), :SAHAR => r.(2) } },
      :astrid       => { :if => [:ch10_standoff, :astrid], :to => { :ASTRID => b.(4), :KAEL => g.(3), :ANJA => g.(2) } },
      :mediate      => { :if => [:ch10_standoff, :mediate], :to => { :ANJA => b.(4), :SAHAR => r.(3), :ASTRID => r.(2), :SIGRUN => g.(2) } },
      :hollis       => { :if => [:ch10_standoff, :hollis], :to => { :ASTRID => g.(5), :YRSA => g.(3), :ANJA => g.(3) } },
      :frostwick    => { :if => [:ch10_mila_split, :save_frostwick], :to => { :MILA => b.(5), :ANJA => b.(2), :ILSA => g.(2), :CELESTINE => b.(2) } },
      :stop_solis   => { :if => [:ch10_mila_split, :stop_solis], :to => { :MILA => g.(5), :ILSA => r.(3), :YSOLDE => r.(2) } },
      # he rides in because you covered for him, whatever you then chose (:reid_returns: a save from before 2026-12-27)
      :reid_back    => { :if => proc { pfm?(:rb_ch10_reid_back) || Prismfall::Choices.get(:ch10_mila_split) == :reid_returns }, :to => { :REID => b.(2), :MILA => b.(2), :BRANN => r.(3) } },
      :kyogre_sea   => { :if => [:ch10_kyogre, :sea], :to => { :ANJA => g.(4), :MILA => b.(4), :MARISOL => b.(3), :YRSA => g.(2) } },
      :kyogre_sleep => { :if => [:ch10_kyogre, :sleep], :to => { :MILA => g.(4), :ANJA => r.(3), :BASTIAN => r.(2) } },
      :kyogre_stay  => { :if => [:ch10_kyogre, :stay], :to => { :YSOLDE => r.(4), :MILA => b.(3), :ANJA => g.(3), :LARCH => r.(2) } },
      :air_all      => { :if => [:ch11_broadcast, :all], :to => { :REID => g.(4), :ROOK => g.(3), :MILA => g.(2), :TESSA => r.(3) } },
      :air_spare    => { :if => [:ch11_broadcast, :spare], :to => { :TESSA => g.(3), :ROOK => g.(2), :REID => b.(2), :MILA => b.(2) } },
      :air_mila     => { :if => [:ch11_broadcast, :mila], :to => { :MILA => b.(4), :REID => b.(3), :ROOK => b.(3), :TESSA => r.(2) } },
      :for_harlan   => { :if => [:ch12_throne, :harlan], :to => { :HARLAN => b.(3), :ILSA => g.(4), :MILA => b.(3), :KAITO => r.(3) } },
      :for_plate    => { :if => [:ch12_throne, :plate], :to => { :HARLAN => r.(3), :ILSA => b.(3), :MILA => g.(4), :DARO => g.(3), :MAGNUS => r.(3) } },
      :for_zygarde  => { :if => [:ch12_throne, :zygarde], :to => { :HARLAN => b.(3), :ILSA => g.(3), :LARCH => b.(3), :SIGRUN => r.(3), :MILA => g.(3) } },
      :roman_clean  => { :if => [:ch15_roman_deal, :clean], :to => { :ROMAN => r.(5), :MAGNUS => r.(3), :NYX => r.(1) } },
      :roman_gone   => { :if => [:ch15_roman_deal, :backs_orin], :to => { :MAGNUS => g.(3), :ODESSA => g.(2) } },
      :held_line    => { :if => [:ch18_front, :hold_line], :to => { :KAEL => g.(4), :YRSA => g.(4), :SIGRUN => r.(4), :TESSA => b.(2) } },
      :ceasefire    => { :if => proc { Prismfall::Choices.get(:ch18_front).nil? }, :to => { :KAEL => r.(4), :YRSA => r.(4), :ASTRID => b.(3), :SIGRUN => b.(3), :BRANN => b.(2) } },
      #--- Vex's offers. They feel what it did to them; they don't know who.
      :vex_lumen    => { :secret => true, :if => [:vex_lumen, :took], :to => { :ROOK => d.(3), :CORVIN => d.(2) } },
      :vex_mirefen  => { :secret => true, :if => [:vex_mirefen, :took], :to => { :CORVIN => d.(5), :YSOLDE => d.(2) } },
      :vex_cinder   => { :secret => true, :if => [:vex_cindervault, :took], :to => { :BRANN => d.(5), :DARO => d.(3) } },
      :vex_verdance => { :secret => true, :if => [:vex_verdance, :took], :to => { :JUNO => d.(4), :CELESTINE => d.(2) } },
      :vex_skyreach => { :secret => true, :if => [:vex_skyreach, :took], :to => { :ODESSA => d.(5), :ILSA => d.(2) } },
      :vex_no       => { :if => vex_no, :to => { :LARCH => b.(3), :NYX => r.(3) } },
      #--- the side roads
      :storm_logs   => { :if => :sq03_storm_logs_done, :to => { :MARISOL => r.(1), :LARCH => r.(2) } },
      :wooloo       => { :if => :sq05_wooloo_done, :to => { :JUNO => b.(1) } },
      :nickit       => { :if => :sq10_nickit_done, :to => { :DORIAN => b.(1) } },
      :salt_pans    => { :if => :sq09_salt_pans_done, :to => { :MARISOL => b.(1), :DORIAN => b.(1) } },
      :moth_nests   => { :if => :sq12_moth_nests_done, :to => { :TAMSIN => b.(2), :JUNO => b.(1) } },
      :wagon        => { :if => :sq13_snagged_wagon_done, :to => { :TAMSIN => b.(1), :SAHAR => b.(1) } },
      :cache        => { :if => :sq_wreckers_cache_opened, :to => { :MARISOL => g.(1), :NYX => r.(1) } },
      :poachers     => { :if => :sq04_poaching_pt1_done, :to => { :MARISOL => b.(2), :LARCH => b.(1) } },
      :sled_pack    => { :if => :sq14_sled_pack_done, :to => { :MILA => b.(2) } },
      :cliff_nest   => { :if => :sq15_cliff_nest_done, :to => { :SIGRUN => r.(2), :ODESSA => b.(2) } },
      :cable        => { :if => :sq16_harbor_cable_done, :to => { :MARISOL => b.(1), :ROOK => r.(1) } },
      :maren_scout  => { :if => :sq17_maren_scout_done, :to => { :MAREN => r.(2) } },
      :arcade       => { :if => :sq18_arcade_rotom_done, :to => { :ROOK => b.(2) } },
      :filters      => { :if => :sq_mirefen_filters_done, :to => { :CORVIN => b.(2) } },
      :banner       => { :if => :sq_bone_carters_banner_done, :to => { :ASTRID => r.(1), :SAHAR => b.(3) } },
      :octave_four  => { :if => proc { octave.call >= 4 }, :to => { :DORIAN => r.(3) } },
      :octave_all   => { :if => proc { octave.call >= 8 }, :to => { :CELESTINE => r.(3) } },
      #--- met before their time
      :sigrun_won   => { :if => early.(:sigrun, :won, :marked), :to => { :SIGRUN => r.(3) } },
      :sigrun_lost  => { :if => early.(:sigrun, :lost), :to => { :SIGRUN => b.(2) } },
      :anja_won     => { :if => early.(:anja, :won), :to => { :ANJA => g.(2) } },
      :anja_lost    => { :if => early.(:anja, :lost), :to => { :ANJA => b.(1) } },
      :nyx_won      => { :if => early.(:nyx, :won), :to => { :NYX => r.(3) } },
      :nyx_lost     => { :if => early.(:nyx, :lost), :to => { :NYX => b.(1) } },
      :stone_won    => { :if => early.(:stonework, :won), :to => { :MAGNUS => g.(3), :BASTIAN => r.(3), :KAITO => b.(2) } },
      :stone_lost   => { :if => early.(:stonework, :lost), :to => { :MAGNUS => r.(1), :BASTIAN => b.(1), :KAITO => g.(1) } },
      :fair_won     => { :if => early.(:celestine, :won), :to => { :CELESTINE => r.(3) } },
      :fair_lost    => { :if => early.(:celestine, :lost), :to => { :CELESTINE => b.(3) } },
      :zygarde_won  => { :if => early.(:harlan, :won), :to => { :HARLAN => r.(2), :ODESSA => r.(1) } },
      :met_ysolde   => { :if => met.(:ysolde), :to => { :YSOLDE => b.(2) } },
      :met_bastian  => { :if => met.(:bastian), :to => { :BASTIAN => b.(2) } },
      :met_odessa   => { :if => met.(:odessa), :to => { :ODESSA => b.(2) } },
      :met_sahar    => { :if => met.(:sahar), :to => { :SAHAR => b.(2) } },
      :met_ilsa     => { :if => met.(:ilsa), :to => { :ILSA => b.(2) } },
      :met_magnus   => { :if => met.(:magnus), :to => { :MAGNUS => b.(2) } }
    }.freeze

    # What each of them usually feels by Chapter 19, and how much that varies, over every history (half of the side content
    # done). Measured, not chosen: after changing a deed or a tie, tools/harness/run_festival_web.rb says what they are now.
    USUAL = {
      :DORIAN => [10.8, 3.8], :TAMSIN => [14.0, 2.3], :MARISOL => [13.1, 3.5], :ROOK => [21.7, 3.2], :SAHAR => [15.8, 3.8], :CORVIN => [12.7, 3.3],
      :BRANN => [12.1, 4.4], :KAITO => [11.3, 2.3], :ANJA => [16.5, 1.8], :ODESSA => [17.5, 3.4], :ILSA => [15.6, 2.5], :BASTIAN => [11.7, 3.1],
      :YSOLDE => [10.0, 3.6], :MAGNUS => [10.8, 2.8], :NYX => [12.6, 3.5], :CELESTINE => [12.1, 3.6], :SIGRUN => [11.9, 2.9], :JUNO => [22.9, 3.8],
      :REID => [27.5, 3.4], :TESSA => [30.6, 3.7], :MILA => [32.3, 2.7], :ROMAN => [15.5, 2.8], :MAREN => [14.7, 2.8], :DARO => [10.3, 3.4],
      :ASTRID => [19.0, 2.1], :KAEL => [10.7, 1.6], :YRSA => [10.2, 1.3], :LARCH => [18.0, 3.4], :HARLAN => [10.9, 1.8]
    }.freeze

    # Together they mean something else. A list inside :all: any one of them will do.
    PATTERNS = {
      :towns_first    => { :all => [:strike, [:gates, :juno_call], :astrid], :to => { :SAHAR => r.(4), :MAREN => b.(1), :KAEL => g.(2) } },
      :plates_first   => { :all => [:rush_vault, :vault, :stop_solis], :to => { :ILSA => r.(2), :BASTIAN => r.(2), :DARO => g.(3), :HARLAN => r.(2) } },
      :creatures      => { :all => [:moths_them, [:kyogre_sea, :kyogre_stay], :for_zygarde], :to => { :LARCH => b.(4), :CELESTINE => b.(4) } },
      :asks_them      => { :all => [:moths_told, :juno_call], :to => { :SAHAR => r.(4), :BASTIAN => b.(3), :YSOLDE => r.(2) } },
      :by_the_book    => { :all => [:turned_in, :turn_in], :to => { :KAITO => r.(2), :NYX => g.(4), :MAREN => g.(1) } },
      :sold_twice     => { :all => [:deal, :convoy], :to => { :MAREN => g.(3), :MARISOL => g.(5) } },
      :signed_twice   => { :all => [:turned_in, :convoy], :to => { :TESSA => g.(3) } },
      :for_reid       => { :all => [:cover, :convoy], :to => { :CORVIN => g.(3) } },
      :named_twice    => { :all => [:turn_in, :air_all], :to => { :REID => g.(5) } },
      :hid_page       => { :all => [:cover, :air_spare], :to => { :TESSA => g.(4), :REID => b.(3) } },
      :man_down       => { :all => [:cover, :for_harlan], :to => { :REID => b.(3), :BRANN => b.(3), :KAITO => r.(3) } },
      :stayed_put     => { :all => [:hold_square, :frostwick], :to => { :ROOK => r.(3) } },
      :dark_twice     => { :all => [:rush_vault, [:strike, :third_road]], :to => { :ROOK => g.(4) } },
      :which_way      => { :all => [:stop_solis, :for_plate], :to => { :MILA => g.(2) } },
      :no_side        => { :all => [:mediate, :third_road], :to => { :SIGRUN => g.(5) } },
      :both_faces     => { :all => [:strike, :hollis], :to => { :MAREN => g.(4), :NYX => r.(4) } },
      :two_masters    => { :all => [:hollis, [:gates, :juno_call]], :to => { :JUNO => g.(6) } },
      :easy_money     => { :secret => true, :all => [:vex_lumen, :vex_cinder], :to => { :ROMAN => r.(2), :TESSA => g.(4) } },
      :light_fingers  => { :secret => true, :all => [:vex_mirefen, :vex_skyreach], :to => { :NYX => r.(4), :TESSA => g.(3) } },
      :second_chances => { :all => [:reid_back, :ceasefire], :to => { :BRANN => b.(3), :YSOLDE => b.(3) } },
      :stood_with     => { :all => [[:strike, :third_road], [:gates, :juno_call], [:frostwick, :reid_back]], :to => { :BRANN => b.(4) } },
      :let_them_go    => { :all => [:let_cross, :stop_solis], :to => { :YSOLDE => r.(4) } },
      :six_early      => { :all => [:sigrun_won, :anja_won, :nyx_won, :stone_won, :fair_won, :zygarde_won], :to => { :LARCH => r.(4), :HARLAN => r.(1) } },
      :good_neighbour => { :all => [:wooloo, :nickit, :salt_pans, :moth_nests], :to => { :DORIAN => b.(3), :LARCH => b.(1) } }
    }.freeze
  end
end
