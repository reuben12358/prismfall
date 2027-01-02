#===============================================================================
# Prismfall Core - 100 The roads not taken (Claude, 2026-12-27; Gemini's ruling 9, REVIEW 71)
#-------------------------------------------------------------------------------
# "A 'roads not taken' page after the credits. The page shows the shape of what was missed, not how."
#
# So it's a road. It starts at Saltmere on the left and runs through every question the story asked you, and it bends the way your
# answers bent you: up for the land, down for the sums, back to the middle for the people (Core 085's weights, which nothing has
# shown you until now, and which it doesn't name either). Where you answered, the answers you didn't give leave the road and fade out. On the
# right are the places a road can end. Yours is lit; one you've reached on another save has its name; the rest are "???".
#
# LEFT and RIGHT walk back along it: which question that was, and how many ways it could have gone. Nothing says what the others were
# worth, or that anything was: you saw the choices when they were on screen.
#
# Shown at the end of the epilogue (mapgen/layouts/story_reboot_ch20.py), and from the Ledger's Endings page afterwards (Core 019).
# When Routes II and III are built they are two more ENDS, and a fork of their own at Chapters 5 and 9.
#
# Event usage: Script: pf_roads_not_taken
# Test: tools/harness/run_roads.rb
#===============================================================================
module Prismfall
  module Roads
    # [choice key, chapter, what it was]. The names are Gemini's (REVIEW 74); 24 characters is what fits.
    FORKS = [
      [:ch1_tide_stone,     1,  "Saltmere's Tide Stone"],
      [:tessa_ch2,          2,  "Gossamer Shrine at Night"],
      [:ch2_moths,          2,  "Twelve Caged Moths"],
      [:ch4_lumen_split,    4,  "Blackout in Lumen"],
      [:ch6_mirefen_strike, 6,  "Mirefen's Bitter Water"],
      [:ch8_reids_bridge,   8,  "Rain on the Ore-Bridge"],
      [:ch9_siege,          9,  "Two Fronts at Verdance"],
      [:ch10_standoff,      10, "Under the Whale-Ribs"],
      [:ch10_mila_split,    10, "Frostwick or the Drill"],
      [:ch10_kyogre,        10, "Kyogre Under the Ice"],
      [:ch11_broadcast,     11, "The Last Page on the Air"],
      [:ch12_throne,        12, "The Falling Glass Arch"],
      [:ch12_ruin_ponr,     12, "The Unset Mind Plate"],
      [:ch14_gate_order,    14, "Crownhaven's Gate Order"],        # a stand-in name, for Gemini (REVIEW 94 made it a question)
      [:ch18_front,         18, "The Glass Dunes Front"],
      [:ch18_fire,          18, "Around the Rimed Fire"],
      [:ch20_door,          20, "The Eighteenth Door"]
    ].freeze
    # Answers a new save can't give (Core 053: from before 2026-12-27).
    RETIRED = { :ch10_mila_split => [:reid_returns] }.freeze

    # Where a road can end => how high on the page (0 the top, 1 the middle, 2 the bottom of the three; Ruin is under all of them).
    ENDS = { :END_RB_OPEN_SKY => 0.0, :END_RB_SEVEN_HEARTHS => 1.0, :END_RB_QUIET_VIGIL => 2.0, :END_RB_HOLLOW_JEWEL => 3.0 }.freeze
    LANE = { :land => 0.0, :people => 1.0, :sums => 2.0 }.freeze

    module_function

    def answer(key); return Prismfall::Choices.get(key); end

    # The story is over on this save: there is a road to look at.
    def finished?
      return false if !Prismfall::Reboot.act1?
      return !ending.nil?
    end

    def ending
      id = Prismfall.state.narrative[:ending]
      return ENDS.key?(id) ? id : nil
    end

    def values(key)
      return Prismfall::Narrative::CHOICES[key][:values] - (RETIRED[key] || []) if !(RETIRED[key] || []).include?(answer(key))
      return Prismfall::Narrative::CHOICES[key][:values]
    end

    # The questions this save was asked, in order: [{ :key, :chapter, :name, :took, :others }, ...]. The Eighteenth Door is only a question
    # if it was open; the Mind Plate is a fork for everybody, whether or not they ever saw it (that's the shape of it).
    def forks
      return FORKS.map { |key, ch, name|
        took = answer(key)
        next nil if !Prismfall::Narrative::CHOICES[key]
        next nil if key == :ch20_door && !Prismfall::EarnedEnding.door_open?
        took = :canon if key == :ch12_ruin_ponr && took.nil?
        next nil if took.nil?
        { :key => key, :chapter => ch, :name => name, :took => took, :others => values(key) - [took] }
      }.compact
    end

    # One question further along: how high the road is after an answer, from where it was. What an answer leans on pulls it that way, by
    # what it weighs; what leans nowhere leaves it where it is. (The latest answers show most: it's a road, not the score. The end of
    # it is the ending itself, which Core 099 settles.)
    PULL = 0.19
    def onward(height, key, value)
      Prismfall::Beliefs.pull(key, value).each { |b, n| height += (LANE[b] - height) * PULL * n }
      return height
    end

    # The whole page as numbers: [[fork, height before it, height after it, [the height each other answer would have gone to]], ...]
    def path
      low = ENDS[:END_RB_HOLLOW_JEWEL]
      here = 1.0                                          # everybody starts from the same pier, in the middle
      return forks.map do |f|
        before = here
        go = lambda { |v| (v == :ruin || (before >= low && f[:chapter] > 12)) ? low : ((v == :canon) ? before.clamp(0.0, 2.0) : onward(before, f[:key], v)) }
        here = go.call(f[:took])
        [f, before, here, f[:others].map(&go)]
      end
    end

    # [endings reached on this machine, all of them, stories cut short found, all of them]
    def counts
      l = Prismfall::Ledger
      ids = l.game_over_ids
      return [ENDS.keys.count { |id| l.ending_seen?(id) }, ENDS.length, ids.count { |id| l.game_over_found?(id) }, ids.length]
    end

    def show
      return false if !finished?
      pbFadeOutIn { Scene.new.main }
      return true
    end

    #---------------------------------------------------------------------------
    class Scene
      LEFT, RIGHT = 26, 362                     # the first question, and where the roads end
      TOP, STEP   = 74, 60                      # the highest road, and how far apart they are
      PANEL_Y     = 292
      REVEAL      = 150                         # frames it takes to draw (USE or BACK shows it all)
      STUB        = 34
      GOLD        = Color.new(238, 208, 122)
      GREY        = Color.new(150, 156, 168)
      DIM         = Color.new(112, 134, 168)

      def main
        @ui = Prismfall::InternalUI
        @path = Prismfall::Roads.path
        @index = nil
        @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @viewport.z = 99999
        @layers = %i[bg stubs road marks panel].each_with_index.to_h do |k, i|
          spr = BitmapSprite.new(Graphics.width, Graphics.height, @viewport)
          spr.z = i
          [k, spr]
        end
        draw_back
        draw_stubs
        draw_road
        draw_marks
        draw_panel
        @head = BitmapSprite.new(12, 12, @viewport)
        @head.z = 10
        @head.visible = false
        @layers[:marks].opacity = @layers[:panel].opacity = 0
        @layers[:road].src_rect.width = @layers[:stubs].src_rect.width = 1
        dot(@head.bitmap, 6, 6, 5, Color.new(255, 244, 208))
        curtain(255, 0)
        reveal
        look_back
        curtain(0, 255)
        @head.dispose
        @layers.each_value(&:dispose)
        @viewport.dispose
      end

      def curtain(from, to)
        16.times do |t|
          @viewport.color = Color.new(0, 0, 0, from + ((to - from) * (t + 1) / 16))
          Graphics.update
          Input.update
        end
      end

      def y_of(height); return (TOP + (STEP * height)).to_f; end

      # Where on the page question number i is. The last stretch belongs to the ending.
      def x_of(i)
        n = [@path.length, 1].max
        return LEFT + (((RIGHT - 54 - LEFT) * i) / n.to_f).round
      end

      # The road's height at each x: [[x0, y0, x1, y1], ...], one bend after each question and one into the ending.
      def bends
        return @bends if @bends
        y = y_of(1.0)
        @bends = []
        @path.each_with_index do |(_f, _before, after, _alts), i|
          @bends.push([x_of(i), y, x_of(i + 1), y_of(after)])
          y = y_of(after)
        end
        @bends.push([x_of(@path.length), y, RIGHT, y_of(Prismfall::Roads::ENDS[Prismfall::Roads.ending] || 1.0)])
        return @bends
      end

      def ease(t); return t * t * (3 - (2 * t)); end

      def y_at(x)
        b = bends.find { |x0, _y0, x1, _y1| x >= x0 && x <= x1 } || ((x < LEFT) ? bends.first : bends.last)
        t = ((x - b[0]) / [(b[2] - b[0]).to_f, 1].max).clamp(0.0, 1.0)
        return b[1] + ((b[3] - b[1]) * ease(t))
      end

      # A soft-edged line from (x0, y0) to (x1, y1), eased. fade: it goes out along the way.
      def stroke(bmp, x0, y0, x1, y1, thick, color, fade = false)
        span = [(x1 - x0).to_f, 1].max
        (x0.round..x1.round).each do |x|
          t = ((x - x0) / span).clamp(0.0, 1.0)
          y = y0 + ((y1 - y0) * ease(t))
          slope = (y1 - y0) * 6 * t * (1 - t) / span
          half = thick / 2.0 * Math.sqrt(1 + (slope * slope))
          alpha = color.alpha * (fade ? (1 - t)**0.8 : 1)
          column(bmp, x, y - half, y + half, color, alpha)
        end
      end

      # One pixel wide, from y0 to y1, its two ends as faint as they are thin.
      def column(bmp, x, y0, y1, color, alpha)
        top = y0.ceil
        bot = y1.floor
        put = lambda { |y, h, a| bmp.fill_rect(x, y, 1, h, Color.new(color.red, color.green, color.blue, a.round)) if h > 0 && a >= 1 }
        put.call(top, bot - top, alpha)
        put.call(top - 1, 1, alpha * (top - y0))
        put.call(bot, 1, alpha * (y1 - bot))
      end

      def dot(bmp, cx, cy, r, color)
        (-r..r).each do |dx|
          h = Math.sqrt([(r * r) - (dx * dx), 0].max)
          column(bmp, cx + dx, cy - h, cy + h, color, color.alpha) if h > 0
        end
      end

      def draw_back
        bmp = @layers[:bg].bitmap
        @ui.draw_backdrop(bmp)
        @ui.draw_header(bmp, _INTL("The Roads Not Taken"), $player ? $player.name : nil)
        @ui.draw_footer(bmp, _INTL("[Left / Right] Look back along it   [X] Close"))
      end

      def draw_stubs
        bmp = @layers[:stubs].bitmap
        @path.each_with_index do |(_f, _before, after, alts), i|
          x = x_of(i)
          y = bends[i][1]
          # each one leaves the road at an angle you can see, whatever it was worth: never closer than 13 to the road or to another
          kept = [y_of(after)]
          alts.map { |a| y_of(a) }.sort_by { |a| (a - kept[0]).abs }.each do |want|
            way = (want < kept[0] || (want == kept[0] && kept.any? { |k| k > kept[0] })) ? -1 : 1
            want += way while kept.any? { |k| (k - want).abs < 13 }
            kept.push(want)
            stroke(bmp, x, y, x + STUB, want, 2, DIM, true)
          end
        end
        # the other ends, and the last of the way to them
        Prismfall::Roads::ENDS.each do |id, lane|
          next if id == Prismfall::Roads.ending
          (RIGHT - 40..RIGHT - 6).each { |px| column(bmp, px, y_of(lane) - 1, y_of(lane) + 1, DIM, 150 * (px - RIGHT + 40) / 34.0) }
        end
      end

      def draw_road
        bmp = @layers[:road].bitmap
        ruin = Prismfall::Roads.ending == :END_RB_HOLLOW_JEWEL
        bends.each_with_index do |(x0, y0, x1, y1), i|
          gone = ruin && i > (@path.index { |f, *_r| f[:key] == :ch12_ruin_ponr } || 0) - 1
          stroke(bmp, x0, y0, x1, y1, 4, gone ? GREY : GOLD)
        end
        @path.each_index { |i| dot(bmp, x_of(i), bends[i][1].round, 4, Color.new(250, 236, 196)) }
      end

      def draw_marks
        bmp = @layers[:marks].bitmap
        pbSetSmallFont(bmp)
        bmp.font.size = 15
        # the chapters, once each
        texts = []
        last = nil
        @path.each_with_index do |(f, *_r), i|
          texts.push([f[:chapter].to_s, x_of(i), 44, :center, @ui::TEXT_DIM, @ui::SHADOW]) if f[:chapter] != last
          last = f[:chapter]
        end
        Prismfall::Roads::ENDS.each do |id, lane|
          y = y_of(lane).round
          mine = id == Prismfall::Roads.ending
          seen = Prismfall::Ledger.ending_seen?(id)
          dot(bmp, RIGHT, y, mine ? 7 : 5, mine ? GOLD : DIM)
          dot(bmp, RIGHT, y, 3, @ui::BG_DARK) if !mine
          name = (mine || seen) ? _INTL(Prismfall::Reboot::ENDINGS[id][:name]) : "???"
          texts.push([name, RIGHT + 14, y - 5, :left, mine ? GOLD : (seen ? @ui::TEXT_WHITE : @ui::TEXT_DIM), @ui::SHADOW])
        end
        pbDrawTextPositions(bmp, texts)
      end

      def draw_panel
        bmp = @layers[:panel].bitmap
        bmp.clear
        w = Graphics.width
        @ui.draw_box(bmp, 10, PANEL_Y, w - 20, 56)
        pbSetSmallFont(bmp)
        bmp.font.size = 18
        if @index.nil?
          ends, all_ends, cut, all_cut = Prismfall::Roads.counts
          pbDrawTextPositions(bmp, [[_INTL("Endings you've reached: {1} of {2}", ends, all_ends), 24, PANEL_Y + 8, :left, @ui::TEXT_WHITE, @ui::SHADOW],
                                    [_INTL("Stories cut short: {1} of {2}", cut, all_cut), 24, PANEL_Y + 30, :left, @ui::TEXT_MUTED, @ui::SHADOW]])
          return
        end
        f = @path[@index][0]
        x = x_of(@index)
        y = bends[@index][1].round
        dot(bmp, x, y, 8, Color.new(255, 244, 208, 110))
        dot(bmp, x, y, 4, Color.new(255, 255, 255))
        pbDrawTextPositions(bmp, [[_INTL("Chapter {1}", f[:chapter]), 24, PANEL_Y + 8, :left, @ui::TEXT_MUTED, @ui::SHADOW],
                                  [_INTL(f[:name]), 24, PANEL_Y + 30, :left, @ui::TEXT_WHITE, @ui::SHADOW]])
        n = f[:others].length + 1
        n.times do |i|
          cx = w - 30 - ((n - 1 - i) * 22)
          dot(bmp, cx, PANEL_Y + 28, 6, (i == 0) ? GOLD : DIM)
          dot(bmp, cx, PANEL_Y + 28, 4, @ui::PANEL_BG) if i > 0
        end
      end

      # It draws itself from the left, with the light at its head; the ends come up when it gets there.
      def reveal
        w = Graphics.width
        (0..REVEAL).each do |t|
          x = LEFT + ((RIGHT - LEFT) * ease(t / REVEAL.to_f)).round
          @layers[:road].src_rect.width = x + 1
          @layers[:stubs].src_rect.width = [x - 6, 1].max
          @head.x = x - 6
          @head.y = y_at(x).round - 6
          @head.visible = true
          Graphics.update
          Input.update
          break if Input.trigger?(Input::USE) || Input.trigger?(Input::BACK)
        end
        @layers[:road].src_rect.width = w
        @layers[:stubs].src_rect.width = w
        @head.visible = false
        20.times do |t|
          @layers[:marks].opacity = @layers[:panel].opacity = 255 * (t + 1) / 20
          Graphics.update
          Input.update
        end
      end

      def look_back
        loop do
          Graphics.update
          Input.update
          if Input.trigger?(Input::BACK) || Input.trigger?(Input::USE)
            pbPlayCloseMenuSE
            break
          end
          step = 0
          step = 1 if Input.repeat?(Input::RIGHT)
          step = -1 if Input.repeat?(Input::LEFT)
          next if step == 0 || @path.empty?
          @index = @index.nil? ? ((step > 0) ? 0 : @path.length - 1) : (@index + step) % @path.length
          pbPlayCursorSE
          draw_panel
        end
      end
    end
  end
end

def pf_roads_not_taken; return Prismfall::Roads.show; end
