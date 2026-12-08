#===============================================================================
# Prismfall Core - the six player looks (Gemini's Player A-F packs; six playable protagonists, Reuben 2026-12-06)
# The intro's reflection in the porthole glass (Prismfall.choose_look, below) calls pbChangePlayer(1..6). Stock
# Essentials has player metadata 1 and 2 only (Red / Leaf): slots 3-6 are added when the game data loads, and all six
# are pointed at Prismfall's own trainer types and overworld sheets when the art and the PBS trainer types are
# installed; otherwise the stock ones stay. The movement sheets (run, bike, surf/dive, fishing) are each used when
# their file is installed: a missing run sheet runs in the walk sheet, the others fall back to the stock set.
# Surf-fishing uses the seated sheet (PLAYER_*_surffish_offset), else the fishing sheet, as stock Essentials does.
# A key may list several sheets: the first one installed is used. (An Interlude's look wins over all of these:
# Core 028 wraps the same methods.)
#   1 PLAYER_A  cobalt jacket          2 PLAYER_B  coral sailor collar     3 PLAYER_C  deep-teal coat and beret
#   4 PLAYER_D  crimson track jacket   5 PLAYER_E  indigo capelet          6 PLAYER_F  emerald field jacket
# Everything that shows the protagonist reads the look from here or from $player.trainer_type: the dialogue portraits
# (Cutscenes 014), the cutscene sheets and acting poses (017, 018), the versus bust (EBDX Bridge 010), the Town Map
# icon (Graphics/UI/Town Map/player_PLAYER_X), the battle front and back (Graphics/Trainers/PLAYER_X[_back]).
#===============================================================================
module Prismfall
  PLAYER_LOOK_LETTERS = %w[A B C D E F].freeze
  PLAYER_LOOKS = {}
  PLAYER_LOOK_LETTERS.each_with_index do |l, i|
    PLAYER_LOOKS[i + 1] = {
      :trainer_type => :"PLAYER_#{l}", :walk => "trainer_PLAYER_#{l}",
      :run => "PLAYER_#{l}_run", :cycle => "PLAYER_#{l}_bike", :surf => "PLAYER_#{l}_surf", :dive => "PLAYER_#{l}_surf",
      :fish => "PLAYER_#{l}_fish_offset", :surf_fish => ["PLAYER_#{l}_surffish_offset", "PLAYER_#{l}_fish_offset"]
    }
  end

  # :PLAYER_A .. :PLAYER_F for the look the player picked (also while an Interlude plays someone else)
  def self.player_art_key
    tt = (($player ? $player.trainer_type : nil).to_s rescue "")
    return tt.to_sym if tt =~ /\APLAYER_[A-F]\z/
    look = PLAYER_LOOKS[($player ? $player.character_ID : 1) || 1] rescue nil
    return (look) ? look[:trainer_type] : :PLAYER_A
  end

  # Player metadata slots for every look the base game has no slot for (3-6): pbChangePlayer needs one each.
  def self.ensure_player_slots
    data = GameData::PlayerMetadata::DATA
    base = data[1]
    PLAYER_LOOKS.each do |id, look|
      next if data.has_key?(id)
      GameData::PlayerMetadata.register({ :id => id, :trainer_type => look[:trainer_type], :walk_charset => look[:walk],
                                          :home => (base ? base.home : nil), :pbs_file_suffix => "" })
    end
  end

  def self.player_look(id)
    look = PLAYER_LOOKS[id]
    return nil if !look
    @player_look_ok ||= {}
    if !@player_look_ok.key?(id)
      @player_look_ok[id] = GameData::TrainerType.exists?(look[:trainer_type]) &&
                            pbResolveBitmap("Graphics/Characters/#{look[:walk]}") &&
                            pbResolveBitmap("Graphics/Trainers/#{look[:trainer_type]}")
    end
    return @player_look_ok[id] ? look : nil
  end

  # look[key] when that sheet is installed (the first installed one of a list), else nil
  def self.player_sheet(look, key)
    @player_sheet_ok ||= {}
    Array(look[key]).each do |name|
      @player_sheet_ok[name] = !!pbResolveBitmap("Graphics/Characters/#{name}") if !@player_sheet_ok.key?(name)
      return name if @player_sheet_ok[name]
    end
    return nil
  end
