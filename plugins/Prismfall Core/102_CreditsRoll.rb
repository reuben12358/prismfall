#===============================================================================
# Prismfall Core - 102 The credits (Claude, 2026-12-27; Gemini's ruling in REVIEW 74, PF-67)
#-------------------------------------------------------------------------------
# Between the epilogue going dark and the roads not taken (100): everybody who made this, going up the screen, and under them the ones who
# walked it, going along. You're in front, and your party is behind you. After the Hollow Jewel you're on your own down there.
#
# Hold USE and it goes by quicker; BACK ends it. About a minute if you leave it alone. The words are docs/CREDITS.md's ("The roll", by way of
# 103); whatever music is on stays on, and after the Hollow Jewel there isn't any.
#
# Event usage: Script: pf_credits_roll
# Test: tools/harness/run_roads.rb
#===============================================================================
module Prismfall
  module CreditsRoll
    LINE    = 22                    # pixels from one line to the next
    GAP     = 40                    # and between one part and the one after it
    SPEED   = 40.0                  # pixels a second
    QUICK   = 7                     # times as fast with USE held
    STAGE   = 300                   # the words go up above this line; the walkers are under it
    HOLD    = 3.0                   # seconds the last words stay
    LAST    = "Thank you for playing."

    module_function

    # Every line with where it starts, from the top of the roll: [[:head or :name, text, y], ...], and how long the whole of it is.
    def rows
      y = 0
      out = []
      PARTS.each do |head, names|
        out << [:head, head, y]
        y += LINE + 4
        names.each { |t| out << [:name, t, y]; y += LINE }
        y += GAP
      end
      return out, y
    end

    def seconds; return (rows[1] + STAGE) / SPEED + HOLD; end

    # Who is walking: file names under Graphics/Characters, you first. On Ruin that's all of it.
    def walkers
      me = GameData::PlayerMetadata.get($player.character_ID)&.walk_charset.to_s
      me = nil if me.empty? || !pbResolveBitmap("Graphics/Characters/#{me}")
      return [me].compact if Prismfall::Tallies.ruin?
      return ([me] + $player.party.reject(&:egg?).map { |pk| follower(pk) }).compact
    end

    def follower(pkmn)
      form = (pkmn.form.to_i > 0) ? "_#{pkmn.form}" : ""
      tries = []
      tries << "Followers shiny/#{pkmn.species}#{form}" << "Followers shiny/#{pkmn.species}" if pkmn.shiny?
      tries << "Followers/#{pkmn.species}#{form}" << "Followers/#{pkmn.species}"
      return tries.find { |f| pbResolveBitmap("Graphics/Characters/#{f}") }
    end

    def show
      pbFadeOutIn { Scene.new.main }
      return true
    end

    #---------------------------------------------------------------------------
    class Scene
      GOLD   = Color.new(238, 208, 122)
      WHITE  = Color.new(236, 238, 244)
      GREY   = Color.new(126, 134, 150)
      SHADE  = Color.new(24, 26, 36)

      def main
        @rows, @length = Prismfall::CreditsRoll.rows
        @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @viewport.z = 99999
        @words = Viewport.new(0, 0, Graphics.width, STAGE)
        @words.z = 100000
        @up = {}                                        # row number => its sprite, while it's on the screen
        stage
        curtain(255, 0)
        roll
        goodbye if !@skipped
        curtain(0, 255)
        @up.each_value { |s| drop(s) }
        [@ground, @hint, @edge].each { |s| drop(s) }
        @folk.each { |f| drop(f[:sprite]) }
        @words.dispose
        @viewport.dispose
      end

      def drop(sprite)
        return if !sprite || sprite.disposed?
        sprite.bitmap&.dispose
        sprite.dispose
      end

      # The ground they walk on, them, and a dark edge for the words to come up out of and go into
      def stage
        @ground = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
        @ground.bitmap.fill_rect(0, 0, Graphics.width, Graphics.height, Color.new(6, 7, 12))
        (0...Graphics.width).each do |x|
          a = 90 - ((x - (Graphics.width / 2)).abs * 90 / (Graphics.width / 2))
          @ground.bitmap.fill_rect(x, STAGE + 62, 1, 1, Color.new(238, 208, 122, a))
        end
        @edge = BitmapSprite.new(Graphics.width, STAGE, @words)
        @edge.z = 10
        36.times do |i|
          c = Color.new(6, 7, 12, 255 - (i * 7))
          @edge.bitmap.fill_rect(0, i, Graphics.width, 1, c)
          @edge.bitmap.fill_rect(0, STAGE - 1 - i, Graphics.width, 1, c)
        end
        names = Prismfall::CreditsRoll.walkers
        @folk = names.each_with_index.map do |file, i|
          s = Sprite.new(@viewport)
          s.bitmap = Bitmap.new("Graphics/Characters/#{file}")
          w, h = s.bitmap.width / 4, s.bitmap.height / 4
          s.src_rect.set(0, h * 2, w, h)                # the third row walks right
          s.ox, s.oy = w / 2, h
          s.z = 20 - i
          { :sprite => s, :x => (Graphics.width / 2) + ((names.length - 1) * 23) - (i * 46), :w => w, :h => h, :step => i * 0.37 }
        end
        walk(0.0)
        @hint = BitmapSprite.new(Graphics.width, 24, @viewport)
        @hint.y = Graphics.height - 24
        pbSetSmallFont(@hint.bitmap)
        pbDrawTextPositions(@hint.bitmap, [[_INTL("[C] Hold: faster      [X] Skip"), Graphics.width - 10, 2, :right, GREY, SHADE]])
      end

      def walk(clock, away = 0)
        @folk.each do |f|
          s = f[:sprite]
          s.src_rect.x = f[:w] * (((clock + f[:step]) * 5).to_i % 4)
          s.x, s.y = (f[:x] + away).round, STAGE + 62
        end
      end

      def curtain(from, to)
        16.times do |t|
          c = Color.new(0, 0, 0, from + ((to - from) * (t + 1) / 16))
          @viewport.color = c
          @words.color = c
          Graphics.update
          Input.update
        end
      end

      def line(row)
        kind, text, _y = row
        s = BitmapSprite.new(Graphics.width, LINE + 6, @words)
        (kind == :head) ? pbSetSystemFont(s.bitmap) : pbSetSmallFont(s.bitmap)
        pbDrawTextPositions(s.bitmap, [[_INTL(text), Graphics.width / 2, 2, :center, (kind == :head) ? GOLD : WHITE, SHADE]])
        return s
      end

      def roll
        gone = 0.0                                      # how far the paper has gone up
        last = start = System.uptime
        until gone > @length + STAGE
          Graphics.update
          Input.update
          now = System.uptime
          gone += (now - last) * SPEED * (Input.press?(Input::USE) ? QUICK : 1)
          last = now
          @hint.opacity = 255 - (((now - start - 5) * 90).clamp(0, 255)).to_i
          place(gone)
          walk(now - start)
          next if !Input.trigger?(Input::BACK)
          @skipped = true
          return
        end
      end

      def place(gone)
        @rows.each_with_index do |row, i|
          y = (STAGE + row[2] - gone).round
          if y < -LINE - 8 || y > STAGE
            drop(@up.delete(i)) if @up[i]
          else
            @up[i] ||= line(row)
            @up[i].y = y
          end
        end
      end

      # The last thing it says; and they walk on, off the side of it
      def goodbye
        s = line([:head, LAST, 0])
        s.y = (STAGE / 2) - 14
        s.opacity = 0
        @up[:last] = s
        start = System.uptime
        far = Graphics.width + 80
        loop do
          Graphics.update
          Input.update
          t = System.uptime - start
          s.opacity = (t * 255).to_i.clamp(0, 255)
          walk(t, [t - 0.6, 0].max * far / (HOLD - 0.6))
          break if t >= HOLD || Input.trigger?(Input::BACK) || Input.trigger?(Input::USE)
        end
      end
    end
  end
end

def pf_credits_roll; return Prismfall::CreditsRoll.show; end
