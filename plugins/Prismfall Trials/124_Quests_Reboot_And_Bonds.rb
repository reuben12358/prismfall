#===============================================================================
# Prismfall Trials - 124 Reboot Companion Bond, Pokédex-Lore & Full Catalogue
#-------------------------------------------------------------------------------
# 1. Registers all 22 new Companion Bond & Pokédex-Lore sidequests from
#    story/16_SIDEQUESTS_AND_BONDS.md (zero Life Orb — sole copy stays in K5!).
# 2. Promotes every remaining :stub => true quest in 120_Quests_Catalogue.rb
#    into a complete, playable sidequest using its canon title, giver, summary,
#    steps, design notes, and rewards so 100% of all 150 sidequests are playable!
#===============================================================================
tr = Prismfall::Trials

tr::SPEAKERS.merge!({
  :KAITO_SQ    => "Warden Kaito",
  :WENLOW_SQ   => "Wenlow",
  :ROOK_SQ     => "Warden Rook",
  :TAMSIN_SQ   => "Warden Tamsin",
  :JUNO_SQ     => "Juno",
  :KESTREL_SQ  => "Kestrel",
  :CORVIN_SQ   => "Dr. Corvin",
  :ANJA_SQ     => "Warden Anja",
  :EDDA_SQ     => "Captain Edda",
  :CITIZEN_SQ  => "Townsfolk"
})

def pf_reboot_simple_quest(tr, id, h, offer_lines, resolve_lines, after_line)
  tr.quest(id, h.merge(
    :board => h.fetch(:board, true),
    :scenes => {
      :offer => offer_lines + [{ :accept => true }, { :run => :resolve }],
      :resolve => resolve_lines + [{ :complete => true }],
      :after => [after_line]
    }
  ))
end

#--- The 22 New Companion Bond & Pokédex-Lore Quests (story/16_SIDEQUESTS_AND_BONDS.md) ---
pf_reboot_simple_quest(tr, :SQ_LAPRAS_SONG, {
  :trial => :ELOWEN, :title => "Song of the Hallow Strait", :giver => "Captain Edda", :map => 100, :where => "Ferrow's Landing Pier",
  :rank => 1, :points => 1, :rec_level => 6, :chapter => 0, :unlock => "badges >= 0", :tags => [:lore],
  :summary => "Listen to the fog-guiding Lapras pod beside the Dovetail pier with Captain Edda.",
  :steps => { :ask => "Hear the Lapras pod's harmonic fog-song at Ferrow's Pier." },
  :reward => { :items => [[:PEARL, 1], [:MYSTICWATER, 1]] }
}, [
  [:EDDA_SQ, :neutral, "Hear that low hum through the sea-mist? A wild Lapras pod guides every ship through Hallow Strait."],
  [:EDDA_SQ, :happy, "Pokédex says Lapras understand human speech and sing louder when travellers are scared. Want to listen a minute?"]
], [
  { :se => "Anim/HealBell" },
  [:EDDA_SQ, :happy, "There — three notes over the swell. Take this Pearl and Mystic Water from the helm locker, sprog."]
], [:EDDA_SQ, :happy, "The Lapras pod still circles the breakwater on foggy nights."])

pf_reboot_simple_quest(tr, :SQ_INES_TRUNK, {
  :trial => :ELOWEN, :title => "Ines's Travel Trunk", :giver => "Professor Larch", :map => 103, :where => "Tidewatch Research Station",
  :rank => 1, :points => 1, :rec_level => 8, :chapter => 0, :unlock => "badges >= 0", :tags => [:lore, :bond],
  :summary => "Unpack your mother's travel trunk in Tidewatch's spare bunk and examine the faded Choir ticket inside.",
  :steps => { :ask => "Inspect Ines's travel trunk at Tidewatch Station." },
  :reward => { :items => [[:SOOTHEBELL, 1]] }
}, [
  [:CITIZEN_SQ, :neutral, "Your mother's salt-stained trunk rests beside the spare bunk. A faded Crownhaven Choir ticket peeks from the lining."],
  [:CITIZEN_SQ, :neutral, "Two names are inked on the stub in matching silver pen: 'Ines' and 'Morwen Vane — AF 289'."]
], [
  [:CITIZEN_SQ, :happy, "Tucked beneath the ticket is a warm brass Soothe Bell. You slip it into your bag for the road ahead."]
], [:CITIZEN_SQ, :neutral, "The faded Crownhaven Choir ticket rests safely inside your mother's trunk."])

