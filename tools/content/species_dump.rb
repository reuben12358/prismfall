#===============================================================================
# Every species' line, types, base stat total and flags as the engine has them (for tools/content/plan_boxes.py).
#   PRISM_RUN_DIR=<private run copy> ruby tools/content/species_dump.rb > species.json
# The engine's own data, not the PBS text: the Gen 9 pack and Base Fixes 007 change some lines after compiling.
#===============================================================================
$stdout.sync = true
real_stdout = $stdout.dup
$stdout.reopen(File::NULL)
load File.join(__dir__, "..", "harness", "boot.rb")
require "json"
out = {}
GameData::Species.each_species do |sp|
  prev = sp.get_previous_species
  out[sp.species.to_s] = { "prev" => (prev == sp.species ? nil : prev.to_s),
                           "family" => sp.get_family_species.map(&:to_s),
                           "types" => sp.types.map(&:to_s), "bst" => sp.base_stats.values.sum,
                           "flags" => sp.flags.map(&:to_s) }
end
real_stdout.puts JSON.generate(out)
