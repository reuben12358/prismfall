#===============================================================================
# Prismfall Trials - Familiar Faces: a hidden quest of early cameos (design/FAMILIAR_FACES.md)
#
# Reuben, 2026-12-11: "have we thought about cameo-ing certain later characters earlier in the story as some sort
# of hidden quest? I dont want it to seem like every chapter is the introduction of a new character that is
# relevant for that chapter only".
#
# Ten Wardens you only meet properly from Gym 6 on are already out in the world in Act I, unnamed: a storyteller on
# Ferrow's docks, an ice-seller in Saltmere harbour, a girl in earmuffs on the Lumen concourse... Talking to one starts
# this hidden quest (never on a board) and marks them met. When you later walk into that Warden's gym, they know you
# and say so in one line at the start of the fight. Meet all ten and beat all ten, and the quest pays out.
# The people are placed by mapgen/layouts/story_familiar_faces.py; their lines live in CAMEOS below so the map and
# the battle say the same things.
#===============================================================================
module Prismfall
  module FamiliarFaces
    QUEST = :FAMILIAR_FACES

    # id => warden trainer, gym number, where (map), who they look like before you know them, what they say the
    # first time, what they say after, and what the Warden says when you meet properly
    CAMEOS = {
      :celestine => { :trainer => [:LEADER_CELESTINE, "Celestine"], :gym => 17, :map => 100, :npc => "Storyteller",
        :first => ["Once upon a time, a ferry came in out of the fog with one more passenger than it left with.",
                   "No, that's not how it ends. I don't tell endings to people who are still in the middle of them."],
        :again => "Come back when you're further along. I'll know the next part by then.",
        :knows => "You're the one off the fog-ferry. I told you I'd know the next part. Here it is." },
      :sigrun    => { :trainer => [:LEADER_SIGRUN, "Sigrun"], :gym => 18, :map => 140, :npc => "Rider",
        :first => ["Saltmere's fish is the only thing worth flying this far south for.",
                   "My dragon disagrees. She thinks it's the gulls."],
        :again => "Don't feed the gulls. She'll take it personally.",
        :knows => "Saltmere's fish market. You kept my dragon off the gulls. Now keep yourself off her teeth." },
      :anja      => { :trainer => [:LEADER_ANJA, "Anja"], :gym => 10, :map => 146, :npc => "Ice-Seller",
        :first => ["Lake ice from the north. Cut in winter, sailed south, sold in summer.",
                   "Southern ice melts before you've finished talking. Ours waits."],
        :again => "Still here. Still cold.",
        :knows => "Saltmere harbour. You asked why my ice was blue. Now you'll find out." },
      :ysolde    => { :trainer => [:LEADER_YSOLDE, "Ysolde"], :gym => 14, :map => 147, :npc => "Veiled Woman",
        :first => ["Every old town keeps one candle lit for someone nobody else remembers.",
                   "I came to light theirs. They'd do the same for mine."],
        :again => "Mind the wax. It remembers footsteps.",
        :knows => "You walked past my candle in Saltmere and didn't blow it out. Most people do." },
      :bastian   => { :trainer => [:LEADER_BASTIAN, "Bastian"], :gym => 13, :map => 120, :npc => "Old Miner",
        :first => ["Good stone under this wood. Old stone. The roots know it; they grow round it.",
                   "Somebody'll dig here one day and wish they hadn't."],
        :again => "Listen to the roots, little one.",
        :knows => "Briarwick. You asked what the roots were growing round. Let's see if you can get round mine." },
      :odessa    => { :trainer => [:LEADER_ODESSA, "Odessa"], :gym => 11, :map => 160, :npc => "Courier",
        :first => ["Gale Post. Letter for... no. Not you. Sorry. You've got a face like somebody who gets letters.",
                   "Wind's coming round from the north. Everything's late when it does that."],
        :again => "Nothing for you today.",
        :knows => "Ebbmouth docks. I said you had a face for letters. Today's says the wind's against you." },
      :sahar     => { :trainer => [:LEADER_SAHAR, "Sahar"], :gym => 5, :map => 167, :npc => "Scholar",
        :first => ["These marks on the mill-stone aren't mason's marks. They're older than the mill. Older than the quay.",
                   "Someone sealed a lot of old words away once. A few of them washed up here."],
        :again => "Don't tell anyone you saw me copying them.",
        :knows => "The mill-stone at Ebbmouth. You saw me copying it. Now you know why I couldn't stop." },
      :ilsa      => { :trainer => [:LEADER_ILSA, "Ilsa"], :gym => 12, :map => 180, :npc => "Girl in Earmuffs",
        :first => ["It's so loud here. Not the trains. The thinking.",
                   "You're quiet, though. Like a room with the door shut. ...Sorry. That's a strange thing to say."],
        :again => "Still quiet. Thank you.",
        :knows => "Lumen. You were the quiet one on the concourse. You're not quiet now." },
      :nyx       => { :trainer => [:LEADER_NYX, "Nyx"], :gym => 16, :map => 181, :npc => "Woman in a Dark Coat",
        :first => ["Lamp oil. Six tins. Lowlight's going to need it, the way things are going.",
                   "When the lights go out up here, people look up. Where I'm from, we look around."],
        :again => "Keep a light by you, love.",
        :knows => "Lowlight. Six tins of oil. You looked around instead of up. Good. Now look at me." },
      :magnus    => { :trainer => [:LEADER_MAGNUS, "Magnus"], :gym => 15, :map => 195, :npc => "Industrialist",
        :first => ["Lumen buys my lampposts by the thousand and calls them art.",
                   "Art doesn't hold up in a gale. Steel does."],
        :again => "Count the rivets. I do.",
        :knows => "The Spire District. You were the one counting my rivets. Count these." }
    }.freeze

    def self.trials; return Prismfall::Trials; end

    def self.met?(id)
      return !!(trials.exists?(QUEST) && trials.flag(QUEST, id))
    end

    # talked to on the map: the first time, the quest starts (quietly) and this face is remembered
    def self.meet(id)
      return false if !CAMEOS[id] || met?(id)
      trials.start(QUEST, false) if !trials.active?(QUEST) && !trials.done?(QUEST)
      trials.set_flag(QUEST, id, true)
      return true
    end

    def self.badge?(gym)
      return false if !$player || !$player.respond_to?(:badges)
      return !!$player.badges[gym - 1]
    end

    def self.known?(id); return met?(id) && badge?(CAMEOS[id][:gym]); end

    def self.check_complete
      return false if !trials.exists?(QUEST) || trials.done?(QUEST) || !trials.active?(QUEST)
      return false if !CAMEOS.keys.all? { |id| known?(id) }
      trials.complete(QUEST)
      return true
    end

    # the start of a Warden's gym fight: they recognise you (once)
    def self.recognise(battle)
      return if !battle.opponent || !defined?(FieldEffects::StoryHooks)
      memo = battle.instance_variable_get(:@prism_familiar) || battle.instance_variable_set(:@prism_familiar, {})
      CAMEOS.each do |id, c|
        next if memo[id] || !met?(id)
        t = FieldEffects::StoryHooks.opposing_trainer(battle, c[:trainer], [0])
        next if !t
        memo[id] = true
        FieldEffects::StoryHooks.speak(battle, t, c[:knows])
      end
    end
  end
end

class Battle
  alias __familiar_pbOnBattlerEnteringBattle pbOnBattlerEnteringBattle
  def pbOnBattlerEnteringBattle(battler_index, skip_event_reset = false)
    ret = __familiar_pbOnBattlerEnteringBattle(battler_index, skip_event_reset)
    Prismfall::FamiliarFaces.recognise(self) if opponent
    return ret
  end

  alias __familiar_pbEndOfBattle pbEndOfBattle
  def pbEndOfBattle
    ret = __familiar_pbEndOfBattle
    Prismfall::FamiliarFaces.check_complete if opponent && @decision == 1
    return ret
  end
end

Prismfall::Trials.quest(:FAMILIAR_FACES, {
  :trial => :ELOWEN, :title => "Familiar Faces", :giver => "nobody, yet", :map => 100,
  :where => "anywhere on the road", :chapter => 1, :board => false, :hidden => true, :points => 3,
  :tags => [:cameo],
  :summary => "People you passed on the road before you were anyone. Some of them remember you.",
  :reward => { :money => 10_000, :items => [[:ABILITYCAPSULE, 1]],
               :text => "Ten Wardens remember you from before you were anyone." }
})
