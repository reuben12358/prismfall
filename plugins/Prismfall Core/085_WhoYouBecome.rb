#===============================================================================
# Prismfall Core - 085 Who you become (Claude, 2026-12-23; design/WHO_YOU_BECOME.md)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-23: "you tell me what are the possible routes the player character is supposed to psychologically go
# down based on the decisions made by them in acts 1-2-3 until the 'point of no return'".
#
# Once nobody's in charge that you can trust, what do you trust instead? Every decision of Acts I to III leans on one of
# three answers:
#   :people  "I'll look after them."          Reid's, taken too far.
#   :sums    "Somebody has to do the sums."    Orin's.
#   :land    "It isn't up to us."              Astrid's.
# (Ruin, "what's one more?", isn't a fourth: it can happen to any of the three. It's Core 079's weight.)
#
# The three decisions about Pokemon (Ch2's moths, Ch10's Kyogre, Ch12's throne) are registered here, with the siege's third
# answer and Ch11's broadcast. Nothing in Acts I to III shows this score or changes because of it: people answer what you DID, one choice at a
# time. It is here for the endings to read.
#
# 2026-12-27 (v8, PF-54; Gemini's rebalance, PROPOSAL section 2): the throne weighed 3 where nothing else weighs more than 2, and it
# settled ties as well, so what you did in that one room could make you any of the three in 27% of stories, whatever you had been for
# eleven chapters. It weighs 2 now, and a tie goes to whoever you already were when you walked in, then to the latest thing you did
# before it. The room still turns a third of stories (34%); it makes you anybody at all in 5%. (tools/audit/endings_reach.py)
#
# 2026-12-31 (PF-79; Gemini's REVIEW 93, and Reuben said yes to it): a twelfth question, :ch18_fire. The night before Crownhaven a friend
# tells you who you've been, from three things you really did (DEED_LINES), another friend disagrees, and you own it or you push back. It
# weighs 2 like everything else and it can't settle a tie, so owning it changes nothing, and pushing back only turns somebody who was
# close to it already. A save that was never asked is who it always was: until :ch18_fire has an answer, every line below does what it
# did before.
#
# Scenes: mapgen/layouts/story_zzz_who_you_become.py, and the fire in story_reboot_ch18.py. Test: tools/harness/run_who_you_become.rb.
#===============================================================================
module Prismfall
  module Beliefs
    # In the order they're asked. [choice key, value] => { belief => weight }
    WEIGHTS = {
      :ch1_tide_stone     => { :turned_in => { :sums => 1 }, :deal => { :land => 1 } },
      :ch2_moths          => { :them => { :people => 2 }, :proof => { :sums => 2 }, :tamsin => { :land => 2 } },
      :ch4_lumen_split    => { :hold_square => { :people => 2 }, :rush_vault => { :sums => 1 } },
      :ch6_mirefen_strike => { :strike => { :land => 2 }, :convoy => { :sums => 2 }, :third_road => { :people => 2 } },
      :ch8_reids_bridge   => { :turn_in => { :sums => 1 }, :cover => { :people => 2 }, :let_cross => { :land => 2 } },
      :ch9_siege          => { :gates => { :people => 2 }, :vault => { :sums => 2 }, :juno => { :land => 2 } },
      :ch10_standoff      => { :astrid => { :people => 1, :land => 1 }, :mediate => { :land => 2 }, :hollis => { :sums => 2 } },
      :ch10_mila_split    => { :save_frostwick => { :people => 2 }, :stop_solis => { :sums => 2 }, :reid_returns => { :people => 1 } },      # the last: saves from before 2026-12-27
      :ch10_kyogre        => { :sea => { :people => 2 }, :sleep => { :sums => 2 }, :stay => { :land => 2 } },
      :ch11_broadcast     => { :all => { :sums => 2 }, :spare => { :people => 2 }, :mila => { :land => 2 } },
      :ch12_throne        => { :harlan => { :people => 2 }, :plate => { :sums => 2 }, :zygarde => { :land => 2 } },
      :ch18_fire          => { :people => { :people => 2 }, :sums => { :sums => 2 }, :land => { :land => 2 } }
    }.freeze
    ALL = [:people, :sums, :land].freeze
    FIRE = :ch18_fire
    # THE SWITCH. An outside review called the fire "a menu in a trench coat" (FEEDBACK_V3 2.4), and the ruling of 2026-12-31 is: it stays, it costs something in
    # the world, and it can be turned off here in one word.
    #   true    pushing back can make you somebody else, if you were level with it or a point away (31.8% of histories). Nobody else.
    #   false   recognition only. You're still asked, a friend still walks out of the firelight, what you did about it still happens (story_reboot_ch18.py,
    #           and Chapter 19 after it), and nothing you say there is weighed: turned? is never true, and the road doesn't bend.
    # Everything that reads the fire goes through pull(), so there is no second place to change. tools/audit/endings_reach.py reads this line too.
    FIRE_TURNS = true
    LATE = [:ch12_throne, FIRE].freeze            # the last thing asked doesn't get to settle a tie: the throne, and the fire after it

    # What a friend says you did, by the fire: one box each, and only what the scene showed. The words are Gemini's (PF-79); what was
    # changed in them, and why, is in design/WHO_YOU_BECOME.md. Nobody names the three, and nobody says if it was right.
    DEED_LINES = {
      [:ch1_tide_stone, :turned_in]       => "You handed Saltmere's Tide Stone survey straight to the Harbour Office.",
      [:ch1_tide_stone, :deal]            => "You cut Hask's dock deal and left Saltmere's Tide Stone with the town.",
      [:ch2_moths, :them]                 => "You went back up to the shrine that same night, for twelve moths in cages.",
      [:ch2_moths, :proof]                => "You followed the cart to the river, and left twelve moths sat in their cages till morning.",
      [:ch2_moths, :tamsin]               => "You woke Tamsin and let her walk into her own wood with the lantern.",
      [:ch4_lumen_split, :hold_square]    => "When Lumen went dark, you stayed in the square with the crowd.",
      [:ch4_lumen_split, :rush_vault]     => "When Lumen went dark, you bolted straight down into the Plate vault.",
      [:ch6_mirefen_strike, :strike]      => "You backed Maren's dock strike in Mirefen and sent Zenith's barges back empty.",
      [:ch6_mirefen_strike, :convoy]      => "You backed Zenith's convoy at Mirefen. One barge got through, and it lit one street.",
      [:ch6_mirefen_strike, :third_road]  => "You fired up Mirefen's bone-char towers to clean the marsh for Corvin's ward.",
      [:ch8_reids_bridge, :turn_in]       => "You stood on the Ore-Bridge and turned Reid in to stop the handoff.",
      [:ch8_reids_bridge, :cover]         => "You lied to Tessa's face on the Ore-Bridge to buy Reid an exit.",
      [:ch8_reids_bridge, :let_cross]     => "You stepped aside on the Ore-Bridge and let Reid make his own mistake.",
      [:ch9_siege, :gates]                => "At Verdance, you held the market gates, and Hollis walked off with the Plate.",
      [:ch9_siege, :vault]                => "At Verdance, you held the vault while the east gate came down on a baker's oven.",
      [:ch9_siege, :juno]                 => "At Verdance, you handed the call to Juno in her first hour as Warden.",
      [:ch10_standoff, :astrid]           => "Under the whale-ribs, you planted your boots beside Captain Astrid.",
      [:ch10_standoff, :mediate]          => "Under the whale-ribs, you walked between both lines and called for Anja.",
      [:ch10_standoff, :hollis]           => "Under the whale-ribs, you backed Commander Hollis, and he shut the road.",
      [:ch10_mila_split, :save_frostwick] => "You picked Frostwick over the Icicle Plate, and Solis crated it up and left.",
      [:ch10_mila_split, :stop_solis]     => "You stayed in Lake Rime's vault for the Plate while a roof came down in Frostwick.",
      [:ch10_mila_split, :reid_returns]   => "You held both Frostwick and Lake Rime because Reid rode in to pay his debt.",
      [:ch10_kyogre, :sea]                => "You had Anja breach Rimeholt's old sea wall so Kyogre could swim free.",
      [:ch10_kyogre, :sleep]              => "You had Anja seal Kyogre back under Lake Rime's ice.",
      [:ch10_kyogre, :stay]               => "You killed the vault lamps and let Kyogre leave on its own time.",
      [:ch11_broadcast, :all]             => "At Skyreach, you told Mila to read Reid's name out to every radio.",
      [:ch11_broadcast, :spare]           => "At Skyreach, you had Mila stop the broadcast short of Reid's name.",
      [:ch11_broadcast, :mila]            => "At Skyreach, you left the last page to Mila and held the deck.",
      [:ch12_throne, :harlan]             => "When the glass arch fell in Lucent, you dove for Harlan before anything else.",
      [:ch12_throne, :plate]              => "When the glass arch fell in Lucent, you sprinted four steps for the Mind Plate.",
      [:ch12_throne, :zygarde]            => "When the glass arch fell in Lucent, you went straight past Harlan to Zygarde."
    }.freeze
    # The same deeds from somebody who was in them. Mila doesn't call herself Mila, and Roman was the one at Verdance's gate.
    IN_IT = {
      :MILA  => {
        [:ch10_mila_split, :save_frostwick] => "You picked my gran over the Icicle Plate, and Solis crated it up and left.",
        [:ch10_mila_split, :stop_solis]     => "You stayed in Lake Rime's vault for the Plate while the roof came down on Gran's stove.",
        [:ch11_broadcast, :all]             => "At Skyreach, you told me to read Reid's name out to every radio.",
        [:ch11_broadcast, :spare]           => "At Skyreach, you had me stop the broadcast short of Reid's name.",
        [:ch11_broadcast, :mila]            => "At Skyreach, you left the last page to me and held the deck."
      },
      :ROMAN => {
        [:ch9_siege, :gates]                => "At Verdance, you held the market gates against me, and Hollis walked off with the Plate.",
        [:ch9_siege, :vault]                => "At Verdance, you held the vault, and left the east gate to Juno and me. A baker lost his oven."
      }
    }.freeze

    module_function

    # What an answer is worth: { belief => weight }. The fire's is nothing when the switch is off.
    def pull(key, value)
      return {} if key == FIRE && !FIRE_TURNS
      return (WEIGHTS[key] || {})[value] || {}
    end

    def score(keys = WEIGHTS.keys)
      s = { :people => 0, :sums => 0, :land => 0 }
      keys.each { |key| pull(key, Prismfall::Choices.get(key)).each { |b, n| s[b] += n } }
      return s
    end

    # Which of the three you are. nil only if nothing has been asked yet. Level: who were you when you walked in to the last thing you
    # were asked, the fire if there was one, then the throne; then the latest thing you did before those.
    def lead(keys = WEIGHTS.keys)
      s = score(keys)
      top = s.values.max
      return nil if top == 0
      level = ALL.select { |b| s[b] == top }
      return level[0] if level.length == 1
      before = keys
      LATE.reverse_each do |last|
        next if last == FIRE && Prismfall::Choices.get(FIRE).nil?            # never asked: it's the throne, as it always was
        before -= [last]
        was = score(before)
        best = level.map { |b| was[b] }.max
        level = level.select { |b| was[b] == best }
        return level[0] if level.length == 1
      end
      before.reverse_each do |key|
        said = pull(key, Prismfall::Choices.get(key)).select { |b, _n| level.include?(b) }
        return said.max_by { |_b, n| n }[0] if said.length == 1
      end
      return level[0]
    end

    # Who you were when you sat down by the fire, and whether what you said there made you somebody else.
    def before_fire; return lead(WEIGHTS.keys - [FIRE]); end
    def turned?; return !Prismfall::Choices.get(FIRE).nil? && lead != before_fire; end

    # Three things you did that made you who you were when you sat down: an early one, one from the middle and the latest.
    # `who` is telling it (IN_IT).
    def campfire_deeds(limit = 3, who = nil)
      me = before_fire
      return [] if me.nil? || limit < 1
      mine = (WEIGHTS.keys - [FIRE]).map { |key| [key, Prismfall::Choices.get(key)] }
      mine = mine.select { |key, val| (pull(key, val)[me] || 0) > 0 && DEED_LINES[[key, val]] }
      if mine.length > limit
        last = mine.length - 1
        mine = (limit == 1) ? [mine[last]] : (0...limit).map { |i| mine[(i * last) / (limit - 1)] }
      end
      return mine.map { |deed| (IN_IT[who] || {})[deed] || DEED_LINES[deed] }
    end

    # In an event: Script: Prismfall::Beliefs.say_campfire_deeds(:ROMAN, :deadpan)
    def say_campfire_deeds(who, expr = :neutral, limit = 3)
      name = who.to_s.capitalize
      campfire_deeds(limit, who).each { |line| pbMessage(format("\\pf[%s,%s]%s: %s", who, expr, name, _INTL(line))) }
      return true
    end

    # For a friend to say it back to you (PF-50: nothing before the Festival did). Which way you're leaning, if you are: :people,
    # :sums, :land, or nil when no answer is ahead of the next by `by`. In an event:
    #   IF('Prismfall::Beliefs.leaning == :people', [...], [IF('Prismfall::Beliefs.leaning == :sums', ...)])
    # After Chapter 4 a player has given three answers and 67% of histories lean somewhere; after Chapter 8, five answers, 85%.
    # Whoever says it says what you DO, and never names the three.
    def leaning(by = 1)
      top, second = score.values.sort.reverse
      return nil if top == 0 || top - second < by
      return lead
    end
  end
end

Prismfall::Narrative::CHOICES.merge!({
  :ch2_moths   => { :values => [:them, :proof, :tamsin], :once => true, :description => "Ch2: the moths in the shrine's cages - let them out, wait for the cart, or tell Tamsin" },
  :ch9_siege   => { :values => [:vault, :gates, :juno], :once => true, :description => "Ch9: the siege of Verdance - the vault, the gates, or let Juno call it" },
  :ch10_kyogre => { :values => [:sea, :sleep, :stay], :once => true, :description => "Ch10: Kyogre, after - open the sea wall, put it back to sleep, or leave it be" },
  :ch11_broadcast => { :values => [:all, :spare, :mila], :once => true, :description => "Ch11: does Mila say Reid's name on the air - all of it, leave him out, or it's her broadcast" },
  :ch12_throne => { :values => [:harlan, :plate, :zygarde], :once => true, :description => "Ch12: you can only reach one - Harlan, the Mind Plate, or Zygarde" },
  :ch18_fire => { :values => [:people, :sums, :land], :once => true, :description => "Ch18: by the fire, a friend says who you've been - own it, or push back" }
}) if defined?(Prismfall::Narrative::CHOICES)