end

module GameData
  class PlayerMetadata
    class << self
      alias pf_look_load load unless method_defined?(:pf_look_load)
      def load
        pf_look_load
        Prismfall.ensure_player_slots
      end
    end

    alias pf_look_trainer_type trainer_type unless method_defined?(:pf_look_trainer_type)
    def trainer_type
      look = Prismfall.player_look(@id)
      return look ? look[:trainer_type] : pf_look_trainer_type
    end

    alias pf_look_walk_charset walk_charset unless method_defined?(:pf_look_walk_charset)
    def walk_charset
      look = Prismfall.player_look(@id)
      return look ? look[:walk] : pf_look_walk_charset
    end

    # without a Prismfall running sheet: run in the walk sheet rather than switch to stock Red/Leaf
    alias pf_look_run_charset run_charset unless method_defined?(:pf_look_run_charset)
    def run_charset
      look = Prismfall.player_look(@id)
      return look ? (Prismfall.player_sheet(look, :run) || look[:walk]) : pf_look_run_charset
    end

    [:cycle, :surf, :dive, :fish, :surf_fish].each do |kind|
      meth = :"#{kind}_charset"
      old = :"pf_look_#{meth}"
      next if !method_defined?(meth) || method_defined?(old)
      alias_method old, meth
      define_method(meth) do
        look = Prismfall.player_look(@id)
        next (look && Prismfall.player_sheet(look, kind)) || send(old)
      end
    end
  end
end

#===============================================================================
# A map event drawn as the protagonist wears the look the player picked. The cutscenes already read the sheet name
# "PLAYER_A" as "the protagonist" (Cutscenes 017 cast_sheet); map events get the same convention, so the Earlier You
# on Yesterday's Road (772) is you and not always Player A.
#===============================================================================
class Game_Event
  alias pf_look_refresh refresh unless method_defined?(:pf_look_refresh)
  def refresh
    pf_look_refresh
    return if !$player || @character_name !~ /\A(trainer_)?PLAYER_A\z/
    own = "#{$1}#{Prismfall.player_art_key}"
    @character_name = own if own != @character_name && pbResolveBitmap("Graphics/Characters/#{own}")
  end
end

