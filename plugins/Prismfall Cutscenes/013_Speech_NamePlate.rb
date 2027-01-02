#===============================================================================
# Prismfall Cutscenes - 013 Speech: the name on a plate of its own (Claude, 2026-12-27; Reuben: "sure thing, go for it"; PF-71)
#-------------------------------------------------------------------------------
# "Juno: Come on, then." used to be printed as it stands, so the name took a piece of the first row and most lines ran to three. Now the
# name sits on a plate on the edge of the box, beside the face if there is one, and the words have the box to themselves in Prismfall
# Speech, a narrow face whose w isn't a u (fonts/, tools/art/make_speech_font.py): a line of 95 characters is two rows.
#
# Every box goes through here, whoever wrote it: "Name: words", with or without a \pf[...] face. What isn't somebody talking keeps its text
# as it was: a sign in capitals ("GAZETTE: ..."), a notice, a label the game prints (NOT_PEOPLE).
#
# Loads before 014 on purpose: 014 needs the "Name: " in the text to know whose face to keep, so this has to be the inside wrapper.
# Test: tools/harness/run_nameplate.rb. Filmed: tools/harness/visual/speech/011_NamePlateCapture.rb
#===============================================================================
module Prismfall
  module NamePlate
    module_function

    ON         = true
    FONTS      = ["Prismfall Speech", "Power Green Narrow"]        # the second is what Essentials ships
    HEIGHT     = 30
    PAD        = 14                 # left and right of the name
    OVERLAP    = 8                  # how far the plate sits down over the box's edge
    INSET      = 12                 # from the box's end, or from the face
    MAX_LABEL  = 36
    Z          = 100_000            # over the box and over the faces (014 VIEWPORT_Z)
    # Labels that aren't anybody.
    NOT_PEOPLE = /\b(?:seeds?|cue|notice|sign|quest|contract|condition|name|gauge|lamp|plate|bout|wave|streak|shrines?|evolution|challengers|glass|entry|
                    act|pin|sent|cost|reward|prize|record|score|total|level|step|goal|hint|note|answer|riddle|warning|stone|rope|scales?|board|
                    screen|book|letter|carousel|game|stage|gym|door|map|list|page|poster|card|crest|wheel|valve|lever|switch|mural|text|tablet|
                    inscription|label|tag|rules?|difficulty|abilit(?:y|ies)|[ie]vs|items?|type|moves?|party|rank|result|mode|status|badges?|cost|tip|speed|
                    solution|combo|chain|jobs|savings|time|power|received|registered|field|bed|bench|bell|lit|reads|cap)(?:\s+(?:\d+|[A-Z]|[IVX]+|one|two|three|four|five))?\z/ix     # the last word is what it is
    CODES      = /\A((?:\\(?:[A-Za-z.|!<>^]\[[^\]]*\]|[A-Za-z]{1,4}\[[^\]]*\]|[brBR]|[.|!])|\s)*)/     # colours, sounds and waits before the name

    # -> [name, the words without it], or nil when nobody is named
    def split(message)
      text  = message.to_s
      codes = text[CODES, 1].to_s
      rest  = text[codes.length..]
      m = rest.match(/\A(\\PN|\?\?\?|[^:\n\\\[\]{}<>#\/()]{1,#{MAX_LABEL}}(?:\s\([^()\n]{1,20}\))?):[ \t]+(?=\S)/i) or return nil
      label = m[1].strip
      return nil if label != "???" && label !~ /\A\\PN\z/i && !person?(label)
      label = $player.name.to_s if label =~ /\A\\PN\z/i && defined?($player) && $player
      return [label, codes + m.post_match]
    end

    def person?(label)
      return false if label !~ /\A[A-ZÀ-Þ]/ || label !~ /[a-zà-þ]/           # a sign shouts; nobody's name does
      return false if label =~ /\A(?:An?|One|Two|Three|All|Both|This|That|These|There|If|On|In|At|To|It|Here|Still to|Now|You|Your|Yes|No|Oh|And|Behind|Where|
                                    With|Carved|Written|Scratched|Painted|Wedged|Stitched|Stamped|Chapter|Scale|Gym\s\d+|Ch\d+|
                                    (?:North|South|East|West|Up|Down)(?=\z|\s(?:off|to|of|and)\b))\b/x
      return false if label =~ /\A[^a-z]{4,}\b/ || label =~ / [—–-] /        # "PYLON 11 (Sky Plate — Odessa)"
      return false if label =~ /\A[^,]*\s[^,]*,/                            # "Sluice wheel W, union-stamped"; "Rook, off-mic" is Rook
      return false if label.gsub(/\b(?:Dr|Mr|Mrs|Ms|Prof|St|Capt|Sgt|Lt)\./, "") =~ /[.!?=]/  # "Locked. A note in the door"
      return true if label =~ /\A(?:Old |Young |Little )?(?:Man|Woman|Boy|Girl|Child|Kid)\b/
      return false if label.sub(/\s\(.*\)\z/, "") =~ NOT_PEOPLE
      label = label.sub(/\s\(.*\)\z/, "")
      small = label.split(/\s+/).count { |w| w =~ /\A[a-z]/ && w !~ /\A(?:of|the|a|an|at|with|in|on|by|for|from|and|over|under|behind|to|de|von|speaking|tube)\z/ }
      return small <= 1                                                      # "Union steward Gunnhild" is somebody; a sentence isn't
    end

    # Where the plate goes: [x, y]. `face` is the open face's rect and side (014, 018), or nil.
    def place(w, msgwindow, face)
      at_top = msgwindow.y <= 0 && msgwindow.height < Graphics.height
      y = at_top ? msgwindow.y + msgwindow.height - OVERLAP : msgwindow.y - HEIGHT + OVERLAP
      left  = msgwindow.x + INSET
      right = msgwindow.x + msgwindow.width - INSET - w
      return left, y if !face
      return [[face[:x] + face[:w] + 2, right].min, y] if face[:side] != :right
      return [[face[:x] - w - 2, left].max, y]
    end

    def speech_font(bmp)
      pbSetNarrowFont(bmp)
      @font ||= FONTS.find { |f| Font.exist?(f) } || bmp.font.name
      bmp.font.name = @font
    end

    # The speech frames keep 48 px clear on the right and 32 on the left. 32 on both: the arrow still has its corner. Returns what it moved.
    def even_margins(msgwindow)
      return nil if !msgwindow.respond_to?(:rightEdge) || msgwindow.skinformat == 0
      spare = msgwindow.rightEdge - msgwindow.leftEdge
      return nil if spare <= 0 || spare > 16
      msgwindow.endX += spare
      return spare
    end

    # The face that's up, whichever of the two drew it.
    def face
      pt = Prismfall::Portrait rescue nil
      cur = pt && pt.respond_to?(:current) ? pt.current : nil
      return nil if !cur || !cur.respond_to?(:rect) || !cur.rect
      side = cur.respond_to?(:side) ? cur.side : :left
      return { :x => cur.rect[0], :y => cur.rect[1], :w => cur.rect[2], :side => side }
    end

    class Plate
      def initialize(name, msgwindow)
        @msg = msgwindow
        @sprite = Sprite.new
        @sprite.z = Z
        probe = Bitmap.new(8, 8)
        pbSetSystemFont(probe)
        tw = probe.text_size(name).width
        probe.dispose
        @w = tw + (PAD * 2)
        @w += 1 if @w.odd?
        @sprite.bitmap = draw(name, @w)
        update
      end

      # Gemini's midnight glass (Core 094), the size of a name
      def draw(name, w)
        h = HEIGHT
        b = Bitmap.new(w, h)
        rim, gold, glass, light = Color.new(16, 20, 38), Color.new(214, 178, 94), Color.new(30, 40, 72), Color.new(52, 68, 112)
        shape(b, 0, 0, w, h, 4, rim)
        shape(b, 2, 2, w - 4, h - 4, 2, gold)
        shape(b, 4, 4, w - 8, h - 8, 2, glass)
        b.fill_rect(6, 4, w - 12, 2, light)
        pbSetSystemFont(b)
        pbDrawTextPositions(b, [[name, w / 2, 6, :center, Color.new(248, 248, 248), Color.new(12, 16, 32)]])
        return b
      end

      def shape(b, x, y, w, h, cut, c)          # a box with its corners off, in 2 px steps
        (0...cut).step(2) { |i| b.fill_rect(x + cut - i, y + i, w - ((cut - i) * 2), h - (i * 2), c) }
        b.fill_rect(x, y + cut, w, h - (cut * 2), c)
      end

      def update
        return if !@sprite || @sprite.disposed?
        @sprite.x, @sprite.y = NamePlate.place(@w, @msg, NamePlate.face)
        @sprite.visible = @msg.visible
      end

      def dispose
        return if !@sprite || @sprite.disposed?
        @sprite.bitmap&.dispose
        @sprite.dispose
      end
    end

    # A message box, start to finish: narrow words, and the plate if somebody is talking.
    def with(msgwindow, message)
      name, words = ON ? split(message) : nil
      bmp = msgwindow.contents
      speech_font(bmp) if ON && bmp && !bmp.disposed?
      wide = ON && even_margins(msgwindow)
      plate = nil
      if name
        begin
          plate = Plate.new(name, msgwindow)
        rescue StandardError => e                 # a plate is never worth a crash: the name goes back into the words
          Prismfall::Cutscenes::Util.log("name plate failed: #{e.class}: #{e.message}") rescue nil
          words = message
        end
      end
      return yield(name ? words : message, plate)
    ensure
      plate&.dispose
      if msgwindow && !msgwindow.disposed?
        msgwindow.endX -= wide if wide
        bmp = msgwindow.contents
        pbSetSystemFont(bmp) if bmp && !bmp.disposed?
      end
    end
  end
end

if defined?(pbMessageDisplay) && !defined?(prismfall_nameplate_pbMessageDisplay)
  alias prismfall_nameplate_pbMessageDisplay pbMessageDisplay

  def pbMessageDisplay(msgwindow, message, letterbyletter = true, commandProc = nil, &block)
    return if !msgwindow
    Prismfall::NamePlate.with(msgwindow, message) do |text, plate|
      next prismfall_nameplate_pbMessageDisplay(msgwindow, text, letterbyletter, commandProc, &block) if !plate
      prismfall_nameplate_pbMessageDisplay(msgwindow, text, letterbyletter, commandProc) do
        plate.update
        block&.call
      end
    end
  end
end

# The answers too, when they need it (2026-12-31). The game makes a choice box as wide as its longest answer, and one over about 43 letters is wider
# than the screen: the box started off the left of it and took the first words with it ("Refuse Orin's seat. Let Velmora..." was "e Orin's seat. ...").
# Such a box is the width of the screen at most, in the narrow face, and whatever is still too long is drawn closer together.
if defined?(Window_CommandPokemonEx) && !Window_CommandPokemonEx.method_defined?(:prismfall_narrow?)
  class Window_CommandPokemonEx
    def prismfall_narrow?; return @prismfall_narrow ? true : false; end

    def resizeToFit(commands, width = nil)
      super
      return if self.width <= Graphics.width || !Prismfall::NamePlate::ON
      @prismfall_narrow = true
      ruler = Bitmap.new(1, 1)
      Prismfall::NamePlate.speech_font(ruler)
      longest = commands.map { |c| ruler.text_size(c).width }.max
      ruler.dispose
      self.width = [longest + 32 + SpriteWindow_Base::TEXT_PADDING + self.borderX, Graphics.width].min
      refresh
    end

    def drawItem(index, count, rect)
      Prismfall::NamePlate.speech_font(self.contents) if @prismfall_narrow
      super
    end
  end
end