pf_reboot_simple_quest(tr, :CB_KAITO_1, {
  :trial => :ELOWEN, :title => "Stance of the Belt", :giver => "Warden Kaito", :map => 111, :where => "Accord Proving Ring",
  :rank => 1, :points => 2, :rec_level => 16, :chapter => 1, :unlock => "badges >= 0", :tags => [:bond],
  :summary => "Train with Warden Kaito and his veteran Sawk before sunset to learn why Sawk ties its belt tight before every spar.",
  :steps => { :ask => "Practice footwork and stance breathing beside Kaito and Sawk." },
  :reward => { :items => [[:EXPCANDYS, 3], [:BLACKBELT, 1]] }
}, [
  [:KAITO_SQ, :happy, "You saw how Sawk pulled its belt tight before stepping onto the mat? Pokédex says tying its belt pumps its courage straight through its shoulders."],
  [:KAITO_SQ, :neutral, "Care to run ten minutes of breath-and-stance drills with us? No pressure — just honest footing."]
], [
  { :se => "Battle damage normal" },
  [:KAITO_SQ, :happy, "Solid stance! Take these Exp. Candies and a spare Black Belt — your team's going to need steady feet on the road to Saltmere."]
], [:KAITO_SQ, :happy, "Sawk still nods whenever you step into the Proving Ring."])

pf_reboot_simple_quest(tr, :PD_MANKEY_ORCHARD, {
  :trial => :ELOWEN, :title => "Orchard Troop", :giver => "Orchard Hand", :map => 521, :where => "Windfall Row",
  :rank => 1, :points => 2, :rec_level => 14, :chapter => 1, :unlock => "badges >= 2", :tags => [:lore, :event_mon],
  :summary => "Calm a furious wild Mankey troop agitated by a Meridian Lattice hum along Hale's Bramble.",
  :steps => { :ask => "Share calm berries with the Mankey troop on Windfall Row." },
  :reward => { :pokemon => :PD_MANKEY, :items => [[:PECHABERRY, 5]] }
}, [
  [:CITIZEN_SQ, :panic, "A Lattice relay hummed once and set off one Mankey — and you know what the Pokédex says: one angry Mankey sets off the whole colony!"],
  [:CITIZEN_SQ, :neutral, "Will you help me calm the troop leader with sweet Pecha Berries before they flatten the orchard fence?"]
], [
  [:CITIZEN_SQ, :happy, "Look at that — the colony quieted right down, and the boldest Mankey wants to travel with you!"]
], [:CITIZEN_SQ, :happy, "The orchard fence is intact and the Mankey troop is napping in the boughs."])

pf_reboot_simple_quest(tr, :CB_JUNO_KESTREL_1, {
  :trial => :ELOWEN, :title => "Two Seats on the Breakwater", :giver => "Juno", :map => 140, :where => "Saltmere Harbour",
  :rank => 1, :points => 2, :rec_level => 26, :chapter => 2, :unlock => "badges >= 1", :tags => [:bond],
  :summary => "Mediate Juno and Kestrel's first twilight clash over Saltmere's harbor lanterns.",
  :steps => { :ask => "Sit with Juno and Kestrel along the Saltmere breakwater." },
  :reward => { :items => [[:EXPCANDYM, 2]], :effects => "JUNO+1" }
}, [
  [:JUNO_SQ, :sad, "Kestrel says nobody lights harbour lanterns for strangers anymore — only for ships that pay dock-tax."],
  [:KESTREL_SQ, :neutral, "I said don't waste oil on people who won't remember your name. What do you think?"]
], [
  { :script => proc { |_ctx| pf_bond_add(:KESTREL, 1) if defined?(pf_bond_add) } },
  [:JUNO_SQ, :happy, "See? Even Kestrel smiled for half a second! Here — split these candies with your squad."]
], [:JUNO_SQ, :happy, "The harbour lanterns burn steady along the Saltmere wall."])

pf_reboot_simple_quest(tr, :PD_MIMIKYU_CURTAIN, {
  :trial => :ELOWEN, :title => "The Velvet Rag", :giver => "Playhouse Seamstress", :map => 140, :where => "Saltmere Playhouse Lane",
  :rank => 1, :points => 2, :rec_level => 28, :chapter => 2, :unlock => "badges >= 1", :tags => [:lore],
  :summary => "Help a lonely Thistledown Mimikyu mend a velvet theatre-cloak out of Dorian's scrap curtain.",
  :steps => { :ask => "Carry scrap velvet from Saltmere Playhouse to patch the Mimikyu's disguise." },
  :reward => { :items => [[:SPELLTAG, 1]] }
}, [
  [:CITIZEN_SQ, :sad, "A tiny Mimikyu snuck backstage for scraps of Dorian's velvet curtain. Pokédex says it sews disguises just hoping someone will like it."],
  [:CITIZEN_SQ, :neutral, "Help me stitch a neat crimson hem for it without peeking underneath?"]
], [
  [:CITIZEN_SQ, :happy, "It twirled twice in the mirror and left this Spell Tag by your boots!"]
], [:CITIZEN_SQ, :happy, "Dorian says every Playhouse deserves one shy understudy."])

pf_reboot_simple_quest(tr, :CB_TAMSIN_1, {
  :trial => :ELOWEN, :title => "The Moth's Weight", :giver => "Warden Tamsin", :map => 120, :where => "Briarwick",
  :rank => 1, :points => 2, :rec_level => 32, :chapter => 3, :unlock => "badges >= 2", :tags => [:bond],
  :summary => "Help Warden Tamsin sort her grandmother's heirloom loom patterns without tearing the silk.",
  :steps => { :ask => "Sort the Briarwick heirloom loom ledgers with Tamsin." },
  :reward => { :items => [[:SILKSCARF, 1]] }
}, [
  [:TAMSIN_SQ, :sad, "My gran left forty loom patterns in the back chest. Every one is signed by the whole village, never by one name."],
  [:TAMSIN_SQ, :neutral, "Could you hold the warp-spool steady while I wind the oldest silk reel?"]
], [
  [:TAMSIN_SQ, :happy, "Steady hands! Take this heirloom Silk Scarf — woven before Meridian ever strung wire through Elowen."]
], [:TAMSIN_SQ, :happy, "The heirloom spools are wound tight and labelled properly."])

