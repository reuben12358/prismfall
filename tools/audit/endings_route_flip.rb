# Read-only audit for scratch/endings/AUDIT_HISTORIES.md: how often one changed answer changes the route.
# PRISM_RUN_DIR=<run copy> ruby tools/audit/endings_route_flip.rb
KIT = File.expand_path("../..", __dir__)
load File.join(KIT, "tools/harness/boot.rb")
load File.join(KIT, "maps_out/Plugins/Prismfall Maps/006_MapStory.rb") if !respond_to?(:pfm_set, true)
load File.join(KIT, "tools/harness/festival_histories.rb")
H = Histories; B = Prismfall::Beliefs
none = { :vex => H::VEX.to_h { |k| [k, :left] }, :flags => {}, :met => {}, :early => {}, :beat_roman => false }
out = []
H.standing_in do
  hist = H.all
  flip = Hash.new(0); n = hist.length; any = 0
  hist.each do |h|
    H.hold(h, none); l = B.lead; got = false
    H::MAIN.each do |k|
      vals = Prismfall::Narrative::CHOICES[k][:values] - [h[k]]
      next if k == :ch10_mila_split
      f = vals.any? { |v| g = h.merge(k => v); g[:ch10_mila_split] = :reid_returns if k == :ch8_reids_bridge && v == :cover; g[:ch10_mila_split] = :save_frostwick if k == :ch8_reids_bridge && h[k] == :cover; H.hold(g, none); B.lead != l }
      flip[k] += 1 if f; got ||= f
    end
    any += 1 if got
  end
  out << "one answer changed, route changes: in %.1f%% of histories at least one single answer does it" % (100.0 * any / n)
  H::MAIN.each { |k| next if k == :ch10_mila_split; out << "  %-20s %.1f%%" % [k, 100.0 * flip[k] / n] }
end
puts "AUDIT"; puts out
