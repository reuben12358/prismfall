#===============================================================================
# Prismfall Core - 089 The people on the road come back (Claude, 2026-12-23; design/RUIN_ROUTE.md, "the kingdoms fight back")
#-------------------------------------------------------------------------------
# The Ruin Route. You take a Plate, and the ordinary trainers of that land get up again: the hiker, the twins, the girl with the
# net from the first road of all. They don't shout and run at you. They stand where they always stood and turn as you go by. Come
# within sight and they walk over; whoever else is on that road comes running, and it's two against you. Beat them and they go home, and
# nobody ever stands there again: by the end of this route the roads are empty.
#
# They have the Pokemon they had then, grown up, at your cap. Where they only had two they've borrowed some.
#
# The rule (Standard and Hard; it bites before anybody says anything, as RUIN_ROUTE.md has it): YOU ROBBED THEM, SO THEY ROB YOU. When
# one of theirs goes down, the Pokemon that did it loses what it's holding, and the next one they send out is holding it. You get
# it all back afterwards. The way through is to bring something nobody wants: they'll take an Iron Ball too.
# (Mega Stones and whatever else can't be knocked off a Pokemon stays yours. Sticky Hold holds.)
#
# It's about what you do, never who's on your team (Reuben, 2026-12-22). Losing is an ordinary loss, and they're still there.
# LANDS says which roads belong to which Plate. No gyms (the Wardens' last stands are there), no story fights, nobody in a mirror.
# Test: tools/harness/run_ruin_returns.rb. The lines are stand-ins for Gemini.
#===============================================================================
module Prismfall
  module RuinReturns
    # Plate => [whose roads, once it's gone]
    LANDS = {
      :MIND   => [345, 355, 741, 742, 743, 752, 755],
      :STONE  => [208, 360, 544, 545, 600, 601, 604, 605, 613, 620, 621, 624, 628, 632, 721, 773, 780, 783, 784, 785, 810],
      :SPOOKY => [781, 790, 800, 804],
      :IRON   => [400, 403, 593, 612, 724, 725, 726, 732, 740, 744, 745, 748, 801, 811, 828, 832],
      :DREAD  => [424, 425, 426, 633, 640, 644, 645, 648, 672, 680, 684, 685, 688, 692, 699, 820, 821, 822, 840, 848, 850, 852],
      :PIXIE  => [149, 289, 520, 521, 524, 525, 527, 528, 540, 541, 546, 552, 594, 595, 602, 603, 634, 641, 658, 681, 682, 693, 700, 703, 708, 756, 841, 860],
      :DRACO  => [254, 560, 561, 562, 563, 564, 577, 578, 580, 581, 584, 590, 592, 652, 660, 661, 662, 663, 664, 665, 666, 668, 673, 701, 704, 705, 712, 720, 723, 728,
                  861, 864, 872, 880, 892]
    }.freeze
    # When it's gone: [the chapter it happens in, the step variable and the step it's done at] (or a flag)
    TAKEN = { :MIND => [12], :STONE => [13, 162, 3], :SPOOKY => [14, 163, 3], :IRON => [15, 164, 3], :DREAD => [16, 165, 2], :PIXIE => [17, :rb_ruin_ilana_done], :DRACO => [18, 167, 4] }.freeze
    NOT_THEM = [:REFLECTION, :HOLLOW_GRUNT_F, :HOLLOW_GRUNT_M].freeze
    SIGHT    = 4            # tiles further than they used to look: they are looking for you (the Ruin road walked end to end, 2026-12-23: at 2 most of them only watched you pass)
    NEAR     = 40           # steps away, at most, for somebody else on that road to come too
    CLASSES  = {
      :kid     => %i[YOUNGSTER LASS BUGCATCHER TWINS PICNICKER CAMPER TUBER_F TUBER_M],
      :crook   => %i[BURGLAR CUEBALL BIKER ROCKER GAMBLER MOON_BROKER LAMP_RUNNER],
      :uniform => %i[MERIDIAN_DIRECTORATE WARDGUARD THORNWATCH THORNGUARD ASHKAAR_EMBER_RIDER ASHKAAR_SOLDIER ASHKAAR_SOLDIER_M ASHKAAR_SOLDIER_F ASHKAAR_OFFICER ISENMAR_TRENCHER
                     ISENMAR_HIRDMAN ISENMAR_SOLDIER_M ISENMAR_SOLDIER_F WYRM_RIDER HARPOONER]
    }.freeze

    #--- what they say -------------------------------------------------------------------------------------------------------
    # You've fought before
    AGAIN = {
      nil      => ["You beat me right here, once. I told my neighbours about it. I was proud.",
                   "I stopped telling people we met on this road.",
                   "I gave you directions that day, didn't I? Keeps coming back to me.",
                   "I've replayed that match a hundred times. Wish I'd lost it to somebody else.",
                   "We shook hands right on this verge. Feels like a different lifetime.",
                   "Figured you'd come back down this road eventually. Been waiting since Tuesday."],
      :kid     => ["Tell me it isn't true.",
                   "You were my favourite Challenger. I kept your match stub.",
                   "I trained every single morning after we battled. It was supposed to be for something good.",
                   "Mum said I'm not allowed to talk to you. So this isn't talking."],
      :crook   => ["Eleven houses I've lifted in my life. Never once took the lights off a town.",
                   "There are rules. Even for our lot. Especially for our lot.",
                   "I'd have fenced half of Crownhaven for you. Not what you took."],
      :uniform => ["I'm off duty. Want that on the record. This one's personal.",
                   "There's a bounty posted at the barracks. Didn't bother asking what it pays.",
                   "Wore this coat to keep roads safe. Guess that starts right here."]
    }.freeze
    # You haven't
    FIRST = {
      nil      => ["So that's what you look like up close.",
                   "Wasn't going to get off the fence. Then you came round the bend.",
                   "You don't know me. I'm nobody. I just live down this lane.",
                   "Expected somebody taller for all the trouble you brought down on us."],
      :kid     => ["You don't look so scary up close.",
                   "I'm not stepping aside. You can walk through the ditch.",
                   "My big sister said to run if I saw you. I'm staying."],
      :crook   => ["I'm a professional, and take it from me, pulling that was low.",
                   "Even the Sump Barons didn't sink that low, and I've worked for three of them."],
      :uniform => ["Captain told us not to meet you solo. Left my radio at the gate.",
                   "Nobody ordered me onto this road. That's why I'm standing in it."]
    }.freeze
    # Whoever comes too, or the ones you haven't met: it's about home
    HOME = {
      :MIND   => ["Nobody in Lucent has slept straight through since that night. You look rested enough.",
                  "My aunt keeps asking me my name at breakfast. She knew it fine before you climbed that stair.",
                  "Half the bell-clocks in the hill wards stopped on the same minute. Nobody can wind them back.",
                  "The kids won't look into puddle water anymore. Tell me that's worth whatever you pocketed."],
      :STONE  => ["Half of Cragholm sleeps out under canvas now. Nobody trusts a stone roof anymore.",
                  "All we ever asked of that mountain was to hold still. Couldn't even leave us that.",
                  "I hauled six neighbours out of the lower galleries. My arms remember how to lift.",
                  "Every seam in the deep shaft groans when the wind shifts. That's your souvenir down here."],
      :SPOOKY => ["My gran's in the Hospice. She used to hear Grandad on quiet nights. She liked it.",
                  "Three hundred years they rested easy down there. You couldn't leave the dead alone?",
                  "The brass bells in Gravenmoor don't ring in the wind anymore. Just hang dead.",
                  "Old lanterns along the bone-road went cold all at once. Even the fog feels wrong now."],
      :IRON   => ["My lad worked the night shift at Strade Works. There isn't a night shift anymore.",
                  "You could always thaw your fingers in Cogsworth. Broke, lost, didn't matter. Not tonight.",
                  "Four thousand folk clocked in at that foundry every dawn. Clocked. Past tense.",
                  "The steam pipes went cold before supper. You can hear your own boots clear across the square."],
      :DREAD  => ["Half of Underveil is hiding from somebody. Funny thing is, we'd have hidden you too.",
                  "Four kids sharing one tallow stub. That's what supper looks like down in the tiers now.",
                  "It was our dark. We knew every step and every corner in it until you tore the floor out.",
                  "Even the Moon Market closed its shutters early. Takes a lot to scare Underveil off its stairs."],
      :PIXIE  => ["That great tree was going to sleep on its own terms. You couldn't even let it have that.",
                  "I keep telling the little ones the leaves are just late this year. They've stopped believing me.",
                  "My mother planted half the spindle-wood along this road. Go on, ask me how it's holding up.",
                  "Not a single lantern-moth came out at dusk. First time in my grandmother's memory."],
      :DRACO  => ["The White Flame went out. It's never been out. Nobody down here knows what you do next.",
                  "Both camps took their helmets off when the ridge went dark. Never thought I'd see that.",
                  "Born and bred on the high pass, and this is the first winter that's ever scared me.",
                  "Even the border hounds stopped barking at the Ashkaar pickets. Everybody's just watching the road."]
    }.freeze
    # When what you were holding is theirs
    TOOK = {
      nil    => ["That's mine now. Funny how quick you notice.",
                 "Thanks. Our town's been running a little short lately.",
                 "Weren't needing that, were you? Didn't think so.",
                 "Oh, does losing what's yours sting a bit?"],
      :kid   => ["You started taking things first!",
                 "Finders keepers. You taught us the rules.",
                 "Hey, fair's fair!"],
      :crook => ["Now THAT'S how you lift a pocket clean.",
                 "Didn't feel a thing, did you? Amateur.",
                 "Nice gear. Looks better on my side of the field."]
    }.freeze
    # ... and it's something nobody would want
    JUNK = ["What in Velmora is this?",
            "...Oh, that's cheap even for you.",
            "Who carries junk like this on purpose?",
            "Tried to stick me with dead weight, did you?"].freeze
    # Beaten: in the battle, and on the way home
    LOSE = ["That's everything I had left. You'd know all about taking that.",
            "There. Now you've cleaned me out too.",
            "Never thought I'd beat you. Just wanted to make you look me in the face.",
            "...At least I can tell the folks at home I stood in your way."].freeze
    LOSE_KID = ["You didn't have to beat me that hard.",
                "I'm telling everybody which way you went.",
                "...I still don't regret trying."].freeze
    HOMEWARD = ["Come on. Leave the gear. Let's head back.",
                "The road's all yours. What's left of it.",
                "Go on, then. Nobody else out here to slow you down.",
                "Don't say a word. Just keep walking."].freeze
    HOMEWARD_KID = ["Come on... let's go back to town. I don't want to look at them anymore.",
                    "You're not a real Champion. Come on, let's go home.",
                    "Fine! Take the road! Nobody wants to play out here anyway!",
                    "I'm going home. And I'm locking the gate behind me."].freeze

    # What nobody would want in their hands
    BAD = %i[IRONBALL LAGGINGTAIL TOXICORB FLAMEORB STICKYBARB RINGTARGET MACHOBRACE POWERWEIGHT POWERBRACER POWERBELT POWERLENS POWERBAND POWERANKLET FULLINCENSE EVERSTONE BLACKSLUDGE UTILITYUMBRELLA].freeze

    module_function

    def on?
      return false if !$PokemonGlobal || !$game_variables || !defined?(Prismfall::Reboot)
      return Prismfall::Reboot.act1? && Prismfall::Tallies.ruin? && $game_variables[102].to_i.between?(12, 19)
    end

    def taken?(plate)
      ch, at, step = TAKEN[plate]
      return true if $game_variables[102].to_i > ch && at != :rb_ruin_ilana_done
      return (respond_to?(:pfm?, true) && pfm?(at)) ? true : false if at.is_a?(Symbol)
      return at ? $game_variables[102].to_i == ch && $game_variables[at].to_i >= step : false
    end

    def land(map_id); return LANDS.keys.find { |k| LANDS[k].include?(map_id) }; end

    # What's on the save: who's gone home for good
    def gone; return (Prismfall.state.narrative[:ruin_returns] ||= {}); end

    #--- who's on this map ------------------------------------------------------------------------------------------------------
    # [page index, trainer type, name, version, the field if the event names one] of a road trainer's fight, or nil
    def fight_of(rpg)
      return nil if !rpg.name[/trainer\(\d+\)/i] || rpg.name[/\ARB (?!Trainer)/]
      rpg.pages.each_with_index do |page, i|
        c = page.condition
        next if c.switch1_valid && !$game_switches[c.switch1_id]
        text = page.list.select { |x| [111, 355, 655].include?(x.code) }.map { |x| x.parameters.map(&:to_s).join(" ") }.join("\n")
        next if text.scan(/TrainerBattle\.start/).length != 1
        m = text[/TrainerBattle\.start\(([^)]*)\)/, 1]
        next if !m || m.scan(/:[A-Z]/).length != 1 || m !~ /\A\s*:(\w+),\s*"([^"]+)"(?:,\s*(\d+))?\s*\z/
        type, name, version = $1.to_sym, $2, $3.to_i
        next if NOT_THEM.include?(type) || (defined?(Prismfall::Bosses::RuinRoute) && Prismfall::Bosses::RuinRoute.named?(type))
        return nil if !GameData::Trainer.exists?(type, name, version)
        field = text[/setBattleRule\("field",\s*:(\w+)\)/, 1]
        return [i, type, name, version, field && field.to_sym]
      end
      return nil
    end

    # event id => { :type, :name, :version, :met, :plate } for everybody on this map who has got up again, from the map's own data
    def who_waits(map_id, events)
      plate = land(map_id)
      return {} if !on? || !plate || !taken?(plate)
      ret = {}
      events.each_value do |rpg|
        f = fight_of(rpg)
        next if !f || gone[[map_id, rpg.id]]
        ret[rpg.id] = { :page => f[0], :type => f[1], :name => f[2], :version => f[3], :field => f[4], :met => ($game_self_switches[[map_id, rpg.id, "A"]] ? true : false), :plate => plate }
      end
      return ret
    end

    # As the map is set up: whoever lives here stands there and turns as you pass; whoever has gone home isn't there
    def place(map_id, map)
      waiting = who_waits(map_id, map.events)
      (@on_map ||= {})[map_id] = waiting                  # (the maps next door are set up too: each has its own)
      map.events.each_value do |rpg|
        h = waiting[rpg.id]
        away = !h && on? && gone[[map_id, rpg.id]]
        next if !h && !away
        page = RPG::Event::Page.new
        if away
          page.through = true
          page.list = [RPG::EventCommand.new(0, 0, [])]
        else
          page.graphic = rpg.pages[h[:page]].graphic
          page.trigger = 2
          page.move_type = 3
          page.move_speed = 4
          page.move_frequency = 6
          route = RPG::MoveRoute.new
          route.repeat = true
          route.skippable = true
          route.list = [RPG::MoveCommand.new(PBMoveRoute::TURN_TOWARD_PLAYER), RPG::MoveCommand.new(PBMoveRoute::WAIT, [4]), RPG::MoveCommand.new(0)]
          page.move_route = route
          page.list = [RPG::EventCommand.new(355, 0, ["pf_ruin_return"]), RPG::EventCommand.new(0, 0, [])]
          rpg.name = rpg.name.sub(/(trainer\()(\d+)/i) { "#{$1}#{$2.to_i + SIGHT}" }
        end
        rpg.pages.push(page)
      end
    end

    # Who's waiting on the map you're on. A loaded save has the map as it was, already set up, so they're looked up again.
    def here
      id = $game_map.map_id
      @on_map ||= {}
      return @on_map[id] ||= who_waits(id, load_data(format("Data/Map%03d.rxdata", id)).events)
    end

    #--- one of them has seen you --------------------------------------------------------------------------------------------------
    def meet(event)
      me = here[event.id]
      return false if !me
      pbExclaim(event)
      pbTurnTowardEvent($game_player, event)
      way = path(event, nil)                                      # (pbNoticePlayer only walks in a straight line, and you may have been halfway round a tree)
      go({ event => (way || []).map { |d| WALK[d] } + [PBMoveRoute::TURN_TOWARD_PLAYER] })
      pbTurnTowardEvent($game_player, event)
      who = [[event, me]]
      other = company(event)
      who << other if other
      foes = who.each_with_index.map { |(_e, h), i| build(h, who.length, (i == 1) ? @last : nil).tap { |t| @last = t } }
      talk(who, foes)
      setBattleRule("double") if foes.length == 2
      setBattleRule("field", me[:field]) if me[:field]                  # (the ground it was fought on the first time)
      won = fight(foes)
      return false if !won
      say(foes[0], pick((kind(who[0][1][:type]) == :kid) ? HOMEWARD_KID : HOMEWARD, foes[0]))
      home(who.map(&:first))
      return true
    end

    def fight(foes)
      @foes = foes
      @said = {}
      return TrainerBattle.start(*foes)
    ensure
      @foes = nil
    end

    # Whoever else can get here, nearest first: [event, what we know about them], once they've walked over
    def company(event)
      best = nil
      here.each do |id, h|
        e = $game_map.events[id]
        next if !e || e == event || gone[[$game_map.map_id, id]]
        next if (e.x - $game_player.x).abs + (e.y - $game_player.y).abs > NEAR
        way = path(e, event)
        best = [e, h, way] if way && way.length <= NEAR && (!best || way.length < best[2].length)
      end
      return nil if !best
      e, h, way = best
      # they set off from where they stand if you can see them; if you can't, you see them come in at the edge of the screen
      x, y, from = e.x, e.y, 0
      way.each_with_index do |d, i|
        x += WAY[d][0]
        y += WAY[d][1]
        from = i + 1 if off_screen?(x, y)
      end
      if from > 0
        way.first(from).each { |d| e.moveto(e.x + WAY[d][0], e.y + WAY[d][1]) }
        way = way.drop(from)
      else
        pbExclaim(e)
      end
      go({ e => [PBMoveRoute::CHANGE_SPEED, 5] + way.map { |d| WALK[d] } + [PBMoveRoute::TURN_TOWARD_PLAYER] })
      return [e, h]
    end

    def off_screen?(x, y); return (x - $game_player.x).abs > 9 || (y - $game_player.y).abs > 7; end

    WAY  = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }.freeze
    WALK = { 2 => PBMoveRoute::DOWN, 4 => PBMoveRoute::LEFT, 6 => PBMoveRoute::RIGHT, 8 => PBMoveRoute::UP }.freeze

    # The shortest way from `e` to a tile beside you (not the one `first` is on): a list of directions, or nil
    def path(e, first)
      goal = WAY.values.map { |dx, dy| [$game_player.x + dx, $game_player.y + dy] }
      goal -= [[first.x, first.y]] if first
      from = { [e.x, e.y] => nil }
      queue = [[e.x, e.y]]
      while (at = queue.shift)
        if goal.include?(at)
          way = []
          while from[at]
            way.unshift(from[at])
            at = [at[0] - WAY[way[0]][0], at[1] - WAY[way[0]][1]]
          end
          return way
        end
        WAY.each do |d, (dx, dy)|
          to = [at[0] + dx, at[1] + dy]
          next if from.key?(to) || (to[0] - e.x).abs + (to[1] - e.y).abs > NEAR || !e.passable?(at[0], at[1], d)
          next if to == [$game_player.x, $game_player.y] || (first && to == [first.x, first.y])
          from[to] = d
          queue << to
        end
      end
      return nil
    end

    def go(routes)
      routes.each { |e, r| pbMoveRoute(e, r) if e }
      600.times do
        break if routes.keys.compact.none?(&:move_route_forcing)
        Graphics.update; Input.update; pbUpdateSceneMap
      end
    end

    # They turn their backs, walk off and aren't there any more
    def home(events)
      routes = {}
      events.each do |e|
        gone[[$game_map.map_id, e.id]] = true
        dx, dy = e.x - $game_player.x, e.y - $game_player.y
        d = (dx.abs > dy.abs) ? ((dx > 0) ? 6 : 4) : ((dy > 0) ? 2 : 8)              # away from you
        d = [2, 4, 6, 8].find { |k| e.passable?(e.x, e.y, k) } || d if !e.passable?(e.x, e.y, d)
        n = 0
        x, y = e.x, e.y
        while n < 5 && e.passable?(x, y, d) do x += WAY[d][0]; y += WAY[d][1]; n += 1 end
        routes[e] = [PBMoveRoute::CHANGE_SPEED, 3] + [WALK[d]] * n + [PBMoveRoute::OPACITY, 170, PBMoveRoute::WAIT, 3, PBMoveRoute::OPACITY, 85, PBMoveRoute::WAIT, 3, PBMoveRoute::OPACITY, 0]
      end
      go(routes)
      events.each do |e|
        here.delete(e.id)
        e.through = true
        e.character_name = ""
        e.moveto(0, 0)
      end
    end

    #--- talk -----------------------------------------------------------------------------------------------------------------
    def kind(type); return CLASSES.keys.find { |k| CLASSES[k].include?(type) }; end

    # One of `lines`, always the same one for the same person, and not the one the last person said
    def pick(lines, trainer)
      i = (trainer.name.sum + $game_map.map_id) % lines.length
      i = (i + 1) % lines.length if lines.length > 1 && lines[i] == @last_line
      return @last_line = lines[i]
    end

    def opening(h, trainer)
      bank = h[:met] ? AGAIN : FIRST
      k = kind(h[:type])
      return pick(bank[k] || bank[nil], trainer)
    end

    def talk(who, foes)
      say(foes[0], opening(who[0][1], foes[0]))
      if foes[1]
        say(foes[1], (kind(who[1][1][:type]) == :kid) ? opening(who[1][1], foes[1]) : pick(HOME[who[1][1][:plate]], foes[1]))
      elsif kind(who[0][1][:type]) != :kid
        say(foes[0], pick(HOME[who[0][1][:plate]], foes[0]))
      end
    end

    def say(trainer, text); pbMessage("#{trainer.full_name}: " + _INTL(text)); end

    #--- who they bring -----------------------------------------------------------------------------------------------------------
    # Three each when there are two of them, five when there's one; from Chapter 17, when they've heard how it goes, four and six
    def bring(count)
      return 3 if Prismfall::Difficulty.casual?
      return ((count == 2) ? 3 : 5) + (($game_variables[102].to_i >= 17) ? 1 : 0)
    end

    # Your cap (Hard), one under it, and on Casual twelve under: a foreman who's kept his Metagross for twelve chapters is still a foreman
    def level; return Prismfall::Difficulty.casual? ? [RuinPatrols.level - 4, 1].max : RuinPatrols.level; end

    # The trainer they were, their Pokemon grown up; `with`: whoever is beside them (no species twice)
    def build(h, count, with = nil)
      old = pbLoadTrainer(h[:type], h[:name], h[:version])
      rng = Random.new(h[:name].sum * 31 + h[:type].to_s.sum)
      t = NPCTrainer.new(old.name, old.trainer_type)
      t.id = $player.make_foreign_ID
      t.lose_text = _INTL(((kind(h[:type]) == :kid) ? LOSE_KID : LOSE)[(old.name.sum + ((with) ? 1 : 0)) % ((kind(h[:type]) == :kid) ? LOSE_KID : LOSE).length])
      taken = with ? with.party.map(&:species) : []
      items = []
      n = bring(count)
      own = old.party.map { |pk| [grown(pk.species, rng), pk.form] }.uniq(&:first).reject { |sp, _f| taken.include?(sp) }
      own.last(n).each { |sp, form| (pk = raise_up(sp, form, t, rng, items)) && t.party << pk }
      types = old.party.flat_map(&:types).uniq
      lent = Spire::SETS.select { |s| (s[:tier] - RuinPatrols.tier).abs <= 1 && (s[:types] & types).any? && RuinPatrols.fit?(s) }.group_by { |s| s[:species] }.to_a.shuffle(random: rng)
      while t.party.length < n && (sp, sets = lent.shift)
        next if (taken + t.party.map(&:species)).include?(sp)
        s = sets[rng.rand(sets.length)]
        t.party.unshift(finish(Spire.build(s, level, t), items, rng))
      end
      return Spire.expert(t)
    end

    # The last form of its line (one of them, where there are several)
    def grown(species, rng)
      sp = species
      6.times do
        up = GameData::Species.get(sp).get_evolutions(true).map(&:first).uniq
        break if up.empty?
        sp = up[rng.rand(up.length)]
      end
      return sp
    end

    # A Pokemon of theirs at your cap: a set the game's own trainers use if there is one, or the best it can know. nil: not one to bring
    def raise_up(species, form, owner, rng, items)
      sets = Spire::SETS.select { |s| s[:species] == species && RuinPatrols.fit?(s) }
      near = sets.select { |s| (s[:tier] - RuinPatrols.tier).abs <= 1 }
      sets = near if !near.empty?
      return finish(Spire.build(sets[rng.rand(sets.length)], level, owner), items, rng) if !sets.empty?
      pk = Pokemon.new(species, level, owner, false)
      pk.form_simple = form if form.to_i > 0 && GameData::Species.get_species_form(species, form).form == form
      hits = pk.baseStats[:ATTACK] >= pk.baseStats[:SPECIAL_ATTACK]
      pk.nature = hits ? (pk.baseStats[:SPEED] >= 80 ? :JOLLY : :ADAMANT) : (pk.baseStats[:SPEED] >= 80 ? :TIMID : :MODEST)
      GameData::Stat.each_main { |s| pk.iv[s.id] = Pokemon::IV_STAT_LIMIT; pk.ev[s.id] = 0 }
      pk.ev[hits ? :ATTACK : :SPECIAL_ATTACK] = 252
      pk.ev[pk.baseStats[:SPEED] >= 60 ? :SPEED : :HP] = 252
      pk.forget_all_moves
      moves_for(pk, hits, rng).each { |m| pk.learn_move(m) }
      return nil if pk.moves.length < 3 || pk.moves.none? { |m| m.power > 0 }             # (an Unown, a Ditto: they've left it at home)
      pk.calc_stats
      return finish(pk, items, rng)
    end

    ITEMS = %i[SITRUSBERRY LEFTOVERS LIFEORB FOCUSSASH LUMBERRY EXPERTBELT ROCKYHELMET].freeze

    def finish(pk, items, rng)
      if Prismfall::Difficulty.casual?
        GameData::Stat.each_main { |s| pk.iv[s.id] = 20; pk.ev[s.id] = 0 }
        pk.calc_stats
      end
      if !pk.item || items.include?(pk.item_id)
        left = ITEMS.select { |i| GameData::Item.exists?(i) && !items.include?(i) }
        pk.item = left[rng.rand(left.length)] if !left.empty?
      end
      items << pk.item_id
      pk.heal
      return pk
    end

    # What it can know by level or from a TM or tutor
    NOT_A_MOVE = /TwoTurnAttack|AttackAndSkipNextTurn|UserFaints|FailsIf|OHKO|Counter|FutureSight|Random|UserLosesHalf|OverrideTarget|LowerUserAttack|MultiTurnAttackConfuse|PowerHigherWithUserFocus|HitThreeTimes|LevitateTarget/
    WEAR = %i[WILLOWISP TOXIC THUNDERWAVE KNOCKOFF LEECHSEED STEALTHROCK SPIKES TAUNT SLEEPPOWDER STUNSPORE GLARE NUZZLE ENCORE YAWN CONFUSERAY].freeze

    def moves_for(pk, physical, rng)
      d = pk.species_data
      known = (d.moves.select { |l, _m| l <= pk.level }.map(&:last) + d.tutor_moves).uniq.map { |m| GameData::Move.try_get(m) }.compact
      worth = lambda do |m|
        next 0 if m.power < 40 || m.function_code.to_s[NOT_A_MOVE]
        pow = m.power * ((m.accuracy == 0) ? 100 : m.accuracy) / 100.0
        pow *= { "HitTwoTimes" => 2, "HitTwoToFiveTimes" => 3 }[m.function_code] || 1
        pow *= 1.5 if d.types.include?(m.type)
        pow *= 0.55 if m.physical? != physical
        next pow
      end
      best = known.group_by(&:type).map { |_t, ms| ms.max_by { |m| [worth.call(m), m.id.to_s] } }.select { |m| worth.call(m) > 0 }.sort_by { |m| [-worth.call(m), m.id.to_s] }
      own, other = best.partition { |m| d.types.include?(m.type) }
      wear = known.map(&:id) & WEAR
      picks = own.first(2).map(&:id)
      picks << wear[rng.rand(wear.length)] if !wear.empty?
      (other + own).each { |m| picks << m.id if picks.uniq.length < 4 }
      return picks.uniq.first(4)
    end

    #--- in the battle: they rob you back -----------------------------------------------------------------------------------------
    # (these battles only: the rule's off everywhere else, and on Casual)
    def robbing?(battle)
      return false if !@foes || Prismfall::Difficulty.casual? || !battle || !battle.opponent
      return battle.opponent.first.equal?(@foes[0]) ? true : false
    end

    def pocket(battle); return battle.instance_variable_get(:@pf_pocket) || battle.instance_variable_set(:@pf_pocket, {}); end

    # One of theirs is down, and somebody's hands did it (poison and sand haven't any)
    def fell(battle, battler, by)
      return if !by || !robbing?(battle) || !battler.opposes? || by.opposes?
      return if battle.pbTeamAbleNonActiveCount(battler.index) == 0                # nobody left to give it to
      (battle.instance_variable_get(:@pf_fell) || battle.instance_variable_set(:@pf_fell, [])) << [by, by.pokemon, battle.pbGetOwnerIndexFromBattlerIndex(battler.index)]
    end

    # The move's over: what the one who did it is holding goes to that trainer (not if it has gone back to its Ball by now)
    def settle(battle)
      fallen = battle.instance_variable_get(:@pf_fell)
      while fallen && (by, pokemon, idx = fallen.shift)
        next if battle.decision > 0 || by.pokemon != pokemon || by.fainted? || !by.item || by.unlosableItem?(by.item) || by.hasActiveAbility?(:STICKYHOLD)
        item, name = by.item_id, by.itemName
        who = battle.opponent[idx]
        by.pbRemoveItem(false)
        battle.pbDisplay(_INTL("{1} took {2}'s {3}!", who.full_name, by.pbThis(true), name))
        (pocket(battle)[idx] ||= []) << item
        next if @said[who]
        @said[who] = true
        lines = BAD.include?(item) ? JUNK : (TOOK[kind(who.trainer_type)] || TOOK[nil])
        FieldEffects::StoryHooks.speak(battle, who, pick(lines, who))
      end
    end

    # ... and the next one out is holding it
    def hand_over(battle, idx_battler, idx_party)
      return if !robbing?(battle) || (idx_battler & 1) == 0
      mine = pocket(battle)[battle.pbGetOwnerIndexFromBattlerIndex(idx_battler)]
      return if !mine || mine.empty?
      pk = battle.pbParty(idx_battler)[idx_party]
      pk.item = mine.shift if pk
    end
  end