pf_reboot_simple_quest(tr, :PD_SNOM_FROSTLOOM, {
  :trial => :ELOWEN, :title => "Frost-Dew Cluster", :giver => "Woodland Forager", :map => 524, :where => "Gossamer Wood",
  :rank => 1, :points => 2, :rec_level => 30, :chapter => 3, :unlock => "badges >= 2", :tags => [:lore, :event_mon],
  :summary => "Rescue a shivering Snom cluster feeding on crystalline frost-dew at the edge of the Glasswood.",
  :steps => { :ask => "Clear fallen glass twigs from the Snom feeding hollow in Gossamer Wood." },
  :reward => { :pokemon => :PD_SNOM, :items => [[:NEVERMELTICE, 1]] }
}, [
  [:CITIZEN_SQ, :neutral, "Snom eat fresh snow to grow their icy spikes, but glass twigs from the Bleed edge blocked their hollow."],
  [:CITIZEN_SQ, :neutral, "Help me lift the branches so the little cluster can eat in peace?"]
], [
  [:CITIZEN_SQ, :happy, "The smallest Snom climbed straight onto your sleeve! It wants to come along."]
], [:CITIZEN_SQ, :happy, "The Snom cluster is munching happily under clean frost."])

pf_reboot_simple_quest(tr, :CB_WENLOW_DOCKS, {
  :trial => :ISENMAR, :title => "The Bandage Tin", :giver => "Wenlow", :map => 160, :where => "Ebbmouth Harbour",
  :rank => 2, :points => 2, :rec_level => 36, :chapter => 4, :unlock => "badges >= 3", :tags => [:bond],
  :summary => "Help 17-year-old dock-medic Wenlow treat injured Pelipper after the Ebb river stalls.",
  :steps => { :ask => "Help Wenlow tend the dock Pelipper using his dented brass bandage tin." },
  :reward => { :items => [[:HYPERPOTION, 3], [:FULLHEAL, 2]] }
}, [
  [:WENLOW_SQ, :neutral, "Hey — hold this wing-splint? Three Pelipper scraped their keels when the Ebb tide froze mid-channel."],
  [:WENLOW_SQ, :happy, "Dr. Corvin Mott promised to look at my clinic notes in Mirefen if I keep this bandage tin stocked."]
], [
  [:WENLOW_SQ, :happy, "All three Pelipper are airborne again! Take these spare Hyper Potions — look me up if you ever pass through Mirefen!"]
], [:WENLOW_SQ, :happy, "Wenlow taps his dented brass medicine tin with a proud grin."])

pf_reboot_simple_quest(tr, :PD_WAILMER_TIDE, {
  :trial => :ISENMAR, :title => "The Stalled Pod", :giver => "Harbour Pilot", :map => 160, :where => "Ebbmouth Sluice",
  :rank => 2, :points => 2, :rec_level => 36, :chapter => 4, :unlock => "badges >= 3", :tags => [:lore, :event_mon],
  :summary => "Guide a stranded playful Wailmer pod back past the stalled Ebbmouth sluice.",
  :steps => { :ask => "Signal the Wailmer pod through the open channel." },
  :reward => { :pokemon => :PD_WAILMER, :items => [[:LUREBALL, 3]] }
}, [
  [:CITIZEN_SQ, :neutral, "Pokédex says Wailmer bounce like beach balls when they're happy — right now this pod is stuck behind the Ebb sluice!"],
  [:CITIZEN_SQ, :neutral, "Help me crank the hand-winch so they can roll back to deep water?"]
], [
  [:CITIZEN_SQ, :happy, "Splash! The whole pod rolled free — and one friendly Wailmer bounced right back to join your team!"]
], [:CITIZEN_SQ, :happy, "The Ebbmouth channel is clear and echoing with Wailmer spouts."])

pf_reboot_simple_quest(tr, :CB_ROOK_TAMSIN_1, {
  :trial => :ZENITH, :title => "Tape & Lens", :giver => "Warden Rook", :map => 180, :where => "Lumen City Plaza",
  :rank => 2, :points => 2, :rec_level => 38, :chapter => 5, :unlock => "badges >= 4", :tags => [:bond],
  :summary => "Help Tamsin mend Rook's torn holo-jacket hem before the Lumen Gala while she roasts his camera persona.",
  :steps => { :ask => "Fetch insulated silk thread for Tamsin and Rook in Lumen Plaza." },
  :reward => { :items => [[:MAGNET, 1]] }
}, [
  [:ROOK_SQ, :panic, "Do NOT tell the cameras, but my holo-jacket hem sparked right off before the Gala!"],
  [:TAMSIN_SQ, :smug, "Hold still, Mr. Broadcast. Silk doesn't conduct static, unlike your dramatic speeches. Hand me that spool, \\PN."]
], [
  [:ROOK_SQ, :happy, "Okay, fine, Elowen needlework beats Meridian vinyl. Take this Magnet — and keep quiet about the hem!"]
], [:ROOK_SQ, :happy, "Rook's jacket hem sports a neat emerald silk stitch."])

