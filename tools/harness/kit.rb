#===============================================================================
# DEV-ONLY: what the game itself has handed a player by a fight (Claude, 2026-12-22)
#   load File.join(HARNESS_DIR, "kit.rb")
#
# The win-rate harness's teams hold items and know TMs. Until now it assumed them (WR4::GYM_TMS, FIELD_TMS, Leftovers
# from Gym 5, a Life Orb from Gym 7 ...); several of those come much later in the game, or not at all, and others come
# sooner. This reads design/benchmarks/road_kit.json (tools/audit/road_kit.rb: every item ball, gift, mart, berry plant
# and reward on the built maps and in the quest data) and answers what a player with b badges has at hand:
#   everything by the end of chapter b, and chapter b+1's own finds before its Gym (not that Gym's TM, which is the
#   reward for the fight). A typical player has the road's ("road": the maps the chapter's road walks, its towns'
#   marts, the Gyms); a prepared one everything a save can reach by then ("all": side areas, quests, ranks).
#   PRISM_KIT=assumed   the old assumed lists (to compare); default: the game's.
#===============================================================================
require "json"

module Kit
  FILE = File.expand_path("../../design/benchmarks/road_kit.json", __dir__)
  MODE = (ENV["PRISM_KIT"] || "game")

  # the berries a test player hangs on a Pokemon that has nothing better, best first
  BERRIES = %i[SITRUSBERRY LUMBERRY ORANBERRY].freeze
  # a held item for a Pokemon with nothing else, best first (after its type booster and a berry)
  FALLBACK = %i[EXPERTBELT SHELLBELL SCOPELENS KINGSROCK WIDELENS BRIGHTPOWDER QUICKCLAW].freeze

  def self.game?; return MODE != "assumed"; end

  def self.data
    @data ||= JSON.parse(File.read(FILE))
  end

  def self.rows(b, prepared)
    ch = [b + 1, 20].min
    @rows ||= {}
    return @rows[[ch, prepared]] ||= data["sources"].select do |s|
      next false if s["ch"] > ch
      next false if s["ch"] == ch && s["gym"] && s["kind"] == "tm"   # that chapter's Gym TM: after the fight
      prepared || s["road"]
    end
  end

  # How many of each: a find counts once per place (the same item on one map, or in one quest's outcomes, is one
  # find told several ways: an event's pages, the old and the reboot's event, a quest's alternative endings);
  # a mart or a berry plant is 99 (as many as wanted).
  def self.count(b, prepared, kind)
    per = {}
    rows(b, prepared).each do |s|
      next if s["kind"] != kind
      place = s["where"].to_s[/\A(\d+|quest \S+|box \S+|gift \S+|\S+ rank \d+)/, 1] || s["where"]
      k = [place, s["id"]]
      per[k] = [per[k] || 0, s["n"].to_i].max
    end
    h = Hash.new(0)
    per.each { |(_place, id), n| h[id.to_sym] = [h[id.to_sym] + n, 99].min }
    return h
  end

  # item => how many
  def self.held(b, prepared)
    @held ||= {}
    return @held[[b, prepared]] ||= count(b, prepared, "held")
  end

  # The TMs by then (their moves), and how many times each can be taught. TMs are reusable (Core 067, Reuben
  # 2026-12-22: the base's are FieldUse = TR, used up when taught): once found, as often as wanted. If the game's
  # TMs were ever single-use again, each copy found would teach once.
  def self.tm_copies(b, prepared)
    @tmc ||= {}
    return @tmc[[b, prepared]] ||= begin
      c = count(b, prepared, "tm")
      c.transform_values! { 99 } if reusable_tms?
      c
    end
  end

  def self.reusable_tms?
    return @reusable if !@reusable.nil?
    it = GameData::Item.try_get(:TM01)
    return (@reusable = it ? !it.consumed_after_use? : true)
  end

  def self.tms(b, prepared); return tm_copies(b, prepared).keys; end

  def self.has?(item, b, prepared); return held(b, prepared)[item.to_sym] > 0; end
  def self.ring?(b, prepared); return rows(b, prepared).any? { |s| s["kind"] == "key" && s["id"] == "MEGARING" }; end

  # A purse for handing items (or TMs) out: each taken once per copy the game gives
  class Purse
    def initialize(b, prepared, tms = false)
      @left = (tms ? Kit.tm_copies(b, prepared) : Kit.held(b, prepared)).dup
    end

    def has?(item); return @left[item.to_sym].to_i > 0; end

    def take(item)
      return nil if !item || !has?(item)
      @left[item.to_sym] -= 1 if @left[item.to_sym] < 99
      return item.to_sym
    end

    def first(list); return list.find { |i| has?(i) }; end
    def berry; return take(first(BERRIES)); end
    def fallback; return take(first(FALLBACK)); end
  end
end
