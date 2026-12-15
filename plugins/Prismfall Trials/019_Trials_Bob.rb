#===============================================================================
# Prismfall Trials - Bob of Lantern Isle (design/BOB.md)
#
# Reuben, 2026-12-11: "why dont we make a sidequest trainer named bob who has pokemon themed around spongebob / this
# trainer sells evolution items for specific water types in the game like prism scale, deepseatooth/scale and some
# weak fossils / make his fight happen in underwater field and make the pokemon named after the correct spongebob
# characters".
#
# Bob keeps a bait shack on Lantern Isle (Lake Sallow, Ch9). He won't sell to anyone his crew hasn't met, and his
# crew only meets people at the bottom of the lake: the fight is on the Underwater field (his diving bell), and you
# can lose it without whiting out. Beat him and his shop opens for good. His crew is in pbs/trainers.txt
# ([SAILOR,Bob], v0 / 100 / 200), each the Pokemon that looks most like the character, whatever its type (Reuben:
# "it doesnt have to be a water type ... u can skip spongebob coz u know... the trainer is named bob"): Patrick
# (Starmie), Squidward (Grapploct), Sandy (Greedent, with Superpower for her karate), Jellyfish (a female Jellicent),
# Gary (Magcargo, holding the Underwater field's Elemental Seed) and Mr. Krabs (Kingler).
#===============================================================================
module Prismfall
  module Bob
    QUEST = :SQ_BOB
    # evolution items for the water lines that live in Velmora, and the two old water fossils Sahar's lab revives
    STOCK = [:PRISMSCALE, :DEEPSEATOOTH, :DEEPSEASCALE, :DRAGONSCALE, :KINGSROCK, :WATERSTONE,
             :HELIXFOSSIL, :DOMEFOSSIL].freeze

    def self.say(text); pbMessage(_INTL(text)); end

    def self.shop
      say("Bob: Welcome back! Prism Scales are fresh today. Well. As fresh as scales get.") if Prismfall::Trials.done?(QUEST)
      pbPokemonMart(STOCK.select { |i| GameData::Item.exists?(i) })
      say("Bob: Come again! Mind the jellyfish on your way up.")
    end

    def self.talk
      return shop if Prismfall::Trials.done?(QUEST)
      first = !Prismfall::Trials.active?(QUEST)
      if first
        say("Bob: Ahoy, landlubber! Welcome to Bob's Bottom-Feeder Bargains, finest shack on Lantern Isle!")
        say("Bob: Scales, teeth, stones, fossils... everything a water Pokémon needs to grow up big and strong!")
        say("Bob: House rule, though. I don't sell to anybody my crew hasn't met.")
        say("Bob: And my crew only meets people at the bottom of the lake.")
        Prismfall::Trials.start(QUEST)
      else
        say("Bob: Back for another dive? The crew's been practising.")
      end
      say("Bob: In you get, the diving bell's round the back! I'm ready! Are you ready?")
      setBattleRule("field", :UNDERWATER)
      setBattleRule("canLose")
      # Optional fight: come back stronger and so is his crew (Prismfall Core 042_CapLock.rb; SQ_BOB is Chapter 9, Lv 55).
      if Prismfall::CapLock.optional_quest(QUEST) { TrainerBattle.start(:SAILOR, "Bob") }
        say("Bob: Barnacles! You beat the whole crew!")
        say("Bob: Mr. Krabs says that makes you a paying customer. He only says nice things about paying customers.")
        Prismfall::Trials.complete(QUEST)
        shop
      else
        say("Bob: Back up to the surface with you! Come down again when you've got your sea legs.")
      end
    end
  end
end

Prismfall::Trials.quest(:SQ_BOB, {
  :trial => :ASHKAAR, :title => "Bob's Bottom-Feeder Bargains", :giver => "Bob", :map => 658,
  :where => "Lantern Isle, Lake Sallow", :chapter => 9, :board => false, :points => 1,
  :tags => [:battle, :shop],
  :summary => "Bob sells evolution items for water Pokémon, but only to people his crew has met at the bottom of the lake.",
  :reward => { :items => [[:PRISMSCALE, 1]],
               :text => "Bob's shop is open to you, and the first Prism Scale is on the house." }
})