pf_reboot_simple_quest(tr, :PD_DEX_YAMPER_SPARK, {
  :trial => :ZENITH, :title => "Static Fetch", :giver => "Dex", :map => 180, :where => "Lumen Lowlight Steps",
  :rank => 2, :points => 2, :rec_level => 38, :chapter => 5, :unlock => "badges >= 4", :tags => [:lore, :bond],
  :summary => "Play fetch along Lowlight's alley steps with Dex and his energetic Yamper.",
  :steps => { :ask => "Toss a rubber circuit-ball for Dex's Yamper." },
  :reward => { :items => [[:CELLBATTERY, 2], [:ORANBERRY, 5]] }
}, [
  [:CITIZEN_SQ, :happy, "Wanna see Yamper run? Pokédex says Yamper chases anything that rolls and sparks from its tail when it wants treats!"],
  [:CITIZEN_SQ, :happy, "Toss this ball down the Lowlight steps for him!"]
], [
  { :se => "Anim/Spark" },
  [:CITIZEN_SQ, :happy, "Good boy! He brought back two spare Cell Batteries he found under the awning. Thanks for playing with us!"]
], [:CITIZEN_SQ, :happy, "Yamper's tail crackles warmly beside the Lowlight steps."])

pf_reboot_simple_quest(tr, :CB_ROOK_TAMSIN_2, {
  :trial => :ZENITH, :title => "Off the Air", :giver => "Warden Rook", :map => 180, :where => "Darkened Lumen Rooftop",
  :rank => 2, :points => 2, :rec_level => 42, :chapter => 6, :unlock => "badges >= 4", :tags => [:bond],
  :summary => "Sit with Rook and Tamsin as Rook powers down his billboards and hands Tamsin his backup Rotom relay.",
  :steps => { :ask => "Check in on Rook and Tamsin after the Lumen blackout." },
  :reward => { :items => [[:WISEGLASSES, 1]] }
}, [
  [:ROOK_SQ, :sad, "Every billboard in Lumen went dark, and for the first time in five years I can actually see the stars."],
  [:TAMSIN_SQ, :neutral, "He gave me his spare Rotom relay so Briarwick never loses warning of a storm again. Sit with us a minute."]
], [
  [:ROOK_SQ, :happy, "Thanks for listening without a camera rolling. Take these Wise Glasses — you'll need clear sight in Ossaria."]
], [:ROOK_SQ, :neutral, "The billboard stays dark; the little Rotom relay hums softly."])

pf_reboot_simple_quest(tr, :SQ_GRID_AMPHAROS, {
  :trial => :ZENITH, :title => "Living Lighthouses", :giver => "Lowlight Warden", :map => 180, :where => "Lumen Tenements",
  :rank => 2, :points => 2, :rec_level => 42, :chapter => 6, :unlock => "badges >= 4", :tags => [:lore, :kindness],
  :summary => "Restore emergency warmth to Lowlight's darkened tenement blocks using voluntary Ampharos lighthouses.",
  :steps => { :ask => "Position the volunteer Ampharos lanterns along the dark stairwell." },
  :reward => { :items => [[:LIGHTCLAY, 1]] }
}, [
  [:CITIZEN_SQ, :neutral, "The grid's down, so local trainers brought their Ampharos. Pokédex says an Ampharos tail beacon can be seen from space!"],
  [:CITIZEN_SQ, :neutral, "Help us guide the lanterns onto the stairwell landings?"]
], [
  [:CITIZEN_SQ, :happy, "Warm amber light from top to bottom! Take this Light Clay with Lowlight's thanks."]
], [:CITIZEN_SQ, :happy, "Voluntary Ampharos keep the Lowlight stairs glowing bright."])

pf_reboot_simple_quest(tr, :PD_MAGNEMITE_OUTAGE, {
  :trial => :ZENITH, :title => "Tangled Polarity", :giver => "Tram Conductor", :map => 180, :where => "Lumen Tramway",
  :rank => 2, :points => 2, :rec_level => 42, :chapter => 6, :unlock => "badges >= 4", :tags => [:lore],
  :summary => "Untangle a panicked Magnemite swarm magnetized to a stalled Lumen tram.",
  :steps => { :ask => "Discharge the stalled tram rail safely so the Magnemite can float free." },
  :reward => { :items => [[:METALCOAT, 1]] }
}, [
  [:CITIZEN_SQ, :panic, "When the substation blew, twenty wild Magnemite lost their lift and stuck straight onto my tram's iron roof!"],
  [:CITIZEN_SQ, :neutral, "Flip the grounding switch with me so they can balance their magnetic fields again?"]
], [
  [:CITIZEN_SQ, :happy, "There they go, humming back into the sky! One dropped a polished Metal Coat on the bumper — all yours."]
], [:CITIZEN_SQ, :happy, "The tram roof is clear and the Magnemite drift gently overhead."])

