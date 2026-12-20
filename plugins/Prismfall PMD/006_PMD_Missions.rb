#===============================================================================
# Prismfall PMD - 006 Five-Rank Naruto-Style Main Quests & Repeatable Bounties
#-------------------------------------------------------------------------------
# Story Bible: "The Veil of Borrowed Names" (design/FERNVEIL_PMD_QUEST.md §7)
#   * D-Rank (Act I, Cap 40):  Bramble Hollow (8F + Rogue Linoone & Zigzagoon)
#   * C-Rank (Act II, Cap 55): Sunken Cedar Marsh (12F + Shrouded Honchkrow)
#   * B-Rank (Act III, Cap 70): Moonlit Bamboo Peak (15F: 9F+Audino Waypoint+6F + Weavile & Accelgor)
#   * A-Rank (Act IV, Cap 85): Crystal Root Abyss (18F: 10F+Audino Waypoint+8F + Corrupted Scolipede & Drapion)
#   * S-Rank (Act V, Cap 90):  Sanctum of a Thousand Leaves (22F + 2 Bosses:
#                              12F Elder Shiftry Mid-Boss & Waypoint +
#                              22F Twin Pinnacle Boss: Forest Guardian Zarude & Shadow-Spirit Mega Greninja!)
#                              -> Unlocks Permanent Keep of BOTH Quiz Hero & Baby Ninja Partner!
#   * Repeatable Chatot Bounty Board (5F-20F scaled to Rank) + 30F Endless Leaf Spire!
#===============================================================================
module PrismfallPMD
  MAIN_MISSIONS = [
    {
      :rank => :D, :rank_idx => 1, :min_badges => 2, :theme => :BRAMBLE_HOLLOW,
      :floors => 8, :waypoint => nil,
      :title => "D-Rank: The Lantern-Runner's Vow",
      :dungeon_name => "Bramble Hollow",
      :boss_name => "Rogue Linoone & Zigzagoon",
      :boss_specs => [
        { :species => :LINOONE,   :name => "Rogue Linoone", :hp => 210, :atk => 24, :is_boss => true },
        { :species => :ZIGZAGOON, :name => "Scout Zigzagoon", :hp => 95, :atk => 16 },
        { :species => :ZIGZAGOON, :name => "Scout Zigzagoon", :hp => 95, :atk => 16 }
      ],
      :intro => [
        "Elder Shiftry: Welcome, young shinobi. Before you earn a D-Rank leaf crest, our Mission Ledger vanished toward Bramble Hollow.",
        "Chatot: Squawk! Eight floors of tangled brambles! Bring back that ledger and keep your partner safe!"
      ],
      :clear => [
        "Rogue Linoone: ...We only took the border scroll because our old den outside the mist was logged! Please—don't shut us out too!",
        "Your Partner glances down at their cracked brass compass as Elder Shiftry quietly grants Linoone shelter at the edge of the clearing.",
        "PROMOTED TO D-RANK GENIN! Repeatable D-Rank Rescue & Fight Bounties are now open on Chatot's Board!"
      ],
      :reward_poke => 500, :reward_items => [[:HEARTSCALE, 2], [:ORANBERRY, 6]]
    },
    {
      :rank => :C, :rank_idx => 2, :min_badges => 5, :theme => :CEDAR_MARSH,
      :floors => 12, :waypoint => nil,
      :title => "C-Rank: Where the Mist Stops",
      :dungeon_name => "Sunken Cedar Marsh",
      :boss_name => "Shrouded Honchkrow",
      :boss_specs => [
        { :species => :HONCHKROW, :name => "Shrouded Honchkrow", :hp => 310, :atk => 30, :is_boss => true },
        { :species => :CROAGUNK,  :name => "Marsh Croagunk", :hp => 125, :atk => 21 },
        { :species => :CROAGUNK,  :name => "Marsh Croagunk", :hp => 125, :atk => 21 }
      ],
      :intro => [
        "Green Kecleon: Help! My purple brother walked into Sunken Cedar Marsh after the perimeter lanterns went dark!",
        "Elder Shiftry: Twelve floors of mire and fog—bring Purple Kecleon home and discover what snuffed the lanterns."
      ],
      :clear => [
        "Shrouded Honchkrow: Heh... blame the Veil itself, little lantern-runner. Something beneath Fernveil is drinking the Heart-Root dry!",
        "Purple Kecleon hops back onto his stall with a grateful bow. Your Partner hides their brass compass, suddenly quiet.",
        "PROMOTED TO C-RANK SCOUT! Kecleon's rare stock & C-Rank Bounties unlocked!"
      ],
      :reward_poke => 1200, :reward_items => [[:HEARTSCALE, 3], [:RED_SHARD, 2], [:BLUE_SHARD, 2]]
    },
    {
      :rank => :B, :rank_idx => 3, :min_badges => 9, :theme => :BAMBOO_PEAK,
      :floors => 15, :waypoint => 9,
      :title => "B-Rank: The Exiled Seventh",
      :dungeon_name => "Moonlit Bamboo Peak",
      :boss_name => "Six-Fang Weavile & Accelgor",
      :boss_specs => [
        { :species => :WEAVILE,  :name => "Six-Fang Weavile", :hp => 380, :atk => 36, :is_boss => true },
        { :species => :SNEASEL,  :name => "Ridge Sneasel", :hp => 165, :atk => 26 },
        { :species => :NINJASK,  :name => "Shadow Ninjask", :hp => 165, :atk => 26 }
      ],
      :intro => [
        "Elder Shiftry: The exiled Six-Fang stole the Scroll of Dew and climbed Moonlit Bamboo Peak—fifteen floors up.",
        "Audino: I've set up a Relay Camp at 9F so you can rest your HP and PP before the final six-floor climb!"
      ],
      :clear => [
        "Weavile: Read the second half of the Scroll, old man! Your sworn brother didn't betray Fernveil—he tried to stop the Veil from erasing us!",
        "Elder Shiftry closes his eyes in silence... then unties the crimson cord sealing the second half of the Scroll of Dew.",
        "PROMOTED TO B-RANK CHUNIN! Audino Relay & B-Rank Bounties unlocked!"
      ],
      :reward_poke => 2500, :reward_items => [[:HEARTSCALE, 4], [:GREEN_SHARD, 3], [:YELLOW_SHARD, 3]]
    },
    {
      :rank => :A, :rank_idx => 4, :min_badges => 13, :theme => :CRYSTAL_ABYSS,
      :floors => 18, :waypoint => 10,
      :title => "A-Rank: The Root That Remembers",
      :dungeon_name => "Crystal Root Abyss",
      :boss_name => "Corrupted Scolipede & Drapion",
      :boss_specs => [
        { :species => :SCOLIPEDE, :name => "Corrupted Scolipede", :hp => 460, :atk => 42, :is_boss => true },
        { :species => :DRAPION,   :name => "Abyss Drapion", :hp => 360, :atk => 36, :is_boss => true }
      ],
      :intro => [
        "Ninjask: Red prism-light is bleeding straight through Velmora's bedrock into the Heart-Root—eighteen floors down!",
        "Elder Shiftry: Every Pokémon in Fernveil will hold the perimeter. Reach 10F's Audino Relay, then purify the Abyss!"
      ],
      :clear => [
        "The corrupted shard shatters into clear emerald dew. The Heart-Root breathes steady again—yet the Veil trembles.",
        "Elder Shiftry: I must tell you the truth at last. Opening the Sanctum will return your human form—and sever you from this side of the mist.",
        "Your Partner stares at the ground, gripping their scarf tight. \"...Then let's climb together one last time.\"",
        "PROMOTED TO A-RANK JONIN! S-Rank Sanctum prepares for Act V!"
      ],
      :reward_poke => 4500, :reward_items => [[:HEARTSCALE, 5], [:PPUP, 2]]
    },
    {
      :rank => :S, :rank_idx => 5, :min_badges => 17, :theme => :LEAF_SANCTUM,
      :floors => 22, :waypoint => 12,
      :title => "S-Rank Finale: Beyond the Canopy",
      :dungeon_name => "Sanctum of a Thousand Leaves",
      :boss_name => "Forest Guardian Zarude & Shadow-Spirit Mega Greninja",
      :midboss_specs => [
        { :species => :SHIFTRY, :name => "Elder Shiftry", :hp => 480, :atk => 42, :is_boss => true }
      ],
      :boss_specs => [
        { :species => :ZARUDE,   :name => "Guardian Zarude", :hp => 560, :atk => 48, :is_boss => true },
        { :species => :GRENINJA, :name => "Shadow-Spirit Greninja", :hp => 520, :atk => 48, :is_boss => true }
      ],
      :intro => [
        "Every lantern in Fernveil burns gold as Chatot, Spinda, Audino, Ninjask, and Twin Kecleon line the trail to the Sanctum.",
        "Elder Shiftry: Twenty-two floors to the Heart of the Canopy. At 12F, I will test your bond myself before you face the Twin Guardians at 22F!"
      ],
      :clear => [
        "Forest Guardian Zarude bows his vine-crowned head; beside him, Shadow-Spirit Mega Greninja lowers his water-blade with a quiet nod to Shiftry.",
        "The Veil of Leaves ceases to be a wall—it blooms into a living doorway open to wearers of the Leaf Crown!",
        "At the Veil-Gate, your Partner braces for goodbye... then leaps straight through the emerald mist into Velmora right beside you!",
        "S-RANK LEAF CROWN EARNED! Your Quiz Hero & Baby Ninja Partner have permanently joined your team!"
      ],
      :reward_poke => 10000, :reward_items => [[:HEARTSCALE, 8], [:PPMAX, 2]]
    }
  ].freeze

  module_function

  def next_main_mission
    idx = state[:main_stage].to_i
    return MAIN_MISSIONS[idx] if idx < MAIN_MISSIONS.length
    nil
  end

  def grant_real_rewards(items_list)
    return if !$bag || !items_list
    items_list.each do |item_sym, qty|
      $bag.add(item_sym, qty) if defined?(GameData::Item) && GameData::Item.exists?(item_sym)
    end
  end

  # Launches the current Naruto-style Rank Main Mission (or Endless Leaf Spire after S-Rank!)
  def talk_elder_shiftry!
    return if !enter_fernveil!
    m = next_main_mission
    if !m
      pbMessage(_INTL("Elder Shiftry: Wear the Leaf Crown with pride, shinobi! The 30F Endless Leaf Spire awaits whenever you wish to test your squad!"))
      if pbConfirmMessage(_INTL("Enter the 30F Endless Leaf Spire?"))
        sc = DungeonScene.new(theme_id: :LEAF_SANCTUM, start_floor: 1, total_floors: 30, waypoint_floor: 15, title: "Endless Leaf Spire")
        res = sc.run
        if res == :cleared
          state[:endless_best] = 30
          grant_real_rewards([[:HEARTSCALE, 5], [:PPUP, 1]])
          pbMessage(_INTL("Elder Shiftry: All thirty floors conquered! Take these Heart Scales and PP Up!"))
        end
      end
      return
    end

    if badge_count < m[:min_badges]
      pbMessage(_INTL("Elder Shiftry: {1} requires {2} Velmora Badges (current Act Cap: Lv. {3}). Take repeatable Bounties from Chatot in the meantime!",
                      m[:title], m[:min_badges], act_level_cap))
      return
    end

    m[:intro].each { |line| pbMessage(_INTL(line)) }
    return if !pbConfirmMessage(_INTL("Depart for {1} ({2}F)?", m[:dungeon_name], m[:floors]))

    wp_cb = proc do |fl_num|
      if m[:rank] == :S && fl_num == 12 && m[:midboss_specs]
        pbMessage(_INTL("12F Sanctum Terrace — Elder Shiftry steps into the clearing with a proud grin!"))
        pbMessage(_INTL("Elder Shiftry: Show me everything Fernveil taught you!"))
        mid = DungeonScene.new(
          theme_id: m[:theme], start_floor: 12, total_floors: 22,
          title: "12F Mid-Boss: Elder Shiftry", boss_specs: m[:midboss_specs]
        )
        mres = mid.run
        if mres != :cleared
          next :escape
        end
        PrismfallPMD.heal_rentals!
        pbMessage(_INTL("Elder Shiftry: Ha! Well fought, young shinobi! Audino Relay restored all HP & PP for the final 10 floors!"))
      else
        pbMessage(_INTL("Audino Relay Camp ({1}F): Full HP & PP restored! Ready for the deeper floors?", fl_num))
      end
      pbConfirmMessage(_INTL("Press onward? (No = warp safely back to Fernveil)")) ? :continue : :escape
    end

    sc = DungeonScene.new(
      theme_id: m[:theme], start_floor: 1, total_floors: m[:floors],
      waypoint_floor: m[:waypoint], title: m[:dungeon_name], on_waypoint: wp_cb
    )
    res = sc.run
    if res == :cleared && m[:boss_specs]
      pbMessage(_INTL("BOSS CHAMBER — {1}!", m[:boss_name]))
      boss_sc = DungeonScene.new(
        theme_id: m[:theme], start_floor: m[:floors], total_floors: m[:floors],
        title: m[:boss_name], boss_specs: m[:boss_specs]
      )
      res = boss_sc.run
    end
    if res == :cleared
      m[:clear].each { |line| pbMessage(_INTL(line)) }
      state[:main_stage] = state[:main_stage].to_i + 1
      state[:rank] = [rank_index, m[:rank_idx]].max
      state[:cleared_ranks] |= [m[:rank]]
      state[:poke] += m[:reward_poke]
      grant_real_rewards(m[:reward_items])
      graduate_rentals! if m[:rank] == :S
    elsif res == :escaped
      pbMessage(_INTL("Returned safely to Fernveil via Escape Orb with all EXP and Poké intact!"))
    elsif res == :fainted
      pbMessage(_INTL("Audino carried your team back to the Healing Lodge. Half your unbanked Poké was lost in the mist."))
    end
  end

  # Chatot's Rank-Tiered Repeatable Rescue & Fight Bounty Board (5F-20F)!
  def open_bounty_board!
    return if !enter_fernveil!
    r = [rank_index, 1].max
    bounties = [
      { :name => "D-Rank Rescue: Lost Seedot (5F Bramble Hollow)",   :theme => :BRAMBLE_HOLLOW, :floors => 5,  :min_r => 1, :items => [[:HEARTSCALE, 1], [:ORANBERRY, 4]],  :poke => 300 },
      { :name => "C-Rank Fight: Marsh Outlaw (8F Cedar Marsh)",      :theme => :CEDAR_MARSH,    :floors => 8,  :min_r => 2, :items => [[:HEARTSCALE, 2], [:RED_SHARD, 2]],  :poke => 650 },
      { :name => "B-Rank Rescue: Ridge Scout (10F Bamboo Peak)",     :theme => :BAMBOO_PEAK,    :floors => 10, :min_r => 3, :items => [[:HEARTSCALE, 2], [:BLUE_SHARD, 2]], :poke => 1100 },
      { :name => "A-Rank Outlaw: Crystal Stalker (12F Abyss)",       :theme => :CRYSTAL_ABYSS,  :floors => 12, :min_r => 4, :items => [[:HEARTSCALE, 3], [:GREEN_SHARD, 3]],:poke => 1800 },
      { :name => "S-Rank Elite: Sanctum Trial (15F Leaf Sanctum)",   :theme => :LEAF_SANCTUM,   :floors => 15, :min_r => 5, :items => [[:HEARTSCALE, 4], [:PPUP, 1]],       :poke => 3000 }
    ].select { |b| r >= b[:min_r] }

    opts = bounties.map { |b| b[:name] } + ["Never mind"]
    pick = pbMessage(_INTL("Chatot's Bounty Board ({1} · Act Cap Lv.{2}):", rank_name, act_level_cap), opts, opts.length)
    return if pick < 0 || pick >= bounties.length
    b = bounties[pick]
    sc = DungeonScene.new(theme_id: b[:theme], start_floor: 1, total_floors: b[:floors],
                          waypoint_floor: (b[:floors] >= 12 ? b[:floors] / 2 : nil), title: b[:name])
    res = sc.run
    if res == :cleared
      state[:bounties_done] += 1
      state[:poke] += b[:poke]
      grant_real_rewards(b[:items])
      pbMessage(_INTL("Chatot: Squawk! Bounty cleared! Earned {1}P and rewards (plus Act-capped Rental EXP)!", b[:poke]))
    elsif res == :escaped
      pbMessage(_INTL("Escaped safely to Fernveil!"))
    elsif res == :fainted
      pbMessage(_INTL("Audino rescued your team! Unbanked Poké was halved."))
    end
  end
end

# Clean script shortcuts callable from Fernveil map events
def pf_pmd_enter;        PrismfallPMD.enter_fernveil!;        end
def pf_pmd_exit;         PrismfallPMD.exit_fernveil!;         end
def pf_pmd_shiftry;      PrismfallPMD.talk_elder_shiftry!;    end
def pf_pmd_board;        PrismfallPMD.open_bounty_board!;     end
def pf_pmd_heal;         PrismfallPMD.heal_rentals!;          end
