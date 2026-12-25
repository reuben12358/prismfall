# Read-only audit for scratch/endings: every history through the three counts, the tipping point and the web.
# PRISM_RUN_DIR=<run copy> ruby tools/audit/endings_histories.rb   (numbers: scratch/endings/AUDIT_HISTORIES.md)
KIT = File.expand_path("../..", __dir__)
load File.join(KIT, "tools/harness/boot.rb")
load File.join(KIT, "maps_out/Plugins/Prismfall Maps/006_MapStory.rb") if !respond_to?(:pfm_set, true)
load File.join(KIT, "tools/harness/festival_histories.rb")
H = Histories; W = Prismfall::FestivalWeb; B = Prismfall::Beliefs; TP = Prismfall::Tipping
FIVE = { :ANJA => "Kyogre", :BASTIAN => "Groudon", :YSOLDE => "Giratina", :MAGNUS => "Zekrom", :SIGRUN => "Reshiram" }
ROUTE = { :people => "Mask", :sums => "Charter", :land => "Thaw" }
def pc(n, of); of == 0 ? "-" : "%.1f%%" % (100.0 * n / of); end
def good(f); f[:bond] + f[:respect] - f[:grudge]; end

none = { :vex => H::VEX.to_h { |k| [k, :left] }, :flags => {}, :met => {}, :early => {}, :beat_roman => false }
allw = { :vex => H::VEX.to_h { |k| [k, :left] }, :flags => H::FLAGS.to_h { |f| [f, true] }, :met => H::FACES.to_h { |f| [f, true] },
         :early => H::EARLY.to_h { |f| [f, :won] }, :beat_roman => true }
alll = allw.merge(:early => H::EARLY.to_h { |f| [f, :lost] })
PROFILES = { "does nothing off the road" => none, "does everything, wins the early fights" => allw, "does everything, loses them" => alll }

vex_sets = [:took, :left].repeated_permutation(H::VEX.length).map { |vs| H::VEX.zip(vs).to_h }
out = []
H.standing_in do
  hist = H.all
  out << "#{hist.length} histories (every answer to the eleven decisions a save can hold together; each counted once)"
  # --- routes ---
  lead = Hash.new(0); tie = Hash.new(0); margin = Hash.new { |h, k| h[k] = [] }; tipped_any = Hash.new(0); tipped_share = Hash.new(0.0)
  thaw = []
  hist.each do |h|
    H.hold(h, none)
    l = B.lead; s = B.score; lead[l] += 1
    top = s.values.sort
    tie[l] += 1 if top[-1] == top[-2]
    margin[l] << top[-1] - top[-2]
    n = vex_sets.count { |v| H.hold(h, none.merge(:vex => v)); TP.tipped? }
    tipped_any[l] += 1 if n > 0
    tipped_share[l] += n.to_f / vex_sets.length
    thaw << h if l == :land
  end
  out << ""; out << "ROUTE by the three counts (highest wins; ties go to the throne, then the latest answer):"
  B::ALL.each do |l|
    m = margin[l]
    out << "  %-8s %5d  %s   decided by a tie-break: %s   lead of 1-2 points: %s   lead of 6+: %s" %
           [ROUTE[l], lead[l], pc(lead[l], hist.length), pc(tie[l], lead[l]), pc(m.count { |x| x.between?(1, 2) }, lead[l]), pc(m.count { |x| x >= 6 }, lead[l])]
  end
  out << ""; out << "THE HOLLOW JEWEL can be offered (weight >= #{TP::TIP}) on:"
  B::ALL.each do |l|
    out << "  %-8s some set of Vex's five reaches it on %s of its histories; over every set of yes/no to the five: %s" %
           [ROUTE[l], pc(tipped_any[l], lead[l]), pc(tipped_share[l], lead[l])]
  end
  H.hold(hist[0], none)
  by_count = (0..5).map { |c| [c, hist.count { |h| v = H::VEX.each_with_index.to_h { |k, i| [k, i < c ? :took : :left] }; H.hold(h, none.merge(:vex => v)); TP.tipped? }] }
  out << "  by offers taken: " + by_count.map { |c, n| "#{c} taken -> #{pc(n, hist.length)}" }.join(", ")

  # --- the Thaw's five ---
  out << ""; out << "THE THAW (#{thaw.length} histories): would each of the five cross a desert on your word?"
  out << "  measure used: goodwill = bond + respect - grudge, from FestivalWeb.feelings (the draft names the web but no number; this is the plainest reading)"
  worst = {}
  PROFILES.each do |name, a|
    g = Hash.new { |x, k| x[k] = [] }; all5 = 0; counts = Hash.new(0); low = nil
    thaw.each do |h|
      H.hold(h, a)
      f = W.feelings
      gs = FIVE.keys.to_h { |w| [w, good(f[w])] }
      gs.each { |w, v| g[w] << v }
      n = gs.count { |_w, v| v > 0 }
      counts[n] += 1
      all5 += 1 if n == 5
      mn = gs.min_by { |_w, v| v }
      low = [mn[1], mn[0], h, f[mn[0]][:why].sort_by { |_d, x| -x }.first(6)] if low.nil? || mn[1] < low[0]
    end
    worst[name] = low
    out << ""; out << "  a player who #{name}:"
    FIVE.each do |w, old|
      a2 = g[w]
      out << "    %-8s (%-8s) warm in %s   lowest %+.1f  middle %+.1f  highest %+.1f" % [w.capitalize, old, pc(a2.count { |v| v > 0 }, a2.length), a2.min, a2.sort[a2.length / 2], a2.max]
    end
    out << "    all five warm with no band cut: #{pc(all5, thaw.length)}   by number warm: " + (0..5).map { |n| "#{n}: #{pc(counts[n], thaw.length)}" }.join("  ")
    out << "    coldest: %s at %+.1f, in the history %s" % [low[1].capitalize, low[0], low[2].map { |k, v| "#{k.to_s.sub(/\Ach\d+_/, '')}=#{v}" }.join(" ")]
    out << "      what they hold against or for you there: " + low[3].map { |d, x| "#{d} #{'%.1f' % x}" }.join(", ")
  end
  need = worst.values.map { |l| -l[0] }.max
  out << ""; out << "  so: if cutting a Warden's old one's band is worth more than %.1f goodwill, every Thaw history can still bring all five." % need
  # which single main answers most often leave somebody cold (does-nothing player)
  cold = Hash.new { |x, k| x[k] = Hash.new(0) }; tot = Hash.new(0)
  thaw.each do |h|
    H.hold(h, none); f = W.feelings
    h.each { |k, v| tot[[k, v]] += 1; FIVE.keys.each { |w| cold[w][[k, v]] += 1 if good(f[w]) <= 0 } }
  end
  out << ""; out << "  the answers that most often leave each one cold (does-nothing player; share of Thaw histories with that answer):"
  FIVE.keys.each do |w|
    top = cold[w].map { |kv, n| [kv, n.to_f / tot[kv]] }.sort_by { |_kv, r| -r }.first(4)
    out << "    %-8s %s" % [w.capitalize, top.map { |(k, v), r| "#{k.to_s.sub(/\Ach\d+_/, '')}=#{v} #{(100 * r).round}%" }.join(", ")]
  end
end
puts "AUDIT"; puts out