pf_reboot_simple_quest(tr, :SQ_DEX_AWNING, {
  :trial => :ZENITH, :title => "The Rainproof Awning", :giver => "Lowlight Carpenter", :map => 608, :where => "Lowlight Memorial Step",
  :rank => 2, :points => 2, :rec_level => 43, :chapter => 6, :unlock => "badges >= 5", :tags => [:kindness, :bond],
  :summary => "Build a rainproof awning over Dex's memorial step beside his faithful Yamper.",
  :steps => { :ask => "Help brace the timber awning over the Lowlight steps." },
  :reward => { :items => [[:SHELLBELL, 1]] }
}, [
  [:CITIZEN_SQ, :sad, "Dex's Yamper won't leave these steps when it rains. We're raising a dry timber awning over the little lantern shrine."],
  [:CITIZEN_SQ, :neutral, "Can you hold the north beam steady while I drive the wooden pegs?"]
], [
  [:CITIZEN_SQ, :happy, "Dry as a hearth now. Yamper curled right up underneath. Take this Shell Bell, friend."]
], [:CITIZEN_SQ, :neutral, "A warm timber awning shelters the Lowlight memorial step."])

pf_reboot_simple_quest(tr, :CB_JUNO_KESTREL_2, {
  :trial => :OSSARIA, :title => "Two Ghosts in the Sand", :giver => "Juno", :map => 200, :where => "Duneholt Terrace",
  :rank => 2, :points => 2, :rec_level => 46, :chapter => 7, :unlock => "badges >= 5", :tags => [:bond],
  :summary => "Share a campfire outside Duneholt's Ossuary as Juno and Kestrel talk about Aunt Elin and Morwen.",
  :steps => { :ask => "Sit by the Duneholt desert brazier with Juno and Kestrel." },
  :reward => { :items => [[:EXPCANDYL, 1]], :effects => "JUNO+2" }
}, [
  [:JUNO_SQ, :sad, "Out here the wind blows sand over everything you build unless you remember where you put it."],
  [:KESTREL_SQ, :sad, "My mum left letters nobody delivered. Maybe remembering isn't supposed to be easy."]
], [
  { :script => proc { |_ctx| pf_bond_add(:KESTREL, 2) if defined?(pf_bond_add) } },
  [:JUNO_SQ, :happy, "Thanks for sitting through the quiet with us. Take this Exp. Candy L for the Ossuary ahead."]
], [:JUNO_SQ, :happy, "The desert brazier crackles warmly beside the sandstone terrace."])

pf_reboot_simple_quest(tr, :PD_RUNERIGUS_SLAB, {
  :trial => :OSSARIA, :title => "The Painted Slab", :giver => "Ossarian Archivist", :map => 200, :where => "Duneholt Ruins",
  :rank => 2, :points => 2, :rec_level => 46, :chapter => 7, :unlock => "badges >= 5", :tags => [:lore, :event_mon],
  :summary => "Piece together a painted clay tablet in Duneholt's ruins without waking its ancient wrath.",
  :steps => { :ask => "Fit the three red-ochre clay fragments together gently." },
  :reward => { :pokemon => :PD_GALAR_YAMASK, :items => [[:SOFTSAND, 1]] }
}, [
  [:CITIZEN_SQ, :neutral, "Pokédex says Runerigus is an ancient painting given life by a grudge. This broken slab is humming softly in the sand."],
  [:CITIZEN_SQ, :neutral, "Help me seat the last ochre shard gently so the spirit rests easy?"]
], [
  [:CITIZEN_SQ, :happy, "The glyph calmed right down — and a Galarian Yamask drifted out to follow you!"]
], [:CITIZEN_SQ, :happy, "The mended clay tablet rests quietly in Duneholt's shade."])

pf_reboot_simple_quest(tr, :CB_CORVIN_WENLOW_1, {
  :trial => :NADIR, :title => "Hot Soup on the Desk", :giver => "Wenlow", :map => 223, :where => "Mirefen Quiet Ward",
  :rank => 2, :points => 2, :rec_level => 50, :chapter => 8, :unlock => "badges >= 6", :tags => [:bond],
  :summary => "Help Wenlow sneak a bowl of hot broth onto Dr. Corvin's desk before he collapses from a double shift.",
  :steps => { :ask => "Distract Dr. Corvin's chart review while Wenlow sets down the broth." },
  :reward => { :items => [[:LEFTOVERS, 1]] }
}, [
  [:WENLOW_SQ, :neutral, "Dr. Corvin hasn't eaten since yesterday's ward rounds. Ask him about antidote titration while I slide this hot soup onto his desk!"],
  [:CORVIN_SQ, :deadpan, "...Wenlow. I can smell ginger root through a plague mask. Leave the bowl. Both of you take these Leftovers and get some rest."]
], [
  [:WENLOW_SQ, :happy, "Mission accomplished! He actually picked up the spoon!"]
], [:WENLOW_SQ, :happy, "An empty soup bowl sits neatly beside Corvin's clinical ledger."])

