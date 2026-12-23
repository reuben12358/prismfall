#===============================================================================
# Prismfall - who a history meets at the Festival, and why (Claude, 2026-12-23; design/FESTIVAL_WEB.md, Core 082-084)
#   PRISM_RUN_DIR=<private run copy> ruby tools/audit/festival_web.rb                 four worked examples
#   ... ruby tools/audit/festival_web.rb ch1=deal moths=them lumen=hold_square mirefen=strike bridge=cover siege=juno standoff=astrid
#           kyogre=sea air=spare throne=harlan [split=save_frostwick] [vex=lumen,skyreach] [did=sq_bone_carters_banner_done,...]
#           [won=sigrun,nyx] [lost=anja] [met=ilsa,ysolde] [roman=won]         one history (what's left out: the first answer, nothing else done)
#   ... ruby tools/audit/festival_web.rb --measure                                  the numbers, over every history
#===============================================================================
load File.join(__dir__, "..", "harness", "boot.rb")
load File.expand_path("../../maps_out/Plugins/Prismfall Maps/006_MapStory.rb", __dir__) if !respond_to?(:pfm_set, true)
load File.join(__dir__, "..", "harness", "festival_histories.rb")
H = Histories
W = Prismfall::FestivalWeb
SHORT = { "ch1" => :ch1_tide_stone, "moths" => :ch2_moths, "lumen" => :ch4_lumen_split, "mirefen" => :ch6_mirefen_strike, "bridge" => :ch8_reids_bridge, "siege" => :ch9_siege,
          "standoff" => :ch10_standoff, "split" => :ch10_mila_split, "kyogre" => :ch10_kyogre, "air" => :ch11_broadcast, "throne" => :ch12_throne }.freeze
def plain(t); return t.sub(/\A\\pf\[.*?\]/, "").gsub("\\PN", "Player"); end
def nm(w); return W.short(w); end

def show(title, h, a)
  H.hold(h, a)
  d = W.make
  Prismfall.state.narrative[:festival_web] = d
  f = W.feelings
  puts "", title, "  answers: #{h.map { |k, v| "#{SHORT.key(k)}=#{v}" }.join(' ')}"
  took = (a[:vex] || {}).select { |_k, v| v == :took }.keys.map { |k| k.to_s.sub("vex_", "") }
  extra = (a[:flags] || {}).select { |_k, v| v }.keys + (a[:early] || {}).compact.map { |k, v| "#{k}:#{v}" } + (a[:met] || {}).select { |_k, v| v }.keys.map { |k| "met #{k}" }
  puts "  Vex: #{took.empty? ? 'nothing' : "took #{took.join(', ')}"}#{extra.empty? ? '' : "; also: #{extra.join(', ')}"}; Roman #{H.held[:ch15_roman_deal] == :clean ? 'kept his hands clean' : "took Orin's chair"}"
  puts "  so: #{Prismfall::Beliefs.score.map { |k, v| "#{k} #{v}" }.join(', ')} -> #{d[:lead]}, and it should be #{nm(W.should)}"
  puts "  the field: #{d[:seeds].map { |w| "#{nm(w)} #{d[:want][w]}" }.join(', ')}"
  d[:foes].each_with_index do |w, i|
    y = d[:why][w]
    puts "  #{['Last sixteen', 'Quarterfinal', 'Semifinal', 'Final'][i]}: #{nm(w).upcase}" + (W.beaten_by(w, i + 1) ? " (put out #{nm(W.beaten_by(w, i + 1))})" : "") + " [#{y ? "#{y[:tone]}: #{y[:deed]}#{y[:via] ? ", from #{nm(y[:via])}" : ''}" : 'nothing'}]"
    W.opening(w).each { |t| puts "      #{plain(t)}" }
    why = f[w][:why].sort_by { |_id, n| -n }.first(5).map { |id, n| v = W.pulls[id][w]; "#{id} #{'%.1f' % n} #{W.tone(id, w)}#{v[:via] ? " (via #{nm(v[:via])})" : ''}" }
    puts "      what pushed them: #{why.join('; ')}"
  end
  puts "  elsewhere: " + (1..3).map { |r| d[:beat][r].map { |x, y| "#{nm(x)} beat #{nm(y)}" }.join(", ") }.join(" / ")
end

if ARGV.include?("--measure")
  puts H.report(H.measure)
elsif ARGV.any? { |x| x.include?("=") }
  g = ARGV.grep(/=/).map { |x| x.split("=", 2) }.to_h
  h = H::MAIN.to_h { |k| [k, (g[SHORT.key(k)] || H::KEYS[k][:values][0]).to_sym] }
  h[:ch10_mila_split] = (h[:ch8_reids_bridge] == :cover) ? :reid_returns : (h[:ch10_mila_split] == :reid_returns ? :save_frostwick : h[:ch10_mila_split])
  bad = h.reject { |k, v| H::KEYS[k][:values].include?(v) }
  abort "no such answer: #{bad.map { |k, v| "#{SHORT.key(k)}=#{v} (#{H::KEYS[k][:values].join(', ')})" }.join('; ')}" if !bad.empty?
  list = lambda { |k| (g[k] || "").split(",").map(&:to_sym) }
  a = { :vex => H::VEX.to_h { |k| [k, list.("vex").include?(k.to_s.sub("vex_", "").to_sym) ? :took : :left] }, :flags => list.("did").to_h { |k| [k, true] },
        :early => list.("won").to_h { |k| [k, :won] }.merge(list.("lost").to_h { |k| [k, :lost] }), :met => list.("met").to_h { |k| [k, true] }, :beat_roman => g["roman"] == "won" }
  H.standing_in { show("Your history", h, a) }
else
  none = H::VEX.to_h { |k| [k, :left] }
  ex = lambda { |vs| H::MAIN.zip(vs).to_h }
  H.standing_in do
    show("1. Looks after everybody, and lied for Reid", ex.(%i[deal them hold_square third_road cover gates mediate reid_returns sea spare harlan]),
         :vex => none, :flags => %i[sq12_moth_nests_done sq_bone_carters_banner_done].to_h { |k| [k, true] })
    show("2. Does the sums, every time", ex.(%i[turned_in proof rush_vault convoy turn_in vault hollis stop_solis sleep all plate]), :vex => none, :beat_roman => true)
    show("3. The second again, with one answer changed: covered for Reid on the bridge", ex.(%i[turned_in proof rush_vault convoy cover vault hollis reid_returns sleep all plate]), :vex => none, :beat_roman => true)
    show("4. Leaves it to the people who live there", ex.(%i[deal tamsin hold_square strike let_cross juno astrid save_frostwick stay mila zygarde]),
         :vex => none, :flags => { :sq_bone_carters_banner_done => true }, :early => { :nyx => :won })
  end
end
