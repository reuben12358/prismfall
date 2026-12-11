#===============================================================================
# Boots Pokemon Essentials v21.1 headlessly:
#   1. RGSS stubs  2. every engine script in numbered order (except 999_Main)
#   3. plugins through the real PluginManager  4. PBS through the real Compiler
# Run from the harness run directory (PRISM_RUN_DIR, default /home/claude/run_trhA), which holds
# Data/Scripts, PBS/ and Plugins/ (the Prismfall plugins are symlinked to the
# kit's plugins/ folder, so fixes made there are what gets tested; ~Prismfall Base Fixes is loaded from the kit
# before the plugins if the run folder doesn't link it).
#
# WHICH BASE. The folder has to be a copy of the PLAYABLE base project, option A of docs/SETUP.md (EBDX Renovation,
# Generation 9 Pack 3.3.8): tools/harness/make_run_copy.py builds it. Until 2026-12-10 the default was a copy of
# option B (Gen 9 Pack 3.2.5), whose moves, stats, abilities and learnsets differ, so every suite tested numbers
# the game is not played on. Harness::BASE says what this run is on, and every suite prints it.
#===============================================================================
HARNESS_DIR = File.expand_path(__dir__)
RUN_DIR     = ENV["PRISM_RUN_DIR"] || "/home/claude/run_trhA"
Dir.chdir(RUN_DIR)
$DEBUG = true            # Essentials debug mode (plugins + PBS get compiled)
$stdout.sync = true
require File.join(HARNESS_DIR, "rgss_stub.rb")

module Harness
  BOOT = { :scripts => [], :plugins => [], :load_errors => [] }

  # { :gen9 => "3.3.8", :option => "A" or "B", :label => "option A (Generation 9 Pack 3.3.8)" }, read from the folder.
  def self.detect_base
    ver = nil
    ["Plugins/Generation 9 Pack Scripts/meta.txt", "Plugins/Generation 9 Pack/meta.txt"].each do |f|
      next if !File.exist?(f)
      ver = File.read(f, :encoding => "UTF-8")[/^\s*Version\s*=\s*(\S+)/, 1]
      break if ver
    end
    option = File.exist?("PBS/moves_Gen_9_Pack.txt") ? "A" : "B"
    { :gen9 => ver, :option => option, :label => "option #{option} (Generation 9 Pack #{ver || '?'})" }
  end

  def self.script_files(dir)
    out = []
    Dir.children(dir).sort.each do |e|
      path = File.join(dir, e)
      if File.directory?(path) then out.concat(script_files(path))
      elsif e.end_with?(".rb") then out << path end
    end
    out
  end

  def self.load_engine
    # Data/Scripts = the base project's Scripts.rxdata, extracted one file per section in order.
    # The Main section is loaded too (it defines pbCallTitle/mainFunction, which plugins alias), minus
    # its trailing game loop.
    files = script_files("Data/Scripts")
    files.each do |f|
      code = File.read(f, :encoding => "UTF-8")
      if File.basename(f) =~ /\A\d+_Main\.rb\z/
        cut = code.index(/^loop do/) or raise "Main section layout changed"
        code = code[0...cut]
      end
      eval(code, TOPLEVEL_BINDING, f)
      BOOT[:scripts] << f
    end
  end
end

Harness::BASE = Harness.detect_base
puts "[harness] base project: #{Harness::BASE[:label]} in #{RUN_DIR}"
if Harness::BASE[:option] != "A"
  puts "[harness] WARNING: this is not the playable base (option A). Base Fixes syncs the battle data, but learnsets,"
  puts "[harness]          Megas and items still differ. Build an option A copy with tools/harness/make_run_copy.py."
end
Harness.load_engine
load File.join(HARNESS_DIR, "engine_shims.rb")

MessageTypes.load_default_messages if FileTest.exist?("Data/messages_core.dat")
# Prismfall Base Fixes patches base-project plugin files as PluginManager evaluates them, so in a game it loads before
# every other plugin. Run folders that don't link it get it here, first, the same way.
BASE_FIXES_DIR = File.expand_path("../../plugins/~Prismfall Base Fixes", HARNESS_DIR)
if Dir.exist?(BASE_FIXES_DIR) && !Dir.exist?("Plugins/~Prismfall Base Fixes")
  Dir.children(BASE_FIXES_DIR).sort.select { |f| f.end_with?(".rb") }.each do |f|
    path = File.join(BASE_FIXES_DIR, f)
    eval(File.read(path, :encoding => "UTF-8"), TOPLEVEL_BINDING, path)
  end
end
File.delete("Data/PluginScripts.rxdata") if File.exist?("Data/PluginScripts.rxdata")   # always recompile plugins
PluginManager.runPlugins
Harness::BOOT[:plugins] = PluginManager.plugins.dup

# Re-assert headless battle intro shims AFTER plugins (e.g. Elite Battle DX) finish loading,
# because EBDX overrides pbBattleAnimation with visual viewport transitions.
def pbBattleAnimation(_bgm = nil, _battletype = 0, _foe = nil)
  $game_temp.in_battle = true
  yield if block_given?
  $game_temp.in_battle = false
end

def pbSceneStandby
  yield if block_given?
end

if ENV["PRISM_COMPILE"] == "1" || !File.exist?("Data/species.dat")
  Compiler.compile_pbs_files
end
# Game.initialize minus the RPG Maker data files (animations, tilesets, maps) battles don't need.
$game_temp   = Game_Temp.new
$game_system = Game_System.new
$data_animations = []; $data_tilesets = []; $data_common_events = []
GameData.load_all