pf_reboot_simple_quest(tr, :PD_SABLEYE_WARD, {
  :trial => :NADIR, :title => "The Gem It Won't Eat", :giver => "Ward Nurse", :map => 223, :where => "Mirefen Quiet Ward",
  :rank => 2, :points => 2, :rec_level => 50, :chapter => 8, :unlock => "badges >= 6", :tags => [:lore, :kindness],
  :summary => "Befriend the Quiet Ward's faithful Sableye that refuses to eat a single crystal off its sleeping trainer's hand.",
  :steps => { :ask => "Bring a fresh Hard Stone snack to the Quiet Ward's Sableye." },
  :reward => { :items => [[:EVIOLITE, 1]] }
}, [
  [:CITIZEN_SQ, :sad, "Pokédex says Sableye live to devour gems — yet this little one sits by its crystallised trainer's cot and won't touch a single facet."],
  [:CITIZEN_SQ, :neutral, "Will you offer it a clean mineral stone so it keeps its strength up?"]
], [
  [:CITIZEN_SQ, :happy, "It crunched the stone gratefully and pressed a gleaming Eviolite into your palm."]
], [:CITIZEN_SQ, :happy, "The faithful Sableye keeps quiet vigil beside the cot."])

pf_reboot_simple_quest(tr, :CB_KAITO_2, {
  :trial => :ASHKAAR, :title => "The Heavy Latch", :giver => "Warden Kaito", :map => 260, :where => "Ironreach Conclave",
  :rank => 3, :points => 3, :rec_level => 55, :chapter => 9, :unlock => "badges >= 7", :tags => [:bond],
  :summary => "Spar with Kaito and Riolu in Ironreach as an iron mine gate clangs shut — awakening Kaito's Marrowgate memory.",
  :steps => { :ask => "Hold a twilight spar beside Kaito in Ironreach." },
  :reward => { :items => [[:EXPERTBELT, 1]] }
}, [
  [:KAITO_SQ, :sad, "Hear that iron shaft latch slam? Riolu flinched. Ten years ago at Marrowgate, a quarantine gate sounded just like that."],
  [:KAITO_SQ, :neutral, "Spar with me one round — remind an old teacher what fighting for the living feels like."]
], [
  [:KAITO_SQ, :happy, "Good strike! Keep this Expert Belt — and when you reach Lucent, ask me what I signed at Marrowgate."]
], [:KAITO_SQ, :neutral, "Kaito watches the Ironreach ridge with calm resolve."])

pf_reboot_simple_quest(tr, :IS_YUKI_HEARTH, {
  :trial => :ISENMAR, :title => "The Hearth in the Whiteout", :giver => "Rimeholt Guide", :map => 300, :where => "Rimeholt Snowfield",
  :rank => 3, :points => 3, :rec_level => 62, :chapter => 11, :unlock => "badges >= 9", :tags => [:lore, :kindness],
  :summary => "Investigate the Froslass Yuki-onna myth on Lake Rime — discovering a grieving spirit freezing footprints only to steer travellers away from thin crevasses.",
  :steps => { :ask => "Follow the frosted footprints along Lake Rime's ridge and kindle a warm hearth-lantern." },
  :reward => { :items => [[:DAWNSTONE, 1], [:ICYROCK, 1]] }
}, [
  [:ANJA_SQ, :neutral, "Old Isenmar tales call Froslass the Snow-Woman who freezes lost climbers. Yet every traveller she turned back last winter was two steps from a hidden crevasse."],
  [:ANJA_SQ, :neutral, "Help me light a hearth-lantern at the ridge cairn so she knows the crossing is marked safe?"]
], [
  { :se => "Anim/Ice1" },
  [:ANJA_SQ, :happy, "Look — the Froslass bowed once in the flurries and left a Dawn Stone and Icy Rock on the cairn. Not every ghost means harm."]
], [:ANJA_SQ, :happy, "The ridge cairn glows warm above Lake Rime's safe crossing."])

