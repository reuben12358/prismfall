# What tools/harness/run_new_story_reach.rb lets stay out of reach on a new save, and why (Claude, 2026-12-24).
# Each was looked at that day. Something here that CAN be reached again is a fault too: the list has to stay true.

# Old switches (S101-S194) that something a new save meets still throws, mostly a Gym's win or a quest. The reach check works
# them out and compares; the text check turns them on for its second reading.
WOKEN = [103, 107, 150, 171, 176, 177, 180, 181, 183, 186, 188, 189].freeze

EXTRA_WAYS = {}                                             # { map => { map => why } }: ways in that no event or edge shows

# Rooms of the old story, and one that was never one
SHUT = {
  166 => "Teo Reyes's cellar (the old Chapter 4)",
  264 => "the Reliquary (the Conclave's vote, the old Chapter 9)",
  265 => "the old Aurel shafts, the same night",
  409 => "a Directorate cell (the old Chapter 16)",
  608 => "the Lowlight after the old story's Shatter; its two quests are on 181 now",
  953 => "Lucent's Glass Court (Rowan's trial, the old Chapter 13)", 954 => "its undercroft",
  955 => "Ilsa's walk through your head (the old Chapter 13)", 956 => "the chapel at the end of it",
  960 => "the Ledger Hall (the old Ruin route's finale)", 961 => "a room off it", 962 => "a room off it", 963 => "a room off it",
  983 => "Voss's office (an old interlude)",
  990 => "the test arena"
}

# Quests that a new save doesn't have
RUIN = "the old Ruin route's contracts; the new route has its own work (design/RUIN_ROUTE.md)"
NINJA = "Fernveil is a village of Pokemon now: Elder Shiftry's rank missions took these over (006 in Prismfall PMD)"
GONE = {
  :CR_OCTAVE => "the old eight singers and their conductor; the new story has its own Travelling Choir, whose sixth voice gives the Eevee (Gemini, PF-14)", :CR_OCTAVE_NINTH_VERSE => "the last verse, which wants all eight",
  :OS_RING_DAY => "the old Ring-Day: the Ring is Brann's, at Gym 16; OS_IRON_HEART has the stone and the explaining",
  :AS_BLACKSMITHS_PRIDE => "the same ring, mended", :AS_FORGE_REMEMBERS => "the same ring, handed over; AS_KILNS_TWIN has the stone",
  :EL_GERALD => "played on the map itself (682, the crown-stand), and he can come with you from there",
  :NA_GARRET => "Garret stands on 263 and fights you himself, from Chapter 8",
  :RUIN_CT_SEAM_CHARGES => RUIN, :RUIN_CT_DEAD_BELLS => RUIN, :RUIN_CT_GRID_LEAK => RUIN, :RUIN_CT_MOTH_ASH => RUIN,
  :RUIN_CT_FORGED_DISPATCH => RUIN, :RUIN_CT_VEIL_REMNANT => RUIN,
  :FV_ACADEMY => NINJA, :FV_CANOPY => NINJA, :FV_SCROLL => NINJA, :FV_SHADOWS => NINJA, :FV_STONE => NINJA, :FV_CROWN => NINJA
}

# Quests no map event starts: the plugin that does
BY_CODE = {
  :FAMILIAR_FACES => "Trials 018", :SQ_BOB => "Trials 019", :ZE_BEAUTY_CONTEST => "Trials 126", :SQ_OPEN_MATS => "Core 044b"
}

# Flags, choices and carried things that something live asks for and nothing live sets. What's behind each was read.
FLAG_OK = {
  /\Ach6_mural[1-4]\z/ => "the four murals set them by number",
  "rb_ch7_gym_won" => "Core 053 sets it when Brann is beaten",
  "fv_welcomed" => "Fernveil's path opens by its five marks too",
  "sakuga_ch17_nyx" => "one line of Nyx's about a raid that isn't in this story",
  "ch13_court" => "the old tribunal's benches and doors: they say something else",
  "ch2_tamsin" => "the old loft scene's choice; the same doors open for Mother Loom's shuttle, which Tamsin gives a new save",
  "ch13_kaito" => "the same benches", "ch2_close" => "Larch's second letter, about the old Matriarch", "ch4_teo" => "a reed-cutter's old line",
  "ch11_anja" => "one margin note", "war_warning" => "a reply from Valen", "war_climax" => "the old war front", "war_legend" => "the same",
  "ch6_drillsite" => "an arrest for the old Duneholt raid", "ch14_thistle_held" => "Thistle on the Darkglass road",
  "pro_fellowship" => "a Meridian card from the old ferry", "fellowship_off" => "the same card, at the Mart",
  "WICKS_LETTER" => "a letter for old Rowan's cell", "wicks_letter_delivered" => "the same", "GALAINVITATION" => "the old Gala's invitation: Glide Cycles gives a new save its Bicycle for the Exhibition preview (V153 >= 1) beside it",
  "HOLLOW" => "a password from the old Lantern Hollow", "ACCORD" => "the Coastwatch door asks for sixteen badges now",
  "vane_step" => "the model ferry in the nursery has its own way in on a new save"
}

NO_THING = {}                                               # { :ITEM => why a new save can't have it }
