#===============================================================================
# The roads not taken (Core 100, Claude 2026-12-27; Gemini's ruling 9 in REVIEW 71): the page after the epilogue.
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_roads.rb
# The road is every question the story asked, in order; its end is the ending you reached; the others are "???" unless you have
# reached them; and nothing on it says what an answer was worth.
#===============================================================================
load File.join(__dir__, "boot.rb")
load File.expand_path("../../maps_out/Plugins/Prismfall Maps/006_MapStory.rb", __dir__) if !respond_to?(:pfm_set, true)      # pfm?, pfm_set
$checks = 0
$fails = []
def check(name, ok, more = "")
  $checks += 1
  $fails << name if !ok
  puts "#{ok ? "PASS" : "FAIL"}  #{name}#{ok ? "" : "  -- #{more}"}"
end

R = Prismfall::Roads
Harness.new_game_state
$prismfall = Prismfall::SaveState.new if defined?(Prismfall::SaveState)
Prismfall::Reboot.act1 = true
def save(ending, said)
  Prismfall::Narrative.store[:choices].clear
  said.each { |k, v| Prismfall::Narrative.store[:choices][k] = v }
  Prismfall.state.narrative[:ending] = ending
  pfm_set(:sq_bone_carters_banner_done, false)
end
PEOPLE = { :ch1_tide_stone => :turned_in, :tessa_ch2 => :ledger, :ch2_moths => :them, :ch4_lumen_split => :hold_square, :ch6_mirefen_strike => :third_road, :ch8_reids_bridge => :turn_in, :ch9_siege => :gates, :ch10_standoff => :mediate,
           :ch10_mila_split => :save_frostwick, :ch10_kyogre => :sea, :ch11_broadcast => :spare, :ch12_throne => :harlan, :ch12_ruin_ponr => :canon, :ch14_gate_order => :warn_gravenmoor, :ch18_front => :hold_line, :ch18_fire => :people, :ch20_seat => :refuse }.freeze
SUMS = PEOPLE.merge(:ch2_moths => :proof, :ch4_lumen_split => :rush_vault, :ch6_mirefen_strike => :convoy, :ch9_siege => :vault, :ch10_standoff => :hollis, :ch10_mila_split => :stop_solis, :ch10_kyogre => :sleep, :ch11_broadcast => :all, :ch14_gate_order => :seal_quiet, :ch18_fire => :sums).freeze
LAND = PEOPLE.merge(:ch1_tide_stone => :deal, :ch2_moths => :tamsin, :ch6_mirefen_strike => :strike, :ch8_reids_bridge => :let_cross, :ch9_siege => :juno, :ch10_kyogre => :stay, :ch11_broadcast => :mila, :ch12_throne => :zygarde, :ch14_gate_order => :broadcast_mila, :ch18_fire => :land).freeze
RUIN = SUMS.merge(:ch12_throne => :plate, :ch12_ruin_ponr => :ruin).tap { |h| h.delete(:ch14_gate_order); h.delete(:ch18_front); h.delete(:ch18_fire); h.delete(:ch20_seat) }.freeze

