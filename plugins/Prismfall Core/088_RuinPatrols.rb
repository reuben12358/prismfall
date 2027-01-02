#===============================================================================
# Prismfall Core - 088 The hue and cry (Claude, 2026-12-23; design/RUIN_ROUTE.md, "the kingdoms fight back")
#-------------------------------------------------------------------------------
# The Ruin Route, from the morning after the throne (Chapter 13). Everybody knows. On any road with grass on it a bird with a
# ring on its leg comes down in front of you, has a look at you and goes. Half a minute later two of the local garrison come up
# the road at a run, and it's two against you. No text says so. The bird is the warning: get off that road before they come
# (another map, a cave, a house) and nobody finds you, though the next road's bird comes sooner.
#
# One patrol a road and two a chapter: after that the posts have heard, and keep their distance. They're the kingdom's own people in the kingdom's own colours, and by the Glass Dunes it's one of
# each side, together. The part that's meant to be unfair (Reuben, 2026-12-22: "dont ease trainers on ruin route, give it ur best
# attempt at pure bullshit while being lore 'accurate'"; RUIN_ROUTE.md: "a mechanic that turns your habits against you, never
# who is on your team"): THEY TALK TO EACH OTHER. Whatever type you've been hitting people with most since the throne, they've
# heard. They send Pokemon that don't mind it, and whoever does mind it is holding the Berry. From the fourth patrol on there's
# a third one who was slower up the hill, and you don't get to rest first. (Not on Casual, either of those.)
#
# Their Pokemon are sets the game's own trainers use (065), at your level cap. No bosses, no bars. Losing is an ordinary loss.
# Test: tools/harness/run_ruin_patrols.rb. Voiced by Gemini (PF-22).
#===============================================================================
module Prismfall
  module RuinPatrols
    FROM, TO   = 13, 19
    LOOK       = 38          # steps on a road before the bird, 0-20 more by the road
    COME       = 26          # steps after it before they're here
    HEARD_FROM = 6           # hits with one type before it's what you're known for
    THIRD_FROM = 4           # the patrol that has a third
    A_CHAPTER  = 2           # patrols beaten before they leave you alone till the next one
    NAMES      = ["RB Patrol 1", "RB Patrol 2", "RB Patrol 3"].freeze
    BIRD       = "RB Patrol bird"
    IDS        = { NAMES[0] => 9861, NAMES[1] => 9862, NAMES[2] => 9863, BIRD => 9864 }.freeze
    # Story maps with an army of their own on them, and two towns
    NOT_HERE   = [360, 400, 893, 920].freeze

    # chapter => who comes: [trainer type, names] twice, the bird, and what types they raise
    WHO = {
      13 => { :who => [[:ASHKAAR_SOLDIER_M, %w[Bren Tarik Odo]], [:ASHKAAR_SOLDIER_F, %w[Senna Ivka Rue]]], :bird => "FLETCHINDER", :types => [:FIRE, :GROUND, :ROCK, :FIGHTING] },
      14 => { :who => [[:WARDGUARD, %w[Aldan Piers Holm]], [:WARDGUARD, %w[Teodor Garrick Wyn]]], :bird => "MURKROW", :types => [:STEEL, :FLYING, :FIGHTING, :NORMAL] },
      15 => { :who => [[:MERIDIAN_DIRECTORATE, %w[Renwick Sloane Pell]], [:MERIDIAN_AGENT_F, %w[Adela Quill Mott]]], :bird => "MAGNEMITE", :types => [:STEEL, :ELECTRIC, :PSYCHIC, :POISON] },
      16 => { :who => [[:DIRECTORATE_RECON, %w[Halder Vane Issa]], [:MERIDIAN_AGENT_M, %w[Corwin Dace Ott]]], :bird => "MURKROW", :types => [:DARK, :GHOST, :POISON, :STEEL] },
      17 => { :who => [[:THORNGUARD, %w[Bryony Hazel Tarn]], [:THORNWATCH, %w[Ash Rowan Linden]]], :bird => "NOCTOWL", :types => [:GRASS, :FAIRY, :BUG, :PSYCHIC] },
      18 => { :who => [[:ISENMAR_HIRDMAN, %w[Ulf Signe Torvald]], [:ASHKAAR_SOLDIER_F, %w[Mira Tamsa Kesh]]], :bird => "BRAVIARY", :types => [:ICE, :FIRE, :WATER, :GROUND] },
      19 => { :who => [[:WARDGUARD, %w[Aldous Merrick Corin]], [:THORNGUARD, %w[Ilsabet Fern Maude]]], :bird => "PIDGEOT", :types => [:STEEL, :DRAGON, :FAIRY, :FLYING] }
    }.freeze

    BERRY = { :FIRE => :OCCABERRY, :WATER => :PASSHOBERRY, :ELECTRIC => :WACANBERRY, :GRASS => :RINDOBERRY, :ICE => :YACHEBERRY, :FIGHTING => :CHOPLEBERRY, :POISON => :KEBIABERRY,
              :GROUND => :SHUCABERRY, :FLYING => :COBABERRY, :PSYCHIC => :PAYAPABERRY, :BUG => :TANGABERRY, :ROCK => :CHARTIBERRY, :GHOST => :KASIBBERRY, :DRAGON => :HABANBERRY,
              :DARK => :COLBURBERRY, :STEEL => :BABIRIBERRY, :FAIRY => :ROSELIBERRY, :NORMAL => :CHILANBERRY }.freeze

    # [the first one's line, the second one's]. {1}: the type they've heard about
    LINES = {
      13 => [["Hold it right there. Same coat as the Cragholm handbill.", "Half the size of the bounty stories, too. Don't blink."],
             ["My brother's still coughing quarry-dust after what you did down there.", "Mine stayed down under the shale. Send out your team."]],
      14 => [["Packs down, hands in the lantern glow. We don't hail twice on Antumbra roads.", "Two bell-watches I waited for these boots to pass."],
             ["Harlan drilled my whole company. His hands still shake after Lucent.", "He can't walk this road right now, so we're walking it for him."]],
      15 => [["Relay match on the southbound verge. Ping dispatch?", "Dispatch can wait till we've got them pinned. Lock the road."],
             ["Director Orin ordered full containment squads, no small patrols.", "Orin isn't out here watching them slip past Cogsworth's perimeter."]],
      16 => [["Half the sump lamps went dark at dawn. You bring cold air with you.", "Ours are still burning. Step out where we can see your belt."],
             ["My kid still had your Saltmere bracket pinned beside the stove.", "Took mine down after Cragholm. Let's get this over with."]],
      17 => [["Heavy stride for someone half of Elowen is watching for.", "Every Noctowl along Gloaming ridge called your turn a mile back."],
             ["Warden Celestine asked the Watch not to bring hate onto this road.", "Harder to keep that promise once you're standing right in front of us."]],
      18 => [["Six weeks back she was raining embers over my glacier trench.", "And your squad froze our supply sleds. Truce holds till you drop."],
             ["Isenmar and Ashkaar couldn't share a ridge without drawing teams.", "Took one word about Wyrmrest to put us on the same side."]],
      19 => [["Last stretch before the Eighteen Gates. Nobody left behind us to call.", "Then we hold this stretch as long as our teams can stand."],
             ["Don't look at us like that. We know how far you walked to get here.", "We know the odds, too. Send out your lead."]]
    }.freeze
    HEARD = ["Runner from the last post flagged your {1} calls. We packed ready.",
             "Every relay bird from the last ridge brought the same word: {1}.",
             "Road-watch logged your {1} hits twice over. Try breaking through.",
             "Word travels fast down this stretch. Whole post braced for {1}."].freeze
    THIRD = ["Wait up! Don't close the line without me!",
             "Bad knee on that scree, still made it. My turn!",
             "Still standing? Good. Save some breath for the rear guard.",
             "Told them I'd make the ridge. Step back and let me in."].freeze
    BEATEN = ["Hold the flank! Leave the packs and fall back!",
              "Get to the signal-post! Tell the next watch every move they threw!",
              "We bought the town ahead ten minutes. That's all a road-watch owes.",
              "Keep walking, then. Every post down this road knows your face."].freeze

    module_function

    def on?
      return false if !$PokemonGlobal || !$game_map || !$game_variables
      return false if !defined?(Prismfall::Reboot) || !Prismfall::Reboot.act1? || !Prismfall::Tallies.ruin?
      return chapter.between?(FROM, TO)
    end

    def chapter; return $game_variables[102].to_i; end

    # A road: outdoors, with grass on it or people waiting to battle (the Wyrmspine is bare rock), and nobody else's story there
    def road?(map_id = $game_map.map_id)
      return false if NOT_HERE.include?(map_id)
      meta = GameData::MapMetadata.try_get(map_id)
      return false if !meta || !meta.outdoor_map
      return true if defined?(Prismfall::RuinReturns) && Prismfall::RuinReturns.land(map_id)
      return !GameData::Encounter.get(map_id, ($PokemonGlobal.encounter_version rescue 0)).nil?
    end

    # What's on the save: { :done => { [map, chapter] => true }, :beaten, :early, :hits => { type => n } }
    def book
      n = Prismfall.state.narrative
      n[:hue_and_cry] = { :done => {}, :beaten => 0, :early => 0, :hits => {} } if !n[:hue_and_cry].is_a?(Hash)
      return n[:hue_and_cry]
    end

    def beaten; return book[:beaten]; end

    # The type you're known for, or nil
    def heard
      t, n = book[:hits].max_by { |_t, k| k }
      return (t && n >= HEARD_FROM && !Prismfall::Difficulty.casual?) ? t : nil
    end

    def hit(type); book[:hits][type] = book[:hits][type].to_i + 1 if type && type != :SHADOW; end

    #--- on the road ---------------------------------------------------------------------------------------------------------
    def forget; @map = nil; @steps = 0; @seen = nil; end

    def step
      return forget if !on? || !road? || book[:done][[$game_map.map_id, chapter]] || book[:done].keys.count { |k| k[1] == chapter } >= A_CHAPTER
      if @map != $game_map.map_id
        book[:early] += 1 if @seen                    # you got off the last road in time: this one's quicker
        forget
        @map = $game_map.map_id
      end
      return if busy?
      @steps += 1
      if !@seen
        spotted if @steps >= look
      elsif @steps >= @seen + COME
        caught
      end
    end

    def look; return [LOOK + ($game_map.map_id * 7) % 21 - 8 * book[:early], 12].max; end

    def busy?
      return true if pbMapInterpreterRunning? || $game_temp.in_menu || $game_temp.in_battle || $game_player.move_route_forcing
      return true if $PokemonGlobal.surfing || $PokemonGlobal.diving || (defined?(pf_interlude?) && pf_interlude?)
      return false
    end

    def ev(name); return $game_map.events[IDS[name]]; end

    # Put on every road's data as it's set up, blank and out of the way, so the map makes and draws them like its own
    def place(map_id, map)
      return if !on? || !road?(map_id)
      IDS.each do |name, id|
        rpg = RPG::Event.new(0, 0)
        rpg.id = id
        rpg.name = name
        page = RPG::Event::Page.new
        page.through = true
        page.step_anime = (name == BIRD)
        page.list = [RPG::EventCommand.new(0, 0, [])]
        rpg.pages = [page]
        map.events[id] = rpg
      end
    end

    def show(event, sprite, x, y, dir)
      event.moveto(x, y)
      event.character_name = sprite
      event.direction = dir
      event.opacity = 255
      event.through = true
    end

    def hide(event)
      event.character_name = ""
      event.moveto(0, 0)
    end

    def go(routes)
      routes.each { |e, r| pbMoveRoute(e, r) if e }
      240.times do
        break if routes.keys.compact.none?(&:move_route_forcing)
        Graphics.update; Input.update; pbUpdateSceneMap
      end
    end

    WAY = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }.freeze
    WALK = { 2 => PBMoveRoute::DOWN, 4 => PBMoveRoute::LEFT, 6 => PBMoveRoute::RIGHT, 8 => PBMoveRoute::UP }.freeze

    # how many tiles you could walk from (x, y) going `d`, up to n
    def clear(x, y, d, n)
      k = 0
      while k < n && $game_player.passable?(x + WAY[d][0] * k, y + WAY[d][1] * k, d) do k += 1 end
      return k
    end

    # The bird: three tiles ahead of you if there's room, a look, and off
    def spotted
      @seen = @steps
      bird = ev(BIRD)
      return if !bird
      d = $game_player.direction
      n = [clear($game_player.x, $game_player.y, d, 3), 1].max
      x, y = $game_player.x + WAY[d][0] * n, $game_player.y + WAY[d][1] * n
      sprite = WHO[chapter][:bird]
      show(bird, "Followers/#{sprite}", x, y - 4, 2)
      go({ bird => [PBMoveRoute::CHANGE_SPEED, 5] + [PBMoveRoute::DOWN] * 4 + [PBMoveRoute::TURN_TOWARD_PLAYER, PBMoveRoute::WAIT, 6] })
      pbSEPlay("Cries/#{sprite}", 90)
      go({ bird => [PBMoveRoute::JUMP, 0, 0, PBMoveRoute::WAIT, 10] + [PBMoveRoute::UP] * 7 + [PBMoveRoute::OPACITY, 0] })
      hide(bird)
    end

    # They come from behind, or from wherever there's the longest straight run at you
    def caught
      back = 10 - $game_player.direction
      runs = [2, 4, 6, 8].map { |d| [d, clear($game_player.x, $game_player.y, d, 7)] }
      far = runs.map(&:last).max
      from, n = runs.find { |d, k| d == back && k >= 3 } || runs.find { |_d, k| k == far }
      n = [n, 2].max
      dx, dy = WAY[from]
      sx, sy = WAY[(dx == 0) ? 6 : 2]                              # the second one runs alongside
      px, py = $game_player.x, $game_player.y
      foes = team
      a, b = ev(NAMES[0]), ev(NAMES[1])
      pbSEPlay("Player bump", 100)
      show(a, sprite_of(foes[0]), px + dx * n, py + dy * n, 10 - from) if a
      show(b, sprite_of(foes[1]), px + dx * n + sx, py + dy * n + sy, 10 - from) if b
      go({ a => [PBMoveRoute::CHANGE_SPEED, 5] + [WALK[10 - from]] * (n - 1), b => [PBMoveRoute::CHANGE_SPEED, 5] + [WALK[10 - from]] * (n - 1),
           $game_player => [PBMoveRoute::WAIT, 8, { 2 => PBMoveRoute::TURN_DOWN, 4 => PBMoveRoute::TURN_LEFT, 6 => PBMoveRoute::TURN_RIGHT, 8 => PBMoveRoute::TURN_UP }[from]] })
      won = meet(foes)
      if won
        go({ a => [PBMoveRoute::CHANGE_SPEED, 5] + [WALK[from]] * [n, 6].min + [PBMoveRoute::OPACITY, 0], b => [PBMoveRoute::CHANGE_SPEED, 5] + [WALK[from]] * [n, 6].min + [PBMoveRoute::OPACITY, 0],
             ev(NAMES[2]) => [PBMoveRoute::CHANGE_SPEED, 5] + [WALK[from]] * [n, 6].min + [PBMoveRoute::OPACITY, 0] })
        book[:done][[$game_map.map_id, chapter]] = true
        book[:beaten] += 1
        book[:early] = 0
      end
      NAMES.each { |nm| hide(ev(nm)) if ev(nm) }
      forget
      return won
    end

    def sprite_of(trainer); return "trainer_#{trainer.trainer_type}"; end

    def say(trainer, text, *args); pbMessage("#{trainer.full_name}: " + _INTL(text, *args)); end

    # The talk and the fights; true if you're still standing
    def meet(foes)
      c, k = chapter, beaten
      one, two = LINES[c][k % LINES[c].length]
      say(foes[0], one)
      say(foes[1], two)
      say(foes[0], HEARD[k % HEARD.length], GameData::Type.get(heard).name) if heard
      return false if !fight(foes[0], foes[1])
      if foes[2]
        e, a = ev(NAMES[2]), ev(NAMES[0])
        if e && a
          show(e, sprite_of(foes[2]), a.x, a.y, a.direction)
          go({ e => [PBMoveRoute::JUMP, 0, 0] })
        end
        say(foes[2], THIRD[k % THIRD.length])
        return false if !fight(foes[2])
      end
      say(foes[0], BEATEN[k % BEATEN.length])
      return true
    end

    def fight(*foes)
      setBattleRule("double") if foes.length == 2
      return TrainerBattle.start(*foes)
    end

    #--- who they are ----------------------------------------------------------------------------------------------------------
    def rng; return Random.new($game_map.map_id * 100 + chapter + ($player.id rescue 0)); end

    def level
      cap = Prismfall::LevelCap.current
      return [cap - 8, 1].max if Prismfall::Difficulty.casual?
      return [cap - (Prismfall::Difficulty.hard? ? 0 : 1), GameData::GrowthRate.max_level].min
    end

    def each_brings; return (chapter >= 16 && !Prismfall::Difficulty.casual?) ? 4 : 3; end

    # The two (or three) of this road's patrol
    def team
      r = rng
      c = WHO[chapter]
      n = c[:who].length + ((beaten + 1 >= THIRD_FROM && !Prismfall::Difficulty.casual?) ? 1 : 0)
      used = []
      return (0...n).map do |i|
        type, names = c[:who][i % c[:who].length]
        t = NPCTrainer.new(names[r.rand(names.length)], type)
        t = NPCTrainer.new(names[(names.index(t.name) + 1) % names.length], type) if used.any? { |u| u.name == t.name }
        t.id = $player.make_foreign_ID
        sets(each_brings, c[:types], used.flat_map { |u| u.party.map(&:species) }, r).each { |s| t.party << pokemon(s, t) }
        used << t
        next Spire.expert(Spire.ring!(t))
      end
    end

    def tier; return Prismfall::Difficulty.casual? ? 2 : (Prismfall::Difficulty.hard? ? 5 : 4); end

    # n sets, one a species: this garrison's types first; if they've heard about you, the ones that don't mind it before those
    def sets(n, types, avoid, r)
      pool = Spire::SETS.select { |s| (s[:tier] - tier).abs <= 1 && (s[:types] & types).any? && !avoid.include?(s[:species]) && fit?(s) }
      t = heard
      order = pool.group_by { |s| s[:species] }.to_a.shuffle(random: r)
      order = order.sort_by.with_index { |(_sp, a), i| [t ? Effectiveness.calculate(t, *a[0][:types]) : 0, i] } if t
      half = t ? (n + 1) / 2 : n                               # half of them picked for you, the rest whoever was on duty
      picks = order.first(half) + order.drop(half).shuffle(random: r).first(n - half)
      return picks.map { |_sp, a| a[r.rand(a.length)] }.sort_by { |s| s[:tier] }
    end

    # Ordinary people's Pokemon: no legendaries, nothing out of the Outer Shatter
    def fit?(set); return !stone?(set) && !(Prismfall.respond_to?(:legendary_species?) && Prismfall.legendary_species?(set[:species])); end

    # Mega Stones are for people with names
    def stone?(set); return GameData::Item.try_get(set[:item])&.flags.to_a.include?("MegaStone"); end

    def pokemon(set, owner)
      pk = Spire.build(set, level, owner)
      if Prismfall::Difficulty.casual?
        GameData::Stat.each_main { |s| pk.iv[s.id] = 20; pk.ev[s.id] = 0 }
        pk.calc_stats
        pk.heal
      elsif (t = heard) && Effectiveness.super_effective_type?(t, *pk.types) && BERRY[t] && GameData::Item.exists?(BERRY[t])
        pk.item = BERRY[t]
      end
      return pk
    end
  end
end

EventHandlers.add(:on_game_map_setup, :prismfall_ruin_patrols, proc { |map_id, map, _tileset| Prismfall::RuinPatrols.place(map_id, map) })
EventHandlers.add(:on_player_step_taken, :prismfall_ruin_patrols, proc { Prismfall::RuinPatrols.step })

# What you hit people with, in any trainer battle since the throne
class Battle::Move
  alias __pf_patrols_damage pbReduceDamage unless method_defined?(:__pf_patrols_damage)
  def pbReduceDamage(user, target)
    if @battle.trainerBattle? && user && user.pbOwnedByPlayer? && target.opposes?(user) && target.damageState.calcDamage.to_i > 0 && Prismfall::RuinPatrols.on?
      Prismfall::RuinPatrols.hit(@calcType)
    end
    return __pf_patrols_damage(user, target)
  end
end
