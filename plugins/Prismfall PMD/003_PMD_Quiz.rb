#===============================================================================
# Prismfall PMD - 003 Personality Quiz & Baby Ninja Partner Picker
#-------------------------------------------------------------------------------
# STRICT CANON RULE (Reuben): ZERO Froakie in Quiz OR Baby Ninja Partner pool!
# (Froakie stays at Act IV 12-Badge Shrine / Greninjite at 16-Badge Shrine!)
#===============================================================================
module PrismfallPMD
  # 12 Classic PMD Personality Quiz Heroes (ZERO Froakie!)
  QUIZ_HEROES = {
    :BRAVE   => { :species => :RIOLU,    :moves => [:FORCEPALM, :VACUUMWAVE, :QUICKATTACK, :SWORDSDANCE],
                  :blurb   => "A fearless aura-seeker who meets every storm head-on." },
    :IMPISH  => { :species => :AXEW,     :moves => [:DUALCHOP, :DRAGONPULSE, :SLASH, :DRAGONDANCE],
                  :blurb   => "Fierce, playful, and always itching for the toughest trail." },
    :CALM    => { :species => :TREECKO,  :moves => [:LEAFBLADE, :ENERGYBALL, :GIGADRAIN, :AGILITY],
                  :blurb   => "Cool-headed under pressure — reads the whole canopy before striking." },
    :QUIET   => { :species => :ROWLET,   :moves => [:RAZORLEAF, :OMINOUSWIND, :PLUCK, :ROOST],
                  :blurb   => "Silent-winged and observant, slipping unseen through the leaves." },
    :RELAXED => { :species => :VULPIX,   :moves => [:FLAMETHROWER, :HEATWAVE, :QUICKATTACK, :WILLOWISP],
                  :blurb   => "Warm-hearted and steady, lighting lanterns when the mist thickens." },
    :MODEST  => { :species => :FENNEKIN, :moves => [:PSYBEAM, :FLAMETHROWER, :HEATWAVE, :CALMMIND],
                  :blurb   => "Sharp-minded and curious, drawn to ancient scrolls and runes." },
    :JOLLY   => { :species => :PIKACHU,  :moves => [:THUNDERBOLT, :DISCHARGE, :QUICKATTACK, :NASTYPLOT],
                  :blurb   => "Electric optimism that rallies every teammate around you." },
    :BOLD    => { :species => :SHINX,    :moves => [:SPARK, :BITE, :DISCHARGE, :HOWL],
                  :blurb   => "Steadfast and sharp-eyed, watching the darkness so friends stay safe." },
    :LONELY  => { :species => :EEVEE,    :moves => [:TAKEDOWN, :SWIFT, :HYPERVOICE, :WORKUP],
                  :blurb   => "Adaptable and fiercely loyal to anyone who shares the road." },
    :SASSY   => { :species => :SKITTY,   :moves => [:FAKEOUT, :DISARMINGVOICE, :BLIZZARD, :SING],
                  :blurb   => "Quick-witted, charming, and impossible to corner." },
    :DOCILE  => { :species => :PHANPY,   :moves => [:BULLDOZE, :ROLLOUT, :ICESHARD, :DEFENSECURL],
                  :blurb   => "Gentle and stubbornly dependable when the path turns steep." },
    :TIMID   => { :species => :CUBONE,   :moves => [:BONEMERANG, :HEADBUTT, :EARTHQUAKE, :FOCUSENERGY],
                  :blurb   => "Quietly courageous — carries an old memory and refuses to break." }
  }.freeze

  # 6 Baby Ninja Partners (ZERO Froakie!)
  NINJA_PARTNERS = [
    { :species => :NINCADA,  :title => "Tunnel Shinobi",  :moves => [:FURYCUTTER, :MUDSLAP, :SILVERWIND, :HONECLAWS] },
    { :species => :SHELMET,  :title => "Armor Ninja",     :moves => [:BUGBUZZ, :STRUGGLEBUG, :ACIDSPRAY, :ACIDARMOR] },
    { :species => :ZORUA,    :title => "Illusion Scout",  :moves => [:NIGHTSLASH, :DARKPULSE, :SNARL, :NASTYPLOT] },
    { :species => :SNEASEL,  :title => "Shadow Blade",    :moves => [:ICESHARD, :SLASH, :BLIZZARD, :SWORDSDANCE] },
    { :species => :SEEDOT,   :title => "Leaf Decoy",      :moves => [:RAZORLEAF, :FOULPLAY, :LEAFSTORM, :GROWTH] },
    { :species => :PAWNIARD, :title => "Iron Kunai",      :moves => [:METALCLAW, :AIRCUTTER, :IRONHEAD, :IRONDEFENSE] }
  ].freeze

  # 8 Authentic PMD-Style Personality Quiz Questions
  QUIZ_QUESTIONS = [
    { :q => "You hear a startled cry from deep inside a misty bramble thicket. What do you do?",
      :a => [
        ["Dash straight in without hesitating!",            { :BRAVE => 3, :BOLD => 2 }],
        ["Circle the treetops to scout the ambush first.",  { :CALM => 3, :QUIET => 2 }],
        ["Call out warmly so whoever's lost hears you.",    { :JOLLY => 3, :RELAXED => 2 }]
      ] },
    { :q => "An ancient sealed scroll washes up beside the forest stream. Your first instinct?",
      :a => [
        ["Study every crest and cipher before opening it.", { :MODEST => 3, :CALM => 2 }],
        ["Crack the wax right now—adventure waits for no one!", { :IMPISH => 3, :BRAVE => 2 }],
        ["Bring it back to the village elder safely.",      { :DOCILE => 3, :TIMID => 2 }]
      ] },
    { :q => "Night falls in a strange dungeon and your lantern flickers low...",
      :a => [
        ["Keep joking so my partner doesn't lose heart.",   { :JOLLY => 3, :SASSY => 2 }],
        ["Step in front and watch every shadow.",           { :BOLD => 3, :BRAVE => 2 }],
        ["Listen closely to the wind—quiet eyes see best.", { :QUIET => 3, :TIMID => 2 }]
      ] },
    { :q => "You find a shiny Poké pouch dropped outside Kecleon's stall.",
      :a => [
        ["Wait by the counter until the owner comes back.", { :DOCILE => 3, :LONELY => 2 }],
        ["Track the footprints myself and hand it over!",   { :IMPISH => 3, :BOLD => 2 }],
        ["Leave it with Chatot—no drama, clean ledger.",    { :CALM => 3, :MODEST => 2 }]
      ] },
    { :q => "What kind of battle makes your heart beat fastest?",
      :a => [
        ["Standing shoulder-to-shoulder against impossible odds!", { :BRAVE => 3, :LONELY => 2 }],
        ["Outsmarting a stronger foe with one clean move.",        { :MODEST => 3, :SASSY => 2 }],
        ["Moving so fast the enemy hits only falling leaves.",     { :QUIET => 3, :IMPISH => 2 }]
      ] },
    { :q => "Spinda offers you a mysterious glowing berry juice with a wink.",
      :a => [
        ["Bottoms up! Could be a Rare Drink!",              { :JOLLY => 3, :IMPISH => 2 }],
        ["Sniff it carefully first, then take a polite sip.", { :RELAXED => 3, :DOCILE => 2 }],
        ["Tease Spinda and dare my partner to try first.",  { :SASSY => 3, :LONELY => 2 }]
      ] },
    { :q => "If you could keep one trinket from the outside world, what would it be?",
      :a => [
        ["A cracked brass compass that still points north.", { :LONELY => 3, :TIMID => 2 }],
        ["A warm lantern glass that glows in any rain.",     { :RELAXED => 3, :MODEST => 2 }],
        ["A weathered red scarf that snaps in the wind.",    { :BRAVE => 2, :BOLD => 2, :JOLLY => 2 }]
      ] },
    { :q => "At the top of the highest mountain, what do you wish for?",
      :a => [
        ["A doorway where both worlds can share the sky.",   { :RELAXED => 3, :CALM => 2 }],
        ["A promise that my partner and I never split up.",  { :LONELY => 3, :DOCILE => 2 }],
        ["To prove even a small spark can outshine legends!", { :TIMID => 3, :SASSY => 2 }]
      ] }
  ].freeze

  module_function

  def score_quiz(answers)
    scores = Hash.new(0)
    QUIZ_QUESTIONS.each_with_index do |q, idx|
      pick = answers[idx].to_i.clamp(0, q[:a].length - 1)
      q[:a][pick][1].each { |nat, pts| scores[nat] += pts }
    end
    best_nat = scores.max_by { |nat, pts| [pts, -QUIZ_HEROES.keys.index(nat).to_i] }&.first || :BRAVE
    return [best_nat, QUIZ_HEROES[best_nat]]
  end

  def build_rental_pokemon(species, moves, level = 25)
    lv = [level, act_level_cap].min
    if defined?(Pokemon) && Pokemon.respond_to?(:new)
      pkmn = Pokemon.new(species, lv)
      pkmn.obtain_text = _INTL("Fernveil Veil-Gate") if pkmn.respond_to?(:obtain_text=)
      valid_moves = moves.select { |m| defined?(GameData::Move) && GameData::Move.exists?(m) }
      if !valid_moves.empty? && pkmn.respond_to?(:learn_move)
        pkmn.moves.clear if pkmn.respond_to?(:moves) && pkmn.moves.respond_to?(:clear)
        valid_moves.first(4).each { |m| pkmn.learn_move(m) }
      end
      pkmn.calc_stats if pkmn.respond_to?(:calc_stats)
      pkmn.heal if pkmn.respond_to?(:heal)
      return pkmn
    end
    # Lightweight headless test struct fallback
    Struct.new(:species, :name, :level, :exp, :ev, :happiness, :moves, :hp, :totalhp) do
      def heal; self.hp = totalhp; end
      def calc_stats; end
      def egg?; false; end
    end.new(species, species.to_s.capitalize, lv, 0, Hash.new(0), 70, moves.dup, 110, 110)
  end

  def run_onboarding_quiz!
    pbMessage(_INTL("A soft veil of emerald mist parts before the ancient arch of Fernveil..."))
    pbMessage(_INTL("Voice of the Heart-Root: \"No human treads beyond the Veil in flesh. Answer honestly—and let the forest show you who you truly are.\""))

    answers = []
    QUIZ_QUESTIONS.each_with_index do |q, i|
      opts = q[:a].map(&:first)
      c = pbMessage(_INTL("({1}/8) {2}", i + 1, q[:q]), opts, 1)
      answers << c.clamp(0, opts.length - 1)
    end
    nat, hero_info = score_quiz(answers)
    hero_name = (GameData::Species.get(hero_info[:species]).name rescue hero_info[:species].to_s.capitalize)
    pbMessage(_INTL("The Heart-Root resonates with a {1} aura!\n{2}", nat.to_s.capitalize, hero_info[:blurb]))
    pbMessage(_INTL("Your forest form is {1}!", hero_name))

    if !pbConfirmMessage(_INTL("Step through the Veil as {1}?", hero_name))
      hero_list = QUIZ_HEROES.values
      h_opts = hero_list.map { |h| (GameData::Species.get(h[:species]).name rescue h[:species].to_s.capitalize) }
      pick = pbMessage(_INTL("Choose the forest form that calls to you:"), h_opts, 1)
      hero_info = hero_list[pick.clamp(0, hero_list.length - 1)]
      hero_name = (GameData::Species.get(hero_info[:species]).name rescue hero_info[:species].to_s.capitalize)
    end

    pbMessage(_INTL("A young Fernveil lantern-runner hurries up to meet you at the Veil-Gate!"))
    p_opts = NINJA_PARTNERS.map do |p|
      sn = (GameData::Species.get(p[:species]).name rescue p[:species].to_s.capitalize)
      _INTL("{1} ({2})", sn, p[:title])
    end
    p_pick = pbMessage(_INTL("Choose your Baby Ninja Partner:"), p_opts, 1)
    part_info = NINJA_PARTNERS[p_pick.clamp(0, NINJA_PARTNERS.length - 1)]
    part_name = (GameData::Species.get(part_info[:species]).name rescue part_info[:species].to_s.capitalize)

    base_lv = [25, act_level_cap - 10].max.clamp(25, act_level_cap)
    hero_pkmn = build_rental_pokemon(hero_info[:species], hero_info[:moves], base_lv)
    part_pkmn = build_rental_pokemon(part_info[:species], part_info[:moves], base_lv)

    state[:hero_species]    = hero_info[:species]
    state[:partner_species] = part_info[:species]
    state[:rental_party]    = [hero_pkmn, part_pkmn]
    state[:rank]            = [rank_index, 1].max   # D-Rank Initiate ready!
    pbMessage(_INTL("Your human team rests safely beyond the mist. Together with {1}, you step into Fernveil as {2}!", part_name, hero_name))
    return true
  end
end