#===============================================================================
# The reflection in the porthole glass: who looks back. Left / Right change the reflection, USE takes it, and
# "Is this you?" can still say no. Event script: Prismfall.choose_look
#===============================================================================
class PrismfallLookPicker
  TEXT  = Color.new(224, 220, 232)
  DIM   = Color.new(140, 136, 156)
  SHADE = Color.new(16, 14, 26)
  FRONT_ZOOM = 1.5
  WALK_ZOOM  = 2.0

  def initialize(ids, index = 0)
    @ids = ids
    @index = index.clamp(0, ids.length - 1)
    @tick = 0
    @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
    @viewport.z = 99_990                       # under the message window ("Is this you?")
    @sprites = {}
    @sprites["bg"] = ColoredPlane.new(Color.new(6, 8, 14), @viewport)
    @sprites["glass"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
    @sprites["front"] = Sprite.new(@viewport)
    @sprites["walk"] = Sprite.new(@viewport)
    @sprites["text"] = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
    @sprites["text"].z = 10
    pbSetSystemFont(@sprites["text"].bitmap)
    draw_glass
    show_look
  end

  # the porthole: a ring of dim light round the reflection, and an arrow each side
  def draw_glass
    bmp = @sprites["glass"].bitmap
    cx = Graphics.width / 2
    cy = 150
    (0...360).step(1) do |deg|
      rad = deg * Math::PI / 180
      [132, 133, 134, 138].each_with_index do |r, i|
        c = (i == 3) ? Color.new(40, 52, 72, 110) : Color.new(86, 104, 132, 200)
        bmp.fill_rect((cx + (Math.cos(rad) * r)).round, (cy + (Math.sin(rad) * r)).round, 2, 2, c)
      end
    end
    return if @ids.length < 2
    9.times do |i|                               # left and right arrows, drawn as pixel wedges
      bmp.fill_rect(38 + i, cy - i, 2, (i * 2) + 2, DIM)
      bmp.fill_rect(Graphics.width - 40 - i, cy - i, 2, (i * 2) + 2, DIM)
    end
  end

  def show_look
    look = Prismfall::PLAYER_LOOKS[@ids[@index]]
    @front_bmp&.dispose
    @walk_bmp&.dispose
    @front_bmp = Bitmap.new("Graphics/Trainers/#{look[:trainer_type]}")
    @walk_bmp  = Bitmap.new("Graphics/Characters/#{look[:walk]}")
    @front_frames = [@front_bmp.width / @front_bmp.height, 1].max     # a strip of square frames, or one picture
    fs = @front_bmp.height
    f = @sprites["front"]
    f.bitmap = @front_bmp
    f.src_rect.set(0, 0, [fs, @front_bmp.width].min, fs)
    f.zoom_x = f.zoom_y = FRONT_ZOOM
    f.ox = f.src_rect.width / 2
    f.oy = fs / 2
    f.x = Graphics.width / 2
    f.y = 150
    w = @sprites["walk"]
    w.bitmap = @walk_bmp
    w.src_rect.set(0, 0, @walk_bmp.width / 4, @walk_bmp.height / 4)   # row 0: facing the glass
    w.zoom_x = w.zoom_y = WALK_ZOOM
    w.ox = w.src_rect.width / 2
    w.oy = w.src_rect.height
    w.x = Graphics.width - 86                   # clear of the porthole ring and of the right arrow
    w.y = 262
    @tick = 0
    bmp = @sprites["text"].bitmap
    bmp.clear
    pbDrawShadowText(bmp, 0, 300, Graphics.width, 32, _INTL("That's me."), TEXT, SHADE, 1)
    if @ids.length > 1
      pbDrawShadowText(bmp, 0, 334, Graphics.width, 32, _INTL("Left / Right: another reflection"), DIM, SHADE, 1)
      pbDrawShadowText(bmp, Graphics.width - 96, 12, 84, 32, _INTL("{1} / {2}", @index + 1, @ids.length), DIM, SHADE, 2)
    end
  end

  def update
    @tick += 1
    if @front_frames > 1                         # the battle sprite's own animation, then a held last frame
      step = (@tick / 4) % (@front_frames + 20)
      @sprites["front"].src_rect.x = [step, @front_frames - 1].min * @front_bmp.height
    end
    @sprites["walk"].src_rect.x = ((@tick / 10) % 4) * (@walk_bmp.width / 4)
  end

  # the id picked
  def main
    loop do
      Graphics.update
      Input.update
      update
      if @ids.length > 1 && (Input.trigger?(Input::LEFT) || Input.trigger?(Input::UP))
        pbPlayCursorSE
        @index = (@index - 1) % @ids.length
        show_look
      elsif @ids.length > 1 && (Input.trigger?(Input::RIGHT) || Input.trigger?(Input::DOWN))
        pbPlayCursorSE
        @index = (@index + 1) % @ids.length
        show_look
      elsif Input.trigger?(Input::USE)
        pbPlayDecisionSE
        break if pbConfirmMessage(_INTL("Is this you?")) { update }
      end
    end
    return @ids[@index]
  end

  def dispose
    pbDisposeSpriteHash(@sprites)
    @front_bmp&.dispose
    @walk_bmp&.dispose
    @viewport.dispose
  end
end

module Prismfall
  # Shows every look whose art and trainer type are installed and sets the one picked (pbChangePlayer). With one
  # look or none installed there is nothing to choose: the first is set and no screen is shown.
  def self.choose_look(default = 1)
    ensure_player_slots
    ids = PLAYER_LOOKS.keys.sort.select { |id| player_look(id) }
    if ids.length < 2
      pbChangePlayer(ids.first || default)
      return ids.first || default
    end
    picker = PrismfallLookPicker.new(ids, ids.index(default) || 0)
    id = picker.main
    picker.dispose
    pbChangePlayer(id)
    return id
  end
end