end

def pf_ruin_return; return Prismfall::RuinReturns.meet(pbMapInterpreter.get_self); end

EventHandlers.add(:on_game_map_setup, :prismfall_ruin_returns, proc { |map_id, map, _tileset| Prismfall::RuinReturns.place(map_id, map) })

class Battle::Battler
  alias __pf_returns_faint pbFaint unless method_defined?(:__pf_returns_faint)
  def pbFaint(showMessage = true)
    by = (fainted? && !@fainted && !@lastFoeAttacker.empty?) ? @battle.battlers[@lastFoeAttacker.last] : nil
    ret = __pf_returns_faint(showMessage)
    Prismfall::RuinReturns.fell(@battle, self, by) if by && @fainted
    return ret
  end

  alias __pf_returns_use_move pbUseMove unless method_defined?(:__pf_returns_use_move)
  def pbUseMove(choice, specialUsage = false)
    ret = __pf_returns_use_move(choice, specialUsage)
    Prismfall::RuinReturns.settle(@battle)
    return ret
  end
end

class Battle
  alias __pf_returns_replace pbReplace unless method_defined?(:__pf_returns_replace)
  def pbReplace(idxBattler, idxParty, batonPass = false)
    Prismfall::RuinReturns.hand_over(self, idxBattler, idxParty)
    return __pf_returns_replace(idxBattler, idxParty, batonPass)
  end
end
