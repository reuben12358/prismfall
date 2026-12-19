#===============================================================================
# Prismfall Core - 017 Story game overs + checkpoints
#-------------------------------------------------------------------------------
#   Prismfall.game_over(:GO_LAST_FERRY)   - call from a map/common event
#   Prismfall.checkpoint                  - autosave before a risky scene
# The game over screen is drawn in code (dark fade, title, epitaph, Ledger
# note), records the ID in the Ledger, then returns to the title screen,
# reloads the last save, or goes back to one of the game's own chapter saves
# (Core 056: a game over earned chapters ago is never a dead save). Uses the vanilla "Return to Title" flag, so the map
# scene shuts down cleanly. Don't call it from inside a battle: use
# setBattleRule("canLose") and call it after the battle returns false.
#===============================================================================
module Prismfall
  module GameOver
    GAME_OVER_ME   = "Prismfall game over"   # Audio/ME; nil = silence (a missing file is silent too)
    FADE_SECONDS   = 1.2
    TITLE_COLOR    = Color.new(200, 56, 64)
    TEXT_COLOR     = Color.new(224, 220, 232)
    DIM_COLOR      = Color.new(140, 136, 156)
    SHADOW_COLOR   = Color.new(0, 0, 0)

    class << self
      attr_accessor :pending_reload
    end

    def self.data_for(id)
      d = Prismfall::Narrative::GAME_OVERS[id]
      Prismfall::Narrative.warn("Unregistered game over #{id.inspect}") if !d
      return d || { :title => id.to_s, :epitaph => "" }
    end

    # Returns true when the player is sent back (the map scene then closes on the next frame).
    # again: a game over earned by losing a fight (Core 058) can offer "Stand again": the screen closes and :retry is
    # returned, nothing is reloaded, and the caller fights again. Not on Hard and not under 'nomercy'.
    def self.retry_allowed?
      return false if defined?(Prismfall::Difficulty) && Prismfall::Difficulty.hard?
      return false if defined?(Prismfall::Passwords) && Prismfall::Passwords.active?(:NO_MERCY)
      return true
    end

    def self.trigger(id, can_reload = true, again = false)
      id = Prismfall::Ledger.canonical_game_over(id)
      data = data_for(id)
      first = Prismfall::Ledger.record_game_over(id)
      EventHandlers.trigger(:prismfall_game_over, id, first)
      pbBGMFade(1.0)
      pbBGSFade(1.0)
      me = data[:me] || GAME_OVER_ME
      pbMEPlay(me) if me
      reload = can_reload && SaveData.exists?
      choice = PrismfallGameOverScene.new(id, data, first, reload, again && retry_allowed?).main
      if choice == :retry
        pbMEStop
        $game_map.autoplay if $game_map
        Graphics.transition(20)
        return :retry
      end
      # :reload, :title, or the path of a chapter save (Core 056)
      self.pending_reload = (choice == :reload) ? true : ((choice.is_a?(String)) ? choice : false)
      pbMapInterpreter.command_end if pbMapInterpreterRunning?
      $game_temp.title_screen_calling = true
      return true
    end
  end

  def self.game_over(id, can_reload = true, again = false)
    return GameOver.trigger(id, can_reload, again)
  end

  # Saves the game (like the Save menu) so a game over can reload right here.
  # Event usage: Script: Prismfall.checkpoint   (place it before the risky
  # scene's trigger, not inside an autorun event that would re-run on load)
  def self.checkpoint(show_message = true)
    return false if $game_temp.in_battle || !$game_system
    return false if defined?(Prismfall::Passwords) && Prismfall::Passwords.active?(:NO_MERCY)   # 'nomercy'

    ok = Game.save
    if show_message
      pbMessage((ok) ? _INTL("\\se[]Progress saved.") : _INTL("\\se[GUI save choice]Save failed."))
    end
    return ok
  end
end