begin
  keys = R::FORKS.map(&:first)
  reg = Prismfall::Narrative::CHOICES
  check("every fork is a question the game asks", keys.all? { |k| reg.key?(k) }, (keys - reg.keys).inspect)
  asked = Prismfall::Reboot::CHOICES.keys | Prismfall::Beliefs::WEIGHTS.keys
  check("every question the story asks is on the road (but Orin's seat, which only ends it, and Roman's deal, which nobody asks)",
        (asked - keys).sort == %i[ch15_roman_deal ch20_seat], (asked - keys).inspect)
  chapters = R::FORKS.map { |f| f[1] }
  check("in the order they come", chapters == chapters.sort)
  check("and each says which chapter its choice is in", R::FORKS.all? { |k, ch, _n| k.to_s[/\Ach(\d+)_/, 1].nil? || k.to_s[/\Ach(\d+)_/, 1].to_i == ch })
  check("four ends, and they're this story's", R::ENDS.keys.sort == Prismfall::Reboot::ENDINGS.keys.sort)

  save(nil, PEOPLE)
  check("nothing to see before the story is over", !R.finished? && R.show == false)
  save(:END_RB_SEVEN_HEARTHS, PEOPLE)
  check("sixteen questions; the stands aren't one of them if they were never asked", R.path.length == 16 && R.forks.none? { |f| f[:key] == :ch20_door }, R.path.length.inspect)
  pfm_set(:sq_bone_carters_banner_done); Prismfall::Narrative.store[:choices][:ch20_door] = :alone
  check("  and they are if they were", R.forks.last[:key] == :ch20_door && R.forks.last[:others] == [:together])
  save(:END_RB_SEVEN_HEARTHS, PEOPLE)
  f = R.forks.find { |x| x[:key] == :ch10_mila_split }
  check("Frostwick had two answers, not the three old saves have", f[:took] == :save_frostwick && f[:others] == [:stop_solis], f.inspect)
  Prismfall::Narrative.store[:choices][:ch10_mila_split] = :reid_returns
  f = R.forks.find { |x| x[:key] == :ch10_mila_split }
  check("  and an old save that has the third keeps it", f[:took] == :reid_returns && f[:others].sort == %i[save_frostwick stop_solis], f.inspect)

  last = lambda { |ending, said| save(ending, said); R.path.last[2] }
  p, s, l, r = last.call(:END_RB_SEVEN_HEARTHS, PEOPLE), last.call(:END_RB_QUIET_VIGIL, SUMS), last.call(:END_RB_OPEN_SKY, LAND), last.call(:END_RB_HOLLOW_JEWEL, RUIN)
  check("the road goes up for the land, down for the sums, and stays between for the people", l < p && p < s && l < 0.6 && s > 1.4 && (0.6..1.4).cover?(p), [l, p, s].map { |x| x.round(2) }.inspect)
  check("and Ruin's goes under all of them, from the Throne on", r == 3.0 && R.path.reject { |x| x[0][:key] == :ch12_ruin_ponr }.all? { |x| x[2] <= 2.0 }, r.inspect)
  save(:END_RB_SEVEN_HEARTHS, PEOPLE)
  fork = R.path.find { |x| x[0][:key] == :ch12_ruin_ponr }
  check("everybody else sees that it was there", fork[2] <= 2.0 && fork[3] == [3.0], fork.inspect)
  check("every answer you didn't give leaves the road", R.path.all? { |fk, _b, _a, alts| alts.length == fk[:others].length && !alts.empty? })

  # draw it for real: everything it writes, on four saves
  $drawn = []
  Object.send(:define_method, :pbDrawTextPositions) { |_b, list| $drawn.concat(list.map { |x| x[0].to_s }) }
  Prismfall::Ledger.define_singleton_method(:ending_seen?) { |id| id == :END_RB_OPEN_SKY }
  hold = nil
  kept = %i[trigger? repeat? update].to_h { |m| [m, Input.method(m)] }
  look = lambda do |ending, said, right|
    save(ending, said)
    $drawn.clear
    n = 0
    Input.define_singleton_method(:update) { n += 1 }
    Input.define_singleton_method(:repeat?) { |b| b == Input::RIGHT && n > 200 && n <= 200 + right }
    Input.define_singleton_method(:trigger?) { |b| b == Input::BACK && n > 240 }
    [R.show, n, $drawn.dup]
  end
  begin
    ok, frames, words = look.call(:END_RB_SEVEN_HEARTHS, PEOPLE, 18)
    check("it opens, draws itself and closes", ok == true && frames.between?(200, 400), [ok, frames].inspect)
    check("your ending has its name, one you've reached before has its name, and the others don't", words.include?("The Seven Hearths") && words.include?("The Open Sky") && !words.include?("The Quiet Vigil") && !words.include?("The Hollow Jewel") && words.count("???") == 2, words.uniq.inspect)
    check("looking back names every question, and goes round", R.forks.all? { |x| words.include?(x[:name]) } && words.count(R::FORKS[0][2]) >= 2)
    values = PEOPLE.values.map(&:to_s) + Prismfall::Beliefs::ALL.map(&:to_s)
    check("nothing says what an answer was, or was worth", words.none? { |w| values.include?(w.downcase) }, words.inspect)
    check("and nothing on it is too long for its place", R::FORKS.all? { |x| x[2].length <= 34 } && Prismfall::Reboot::ENDINGS.values.all? { |d| d[:name].length <= 18 })
    [[:END_RB_QUIET_VIGIL, SUMS], [:END_RB_OPEN_SKY, LAND], [:END_RB_HOLLOW_JEWEL, RUIN], [:END_RB_OPEN_SKY, {}]].each do |e, said|
      check("  #{e}#{said.empty? ? ', a save that was never asked anything' : ''}: it draws", look.call(e, said, 3)[0] == true)
    end
  ensure
    kept.each { |m, orig| Input.define_singleton_method(m) { |*a| orig.call(*a) } }
  end

  puts "== the credits, before it (Core 102)"
  CR = Prismfall::CreditsRoll
  rows, length = CR.rows
  check("every line under the one before it", rows.each_cons(2).all? { |a, b| b[2] - a[2] >= CR::LINE } && length > rows.last[2], length.inspect)
  check("about a minute, if you leave it alone (#{CR.seconds.round} seconds)", CR.seconds.between?(40, 90))
  check("nothing on it too long for the screen", rows.all? { |k, t, _y| t.length <= (k == :head ? 34 : 50) }, rows.max_by { |r| r[1].length }.inspect)
  $player.party.replace([Pokemon.new(:GARCHOMP, 90), Pokemon.new(:MIMIKYU, 90)])
  Object.send(:alias_method, :__was_resolve, :pbResolveBitmap)
  Object.send(:define_method, :pbResolveBitmap) { |x| x }
  save(:END_RB_OPEN_SKY, LAND)
  canon = CR.walkers
  save(:END_RB_HOLLOW_JEWEL, RUIN)
  ruin = CR.walkers
  check("your party walks behind you; after the Hollow Jewel nobody does", canon.last(2) == ["Followers/GARCHOMP", "Followers/MIMIKYU"] && canon.length == 3 && ruin == canon.first(1) && ruin.none? { |f| f.start_with?("Followers") }, [canon, ruin].inspect)
  kept = %i[trigger? press?].to_h { |m| [m, Input.method(m)] }
  clock = System.method(:uptime)
  walked = CR.method(:walkers)
  begin
    t = 0.0
    System.define_singleton_method(:uptime) { t += 0.05 }
    CR.define_singleton_method(:walkers) { [] }                          # no graphics here to load
    Input.define_singleton_method(:press?) { |_b| false }
    Input.define_singleton_method(:trigger?) { |_b| false }
    $drawn.clear
    ok = CR.show
    whole = t
    check("it rolls from the first line to the last, thanks you, and closes", ok == true && rows.all? { |_k, x, _y| $drawn.include?(x) } && $drawn.include?(CR::LAST) && whole.between?(CR.seconds - 5, CR.seconds + 15), [whole, CR.seconds, (rows.map { |r| r[1] } - $drawn).first(3)].inspect)
    t = 0.0
    Input.define_singleton_method(:press?) { |b| b == Input::USE }
    CR.show
    check("  quicker with USE held", t < whole / 3, t.inspect)
    t = 0.0
    $drawn.clear
    Input.define_singleton_method(:trigger?) { |b| b == Input::BACK && t > 4 }
    CR.show
    check("  and BACK ends it", t < 6 && !$drawn.include?(CR::LAST), t.inspect)
  ensure
    kept.each { |m, orig| Input.define_singleton_method(m) { |*a| orig.call(*a) } }
    System.define_singleton_method(:uptime) { clock.call }
    CR.define_singleton_method(:walkers) { walked.call }
    Object.send(:alias_method, :pbResolveBitmap, :__was_resolve)
  end
rescue => e
  check("the test ran to the end", false, "#{e.class}: #{e.message} #{e.backtrace.first(4).join(' | ')}")
end
puts "\n#{$fails.empty? ? "ALL PASSED (#{$checks} checks)" : "#{$fails.length} of #{$checks} FAILED: #{$fails.join(' | ')}"}"
exit($fails.empty? ? 0 : 1)
