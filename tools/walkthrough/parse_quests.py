#!/usr/bin/env python3
"""Extract all live Trials quests directly from plugins/Prismfall Trials/*.rb via Ruby to quests.json."""
import collections
import json
import subprocess
from paths import repo, tmp

RUBY_DUMP = r'''
require "json"
root   = ARGV[0]
plugin = File.join(root, "plugins", "Prismfall Trials")

def _INTL(s, *args)
  s = s.to_s.dup
  args.each_with_index { |a, i| s.gsub!("{#{i + 1}}", a.to_s) }
  s
end

module Prismfall
  module Trials
    def self.warn(msg); end
    module BadgeTiers; RUMOURS = {}; end
  end
end

["001_Trials_Config.rb", "003_Trials_Registry.rb"].each { |f| load File.join(plugin, f) }
module Prismfall; module Trials; SPEAKERS = {} unless const_defined?(:SPEAKERS); end; end
Dir.children(plugin).sort.select { |f| f =~ /\A1\d\d_.*\.rb\z/ }.each { |f| load File.join(plugin, f) }

TR = Prismfall::Trials
EM = Prismfall::EventMons

def mon_desc(id)
  d = EM.get(id)
  return id.to_s unless d
  sp = d[:species].to_s
  lv = d[:level].is_a?(Hash) ? (d[:level][:STANDARD] || d[:level][:default]) : d[:level]
  out = { "id" => id.to_s, "species" => sp, "form" => d[:form], "level" => lv,
          "ability" => d[:ability]&.to_s, "nickname" => d[:nickname], "kind" => d[:kind]&.to_s }
  out
end

def fmt_reward(r)
  return nil unless r.is_a?(Hash)
  {
    "items"   => (r[:items] || []).map { |i| [i[0].to_s, i[1] || 1] },
    "money"   => r[:money],
    "pokemon" => r[:pokemon] ? mon_desc(r[:pokemon]) : nil,
    "effects" => r[:effects],
    "text"    => r[:text]
  }
end

quests = TR.quest_ids.map do |id|
  q = TR.get(id)
  t = TR::TRIALS[q[:trial]] || {}
  {
    "id"         => id.to_s,
    "trial"      => q[:trial].to_s,
    "trial_name" => t[:name] || q[:trial].to_s,
    "kingdom"    => t[:kingdom] || "",
    "name"       => q[:title].to_s,
    "giver"      => q[:giver].to_s,
    "map"        => q[:map],
    "where"      => q[:where].to_s,
    "rank"       => q[:rank] || 1,
    "points"     => q[:points] || 1,
    "rec_level"  => q[:rec_level],
    "ch"         => q[:chapter].to_s,
    "unlock"     => q[:unlock].to_s,
    "requires"   => (q[:requires] || []).map(&:to_s),
    "what"       => q[:summary].to_s,
    "reward_raw" => fmt_reward(q[:reward]),
    "outcomes"   => (q[:outcomes] || {}).transform_keys(&:to_s).transform_values { |v| fmt_reward(v) },
    "touches"    => q[:touches].to_s,
    "tags"       => (q[:tags] || []).map(&:to_s),
    "stub"       => !!q[:stub],
    "hidden"     => !!q[:hidden],
    "status"     => q[:stub] ? "stub" : "wired"
  }
end

puts JSON.generate(quests)
'''


def main():
    raw = subprocess.check_output(['ruby', '-e', RUBY_DUMP, repo()], text=True)
    rows = json.loads(raw)
    json.dump(rows, open(tmp('quests.json'), 'w', encoding='utf-8'), indent=1)
    c = collections.Counter(r['ch'] for r in rows)
    stubs = sum(1 for r in rows if r['stub'])
    print('quests.json: total =', len(rows), 'stubs =', stubs,
          'by ch =', sorted(c.items(), key=lambda x: int(x[0]) if x[0].isdigit() else 99))


if __name__ == '__main__':
    main()