#===============================================================================
# The code-drawn screen
#===============================================================================
class PrismfallGameOverScene
  def initialize(id, data, first_time, can_reload, again = false)
    @again = again
    @id = id
    @data = data
    @first_time = first_time
    @can_reload = can_reload
  end

  def wait_fade(sprites, from, to, seconds)
    start = System.uptime
    loop do
      t = [(System.uptime - start) / seconds, 1.0].min
      sprites.each { |s| s.opacity = from + ((to - from) * t) }
      Graphics.update
      Input.update
      break if t >= 1.0
    end
  end

  # How many lines the epitaph wraps to at this width (the layout below has room for three at its normal height).
  def epitaph_lines(bmp, epitaph, width)
    return 0 if epitaph.empty?
    chars = getFormattedText(bmp, 0, 0, width, -1, "<ac>" + epitaph + "</ac>", 32)
    return [chars.map { |c| c[2] }.uniq.length, 1].max
  rescue StandardError
    return 3
  end

  def draw_text(bmp)
    w = Graphics.width
    gm = Prismfall::GameOver
    pbSetSystemFont(bmp)
    epitaph = _INTL(@data[:epitaph].to_s)
    # A fourth (or fifth) epitaph line ran into the Ledger note below it (Weather, Somebody Else's Story, Long Live the
    # King). The heading and epitaph move up by a line for each line past three; the note and the options stay put.
    up = [[epitaph_lines(bmp, epitaph, w - 96) - 3, 0].max * 30, 60].min
    pbSetSmallFont(bmp)
    pbDrawTextPositions(bmp, [[_INTL("GAME OVER"), w / 2, 70 - up, :center, gm::DIM_COLOR, gm::SHADOW_COLOR]])
    pbSetSystemFont(bmp)
    bmp.font.size = 40
    pbDrawTextPositions(bmp, [[_INTL(@data[:title].to_s), w / 2, 96 - up, :center, gm::TITLE_COLOR, gm::SHADOW_COLOR]])
    pbSetSystemFont(bmp)
    drawFormattedTextEx(bmp, 48, 160 - up, w - 96, "<ac>" + epitaph + "</ac>", gm::TEXT_COLOR, gm::SHADOW_COLOR) if !epitaph.empty?
    pbSetSmallFont(bmp)
    found, total = Prismfall::Ledger.game_over_progress      # this story's game overs (Core 059)
    note = (@first_time) ? _INTL("A new entry was written in the Ledger. ({1}/{2})", found, total) :
                           _INTL("Ledger: {1}/{2}", found, total)
    pbDrawTextPositions(bmp, [[note, w / 2, (up > 0) ? 266 : 262, :center, gm::DIM_COLOR, gm::SHADOW_COLOR]])
  end

  def draw_options(bmp, index, options)
    gm = Prismfall::GameOver
    bmp.fill_rect(0, 296, Graphics.width, 80, Color.new(0, 0, 0))
    pbSetSystemFont(bmp)
    texts = []
    step = (options.length > 3) ? 21 : ((options.length > 2) ? 27 : 34)      # three or four options fit the same band
    options.each_with_index do |opt, i|
      label = (i == index) ? "> " + opt[1] + " <" : opt[1]
      texts.push([label, Graphics.width / 2, ((options.length > 3) ? 290 : ((options.length > 2) ? 296 : 300)) + (i * step), :center,
                  (i == index) ? gm::TEXT_COLOR : gm::DIM_COLOR, gm::SHADOW_COLOR])
    end
    pbDrawTextPositions(bmp, texts)
  end

  # "Go back to a chapter": left and right pick one of the game's own chapter saves (Core 056), Use loads it, Back
  # returns to the options. Returns the save's path or nil.
  def pick_chapter(bmp, saves)
    gm = Prismfall::GameOver
    i = 0
    loop do
      bmp.fill_rect(0, 296, Graphics.width, 88, Color.new(0, 0, 0))
      pbSetSystemFont(bmp)
      pbDrawTextPositions(bmp, [
        [_INTL("Go back to the start of"), Graphics.width / 2, 300, :center, gm::DIM_COLOR, gm::SHADOW_COLOR],
        [_INTL("<  Chapter {1}  >", saves[i][0]), Graphics.width / 2, 332, :center, gm::TEXT_COLOR, gm::SHADOW_COLOR]
      ])
      loop do
        Graphics.update
        Input.update
        if Input.trigger?(Input::LEFT) || Input.trigger?(Input::RIGHT)
          i = (i + ((Input.trigger?(Input::RIGHT)) ? -1 : 1)) % saves.length     # right = later chapter
          pbPlayCursorSE
          break
        elsif Input.trigger?(Input::USE)
          pbPlayDecisionSE
          return saves[i][1]
        elsif Input.trigger?(Input::BACK)
          pbPlayCancelSE
          return nil
        end
      end
    end
  end

  # Returns :reload, :title, or the path of a chapter save.
  def main
    viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
    viewport.z = 999_999
    bg = ColoredPlane.new(Color.new(0, 0, 0), viewport)
    bg.opacity = 0
    text = BitmapSprite.new(Graphics.width, Graphics.height, viewport)
    text.opacity = 0
    draw_text(text.bitmap)
    wait_fade([bg], 0, 255, Prismfall::GameOver::FADE_SECONDS)
    wait_fade([text], 0, 255, Prismfall::GameOver::FADE_SECONDS)
    options = []
    saves = (@can_reload && defined?(Prismfall::ChapterSaves) && !Prismfall::ChapterSaves.off?) ? Prismfall::ChapterSaves.list : []
    options.push([:retry, _INTL("Stand again")]) if @again
    options.push([:reload, _INTL("Load last save")]) if @can_reload
    options.push([:chapter, _INTL("Go back to a chapter")]) if !saves.empty?
    options.push([:title, _INTL("Return to title")])
    index = 0
    picked = nil
    draw_options(text.bitmap, index, options)
    loop do
      Graphics.update
      Input.update
      if Input.trigger?(Input::UP) || Input.trigger?(Input::DOWN)
        index = (index + ((Input.trigger?(Input::UP)) ? -1 : 1)) % options.length
        pbPlayCursorSE
        draw_options(text.bitmap, index, options)
      elsif Input.trigger?(Input::USE)
        pbPlayDecisionSE
        break if options[index][0] != :chapter
        picked = pick_chapter(text.bitmap, saves)
        break if picked
        draw_options(text.bitmap, index, options)
      end
    end
    Graphics.freeze   # keep the black screen until the next scene transitions in
    text.dispose
    bg.dispose
    viewport.dispose
    return picked || options[index][0]
  end
