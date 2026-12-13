#===============================================================================
# Prismfall - headless test of the sakuga NPC fights (Gemini's 025_SakugaCombatEngine.rb) and their staging
# (mapgen/layouts/story_sakuga.py)
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_sakuga.rb
# 1. Every asset the four scenes load resolves in the shipped game: character sheets, animation sheets, battler
#    sprites, BGM and SE (the repo's graphics/ and audio/, else the base project). A missing battler pack crashed
#    all four on a clean build once (REVIEW.md 2026-12-13, B1); this catches that class of break.
# 2. Each scene is staged once on its map at the moment its chapter script names, and the built gate opens only then.
#===============================================================================
load File.join(__dir__, "boot.rb")
RESULTS = []
def check(name, ok, detail = "")
  RESULTS << [name, ok ? true : false]
  puts "#{ok ? 'PASS' : 'FAIL'}  #{name}#{ok || detail.to_s.empty? ? '' : "  -- #{detail}"}"
end

REPO = File.expand_path("../..", __dir__)
BASE = ENV["PRISM_BASE"] || "/home/claude/ref/ebdx_renovation"
SRC  = File.read(File.join(REPO, "plugins", "Prismfall Cutscenes", "025_SakugaCombatEngine.rb"))
MANIFEST = File.read(File.join(REPO, "audio", "manifest.tsv")).lines.map { |l| l.split("\t") }
SCENES = {
  :CH01_KAITO_DOJO_SAKUGA     => [111, "sakuga_ch1_kaito",        nil],
  :CH05_VALEN_SPIRE_SAKUGA    => [195, "sakuga_ch5_valen",        ["CH5_STEP", 6]],
  :CH13_ILSA_VS_SIGRUN_SAKUGA => [343, "sakuga_ch13_ilsa_sigrun", ["CH13_STEP", 8]],
  :CH17_NYX_SAKUGA            => [433, "sakuga_ch17_nyx",         ["CH17_STEP", 3]]
}

def file_in?(rel, exts)
  [File.join(REPO, rel.sub(/\AGraphics/, "graphics")), File.join(BASE, rel)].any? do |stem|
    exts.any? { |e| File.exist?(stem + e) }
  end
end

def audio?(kind, name)
  return true if MANIFEST.any? { |r| r[1] == kind && r[2] == name }
  return true if File.exist?(File.join(REPO, "audio", "gemini_cc0", kind, name + ".ogg"))
  %w[.ogg .mid .wav .mp3].any? { |e| File.exist?(File.join(BASE, "Audio", kind, name + e)) }
end

