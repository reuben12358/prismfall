#===============================================================================
# Prismfall Core - the plate that comes down with a place's name on it.  (Claude 2027-01-02)
#
# Two things were wrong.  188 of the 682 names are longer than the plate, and the end of the name fell off it: "Skyreach - Lower
# Gantries" said "Skyreach - Lower".  And the game has nine plates, drawn for caves, cities, forests, lakes, parks, roads, seas and
# towns, and we hung the plain grey one everywhere.
#   * A place inside a place ("Skyreach - Lower Gantries") has the big one on the first line and the small one under it.
#   * Any other name too long for the line is written smaller, and on two lines if it still doesn't go.
#   * The plate goes by the kind of place: KINDS below, by map; then what its battles look like; then the plain one, for indoors.
# A map that names a plate in its metadata (LocationSign) keeps it.
#===============================================================================
module Prismfall
  module PlacePlates
    ROOM = 228                     # how wide a line can be on the plate, in dots
    KINDS = {
      "HGSS town"   => [100, 120, 160, 167, 220, 530, 570, 590, 610, 630, 650, 670, 690, 710, 730, 750, 770, 830, 850, 870, 890,
                        930, 931, 970, 973],
      "HGSS city"   => [140, 146, 147, 180, 181, 194, 195, 196, 200, 203, 204, 205, 214, 240, 243, 245, 248, 249, 260, 280, 283, 284, 285,
                        296, 300, 303, 304, 305, 309, 314, 320, 323, 324, 326, 340, 343, 346, 347, 360, 380, 400, 420, 423, 425, 440, 460,
                        480, 482, 483, 486, 495, 496, 497, 498, 499, 608, 746, 753, 768, 921, 922, 924, 927, 963, 977],
      "HGSS route"  => [520, 521, 527, 528, 540, 552, 560, 561, 566, 568, 577, 578, 579, 581, 592, 593, 594, 595, 600, 601, 602, 603,
                        612, 613, 620, 621, 628, 632, 634, 635, 640, 652, 660, 661, 662, 666, 668, 672, 673, 692, 693, 700, 712, 720, 721,
                        724, 726, 732, 740, 748, 755, 756, 760, 761, 772, 773, 780, 781, 788, 790, 800, 801, 810, 811, 820, 828, 832, 861,
                        872, 880, 886, 892, 893, 920, 925, 926, 929, 971],
      "HGSS forest" => [524, 525, 529, 562, 563, 663, 682, 698, 701, 703, 708, 741, 743, 752, 808, 841, 860],
      "HGSS park"   => [294, 489, 681, 688, 868, 888, 975],
      "HGSS lake"   => [424, 580, 588, 633, 641, 648, 728, 742, 821],
      "HGSS sea"    => [541, 658, 733, 900, 901, 905, 972, 974]
    }
    BY_MAP = KINDS.each_with_object({}) { |(plate, maps), h| maps.each { |m| h[m] ||= plate } }

    BUILT   = /Gym|Keep|Athenaeum|Palace|Necropolis|Bell Tower|Lift Galleries/     # cut in rock or not, somebody's building: the plain plate

    module_function

    def plate_for(map_id)
      return BY_MAP[map_id] if BY_MAP[map_id]
      data = GameData::MapMetadata.try_get(map_id)
      return nil if data && data.name.to_s[BUILT]
      return "HGSS cave" if data && !data.outdoor_map && data.battle_background.to_s[/\A(?:cave|rocky|volcan|ice|marsh|sand|water|mountain)/]
      return nil
    end

    # -> nil if the engine's own way of writing it will do, or the lines to write small
    def lines(name)
      return name.split(" - ", 2) if name.include?(" - ")
      return nil if yield(name, false) <= ROOM
      return [name] if yield(name, true) <= ROOM
      words = name.split
      cut = (1...words.length).min_by { |i| (words[0, i].join(" ").length - words[i..].join(" ").length).abs }
      return [words[0, cut].join(" "), words[cut..].join(" ")]
    end
  end
end

if defined?(LocationWindow)
  module Prismfall
    module PlacePlatesWindow
      def initialize(name, graphic_name = nil)
        @pf_name = name
        if graphic_name == Settings::DEFAULT_LOCATION_SIGN_GRAPHIC
          own = Prismfall::PlacePlates.plate_for($game_map.map_id)
          graphic_name = own if own && pbResolveBitmap("Graphics/UI/Location/#{own}")
        end
        super(name, graphic_name)
      end

      def apply_style(graphic_name)
        super
        return if !@graphic.is_a?(Sprite) || !graphic_name.to_s.start_with?("HGSS")
        bmp = Bitmap.new(@graphic.bitmap.width, @graphic.bitmap.height)
        bmp.blt(0, 0, @graphic.bitmap, @graphic.bitmap.rect)
        said = Prismfall::PlacePlates.lines(@pf_name) do |text, small|
          small ? pbSetSmallFont(bmp) : pbSetSystemFont(bmp)
          bmp.text_size(text).width
        end
        return bmp.dispose if !said
        pbSetSmallFont(bmp)
        _f, base, shadow = Settings::LOCATION_SIGN_GRAPHIC_STYLES[:hgss].find { |s| s[0] == graphic_name }
        top = said.length == 1 ? 24 : 16
        pbDrawTextPositions(bmp, said.each_with_index.map { |t, i| [t, bmp.width / 2, top + (i * 18), :center, base, shadow] })
        @pf_plate = bmp
        @graphic.bitmap = bmp
        @window.text = ""
      end

      def dispose
        super
        @pf_plate&.dispose
        @pf_plate = nil
      end
    end
  end
  LocationWindow.prepend(Prismfall::PlacePlatesWindow)
end