end

#===============================================================================
# "Load last save" after a game over: the title call is redirected once.
#===============================================================================
class PrismfallReloadScene
  def initialize(path = nil)
    @path = (path.is_a?(String)) ? path : nil      # a chapter save (Core 056); nil = the player's own save
  end

  def main
    save_data = {}
    begin
      if @path && File.file?(@path) then save_data = SaveData.read_from_file(@path)
      elsif SaveData.exists? then save_data = SaveData.read_from_file(SaveData::FILE_PATH) end
    rescue StandardError
      save_data = {}
    end
    if save_data.is_a?(Hash) && !save_data.empty? && SaveData.valid?(save_data)
      Game.load(save_data)
    else
      $scene = __prismfall_core_pbCallTitle
    end
  end
end

#===============================================================================
# Nothing starts once the map is closing.
# A game over called from an AUTORUN page ends that event (command_end) and asks for the title. But the main
# interpreter, in the same update, refreshes the map and sets up any starting event, and the autorun page is still
# valid, so the scene started again at once, before Scene_Map ever saw the title flag: after "Load last save" on Live
# Wire (952) the vault scene's first command, its checkpoint, SAVED OVER the save with the party as the lost fight
# left it, the movie played, and only then did the game reload, into that save. (Found recording the clip: the boss
# fight began again with the party's HP unrestored.) While the title is being called, no event is set up.
#===============================================================================
class Interpreter
  alias __prismfall_core_go_setup_starting_event setup_starting_event unless method_defined?(:__prismfall_core_go_setup_starting_event)
  def setup_starting_event
    return if $game_temp && $game_temp.title_screen_calling
    __prismfall_core_go_setup_starting_event
  end
end

alias __prismfall_core_pbCallTitle pbCallTitle unless defined?(__prismfall_core_pbCallTitle)
def pbCallTitle
  if Prismfall::GameOver.pending_reload
    which = Prismfall::GameOver.pending_reload
    Prismfall::GameOver.pending_reload = false
    return PrismfallReloadScene.new(which)
  end
  return __prismfall_core_pbCallTitle
end