# 1. assets
sheets = SRC.scan(/sheet:\s*"([^"]+)"/).flatten.uniq
missing = sheets.reject { |s| file_in?("Graphics/Characters/#{s}", [".png"]) || file_in?("Graphics/Animations/#{s}", [".png"]) }
check("all #{sheets.size} actor and effect sheets the scenes use exist", missing.empty?, missing.inspect)
anims = SRC.scan(/"(pf_(?:vfx|pose)_[a-z0-9_]+)"/).flatten.uniq
missing = anims.reject { |s| file_in?("Graphics/Animations/#{s}", [".png"]) }
check("all #{anims.size} pose and VFX sheets exist", missing.empty?, missing.inspect)
bgm = SRC.scan(/play_bgm\("([^"]+)"/).flatten.uniq
missing = bgm.reject { |b| audio?("BGM", b) }
check("all #{bgm.size} BGM tracks exist: #{bgm.join(', ')}", missing.empty?, missing.inspect)
se = SRC.scan(/play_se\("([^"#]+)"/).flatten.uniq
missing = se.reject { |s| audio?("SE", s) }
check("all #{se.size} sound effects exist", missing.empty?, missing.inspect)
# install_audio.py keeps the first row of a name and skips the rest, so a second row
# with the same folder/name never ships (v13: the old Kestrel .mid hid the new ogg)
dups = MANIFEST.drop(1).reject { |r| r[3].to_s.start_with?("(") }.group_by { |r| [r[1], r[2]] }
               .select { |_k, rows| rows.size > 1 }.keys
check("no two installable audio manifest rows share a name", dups.empty?, dups.inspect)
dex_map = Prismfall::AdvancedAnimations::BattlerActor::DEX_TO_SPECIES rescue {}
# Sakuga v5: fighters are HGSS followers (species: => Graphics/Characters/Followers/<SPECIES>.png)
species = SRC.scan(/spawn_(?:battler|pokemon)\([^)]*?species:\s*:([A-Z_0-9]+)/m).flatten.uniq
nofollow = species.reject do |sp|
  GameData::Species.exists?(sp.sub(/_\d+\z/, "").to_sym) &&
    (file_in?("Graphics/Characters/Followers/#{sp}", [".png"]) ||
     file_in?("Graphics/Characters/Followers/#{sp.sub(/_\d+\z/, '')}", [".png"]))
end
check("every follower the scenes spawn (#{species.size}) is a species with a Followers sheet",
      !species.empty? && nofollow.empty?, nofollow.inspect)
# the Mega echoes in Kestrel Unbound still spawn battler sprites by dex number (mega_specs)
dexes = (SRC.scan(/spawn_battler\([^)]*?dex:\s*"([0-9_]+)"/m) + SRC.scan(/\["(\d{3}(?:_\d+)?)",\s*[\d.]+,\s*(?:true|false)\]/)).flatten.uniq
unmapped = dexes.reject { |d| dex_map[d] }
check("every battler spawned by dex number (#{dexes.size}) maps to a species", !dexes.empty? && unmapped.empty?, unmapped.inspect)
nosprite = dexes.map { |d| dex_map[d] }.compact.reject do |sp|
  base = sp.sub(/_\d+\z/, "")
  GameData::Species.exists?(base.to_sym) &&
    (file_in?("Graphics/Pokemon/Front/#{sp}", [".png"]) || file_in?("Graphics/Pokemon/Back/#{sp}", [".png"]))
end
check("each of those has a sprite in Graphics/Pokemon, so no outside battler pack is needed", nosprite.empty?, nosprite.inspect)

# 2. registry and staging
reg = Prismfall::Cutscene::SCENES
SCENES.each do |id, (map, flag, gate)|
  e = reg[id]
  check("#{id} is registered and its play method exists",
        e && Prismfall::AdvancedAnimations.respond_to?(e[:play]), e.inspect[0, 120])
  bytes = File.binread(File.join(REPO, "maps_out", "Data", format("Map%03d.rxdata", map)))
  check("  staged on map #{map}: plays it once (pfm :#{flag})",
        bytes.include?("Sakuga (once)") && bytes.include?("pfm_cutscene(:#{id})") && bytes.include?("pfm_set(:#{flag}, true)"))
  cond = bytes[/!pfm_get\(:#{flag}\) && \(([^\x00]*?)\)\x00?/n, 1] || bytes[/!pfm_get\(:#{flag}\) && \((.*?)\)"?/n, 1]
  next if !gate || !cond
  var = cond[/\$game_variables\[(\d+)\]/, 1].to_i
  $game_variables = Hash.new(0)
  opens = (0..14).select { |v| $game_variables[var] = v; eval(cond) }
  check("  the built gate opens at #{gate[0]} = #{gate[1]} and no other step", opens == [gate[1]], [cond, opens].inspect)
end
# the two v15 scenes play inside a story sequence, not from their own autorun event
INLINE = { :CH09_ROWAN_UNMASKING_SAKUGA => [264, "Glass Shatter Burst"],    # shot 4 of IR-1, before shot 5's burst
           :CH11_KYOGRE_HARBOR_SAKUGA   => [300, "wild_battle(:KYOGRE_ISENMAR)"] }   # right before the Kyogre fight
INLINE.each do |id, (map, after)|
  e = reg[id]
  check("#{id} is registered, staged on #{map} and its play method exists",
        e && Array(e[:staged]).include?(map) && Prismfall::AdvancedAnimations.respond_to?(e[:play]), e.inspect[0, 120])
  bytes = File.binread(File.join(REPO, "maps_out", "Data", format("Map%03d.rxdata", map)))
  i = bytes.index("pfm_cutscene(:#{id})"); j = bytes.index(after)
  check("  map #{map} plays it once, before #{after}", i && j && i < j && bytes.scan("pfm_cutscene(:#{id})").size == 1,
        [i, j].inspect)
end
# the engine reuses the live map: a scene played mid-sequence must not reload it (events would snap back)
src17 = File.read(File.join(REPO, "plugins", "Prismfall Cutscenes", "017_AdvancedAnimations.rb"))
check("transfer_map to the map the player is on does not reload it, and restore_session only reloads after a reload",
      src17.include?("if $game_map && $game_map.map_id == map_id") && src17.include?("$game_map.setup(s[:map_id]) if reload"))
k = File.binread(File.join(REPO, "maps_out", "Data", "Map111.rxdata"))[/!pfm_get\(:sakuga_ch1_kaito\) && \((.*?\)\)?)\)/n, 1]
check("Kaito's fight is gated on his badge not yet won", k.to_s.include?("pfm_gym_won?(:LEADER_KAITO)"), k.inspect)
nod = File.binread(File.join(REPO, "maps_out", "Data", "Map433.rxdata"))
check("Nyx's greeting nods to the scorch-mark only after the fight played",
      nod.include?("pfm_get(:sakuga_ch17_nyx)") && nod.include?("Forgive the scorch-mark on the carpet"))

fails = RESULTS.count { |x| !x[1] }
puts "", "#{RESULTS.size - fails}/#{RESULTS.size} checks passed"
exit(fails == 0 ? 0 : 1)