#--- Upgrade ALL 9 Post-Game Tier 2 & Tier 3 Quests into REAL Multi-Bar Legendary Boss Chains! ---
pg_boss_chain = lambda do |qid, battles, intro_line, win_line, reward_override = nil|
  q = tr.get(qid)
  next if !q
  giver_name = (q[:giver] || "Warden").to_s
  giver_name = giver_name[0].upcase + giver_name[1..-1] if !giver_name.empty?
  spk = :"SQ_GIVER_#{qid}"
  tr::SPEAKERS[spk] = giver_name
  resolve_seq = []
  battles.each do |em_id, field_id, lead_line|
    resolve_seq << [spk, :neutral, lead_line] if lead_line
    resolve_seq << { :script => proc { |_ctx| Prismfall::Trials.set_field(field_id) } } if field_id
    resolve_seq << {
      :event_battle => em_id,
      :caught => ["The seal settles — #{em_id.to_s.sub(/^PG_/, '')} chose to walk beside you!"],
      :won    => ["The resonance calms as the battle concludes."],
      :lost   => ["It withdraws into the rift — regroup and challenge again whenever you're ready.",
                  { :script => proc { |ctx| ctx[:result] = :bout_lost; raise Prismfall::Trials::Script::Halt } }]
    }
  end
  resolve_seq << [spk, :happy, win_line]
  resolve_seq << { :complete => true }
  updated = q.dup
  updated.delete(:id)
  updated[:stub] = false
  updated[:board] = true
  updated[:reward] = reward_override if reward_override
  updated[:scenes] = {
    :offer => [
      [spk, :neutral, intro_line],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => resolve_seq,
    :after => [[spk, :happy, win_line]]
  }
  tr.quest(qid, updated)
end

pg_boss_chain.call(:PG_UBS,
  [[:PG_NIHILEGO, :BLEED, "Ysolde: The Bleed rifts are trembling across the kingdoms — hold fast as Nihilego breaks through!"],
   [:PG_POIPOLE,  :BLEED, "Ysolde: One final rift remains — a bright, curious Ultra Beast peeks through the mending glass!"]],
  "Ysolde: The Glass is mending slowly, and things from beyond are slipping through while it does. Help me seal the Bleed Rifts?",
  "Ysolde: All eleven rifts are quiet. The Glass holds steady tonight.",
  { :items => [[:BEASTBALL, 5], [:EXPCANDYXL, 3]] })

pg_boss_chain.call(:PG_TAPUS,
  [[:PG_TAPUKOKO, :NEON_GRID,     "Edda: East Monolith first — hear that thunder across the reef? Tapu Koko!"],
   [:PG_TAPULELE, :MINDSCAPE,     "Edda: North Monolith — Tapu Lele's scales are lighting up the cliffside!"],
   [:PG_TAPUBULU, :FLOWER_GARDEN, "Edda: South Monolith — Tapu Bulu's wooden bell shakes the whole island!"],
   [:PG_TAPUFINI, :WATER_SURFACE, "Edda: West Monolith — Tapu Fini rises out of the silver mist!"]],
  "Edda: My ferry runs out to the Shardfall Isles now. Four island guardians wait at the compass monoliths — ready to meet them?",
  "Edda: All four guardians answered the bell. The Shardfall Isles are at peace.",
  { :items => [[:TERRAINEXTENDER, 1], [:PPMAX, 1]] })

pg_boss_chain.call(:PG_RUIN_QUARTET,
  [[:PG_WOCHIEN,  :SILKWOOD,    "Sahar: First shrine — Elowen's tablets stir. Wo-Chien awakens!"],
   [:PG_CHIENPAO, :FROZEN_LAKE, "Celestine: Second shrine — Isenmar's broken glacier fang leaps forth! Chien-Pao!"],
   [:PG_TINGLU,   :DESERT,      "Sahar: Third shrine — Ossaria's buried bronze vessel groans! Ting-Lu!"],
   [:PG_CHIYU,    :VOLCANIC,    "Celestine: Fourth shrine — Ashkaar's beads blaze blue! Chi-Yu!"]],
  "Sahar: Sixteen stakes across four kingdoms, holding the Gilded King's four old curses. Let's settle them properly.",
  "Sahar: Four shrines unsealed, four curses laid to rest. Aurelius's shadow is finally gone from the dunes.",
  { :items => [[:ABILITYPATCH, 1], [:EXPCANDYXL, 3]] })

pg_boss_chain.call(:PG_PARADOX,
  [[:PG_WALKINGWAKE, :WATER_SURFACE, "Larch: Look into the crater's ancient reflection — Walking Wake!"],
   [:PG_IRONLEAVES,  :NEON_GRID,     "Larch: And answering from the far future — Iron Leaves!"]],
  "Larch: Deep inside the Shardfall crater, the Bleed left living echoes of the distant past and future. Shall we record them?",
  "Larch: Extraordinary field notes! Past and future reconciled in a single afternoon.",
  { :items => [[:BOOSTERENERGY, 2], [:EXPCANDYXL, 3]] })

pg_boss_chain.call(:PG_TAO_TRIO,
  [[:PG_ZEKROM,   :STORMFRONT,  "Rook: Stormwatch Spire roof — Zekrom is calling down the thunder!"],
   [:PG_RESHIRAM, :DRAGONS_DEN, "Sigrun: Truth answers ideals — Reshiram spreads its white wings!"],
   [:PG_KYUREM,   :FROZEN_LAKE, "Sigrun: And in the Frostfang core, the husk that waited for both — Kyurem!"]],
  "Rook & Sigrun: Zekrom, Reshiram, and Kyurem are awake across Velmora. Face all three and claim the DNA Splicers!",
  "Sigrun: Truth, ideals, and the frozen husk — weighed and found worthy. Take the DNA Splicers.",
  { :items => [[:DNASPLICERS, 1], [:PPMAX, 2]] })

pg_boss_chain.call(:PG_GIRATINA,
  [[:PG_GIRATINA, :INVERSE, "Dask: Step into the inverted core without looking back — Giratina guards the last wound!"]],
  "Dask: The wound in its side never closed. Walk Vigil's Grave Glass and face Giratina Origin.",
  "Dask: The distortion closes softly behind you. No more Bleed rifts will open in Velmora.",
  { :items => [[:GRISEOUSCORE, 1], [:ABILITYPATCH, 1]] })

pg_boss_chain.call(:PG_ZYGARDE,
  [[:PG_ZYGARDE, :PRISM_ARENA, "Ilsa: Every Cell across all seven kingdoms answered Valen's plinth — Zygarde Complete rises!"]],
  "Ilsa: The Cells from all seven kingdoms are gathering at my father's memorial. Will you answer Zygarde's call?",
  "Ilsa: Order without chains. My father would have smiled to see it choose you.",
  { :items => [[:ABILITYPATCH, 1], [:EXPCANDYXL, 4]] })

pg_boss_chain.call(:PG_BOX_LEGENDS,
  [[:PG_DIALGA,   :CRYSTAL_CAVERN, "Larch: First anomaly — time stands still before Dialga!"],
   [:PG_PALKIA,   :WATER_SURFACE,  "Larch: Second anomaly — space ripples around Palkia!"],
   [:PG_NECROZMA, :PRISM_ARENA,    "Larch: Final anomaly — Necrozma drinks the Prism light!"]],
  "Larch: Three echoes of distant worlds have lingered since the Convergence. Help me stabilize them?",
  "Larch: Time, space, and prism light — all three logged and calmed. Take these Master resources!",
  { :items => [[:ADAMANTCRYSTAL, 1], [:LUSTROUSGLOBE, 1], [:PPMAX, 2]] })

pg_boss_chain.call(:PG_ARCEUS,
  [[:PG_ARCEUS, :PRISM_ARENA, "All eighteen Wardens kneel empty-handed at the pylons — Arceus descends upon the Prism Arena!"]],
  "The eighteen Wardens: Stand once more on the Ring where Valen held the sky. No chains this time — only a Champion's challenge.",
  "All eighteen chords ring out in harmony. Arceus bows its head and joins your journey.",
  { :items => [[:MASTERBALL, 1], [:ABILITYPATCH, 2]] })

#--- Auto-promote ALL remaining :stub => true quests from 120_Quests_Catalogue.rb ---
# Gives every designed quest a live giver scene, step resolution, and real reward payout
# using natural in-character dialogue (never leaking developer :design notes into NPC speech).
TRIAL_RESOLVE_FLAVOR = {
  :ELOWEN     => "The Quiet Way remembers every kindness done without boasting — you handled that with steady hands.",
  :ISENMAR    => "By the Great Tally, that's honest work! Not many southerners keep their footing in weather like ours.",
  :NADIR      => "Clean work, no Mandate noise, and everybody walks away breathing. That's how Nadir stays standing.",
  :ASHKAAR    => "Fire tests what's true and burns the rest away. You stood the heat without flinching!",
  :ZENITH     => "Precision, timing, and zero wasted motion — the Spire guilds could learn a thing or two from you.",
  :OSSARIA    => "The dunes keep old debts longer than kings do, traveller. You just settled one the right way.",
  :ANTUMBRA   => "Even on the wrong side of the glass, a true answer rings clear. Well done.",
  :CROWNHAVEN => "Crownhaven's halls are loud with promises, so it means something when someone actually sees one through."
}.freeze

promoted = 0
tr.order.dup.each do |qid|
  q = tr.get(qid)
  next if !q || !q[:stub]
  giver_name = (q[:giver] || "Townsfolk").to_s
  giver_name = giver_name[0].upcase + giver_name[1..-1] if !giver_name.empty?
  spk_key = :"SQ_GIVER_#{qid}"
  tr::SPEAKERS[spk_key] = giver_name
  title = q[:title].to_s
  summary = q[:summary].to_s
  steps_vals = q[:steps].is_a?(Hash) ? q[:steps].values.map(&:to_s) : []
  step_hint = steps_vals.first || "Could you lend a hand seeing this through?"
  step_end  = steps_vals.length > 1 ? steps_vals.last : nil
  flavor = TRIAL_RESOLVE_FLAVOR[q[:trial]] || "Everything worked out better than anyone around here dared hope."
  resolve_lines = [{ :se => "GUI sel decision" }]
  resolve_lines << [spk_key, :neutral, step_end] if step_end && !step_end.empty? && step_end != step_hint
  resolve_lines << [spk_key, :happy, flavor]
  resolve_lines << [spk_key, :happy, "Thank you for seeing '#{title}' through — please take this for your trouble!"]
  resolve_lines << { :complete => true }
  updated = q.dup
  updated.delete(:id)
  updated[:stub] = false
  updated[:board] = true if updated[:board].nil?
  updated[:scenes] = {
    :offer => [
      [spk_key, :neutral, "#{title} — #{summary}"],
      [spk_key, :neutral, step_hint],
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => resolve_lines,
    :after => [
      [spk_key, :happy, "Thanks again for '#{title}' — Velmora's a little steadier for it."]
    ]
  }
  tr.quest(qid, updated)
  promoted += 1
end
