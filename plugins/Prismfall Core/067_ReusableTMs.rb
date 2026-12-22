#===============================================================================
# Prismfall - TMs are reusable (Claude, 2026-12-22)
#
# Reuben, 2026-12-22: "tms are reusable". The base project's TMs (TM01-TM1xx, Gen 9 Pack) are FieldUse = TR, so
# Essentials used each one up when it was taught, as Scarlet and Violet do. Every item named TM<number> is a TM
# again here: taught as often as wanted (pbMoveTutorChoose keeps it), kept in the TM pocket without a count,
# bought once at a Mart, drawn with the TM icon. TR items named TR<number> (none in the base today) stay TRs.
# Done on the loaded data, so the PBS files stay the base's.
#===============================================================================
module GameData
  class Item
    TM_ID = /\ATM\d+\z/

    # a TM-numbered item the base made a TR: a TM again
    def pf_reusable_tm!
      @field_use = 3 if @field_use == 5 && @id.to_s =~ TM_ID
    end

    class << self
      alias pf_tm_load load unless method_defined?(:pf_tm_load)
      def load
        pf_tm_load
        self::DATA.each_value { |it| it.pf_reusable_tm! }
      end
    end
  end
end

# the data may already be loaded when the plugins are (a running game reloading its scripts, the test harness)
GameData::Item::DATA.each_value { |it| it.pf_reusable_tm! } if defined?(GameData::Item::DATA)
