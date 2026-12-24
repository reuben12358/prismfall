#===============================================================================
# Prismfall - what a new save can set by playing: map flags, choices, carried things (Claude, 2026-12-24)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/new_story_settable.rb     prints one line: SETTABLE a b c ...
# run_new_story_text.rb asks this before it boots. A condition that reads one of these names can go either way on a
# new save, so the text check reads both sides of it; one that reads a name nothing live sets stays as it stands (off).
# Cocoonfall Hollow's way home had a line about Kestrel behind pf_choice(:ch2_matriarch) == :soothe, and the check
# only ever read the other side.
# The rules for "live" are run_new_story_reach.rb's own (its first half is run here): the page can show on a new save,
# and the branch isn't an old save's.
#===============================================================================
HEAD = File.read(File.join(__dir__, "run_new_story_reach.rb"), encoding: "utf-8")
eval(HEAD[0...HEAD.index("#--- ROOMS")].gsub("__dir__", File.expand_path(__dir__).inspect) + "\n$reach_maps = maps\n", TOPLEVEL_BINDING, "reach_head")
SETS = /pfm_set\(\s*:(\w+)|pfm_inc\w*\(\s*:(\w+)|pfm_item\(\s*:(\w+)|pf_mega_stone\(\s*:(\w+)|pf_choose\(\s*:(\w+)|Choices\.make\(\s*:(\w+)|pbReceiveItem\(\s*:(\w+)|pbItemBall\(\s*:(\w+)|bag\.add\(\s*:(\w+)/
set = {}
$reach_maps.each do |id, evs|
  next if SHUT.key?(id)
  evs.each { |e| e.pages.each { |p| next if !page?(p); each_op(p.ops) { |k, a| a.to_s.scan(SETS) { |m| set[m.compact[0]] = true } if k == :script } } }
end
# the Trials' quests set flags and choices from their scenes too
Dir[File.expand_path("../../plugins/Prismfall Trials/1*.rb", __dir__)].each do |f|
  File.read(f, encoding: "utf-8").scan(/:(?:choose|set_flag|flag)\s*=>\s*\[?:(\w+)|pf_choose\(\s*:(\w+)|pfm_set\(\s*:(\w+)/) { |m| set[m.compact[0]] = true }
end
puts "SETTABLE #{set.keys.sort.join(' ')}"
