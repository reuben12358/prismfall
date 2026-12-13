#===============================================================================
# Prismfall Core - 036 Dynamic Act-Reactive Title Screens
#-------------------------------------------------------------------------------
# Automatically selects Reuben's signed-off Act-reactive Title Screen artwork
# (`Graphics/Titles/title.png`, `title_act2.png` .. `title_act6.png`, `title_ruin.png`,
# and matching `bg.png` / `bg_act2..6.png` / `bg_ruin.png`) by peeking at the
# player's latest SaveData (V102 STORY_CHAPTER, S160 POSTGAME, and Ruin state).
# Hooks RPG::Cache.title cleanly so both Vanilla Essentials and EBDX Title
# Screens pick up the dynamic Act art automatically with zero crashes!
#===============================================================================
module Prismfall
  module DynamicTitle
    # Returns the suffix ("", "_act2".."_act6", "_ruin") for current save progress.
    def self.suffix_for(chapter:, postgame: false, ruin: false)
      return "_ruin" if ruin
      return "_act6" if postgame
      case chapter.to_i
      when 0..5   then ""
      when 6..9   then "_act2"
      when 10..13 then "_act3"
      when 14..17 then "_act4"
      when 18..25 then "_act5"
      else ""
      end
    end

    def self.title_name_for(chapter:, postgame: false, ruin: false, base: "title")
      suf = suffix_for(chapter: chapter, postgame: postgame, ruin: ruin)
      cand = "#{base}#{suf}"
      return (!suf.empty? && pbResolveBitmap("Graphics/Titles/#{cand}")) ? cand : base
    end

    @cached_sig = nil
    @cached_state = [0, false, false]

    def self.peek_save_state
      return [0, false, false] unless defined?(SaveData) && SaveData.exists?
      path = SaveData::FILE_PATH
      st = File.stat(path) rescue nil
      return [0, false, false] unless st
      sig = [path, st.mtime.to_i, st.size]
      return @cached_state if @cached_sig == sig
      chapter = 0
      postgame = false
      ruin = false
      begin
        # Read-only Marshal peek: avoids SaveData.read_from_file conversions/writes on title renders.
        save = File.open(path, "rb") { |f| Marshal.load(f) }
        if save.is_a?(Hash)
          vars = save[:variables]
          sws  = save[:switches]
          chapter  = vars[102].to_i if vars && vars.respond_to?(:[])
          postgame = !!sws[160]     if sws  && sws.respond_to?(:[])
          pf = save[:prismfall]
          if pf && pf.respond_to?(:narrative) && pf.narrative.is_a?(Hash)
            ruin = !!pf.narrative[:ruin_route]
            postgame ||= !!pf.narrative[:postgame]
          end
        end
      rescue StandardError
        # Corrupt/incompatible save falls back gracefully to Act I title.png
      end
      @cached_sig = sig
      @cached_state = [chapter, postgame, ruin]
      return @cached_state
    end

    def self.current_title_name(base: "title")
      chapter, postgame, ruin = peek_save_state
      return title_name_for(chapter: chapter, postgame: postgame, ruin: ruin, base: base)
    end
  end
end

# Hook RPG::Cache.title safely so both Vanilla Essentials & EBDX pick up Act-reactive titles!
if defined?(RPG::Cache) && RPG::Cache.respond_to?(:title)
  module RPG
    module Cache
      class << self
        alias __prismfall_dyn_title title unless method_defined?(:__prismfall_dyn_title)
        def title(filename, *args)
          if !@pf_in_dyn_title && (filename == "title" || filename == "bg")
            @pf_in_dyn_title = true
            begin
              dyn = Prismfall::DynamicTitle.current_title_name(base: filename)
              filename = dyn if dyn && !dyn.empty?
            ensure
              @pf_in_dyn_title = false
            end
          end
          return __prismfall_dyn_title(filename, *args)
        end
      end
    end
  end
end
