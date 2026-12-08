#!/usr/bin/env python3
"""Extract all live EventMons from plugins/Prismfall Trials/*.rb via Ruby to eventmons.json."""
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

EM = Prismfall::EventMons

rows = EM.ids.map do |id|
  d = EM.get(id)
  lv = d[:level].is_a?(Hash) ? (d[:level][:STANDARD] || d[:level][:default]) : d[:level]
  {
    "id"       => id.to_s,
    "species"  => d[:species].to_s,
    "form"     => d[:form],
    "level"    => lv,
    "ability"  => d[:ability]&.to_s,
    "moves"    => (d[:moves] || []).map(&:to_s),
    "item"     => d[:item]&.to_s,
    "nickname" => d[:nickname],
    "kind"     => d[:kind].to_s,
    "ch"       => d[:chapter].to_s,
    "badges"   => d[:badges],
    "map"      => d[:map],
    "where"    => d[:where].to_s,
    "how"      => d[:how].to_s,
    "why"      => d[:why].to_s,
    "quest"    => d[:quest]&.to_s,
    "stub"     => !!d[:stub],
    "status"   => d[:stub] ? "stub" : "implemented"
  }
end

puts JSON.generate(rows)
'''


def main():
    raw = subprocess.check_output(['ruby', '-e', RUBY_DUMP, repo()], text=True)
    rows = json.loads(raw)
    json.dump(rows, open(tmp('eventmons.json'), 'w', encoding='utf-8'), indent=1)
    c = collections.Counter(r['ch'] for r in rows)
    stubs = sum(1 for r in rows if r['stub'])
    print('eventmons.json: total =', len(rows), 'stubs =', stubs,
          'by ch =', sorted(c.items(), key=lambda x: int(x[0]) if x[0].isdigit() else 99))


if __name__ == '__main__':
    main()
