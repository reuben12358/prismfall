#===============================================================================
# Prismfall Trials - 124 Reboot Companion Bond, Pokédex-Lore & Full Catalogue
#-------------------------------------------------------------------------------
# 1. Registers all 22 Companion Bond & Pokédex-Lore sidequests from
#    story/16_SIDEQUESTS_AND_BONDS.md (zero Life Orb — sole copy stays in K5!).
# 2. Upgrades all 9 Post-Game Tier 2 & Tier 3 Legendary Boss Chains from
#    115_Quests_Postgame.rb into live multi-bar encounters with full cast voices
#    and portraits so 100% of all 156 sidequests are playable!
#===============================================================================
tr = Prismfall::Trials

tr::SPEAKERS.merge!({
  # Legacy aliases kept for compatibility
  :KAITO_SQ           => "Warden Kaito",
  :WENLOW_SQ          => "Wenlow",
  :ROOK_SQ            => "Warden Rook",
  :TAMSIN_SQ          => "Warden Tamsin",
  :JUNO_SQ            => "Juno",
  :KESTREL_SQ         => "Kestrel",
  :CORVIN_SQ          => "Dr. Corvin",
  :ANJA_SQ            => "Warden Anja",
  :EDDA_SQ            => "Captain Edda",
  :CITIZEN_SQ         => "Townsfolk",
  # Grounded non-cast speakers for regional Pokédex-lore & town quests
  :ORCHARD_HAND       => "Orchard Hand",
  :SEAMSTRESS         => "Playhouse Seamstress",
  :WOODLAND_FORAGER   => "Woodland Forager",
  :HARBOUR_PILOT      => "Harbour Pilot",
  :LOWLIGHT_WARDEN    => "Lowlight Warden",
  :TRAM_CONDUCTOR     => "Tram Conductor",
  :LOWLIGHT_CARPENTER => "Lowlight Carpenter",
  :OSSARIAN_ARCHIVIST => "Ossarian Archivist",
  :WARD_NURSE         => "Ward Nurse"
})

pf_cry = lambda do |species, form = 0|
  { :script => proc { |_ctx| Pokemon.play_cry(species, form) rescue nil } }
end

def pf_reboot_simple_quest(tr, id, h, offer_lines, resolve_lines, after_lines)
  after_arr = (after_lines.is_a?(Array) && after_lines[0].is_a?(Symbol)) ? [after_lines] : Array(after_lines)
  tr.quest(id, h.merge(
    :board => h.fetch(:board, true),
    :scenes => {
      :offer => offer_lines + [{ :accept => true }, { :run => :resolve }],
      :resolve => resolve_lines + [{ :complete => true }],
      :after => after_arr
    }
  ))
end

#--- The 22 Companion Bond & Pokédex-Lore Quests (story/16_SIDEQUESTS_AND_BONDS.md) ---

# 1. SQ_LAPRAS_SONG (Prologue, Ch0 — Captain Edda)
pf_reboot_simple_quest(tr, :SQ_LAPRAS_SONG, {
  :trial => :ELOWEN, :title => "Song of the Hallow Strait", :giver => "Captain Edda", :map => 100, :where => "Ferrow's Landing Pier",
  :rank => 1, :points => 1, :rec_level => 6, :chapter => 0, :unlock => "badges >= 0", :tags => [:lore],
  :summary => "Listen to the fog-guiding Lapras pod beside the Dovetail pier with Captain Edda.",
  :steps => { :ask => "Hear the Lapras pod's harmonic fog-song at Ferrow's Pier." },
  :reward => { :items => [[:PEARL, 1], [:MYSTICWATER, 1]] }
}, [
  pf_cry.call(:LAPRAS),
  [:EDDA, :neutral, "Easy on the rail, sprog. Look down by the wet pilings — see that grey shell breaking the mist? My Wingull's already tucked its beak in."],
  [:EDDA, :happy, "That's the Hallow Strait Lapras pod. Old deck-books say they understand plain speech, and they sing louder whenever a ferry's carrying somebody scared."],
  [:EDDA, :sad, "Funny thing... I heard a woman hum that exact three-note pitch off my bow ten winters back, on a night thick as clam chowder. Care to stand a minute and listen?"]
], [
  { :choice => [:EDDA, :neutral, "Fog's rolling in off the breakwater. How do you want to meet them, sprog?"], :cancel => 2, :options => [
    ["Hum three low notes back over the water.", [
      { :se => "Anim/HealBell" },
      pf_cry.call(:LAPRAS),
      [:EDDA, :surprised, "Ha! Look at the lead cow tilt her neck straight toward your boots! She's answering your pitch dead-on — steady as a silver tuning-fork."],
      [:EDDA, :happy, "You've got sea-ears, kid. Never mind what the landlubbers say about quiet passengers."]
    ]],
    ["Rest both hands on the rail and listen in silence.", [
      { :se => "Anim/HealBell" },
      pf_cry.call(:LAPRAS),
      [:EDDA, :neutral, "Not a word out of you, eh? Look at that — two calves floated right under the fender anyway, rubbing their flippers against the tarred timber."],
      [:EDDA, :happy, "Good sense. Lapras know the difference between an empty head and a calm one."]
    ]],
    ["Maybe after I stretch my sea-legs.", [
      [:EDDA, :neutral, "Suit yourself, sprog. Tide's slack for another hour — pod won't wander far."],
      { :end => true }
    ]]
  ] },
  [:EDDA, :happy, "There — three notes clear across the swell, and the fog's already thinning off the buoy. Take this Pearl and Mystic Water from the helm locker, sprog."]
], [
  [:EDDA, :happy, "Hear that low hum past the breakwater? Same pod still checks the Dovetail's mooring ropes every foggy evening."]
])

# 2. SQ_INES_TRUNK (Prologue, Ch0 — Professor Larch)
pf_reboot_simple_quest(tr, :SQ_INES_TRUNK, {
  :trial => :ELOWEN, :title => "Ines's Travel Trunk", :giver => "Professor Larch", :map => 103, :where => "Tidewatch Research Station",
  :rank => 1, :points => 1, :rec_level => 8, :chapter => 0, :unlock => "badges >= 0", :tags => [:lore, :bond],
  :summary => "Unpack your mother's travel trunk in Tidewatch's spare bunk and examine the faded Choir ticket inside.",
  :steps => { :ask => "Inspect Ines's travel trunk at Tidewatch Station." },
  :reward => { :items => [[:SOOTHEBELL, 1]] }
}, [
  [:LARCH, :neutral, "Before you bolt for the coast road — stop. Your mother's salt-stained trunk is still tucked beside the spare bunk, and the brass hasp finally took oil."],
  [:LARCH, :sad, "I didn't rummage past the top shawl, though half the Sanctuary starters kept scratching at the cedar lid every time the foghorn blew. Something in the lining hums."],
  [:LARCH, :neutral, "Look there under the folded sheet music: a faded Crownhaven Prism Choir ticket, inked on the stub in matching silver pen — 'Ines' and 'Morwen Vane — AF 289'."]
], [
  { :choice => [:LARCH, :neutral, "You're squinting at the stub like your mother used to squint at a sharp note. What's on your mind?"], :cancel => 2, :options => [
    ["Ask who Morwen Vane was to my mother.", [
      [:LARCH, :sad, "The finest contralto ever to sneak out of Choir rehearsal early — and once the Ghost Warden of Antumbra. They shared one silver tuning-fork between them."],
      [:LARCH, :neutral, "When people in Crownhaven stopped saying Morwen's name out loud, Ines never scratched hers off that stub. Keep that in mind if you ever meet her boy on the cliffs."]
    ]],
    ["Point out my starter sniffing the brass bell inside.", [
      { :se => "Anim/HealBell" },
      [:LARCH, :surprised, "Well now — look at your foreign partner nudging that tarnished bell with its nose! Not a flicker of Imprint static in its fur, either."],
      [:LARCH, :smug, "Fascinating. A NULL traveler and an overseas starter both drawn to old brass that's never touched a Meridian wire. Remind me to write that down before my kelp tea goes cold."]
    ]],
    ["I'll unpack the rest in a minute.", [
      [:LARCH, :neutral, "Take your time. The trunk's waited ten years; it can manage five minutes."],
      { :end => true }
    ]]
  ] },
  { :se => "Anim/HealBell" },
  [:LARCH, :happy, "Take the Soothe Bell from beneath the ticket, \\PN. Ines kept it wrapped in felt so it wouldn't ring on the ferry — let it ring on the road now."]
], [
  [:LARCH, :neutral, "I locked the Choir stub back inside the dry cedar lining for you. Come drink terrible kelp tea whenever you need a quiet bunk."]
])

# 3. CB_KAITO_1 (Act I, Ch1 — Warden Kaito)
pf_reboot_simple_quest(tr, :CB_KAITO_1, {
  :trial => :ELOWEN, :title => "Stance of the Belt", :giver => "Warden Kaito", :map => 111, :where => "Accord Proving Ring",
  :rank => 1, :points => 2, :rec_level => 16, :chapter => 1, :unlock => "badges >= 0", :tags => [:bond],
  :summary => "Train with Warden Kaito and his veteran Sawk before sunset to learn why Sawk ties its belt tight before every spar.",
  :steps => { :ask => "Practice footwork and stance breathing beside Kaito and Sawk." },
  :reward => { :items => [[:EXPCANDYS, 3], [:BLACKBELT, 1]] }
}, [
  pf_cry.call(:SAWK),
  [:KAITO, :neutral, "Wait. Watch Sawk's hands before it crosses the chalk line. Hear the weave creak?"],
  [:KAITO, :happy, "Pokédex says tying its black belt sends courage straight through its shoulders. Truth is simpler — a tight knot reminds you not to throw a strike you can't stand behind."],
  pf_cry.call(:RIOLU),
  [:KAITO, :neutral, "Even Riolu's tugging its own little wrist-wrap straight, though it keeps tilting its ears at your chest instead of the mat. Ten minutes of breath-and-footing before dark?"]
], [
  { :choice => [:KAITO, :neutral, "Heels down. Shoulders loose. Ready to step onto the chalk?"], :cancel => 2, :options => [
    ["Square my feet and match Sawk's exhale.", [
      { :se => "Battle damage normal" },
      pf_cry.call(:SAWK),
      [:KAITO, :happy, "Good. No bouncing on your toes like a nervous rookie — Sawk just gave you the half-nod it usually saves for ten-year fighters."],
      [:KAITO, :neutral, "Your team reads your heels before they read your orders. Plant yourself, and they'll hold the line."]
    ]],
    ["Ask why Riolu keeps staring toward the ring gate.", [
      pf_cry.call(:RIOLU),
      [:KAITO, :sad, "...Sharp eyes. Riolu hates iron latches snapping shut behind it, and your Aura's quiet as deep snow — threw the pup off its rhythm."],
      { :se => "Battle damage normal" },
      [:KAITO, :neutral, "Forget the gate. Step in, drop your weight, and breathe out on three. That's better."]
    ]],
    ["Give me a minute to shake out my legs.", [
      [:KAITO, :neutral, "Mats aren't going anywhere. Come back when your breath's steady."],
      { :end => true }
    ]]
  ] },
  [:KAITO, :happy, "Solid work. Take these Exp. Candies and a spare Black Belt — Saltmere's theatre tricks won't rattle a fighter with honest footing."]
], [
  pf_cry.call(:SAWK),
  [:KAITO, :happy, "Sawk just squared its shoulders when you walked in. That's high praise from a belt that old."]
])

# 4. PD_MANKEY_ORCHARD (Act I, Ch1 — Orchard Hand)
pf_reboot_simple_quest(tr, :PD_MANKEY_ORCHARD, {
  :trial => :ELOWEN, :title => "Orchard Troop", :giver => "Orchard Hand", :map => 521, :where => "Windfall Row",
  :rank => 1, :points => 2, :rec_level => 14, :chapter => 1, :unlock => "badges >= 8", :tags => [:lore, :event_mon],
  :summary => "Calm a furious wild Mankey troop agitated by a Meridian Lattice hum along Hale's Bramble.",
  :steps => { :ask => "Share calm berries with the Mankey troop on Windfall Row." },
  :reward => { :pokemon => :PD_MANKEY, :items => [[:PECHABERRY, 5]] }
}, [
  pf_cry.call(:MANKEY),
  [:ORCHARD_HAND, :panic, "Duck! That's the third windfall peach slung past my ear! Meridian's roadside Lattice relay buzzed once at noon and set off the whole ridge!"],
  [:ORCHARD_HAND, :sad, "You know what the Pokédex says — if one Mankey loses its temper, the whole troop catches fire until there's not a fence-post left standing. Even my Herdier crawled under the cider cart!"],
  [:ORCHARD_HAND, :neutral, "I've got a hamper of sweet Pecha Berries right here, only my knees rattle every time the alpha rattles the rail. Lend a steady hand?"]
], [
  { :choice => [:ORCHARD_HAND, :neutral, "Look at that little furball stomping the top post. How do we quiet the troop?"], :cancel => 2, :options => [
    ["Set the Pecha basket down and take two slow breaths.", [
      pf_cry.call(:MANKEY),
      [:ORCHARD_HAND, :surprised, "Well I'll be — the alpha froze mid-snarl! Sniffed your cuff, snatched a bruised Pecha with both paws, and sat right down on the fence-rail to chew!"],
      [:ORCHARD_HAND, :happy, "Whole troop's climbing back into the boughs now. Guess it helps when somebody doesn't smell like panicked sweat or buzzing copper wire."]
    ]],
    ["Whistle low to drown out the Meridian relay hum.", [
      { :se => "Anim/HealBell" },
      pf_cry.call(:MANKEY),
      [:ORCHARD_HAND, :surprised, "Smart! The alpha's ears swiveled right away from the humming pylon and locked onto your tune — then it scooped two Pechas straight out of the hamper!"],
      [:ORCHARD_HAND, :happy, "Meridian promises warm orchards in winter, then lets their wires drive the wildlife half-mad. You've got real calm in you, traveler."]
    ]],
    ["Let me check my pack first.", [
      [:ORCHARD_HAND, :panic, "Don't take long — those cider barrels won't survive another volley!"],
      { :end => true }
    ]]
  ] },
  pf_cry.call(:MANKEY),
  [:ORCHARD_HAND, :happy, "Ha! Look who hopped down and thumped your boot with its tail — the boldest Mankey wants to travel with you! Take these extra Pecha Berries for the road, too."]
], [
  [:ORCHARD_HAND, :happy, "Fence is still standing and the rest of the troop's snoring in the sunny boughs. Best afternoon's peace we've had since Meridian strung that relay."]
])

# 5. CB_JUNO_KESTREL_1 (Act I, Ch2 — Juno & Kestrel)
pf_reboot_simple_quest(tr, :CB_JUNO_KESTREL_1, {
  :trial => :ELOWEN, :title => "Two Seats on the Breakwater", :giver => "Juno", :map => 140, :where => "Saltmere Harbour",
  :rank => 1, :points => 2, :rec_level => 26, :chapter => 2, :unlock => "badges >= 0", :tags => [:bond],
  :summary => "Mediate Juno and Kestrel's first twilight clash over Saltmere's harbor lanterns.",
  :steps => { :ask => "Sit with Juno and Kestrel along the Saltmere breakwater." },
  :reward => { :items => [[:EXPCANDYM, 2]], :effects => "JUNO+1" }
}, [
  pf_cry.call(:BOUNSWEET),
  [:JUNO, :sad, "\\PN, tell him! Even Sweetpea tried rolling a salt-caramel wrapper onto his boot to cheer him up, and he STILL says nobody lights harbour lanterns for strangers anymore."],
  [:KESTREL, :angry, "Don't twist my words, Hale. Look at the quay ledger — every drop of whale-oil on this wall is taxed to paying merchant hulls. Nobody burns a wick for people who vanish by morning."],
  [:JUNO, :neutral, "That Wingull just tried nicking my snack cone and you flicked a pebble to shoo it off without even looking up, Kestrel. You care more than you let on."]
], [
  { :choice => [:KESTREL, :deadpan, "Hmph. Coat's too thin for this sea-wind anyway. Go on then, \\PN — settle it so she stops lecturing my boots."], :cancel => 2, :options => [
    ["Back Juno — you light a lamp for whoever still needs the shore.", [
      pf_cry.call(:BOUNSWEET),
      [:JUNO, :happy, "Yes! Hear that, Kestrel? Sweetpea's doing her little victory spin! Even one lantern on a foggy wall means somebody remembered you were out there."],
      [:KESTREL, :sad, "...Tch. Stop tapping my coat hem, you ridiculous berry. Fine. Maybe my grandmother still keeps Ferrow's lighthouse burning for the same stubborn reason."]
    ]],
    ["Meet Kestrel halfway — oil isn't free, so tend the lights that matter.", [
      [:KESTREL, :surprised, "...Huh. Didn't expect you to count the cost. Fair enough — waste a lamp and it's dark when the real storm hits."],
      [:JUNO, :happy, "Wait — that STILL means lighting the breakwater tonight! Look, Kestrel's mouth twitched! You almost smiled, don't hide behind your collar!"]
    ]],
    ["I'll let you two argue with the tide for now.", [
      [:JUNO, :sad, "Don't leave me alone with Lord Grumpy-Coat! Come sit with us once you're free!"],
      { :end => true }
    ]]
  ] },
  { :script => proc { |_ctx| pf_bond_add(:KESTREL, 1) if defined?(pf_bond_add) } },
  [:KESTREL, :neutral, "Keep your voice down, Hale. Here — split these candies with your squad before the sea-mist ruins the paper, \\PN. Don't make a speech about it."],
  [:JUNO, :happy, "See? Best twilight truce in Saltmere! Thanks for sitting on the cold wall with both of us."]
], [
  [:JUNO, :happy, "All twelve harbour lanterns stayed lit past midnight — and I swear I saw Kestrel top off the last wick before he walked back to the inn."]
])

# 6. PD_MIMIKYU_CURTAIN (Act I, Ch2 — Playhouse Seamstress & Dorian)
pf_reboot_simple_quest(tr, :PD_MIMIKYU_CURTAIN, {
  :trial => :ELOWEN, :title => "The Velvet Rag", :giver => "Playhouse Seamstress", :map => 140, :where => "Saltmere Playhouse Lane",
  :rank => 1, :points => 2, :rec_level => 28, :chapter => 2, :unlock => "badges >= 0", :tags => [:lore],
  :summary => "Help a lonely Thistledown Mimikyu mend a velvet theatre-cloak out of Dorian's scrap curtain.",
  :steps => { :ask => "Carry scrap velvet from Saltmere Playhouse to patch the Mimikyu's disguise." },
  :reward => { :items => [[:SPELLTAG, 1]] }
}, [
  pf_cry.call(:MIMIKYU),
  [:SEAMSTRESS, :sad, "Shh — don't lift the cloth bolt! A tiny Mimikyu drifted in from Thistledown lane and dragged a yard of Dorian's crimson curtain scrap behind the hat-boxes."],
  [:SEAMSTRESS, :neutral, "Pokédex says Mimikyu patch rags by candlelight just hoping somebody will look at them without screaming. Poor mite's chalk ears are crooked and its hem is dragging in puddle-salt."],
  pf_cry.call(:CHATOT),
  [:DORIAN, :happy, "Aha! Even my Chatot spotted our shy backstage guest! Never begrudge a fellow performer good velvet, darling — help my stitcher pin a proper cloak without peeking underneath!"]
], [
  { :choice => [:SEAMSTRESS, :neutral, "Its little shadow-claw is holding the fabric up for us. How should we finish the cloak?"], :cancel => 2, :options => [
    ["Hold the crimson hem taut while keeping my eyes strictly on the seam.", [
      { :se => "GUI naming confirm" },
      pf_cry.call(:MIMIKYU),
      [:SEAMSTRESS, :happy, "Steady fingers! Not even a sideways glance under the rag — hear that happy little rattle? It straightened its own chalk ear in the mirror!"],
      [:DORIAN, :happy, "Magnificent etiquette! Every soul in Velmora wears a borrowed costume now and again, darling — the least we can do is tailor it kindly."]
    ]],
    ["Pin a tiny spare gold tassel from Dorian's prop trunk onto the collar.", [
      { :se => "Anim/HealBell" },
      pf_cry.call(:MIMIKYU),
      [:DORIAN, :surprised, "Oh, inspired! Look at it twirl twice before the dressing-room glass — a standing ovation waiting to happen!"],
      [:SEAMSTRESS, :happy, "Bless its little stitched heart. I haven't seen a Mimikyu puff up that proud in twenty seasons."]
    ]],
    ["I'll lend a hand in a moment.", [
      [:SEAMSTRESS, :neutral, "We'll keep the pins out of sight till you're back — wouldn't want to spook the poor dear."],
      { :end => true }
    ]]
  ] },
  [:SEAMSTRESS, :happy, "Look by your boot-toe! It slid a warm Spell Tag out from under its new crimson hem — that's its way of signing your playbill."]
], [
  [:DORIAN, :happy, "Our shy velvet understudy still watches rehearsals from the rafters, darling. Chatot even saves it the best harmony line."]
])

# 7. CB_TAMSIN_1 (Act I, Ch3 — Warden Tamsin)
pf_reboot_simple_quest(tr, :CB_TAMSIN_1, {
  :trial => :ELOWEN, :title => "The Moth's Weight", :giver => "Warden Tamsin", :map => 120, :where => "Briarwick",
  :rank => 1, :points => 2, :rec_level => 32, :chapter => 3, :unlock => "badges >= 1", :tags => [:bond],
  :summary => "Help Warden Tamsin sort her grandmother's heirloom loom patterns without tearing the silk.",
  :steps => { :ask => "Sort the Briarwick heirloom loom ledgers with Tamsin." },
  :reward => { :items => [[:SILKSCARF, 1]] }
}, [
  pf_cry.call(:RIBOMBEE),
  [:TAMSIN, :sad, "Hold still, Ribombee — stop dusting pollen onto the ink, you're making me sneeze! Sorry, \\PN. My gran left forty heirloom loom patterns in this cedar chest, and the oldest reel's fraying."],
  [:TAMSIN, :neutral, "Look at the margins. Not one of them is signed by a single master weaver — every bolt lists the spinners, the dyers, even the kids who fetched mulberry leaves for the silk-moths."],
  [:TAMSIN, :sad, "Meridian's salesmen keep telling me one Lattice wire replaces twelve looms. Easy to say when you've never felt how heavy a village's memory weighs in your palms."]
], [
  { :choice => [:TAMSIN, :neutral, "My hands are still ink-stained from the dye vat. Could you hold the warp-spool while Leavanny and I wind the oldest silk?"], :cancel => 2, :options => [
    ["Keep even tension on the cedar spool without rushing.", [
      pf_cry.call(:LEAVANNY),
      [:TAMSIN, :happy, "Oh — steady! Look at Leavanny snipping the frayed selvage clean with one leaf-blade without snagging a single warp thread!"],
      [:TAMSIN, :blush, "You've got better loom-hands than half the apprentices I yelled at last Tuesday. Don't tell them I said that."]
    ]],
    ["Ask which pattern in the chest was her grandmother's favorite.", [
      pf_cry.call(:RIBOMBEE),
      [:TAMSIN, :happy, "That moth-wing border right there — same stitch as the shawl around my shoulders. Gran said a good weave holds warmth without choking the wearer."],
      [:TAMSIN, :neutral, "Ribombee just tucked the loose end cleanly under the batten. There — wound straight and safe for another fifty winters."]
    ]],
    ["Let me wash my hands first and come right back.", [
      [:TAMSIN, :neutral, "Good instinct — raw Briarwick silk remembers every drop of road-grease. I'll keep the chest lid propped."],
      { :end => true }
    ]]
  ] },
  [:TAMSIN, :happy, "All forty ledgers labeled and dry. Take this heirloom Silk Scarf, \\PN — woven long before Meridian ever strung a copper wire into Elowen."]
], [
  [:TAMSIN, :happy, "Leavanny folded the last heirloom bolt right beside Gran's shawl. Whenever I doubt myself, I read all the names in the margin again."]
])

# 8. PD_SNOM_FROSTLOOM (Act I, Ch3 — Woodland Forager)
pf_reboot_simple_quest(tr, :PD_SNOM_FROSTLOOM, {
  :trial => :ELOWEN, :title => "Frost-Dew Cluster", :giver => "Woodland Forager", :map => 524, :where => "Gossamer Wood",
  :rank => 1, :points => 2, :rec_level => 30, :chapter => 3, :unlock => "badges >= 1", :tags => [:lore, :event_mon],
  :summary => "Rescue a shivering Snom cluster feeding on crystalline frost-dew at the edge of the Glasswood.",
  :steps => { :ask => "Clear fallen glass twigs from the Snom feeding hollow in Gossamer Wood." },
  :reward => { :pokemon => :PD_SNOM, :items => [[:NEVERMELTICE, 1]] }
}, [
  pf_cry.call(:SNOM),
  [:WOODLAND_FORAGER, :neutral, "Watch your boots by the birch roots — hear that tiny chattering click? A whole cluster of wild Snom's trapped behind fallen Bleed-glass twigs."],
  [:WOODLAND_FORAGER, :sad, "Pokédex says Snom eat clean snow every night to grow their icy back-spikes. Only this crystal-crust from the Glasswood edge cuts their little mouths if they chew it."],
  [:WOODLAND_FORAGER, :neutral, "My hands go numb touching Bleed-wood for two seconds, yet it doesn't seem to rattle you a bit. Help me clear their hollow?"]
], [
  { :choice => [:WOODLAND_FORAGER, :neutral, "The smallest one's puffing frosty mist at the thorns. How should we open the hollow?"], :cancel => 2, :options => [
    ["Lift the glassed birch boughs slowly from the base.", [
      { :se => "Anim/Ice1" },
      pf_cry.call(:SNOM),
      [:WOODLAND_FORAGER, :surprised, "Didn't even snap a twig — and the crystal rim didn't bite your palms once! Look at the whole cluster inching straight for the clean drift-snow!"],
      [:WOODLAND_FORAGER, :happy, "Listen to those tiny mandibles crunching away. Best sound in Gossamer Wood."]
    ]],
    ["Scoop fresh frost-dew onto a flat bark tray beside the gap.", [
      { :se => "Anim/Ice1" },
      pf_cry.call(:SNOM),
      [:WOODLAND_FORAGER, :happy, "Clever! Five little white lumps waddled straight out from under the glass tangle and onto your bark tray without a single scratch!"],
      [:WOODLAND_FORAGER, :neutral, "Once they're out of the thorns, lifting the dead branch is easy work."]
    ]],
    ["Let me pull my gloves on first.", [
      [:WOODLAND_FORAGER, :neutral, "No rush — I'll keep the wild Murkrow off the hollow while you get ready."],
      { :end => true }
    ]]
  ] },
  pf_cry.call(:SNOM),
  [:WOODLAND_FORAGER, :happy, "Ha — look at the tiniest Snom climbing straight up your cuff to nibble a snowflake off your sleeve! Take it and this Never-Melt Ice — clearly you've been chosen."]
], [
  [:WOODLAND_FORAGER, :happy, "The rest of the Snom cluster is fat as snowballs under clean frost-dew now. Not a Bleed twig left within twenty paces."]
])

# 9. CB_WENLOW_DOCKS (Act I, Ch4 — Wenlow)
pf_reboot_simple_quest(tr, :CB_WENLOW_DOCKS, {
  :trial => :ISENMAR, :title => "The Bandage Tin", :giver => "Wenlow", :map => 160, :where => "Ebbmouth Harbour",
  :rank => 2, :points => 2, :rec_level => 36, :chapter => 4, :unlock => "badges >= 2", :tags => [:bond],
  :summary => "Help 17-year-old dock-medic Wenlow treat injured Pelipper after the Ebb river stalls.",
  :steps => { :ask => "Help Wenlow tend the dock Pelipper using his dented brass bandage tin." },
  :reward => { :items => [[:HYPERPOTION, 3], [:FULLHEAL, 2]] }
}, [
  pf_cry.call(:PELIPPER),
  [:WENLOW, :panic, "Whoa — careful of the gauze roll! Sorry, sorry, dropped my splints twice already! Hey — you're a trainer, right? Can you brace this Pelipper's keel for thirty seconds?"],
  pf_cry.call(:CHANSEY),
  [:WENLOW, :happy, "Good catch, Chansey! Look at her tapping my brass bandage tin with one paw like I'm the clumsy one — okay, fair, I AM the clumsy one. Three Pelipper scraped their wings on the weir when the Ebb river froze mid-tide."],
  [:WENLOW, :neutral, "My childhood friend Teo says I'm wasting bandages on dock-birds, but Dr. Corvin Mott over in Mirefen promised to read my clinic notes if I keep this tin stocked and my stitches neat."]
], [
  { :choice => [:WENLOW, :neutral, "Chansey's got the ointment jar ready! Give me a hand before this big fellow snaps my thumb off?"], :cancel => 2, :options => [
    ["Steady the eldest Pelipper's bill and hold the wing-splint straight.", [
      pf_cry.call(:CHANSEY),
      pf_cry.call(:PELIPPER),
      [:WENLOW, :happy, "Boom — cleanest figure-eight wrap I've tied all month! Hear that happy bill-clack? Chansey even slid it a spare berry from her pouch."],
      [:WENLOW, :blush, "You didn't flinch once when it flapped salt in our eyes. Wish Teo had half your patience before he runs off to argue with harbour patrols."]
    ]],
    ["Ask how his brass bandage tin got that huge dent in the corner.", [
      pf_cry.call(:CHANSEY),
      [:WENLOW, :happy, "Ha! Stopped a rogue Wingull's dive-bomb for a toddler on Mill Quay last autumn — tin took the beak so my ribs didn't have to!"],
      [:WENLOW, :neutral, "Got the last splint set while I was talking, too! Chansey says I do better stitches when I stop overthinking them."]
    ]],
    ["Hang on, let me free up my hands first.", [
      [:WENLOW, :happy, "No sweat! Chansey and I will keep feeding them dried kelp till you swing back."],
      { :end => true }
    ]]
  ] },
  pf_cry.call(:PELIPPER),
  [:WENLOW, :happy, "All three Pelipper are back on the updraft! Here — take these spare Hyper Potions and Full Heals from my kit, \\PN. If you ever pass through Mirefen, look me up at Dr. Mott's ward — supper's on me!"]
], [
  pf_cry.call(:CHANSEY),
  [:WENLOW, :happy, "Tin's latched tight, gauze is dry, and Chansey only scolded me once today. See you down the road in Mirefen, \\PN!"]
])

# 10. PD_WAILMER_TIDE (Act I, Ch4 — Harbour Pilot)
pf_reboot_simple_quest(tr, :PD_WAILMER_TIDE, {
  :trial => :ISENMAR, :title => "The Stalled Pod", :giver => "Harbour Pilot", :map => 160, :where => "Ebbmouth Sluice",
  :rank => 2, :points => 2, :rec_level => 36, :chapter => 4, :unlock => "badges >= 2", :tags => [:lore, :event_mon],
  :summary => "Guide a stranded playful Wailmer pod back past the stalled Ebbmouth sluice.",
  :steps => { :ask => "Signal the Wailmer pod through the open channel." },
  :reward => { :pokemon => :PD_WAILMER, :items => [[:LUREBALL, 3]] }
}, [
  pf_cry.call(:WAILMER),
  [:HARBOUR_PILOT, :panic, "Oi — mind the splash! Meridian's shiny electric sluice-winch jammed solid the second the Ebb tide stuttered, and now a whole pod of Wailmer's boxed in behind the iron weir!"],
  [:HARBOUR_PILOT, :neutral, "Pokédex says Wailmer bounce like giant striped beach balls when they're happy — right now they're bouncing off my stone pilings out of pure spite and soaking my dry socks."],
  [:HARBOUR_PILOT, :neutral, "Old manual crank still works if two pairs of shoulders lean on it at once. Help me haul the gate before the tide drops any lower?"]
], [
  { :choice => [:HARBOUR_PILOT, :neutral, "Gate chain's rusted half-shut and the lead Wailmer's blowing rainbows at us. Ready on three?"], :cancel => 2, :options => [
    ["Throw my weight onto the manual iron crank beside him.", [
      { :se => "Anim/Water1" },
      pf_cry.call(:WAILMER),
      [:HARBOUR_PILOT, :happy, "Heave — THERE she goes! Iron teeth caught clean and up comes the weir! Look at 'em roll belly-first straight over the sill like blue barrels!"],
      [:HARBOUR_PILOT, :happy, "Should've never traded iron cranks for Meridian's finicky motors in the first place!"]
    ]],
    ["Wave a warm harbour lantern to guide the lead Wailmer clear of the iron.", [
      { :se => "Anim/Water1" },
      pf_cry.call(:WAILMER),
      [:HARBOUR_PILOT, :surprised, "Hah! Smart thinking — the big lead spotted your lantern arc, lined the calves up single-file, and rode the surge straight past the iron teeth without a scrape!"],
      [:HARBOUR_PILOT, :happy, "Whole harbour's echoing with spouts now!"]
    ]],
    ["Give me a second to catch my grip.", [
      [:HARBOUR_PILOT, :neutral, "I'll keep tossing sea-biscuits so they stop headbutting the sluice-post till you're back."],
      { :end => true }
    ]]
  ] },
  pf_cry.call(:WAILMER),
  [:HARBOUR_PILOT, :happy, "Whoa — look who bounced right back up onto the sandbar and bumped your shins! That friendly Wailmer wants to sail with you — take these Lure Balls from the quay box, too!"]
], [
  [:HARBOUR_PILOT, :happy, "Channel's clear and the manual crank's greased fresh. Pod still blows a double spout past the pier whenever the tide turns right."]
])

# 11. CB_ROOK_TAMSIN_1 (Act I, Ch5 — Warden Rook & Warden Tamsin)
pf_reboot_simple_quest(tr, :CB_ROOK_TAMSIN_1, {
  :trial => :ZENITH, :title => "Tape & Lens", :giver => "Warden Rook", :map => 180, :where => "Lumen City Plaza",
  :rank => 2, :points => 2, :rec_level => 38, :chapter => 5, :unlock => "badges >= 3", :tags => [:bond],
  :summary => "Help Tamsin mend Rook's torn holo-jacket hem before the Lumen Gala while she roasts his camera persona.",
  :steps => { :ask => "Fetch insulated silk thread for Tamsin and Rook in Lumen Plaza." },
  :reward => { :items => [[:MAGNET, 1]] }
}, [
  pf_cry.call(:ROTOM),
  [:ROOK, :panic, "Rotom — STOP FLASHING THE SHUTTER! Not live! Do NOT clip this! \\PN, swear on your badge case you won't repeat a word of this, my holo-jacket hem literally sparked apart ten minutes before the Gala!"],
  pf_cry.call(:GALVANTULA),
  [:TAMSIN, :smug, "Hold still, Mr. Ten-Million-Viewers. Your camera drone tangled itself straight into my measuring tape, and my Galvantula's the only reason that cheap Zenith vinyl didn't singe your ankle."],
  [:ROOK, :blush, "Hey, this jacket cost three sponsor endorsements! And stop smirking — my Rotom's zooming in on the rip because YOU'RE laughing!"]
], [
  { :choice => [:TAMSIN, :neutral, "Briarwick silk doesn't conduct static, unlike his speeches. Lend a hand here, \\PN?"], :cancel => 2, :options => [
    ["Hold the emerald silk bobbin steady for Tamsin's needle.", [
      { :se => "Anim/Spark" },
      pf_cry.call(:GALVANTULA),
      [:TAMSIN, :happy, "Nice and taut — Galvantula caught the last stray spark right off the seam! Look at that stitch line: cleaner than anything off a Meridian press."],
      [:ROOK, :blush, "...Wait. Emerald actually looks weirdly good against the black cuff. Don't look at me like that, Loom, I'm complimenting your craft!"]
    ]],
    ["Cup a hand over Rook's Rotom lens before it uploads the rip.", [
      pf_cry.call(:ROTOM),
      [:ROOK, :happy, "LIFESAVER! You hear that, Rotom? \\PN understands brand preservation — stop giggling behind the bezel!"],
      [:TAMSIN, :smug, "Done. One insulated emerald hem, zero exposed copper. Next time buy cloth that survives a drizzle instead of a billboard flash, Calder."]
    ]],
    ["I'll step out of frame for a second.", [
      [:ROOK, :panic, "Don't walk away while she's holding a steel needle near my ribs!"],
      { :end => true }
    ]]
  ] },
  [:ROOK, :happy, "Okay, okay — Elowen needlework officially destroys Meridian vinyl. Take this Magnet, \\PN, and if anyone at the Gala asks about the green thread, tell them it's limited-edition!"],
  [:TAMSIN, :happy, "Unbelievable. Still — keep the spare pin in your pocket, Rook. Just in case."]
], [
  [:ROOK, :blush, "Rotom keeps trying to film the emerald stitch on my cuff. Honestly? I kind of stopped telling it to cut the feed."]
])

# 12. PD_DEX_YAMPER_SPARK (Act I, Ch5 — Dex)
pf_reboot_simple_quest(tr, :PD_DEX_YAMPER_SPARK, {
  :trial => :ZENITH, :title => "Static Fetch", :giver => "Dex", :map => 180, :where => "Lumen Lowlight Steps",
  :rank => 2, :points => 2, :rec_level => 38, :chapter => 5, :unlock => "badges >= 3", :tags => [:lore, :bond],
  :summary => "Play fetch along Lowlight's alley steps with Dex and his energetic Yamper.",
  :steps => { :ask => "Toss a rubber circuit-ball for Dex's Yamper." },
  :reward => { :items => [[:CELLBATTERY, 2], [:ORANBERRY, 5]] }
}, [
  pf_cry.call(:YAMPER),
  [:DEX, :happy, "HEY! Fizzbolt cold out the bucket — oh wait, you're the trainer with the cool starter! Check out my Yamper barking at that busker's microphone cable!"],
  [:DEX, :happy, "Pokédex says Yamper'll chase anything that rolls and pops gold sparks off its tail whenever it wants treats! I swear this little guy could light up all of Lowlight by himself if the upper-city grid ever blinked."],
  [:DEX, :neutral, "C'mon, toss his rubber circuit-ball down the concrete stairs! I'm saving my pitching arm for hauling soda crates tonight!"]
], [
  { :choice => [:DEX, :happy, "Look at his paws skidding already — ready to launch it down Lowlight Steps?"], :cancel => 2, :options => [
    ["Bounce the rubber circuit-ball all the way down the staircase.", [
      { :se => "Anim/Spark" },
      pf_cry.call(:YAMPER),
      [:DEX, :happy, "WOOHOO! Did you see him take three steps at once with his ears flapping straight back?! Tail lit up the whole alley brick like a neon sign!"],
      [:DEX, :happy, "Hah — he didn't even drop the ball when he skidded into the crate! Best fetch dog in Zenith, hands down!"]
    ]],
    ["Fake a toss first to watch Yamper's ears perk, then roll it clean.", [
      { :se => "Anim/Spark" },
      pf_cry.call(:YAMPER),
      [:DEX, :shocked, "Oh, sneaky! Look at that tiny outraged bark when he realized you faked him — then ZOOM, gold sparks right off his ruff!"],
      [:DEX, :happy, "Don't worry, buddy, \\PN's only teasing! Look at him grinning up at your knees!"]
    ]],
    ["Rain check for five minutes, Dex.", [
      [:DEX, :happy, "Aw, alright! Yamper's gonna stare holes in your shoes till you throw it, though!"],
      { :end => true }
    ]]
  ] },
  pf_cry.call(:YAMPER),
  [:DEX, :happy, "Whoa, good boy! He dug two spare Cell Batteries right out from under the shop awning and set 'em by your boots — plus take these Oran Berries from my lunch crate! Next Fizzbolt's on the house, \\PN!"]
], [
  pf_cry.call(:YAMPER),
  [:DEX, :happy, "Yamper's still wagging sparks at everyone who walks down Lowlight Steps. Stick around for the Gala fireworks tonight — bet we can see 'em right from here!"]
])

# 13. CB_ROOK_TAMSIN_2 (Act II, Ch6 — Warden Rook & Warden Tamsin)
pf_reboot_simple_quest(tr, :CB_ROOK_TAMSIN_2, {
  :trial => :ZENITH, :title => "Off the Air", :giver => "Warden Rook", :map => 180, :where => "Darkened Lumen Rooftop",
  :rank => 2, :points => 2, :rec_level => 42, :chapter => 6, :unlock => "badges >= 3", :tags => [:bond],
  :summary => "Sit with Rook and Tamsin as Rook powers down his billboards and hands Tamsin his backup Rotom relay.",
  :steps => { :ask => "Check in on Rook and Tamsin after the Lumen blackout." },
  :reward => { :items => [[:WISEGLASSES, 1]] }
}, [
  [:ROOK, :sad, "Every billboard in Lumen went black, and for the first time in five years I can actually see the stars over the Spire. Turns out they were up there the whole time I was yelling into a lens."],
  pf_cry.call(:ROTOM),
  [:TAMSIN, :neutral, "Look at his Rotom — shutter dark, zero overlay, curled right against my moth-wing shawl like it's finally allowed to sleep. Rook pulled the main breaker on his sponsor towers himself."],
  [:ROOK, :sad, "I gave her my backup Rotom relay so Briarwick never loses storm-warning when Meridian's grid coughs. Didn't deserve the spotlight, \\PN. Definitely didn't deserve Lowlight."]
], [
  { :choice => [:TAMSIN, :sad, "He's been staring at that dead skyline since midnight. Sit with us a minute, \\PN?"], :cancel => 2, :options => [
    ["Sit beside them on the parapet and watch the dark sky in silence.", [
      pf_cry.call(:ROTOM),
      [:ROOK, :neutral, "...Huh. Five minutes without a single chime, cue-card, or fake laugh. Even Rotom stopped twitching its antennae."],
      [:TAMSIN, :happy, "See? You don't have to perform to keep people warm, Rook. Just keep your frequency tuned so I know where you and \\PN are on the road."]
    ]],
    ["Tell Rook the quiet suits him far better than the billboards.", [
      [:ROOK, :surprised, "...You mean that? Guess Tamsin's been hitting me over the head with the same line since yesterday, and it's finally sinking in."],
      [:TAMSIN, :blush, "I did NOT hit you over the head — I handed you tea and took your visor away. Big difference, Calder."]
    ]],
    ["I'll give you two a quiet moment first.", [
      [:TAMSIN, :neutral, "We're not going anywhere till dawn. Come back up whenever you want some air."],
      { :end => true }
    ]]
  ] },
  [:ROOK, :happy, "Thanks for listening without a camera rolling, \\PN. Take these Wise Glasses out of my old broadcast kit — Ossaria's glare is brutal, and you're going to need clear sight."]
], [
  [:ROOK, :neutral, "Billboards stay dead. Only light left up here is the little green pulse on Tamsin's backup Rotom relay — and honestly, that's plenty."]
])

# 14. SQ_GRID_AMPHAROS (Act II, Ch6 — Lowlight Warden)
pf_reboot_simple_quest(tr, :SQ_GRID_AMPHAROS, {
  :trial => :ZENITH, :title => "Living Lighthouses", :giver => "Lowlight Warden", :map => 180, :where => "Lumen Tenements",
  :rank => 2, :points => 2, :rec_level => 42, :chapter => 6, :unlock => "badges >= 3", :tags => [:lore, :kindness],
  :summary => "Restore emergency warmth to Lowlight's darkened tenement blocks using voluntary Ampharos lighthouses.",
  :steps => { :ask => "Position the volunteer Ampharos lanterns along the dark stairwell." },
  :reward => { :items => [[:LIGHTCLAY, 1]] }
}, [
  pf_cry.call(:AMPHAROS),
  [:LOWLIGHT_WARDEN, :sad, "Meridian's repair crews lit up the Spire terraces first and left Lowlight's tenements pitch-black. Funny how quick they forget whose meters paid for the winter Lattice."],
  [:LOWLIGHT_WARDEN, :neutral, "So local trainers brought their Ampharos instead. Pokédex says an Ampharos tail-beacon can be spotted clear from space — right now we just need three landings safe for grandmothers carrying soup pots."],
  pf_cry.call(:MAREEP),
  [:LOWLIGHT_WARDEN, :neutral, "Half the kids' Mareep are already huddled along the lower banister to warm cold fingers. Help me walk the volunteer Ampharos up the dark stairs?"]
], [
  { :choice => [:LOWLIGHT_WARDEN, :neutral, "Stairwell's pitch-dark past the second turn. Where do we start?"], :cancel => 2, :options => [
    ["Lead the eldest Ampharos to the top landing so the glow spills down.", [
      { :se => "Anim/Spark" },
      pf_cry.call(:AMPHAROS),
      [:LOWLIGHT_WARDEN, :happy, "Look at that tail-gem bloom! Warm amber clear down all four flights — not that harsh blue Lattice glare, either. Doors are opening on every floor!"],
      [:LOWLIGHT_WARDEN, :happy, "The old Ampharos even dipped its chin so the little kids could see the bottom step."]
    ]],
    ["Check the lower hallway Mareep blankets first, then station the beacons.", [
      { :se => "Anim/Spark" },
      pf_cry.call(:MAREEP),
      pf_cry.call(:AMPHAROS),
      [:LOWLIGHT_WARDEN, :happy, "Look how quick the Mareep calmed once you checked their wool — and straight away the Ampharos answered from the upper turn, lighting the whole block gold!"],
      [:LOWLIGHT_WARDEN, :neutral, "Turns out neighbors beat power monopolies every single night of the week."]
    ]],
    ["Give me a minute to check my team.", [
      [:LOWLIGHT_WARDEN, :neutral, "No hurry — we've got oil stubs burning on the porch till you're ready."],
      { :end => true }
    ]]
  ] },
  [:LOWLIGHT_WARDEN, :happy, "Warm light from cellar to roof, and nobody owes Meridian a single credit for it. Take this Light Clay with all of Lowlight's thanks, \\PN."]
], [
  pf_cry.call(:AMPHAROS),
  [:LOWLIGHT_WARDEN, :happy, "Voluntary Ampharos still trade shifts on the landings every dusk. Kids call the stairwell the Amber Lighthouse now."]
])

# 15. PD_MAGNEMITE_OUTAGE (Act II, Ch6 — Tram Conductor)
pf_reboot_simple_quest(tr, :PD_MAGNEMITE_OUTAGE, {
  :trial => :ZENITH, :title => "Tangled Polarity", :giver => "Tram Conductor", :map => 180, :where => "Lumen Tramway",
  :rank => 2, :points => 2, :rec_level => 42, :chapter => 6, :unlock => "badges >= 3", :tags => [:lore],
  :summary => "Untangle a panicked Magnemite swarm magnetized to a stalled Lumen tram.",
  :steps => { :ask => "Discharge the stalled tram rail safely so the Magnemite can float free." },
  :reward => { :items => [[:METALCOAT, 1]] }
}, [
  pf_cry.call(:MAGNEMITE),
  [:TRAM_CONDUCTOR, :panic, "Mind your belt buckle! When the substation surged, twenty wild Magnemite lost their lift and clanked nose-first straight onto my tram's iron roof like stubborn iron burrs!"],
  [:TRAM_CONDUCTOR, :sad, "Listen to their side-screws whirring backward — poor little sparks are terrified they'll crack their magnets if I try prying 'em off by hand."],
  [:TRAM_CONDUCTOR, :neutral, "If we throw the copper grounding switch on the rail at the same time, the surge bleeds straight into earth and they can balance their fields clean. Give me a hand?"]
], [
  { :choice => [:TRAM_CONDUCTOR, :neutral, "Rail's humming like a hornets' nest. Ready to ground it?"], :cancel => 2, :options => [
    ["Pull the manual copper grounding bar down cleanly with him.", [
      { :se => "Anim/Spark" },
      pf_cry.call(:MAGNEMITE),
      [:TRAM_CONDUCTOR, :happy, "CLICK — and UP they bob! Twenty silver lanterns chiming free off the roof without a single cracked magnet!"],
      [:TRAM_CONDUCTOR, :happy, "Haha, one even looped twice around my brass cap before drifting back toward the power-poles!"]
    ]],
    ["Tap the brass tram bell softly first so the flock doesn't bolt.", [
      { :se => "Anim/HealBell" },
      { :se => "Anim/Spark" },
      pf_cry.call(:MAGNEMITE),
      [:TRAM_CONDUCTOR, :surprised, "Well look at that — the minute the bell rang, every eye on the roof blinked calm and turned in unison! Grounding bar slid down smooth as butter!"],
      [:TRAM_CONDUCTOR, :happy, "You've got a steadier touch with steel than half Zenith's rail-engineers."]
    ]],
    ["Hold off just a moment.", [
      [:TRAM_CONDUCTOR, :panic, "Don't leave me listening to twenty rattling screws too long — my ears are already buzzing!"],
      { :end => true }
    ]]
  ] },
  [:TRAM_CONDUCTOR, :happy, "Roof's clear and the line's safe again! Look what the biggest Magnemite set right on my front bumper before floating off — a polished Metal Coat, all yours!"]
], [
  [:TRAM_CONDUCTOR, :happy, "Same Magnemite flock still drifts alongside my evening run, humming clean in pitch with the rail bell."]
])

# 16. SQ_DEX_AWNING (Act II, Ch6 — Lowlight Carpenter)
pf_reboot_simple_quest(tr, :SQ_DEX_AWNING, {
  :trial => :ZENITH, :title => "The Rainproof Awning", :giver => "Lowlight Carpenter", :map => 608, :where => "Lowlight Memorial Step",
  :rank => 2, :points => 2, :rec_level => 43, :chapter => 6, :unlock => "badges >= 4", :tags => [:kindness, :bond],
  :summary => "Build a rainproof awning over Dex's memorial step beside his faithful Yamper.",
  :steps => { :ask => "Help brace the timber awning over the Lowlight steps." },
  :reward => { :items => [[:SHELLBELL, 1]] }
}, [
  pf_cry.call(:YAMPER),
  [:LOWLIGHT_CARPENTER, :sad, "Keep your voice low, friend — don't want to startle him. Dex's Yamper hasn't budged off these concrete steps since the Shatter, not even when the cold rain pours straight down his ears."],
  [:LOWLIGHT_CARPENTER, :neutral, "Some kid in a plain dark hoodie's been sneaking down at three in the morning to leave warm stew beside the Fizzbolt cans, only the wind keeps soaking the little lantern shrine."],
  [:LOWLIGHT_CARPENTER, :sad, "I milled four cedar posts and a sloped plank roof out of dry crate-wood. If you can hold the north beam plumb while I drive the wooden pegs, that pup won't spend another night shivering."]
], [
  { :choice => [:LOWLIGHT_CARPENTER, :neutral, "Drizzle's picking up off the roof-gutters. Ready to raise the awning?"], :cancel => 2, :options => [
    ["Brace the north cedar post straight while he drives the pegs.", [
      { :se => "GUI naming confirm" },
      pf_cry.call(:YAMPER),
      [:LOWLIGHT_CARPENTER, :happy, "Tight as a ship's mortise! Hear that? Rain's drumming on cedar instead of his back — look at him trot underneath, shake the drops off his ruff, and curl right up by the warm lantern."],
      [:LOWLIGHT_CARPENTER, :sad, "One small yip, and down went his chin on his paws. Good boy, Yamper. Stay dry till your boy wakes up."]
    ]],
    ["Set the pegs firm and tuck a dry cloth beside the Fizzbolt shrine.", [
      { :se => "GUI naming confirm" },
      pf_cry.call(:YAMPER),
      [:LOWLIGHT_CARPENTER, :sad, "...Look at him sniff your sleeve, then curl straight onto that dry cloth right under the new eaves. You knew Dex before the night broke, didn't you?"],
      [:LOWLIGHT_CARPENTER, :neutral, "Then we're both keeping his corner dry until he comes back to finish his joke."]
    ]],
    ["Give me a moment first.", [
      [:LOWLIGHT_CARPENTER, :neutral, "Take your time, friend. Timber's cut and waiting whenever your hands are free."],
      { :end => true }
    ]]
  ] },
  [:LOWLIGHT_CARPENTER, :happy, "Dry as a hearth now, and the wind can't touch his ears anymore. Take this Shell Bell I found wedged in my toolbox — feels right that it travels with someone who remembers Lowlight."]
], [
  pf_cry.call(:YAMPER),
  [:LOWLIGHT_CARPENTER, :neutral, "Awning hasn't leaked a drop, and Yamper's stew bowl was licked clean before dawn again. Whole block watches out for him now."]
])

# 17. CB_JUNO_KESTREL_2 (Act II, Ch7 — Juno & Kestrel)
pf_reboot_simple_quest(tr, :CB_JUNO_KESTREL_2, {
  :trial => :OSSARIA, :title => "Two Ghosts in the Sand", :giver => "Juno", :map => 200, :where => "Duneholt Terrace",
  :rank => 2, :points => 2, :rec_level => 46, :chapter => 7, :unlock => "badges >= 4", :tags => [:bond],
  :summary => "Share a campfire outside Duneholt's Ossuary as Juno and Kestrel talk about Aunt Elin and Morwen.",
  :steps => { :ask => "Sit by the Duneholt desert brazier with Juno and Kestrel." },
  :reward => { :items => [[:EXPCANDYL, 1]], :effects => "JUNO+2" }
}, [
  pf_cry.call(:STEENEE),
  [:JUNO, :sad, "Out here the wind buries everything you build unless you keep digging it back out. Even Sweetpea's been sorting bruised figs beside the brazier just to keep busy — look, she nudged the cleanest one right against Kestrel's knee."],
  pf_cry.call(:DOUBLADE),
  [:KESTREL, :sad, "Hear my Doublade humming in its sheath every time the wind crosses the Ossuary? My grandmother gave me Morwen's line, yet half her letters never reached whoever she wrote them to."],
  [:JUNO, :sad, "Aunt Elin's still under the Bride Tree's bloom, and Uncle Rowan hasn't written since Briarwick... Sometimes I'm scared if I stop counting the names, I'll start forgetting what their voices sounded like."]
], [
  { :choice => [:KESTREL, :neutral, "You don't have to fix it, \\PN. Just — tell us straight. Do you think remembering is worth the weight?"], :cancel => 2, :options => [
    ["Tell them the people we remember only vanish if we stop carrying them.", [
      pf_cry.call(:STEENEE),
      [:JUNO, :crying, "Heh... sorry, desert dust in my eyes. Sweetpea agrees — look at her patting your elbow! Then we don't drop a single name, Kestrel. Not Aunt Elin, not your mum."],
      [:KESTREL, :neutral, "...Yeah. Fair deal, Hale. And stop trying to hand me another fig — actually, fine. Give it here."]
    ]],
    ["Sit silent and feed dry brushwood onto the brazier until the sparks climb.", [
      pf_cry.call(:DOUBLADE),
      [:KESTREL, :sad, "...Funny. Doublade's sash stopped rattling the second you sat down. Guess you don't need a speech to hold a watch."],
      [:JUNO, :happy, "Look at that fire catching bright against the sandstone. Thank you for sitting through the quiet with us, \\PN."]
    ]],
    ["Let me stretch my legs and come right back.", [
      [:JUNO, :neutral, "Brazier's got plenty of kindling left — save yourself a warm stone."],
      { :end => true }
    ]]
  ] },
  { :script => proc { |_ctx| pf_bond_add(:KESTREL, 2) if defined?(pf_bond_add) } },
  [:KESTREL, :neutral, "We're not walking into Duneholt's Ossuary half-asleep. Take this Exp. Candy L — both of us pitched in for it."],
  [:JUNO, :happy, "Whatever waits under the sand tomorrow, we're facing it together — even if Kestrel pretends he's only here to beat you to the door."]
], [
  [:JUNO, :happy, "The embers lasted till sunrise, and Kestrel didn't even complain when Sweetpea fell asleep leaning against his coat sleeve."]
])

# 18. PD_RUNERIGUS_SLAB (Act II, Ch7 — Ossarian Archivist)
pf_reboot_simple_quest(tr, :PD_RUNERIGUS_SLAB, {
  :trial => :OSSARIA, :title => "The Painted Slab", :giver => "Ossarian Archivist", :map => 200, :where => "Duneholt Ruins",
  :rank => 2, :points => 2, :rec_level => 46, :chapter => 7, :unlock => "badges >= 4", :tags => [:lore, :event_mon],
  :summary => "Piece together a painted clay tablet in Duneholt's ruins without waking its ancient wrath.",
  :steps => { :ask => "Fit the three red-ochre clay fragments together gently." },
  :reward => { :pokemon => :PD_GALAR_YAMASK, :items => [[:SOFTSAND, 1]] }
}, [
  pf_cry.call(:YAMASK, 1),
  [:OSSARIAN_ARCHIVIST, :neutral, "Easy on the loose flagstones — hear that dry, humming scrape under the dune-shade? That's a three-piece red-ochre fresco broken clean out of an old pre-Gilded frieze."],
  [:OSSARIAN_ARCHIVIST, :sad, "Pokédex says Runerigus is an ancient painting given angry life by a grudge. Warden Sahar always tells us: the desert keeps everything, so knock politely before you touch what's buried."],
  [:OSSARIAN_ARCHIVIST, :neutral, "Two shards seated fine, only the last corner vibrates whenever my brass calipers get near it. Want to try bare hands?"]
], [
  { :choice => [:OSSARIAN_ARCHIVIST, :neutral, "The ochre lines are humming like a plucked string. How do we seat the last piece?"], :cancel => 2, :options => [
    ["Lower the ochre corner slowly with bare fingers, zero rush.", [
      { :se => "Anim/HealBell" },
      pf_cry.call(:YAMASK, 1),
      [:OSSARIAN_ARCHIVIST, :surprised, "Not a crack — and the angry vibration dropped straight into a calm chime! Look at that tiny wisp tracing its shadowy hand along the mended seam!"],
      [:OSSARIAN_ARCHIVIST, :happy, "Aurelius's gold rots and cracks, yet honest clay remembers who treated it gently."]
    ]],
    ["Brush the grit off the border rune first before seating the shard.", [
      { :se => "Anim/HealBell" },
      pf_cry.call(:YAMASK, 1),
      [:OSSARIAN_ARCHIVIST, :happy, "Aha! Sahar's own textbook rule — clean the threshold before you knock! The clay locked flush as if it had never broken at all."],
      [:OSSARIAN_ARCHIVIST, :surprised, "Wait — don't blink! Something small just peeled straight out of the shadow behind the frieze!"]
    ]],
    ["Give me a minute to dust my hands.", [
      [:OSSARIAN_ARCHIVIST, :neutral, "No hurry — clay's waited three centuries, it won't mind five minutes."],
      { :end => true }
    ]]
  ] },
  pf_cry.call(:YAMASK, 1),
  [:OSSARIAN_ARCHIVIST, :happy, "A Galarian Yamask drifted right off the mended slab to hover behind your shoulder! Take it and this Soft Sand — clearly it likes your manners better than my calipers."]
], [
  [:OSSARIAN_ARCHIVIST, :happy, "Mended tablet hasn't hummed in anger once since you left. Warden Sahar already asked who had hands steady enough to seat it bare."]
])

# 19. CB_CORVIN_WENLOW_1 (Act II, Ch8 — Wenlow & Dr. Corvin)
pf_reboot_simple_quest(tr, :CB_CORVIN_WENLOW_1, {
  :trial => :NADIR, :title => "Hot Soup on the Desk", :giver => "Wenlow", :map => 223, :where => "Mirefen Quiet Ward",
  :rank => 2, :points => 2, :rec_level => 50, :chapter => 8, :unlock => "badges >= 5", :tags => [:bond],
  :summary => "Help Wenlow sneak a bowl of hot broth onto Dr. Corvin's desk before he collapses from a double shift.",
  :steps => { :ask => "Distract Dr. Corvin's chart review while Wenlow sets down the broth." },
  :reward => { :items => [[:LEFTOVERS, 1]] }
}, [
  pf_cry.call(:CHANSEY),
  [:WENLOW, :neutral, "Psst — \\PN! Remember my Ebbmouth bandage tin? Made it to Mirefen! Only slight snag: Dr. Corvin hasn't eaten since yesterday's ward rounds, and he's been snapping at anyone who comes near his desk with a tray."],
  [:WENLOW, :happy, "Chansey's tapping my tin with the wooden ladle as our signal! If you keep him talking for ten seconds, I'll slide this hot ginger-kelp broth right next to his ledger before his Crobat rats me out!"],
  pf_cry.call(:CROBAT),
  [:CORVIN, :deadpan, "...Wenlow. My Crobat is hanging two feet above your head, and I can smell Mirefen ginger root through three layers of oilcloth and a plague mask."]
], [
  { :choice => [:CORVIN, :deadpan, "Well, \\PN? Since my apprentice recruited an accomplice for culinary ambush, what clinical emergency brings you to my desk?"], :cancel => 2, :options => [
    ["Ask him seriously about Sweetrot antidote titration ratios.", [
      [:CORVIN, :neutral, "Hmph. Finally someone who asks a sensible question — three parts marsh-saline to one part charcoal distillate, never heated past... wait."],
      pf_cry.call(:CHANSEY),
      [:WENLOW, :happy, "BOOM! Bowl landed! Chansey slipped the spoon right under his elbow while he was explaining titration!"],
      [:CORVIN, :sad, "...Incorrigible boy. Fine. If I don't drink it, you'll trip over a MooMoo Milk tray next and soak all forty charts."]
    ]],
    ["Tell Dr. Corvin straight that forty cots need their doctor upright.", [
      pf_cry.call(:CROBAT),
      [:CORVIN, :surprised, "...Blunt as a bone-saw. Even Crobat stopped glaring at the steam — traitors, all three of you."],
      [:WENLOW, :happy, "Told you \\PN doesn't bluff, Doc! Eat while the broth's hot — I promise I already restocked every bandage roll in the north aisle!"]
    ]],
    ["I'll step out before Dr. Corvin prescribes me bedrest.", [
      [:WENLOW, :panic, "Don't abandon the soup mission now! Swing back before it goes cold!"],
      { :end => true }
    ]]
  ] },
  [:CORVIN, :deadpan, "Hmph. Not half bad, Wenlow — barely oversalted. Both of you take these Leftovers from the ward pantry and get some honest sleep before I lock the doors."],
  [:WENLOW, :happy, "Yes!! He actually picked up the spoon! Best Mirefen supper of the week, \\PN!"]
], [
  [:WENLOW, :happy, "Empty bowl sitting neat beside his ledger, and Corvin only grumbled twice when Chansey wiped his desk! I'm calling that a medical miracle."]
])

# 20. PD_SABLEYE_WARD (Act II, Ch8 — Ward Nurse)
pf_reboot_simple_quest(tr, :PD_SABLEYE_WARD, {
  :trial => :NADIR, :title => "The Gem It Won't Eat", :giver => "Ward Nurse", :map => 223, :where => "Mirefen Quiet Ward",
  :rank => 2, :points => 2, :rec_level => 50, :chapter => 8, :unlock => "badges >= 5", :tags => [:lore, :kindness],
  :summary => "Befriend the Quiet Ward's faithful Sableye that refuses to eat a single crystal off its sleeping trainer's hand.",
  :steps => { :ask => "Bring a fresh Hard Stone snack to the Quiet Ward's Sableye." },
  :reward => { :items => [[:EVIOLITE, 1]] }
}, [
  pf_cry.call(:SABLEYE),
  [:WARD_NURSE, :sad, "Look quietly past the third curtain — see that little Sableye perched on the folding stool beside Cot Twelve?"],
  [:WARD_NURSE, :sad, "Pokédex says Sableye live to devour glittering gems, yet its trainer was Fixed in the sump-mist last winter, hand turned clear as quartz — and that little creature hasn't touched a single facet of her fingers."],
  [:WARD_NURSE, :neutral, "It's getting thin sitting vigil day and night, and it hisses at my metal tweezers. Will you offer it a plain, clean mineral Hard Stone so it keeps its strength up?"]
], [
  { :choice => [:WARD_NURSE, :neutral, "Its jeweled eyes are locked straight onto yours. How should we offer the stone?"], :cancel => 2, :options => [
    ["Kneel at eye level and hold the Hard Stone out on a flat palm.", [
      pf_cry.call(:SABLEYE),
      [:WARD_NURSE, :surprised, "Look at that — didn't even bare its claws. Sniffed your wrist, glanced back once at its trainer's blanket, then took the stone gently in both paws and crunched it clean!"],
      [:WARD_NURSE, :happy, "Dr. Corvin says Pokémon understand grief faster than people do. Watching that little one, I believe him."]
    ]],
    ["Set the Hard Stone quietly beside the foot of the cot and step back.", [
      pf_cry.call(:SABLEYE),
      [:WARD_NURSE, :happy, "Smart and gentle. It hopped down the second you gave it room, devoured every crumb, and then climbed right back up to rest its chin on the blanket edge."],
      [:WARD_NURSE, :sad, "Never leaves her side for more than ten heartbeats."]
    ]],
    ["Let me wash my hands at the basin first.", [
      [:WARD_NURSE, :neutral, "Good ward habit. The little watcher will be right on its stool when you return."],
      { :end => true }
    ]]
  ] },
  pf_cry.call(:SABLEYE),
  [:WARD_NURSE, :happy, "Oh — look what it pulled out from behind the stool leg and pressed into your palm: a gleaming Eviolite! It wants you to keep fighting until these cots wake up."]
], [
  [:WARD_NURSE, :happy, "Our faithful little Sableye's eating properly every evening now — and still guarding its trainer's hand without a scratch on the crystal."]
])

# 21. CB_KAITO_2 (Act II, Ch9 — Warden Kaito)
pf_reboot_simple_quest(tr, :CB_KAITO_2, {
  :trial => :ASHKAAR, :title => "The Heavy Latch", :giver => "Warden Kaito", :map => 260, :where => "Ironreach Conclave",
  :rank => 3, :points => 3, :rec_level => 55, :chapter => 9, :unlock => "badges >= 6", :tags => [:bond],
  :summary => "Spar with Kaito and Riolu in Ironreach as an iron mine gate clangs shut — awakening Kaito's Marrowgate memory.",
  :steps => { :ask => "Hold a twilight spar beside Kaito in Ironreach." },
  :reward => { :items => [[:EXPERTBELT, 1]] }
}, [
  { :se => "Battle damage normal" },
  pf_cry.call(:RIOLU),
  [:KAITO, :sad, "...Hear that iron shaft-latch slam down the tunnel? Look at Riolu — ears flat, whole spine locked up tight. Just like back at the Proving Ring."],
  [:KAITO, :sad, "Ten years ago at Marrowgate, a quarantine gate made that exact clang when I threw the bolt on Valen's orders. I almost told you in Elowen — then bit my tongue like a coward."],
  [:KAITO, :neutral, "Not tonight. Spar with me one honest round on the slag stone — remind an old soldier what fighting for the living feels like."]
], [
  { :choice => [:KAITO, :neutral, "Riolu's watching your hands, \\PN. Step in?"], :cancel => 2, :options => [
    ["Pause until Riolu's ears settle, then bow and take a guard.", [
      pf_cry.call(:RIOLU),
      { :se => "Battle damage normal" },
      [:KAITO, :surprised, "...You waited for the pup to breathe first. Look — Riolu pressed its nose straight against my wrapped wrist, let out one shake, and dropped cleanly into stance."],
      [:KAITO, :happy, "Ha! Good strike! You carry that quiet inside you like a shield, not a wall. I needed to see that."]
    ]],
    ["Square straight into Kaito's opening stance and trade strikes hard.", [
      { :se => "Battle damage normal" },
      pf_cry.call(:RIOLU),
      [:KAITO, :happy, "There! Solid follow-through — no hesitation, no hiding behind a title! Even Riolu stopped listening to the iron shafts the second our guards met!"],
      [:KAITO, :neutral, "A clean bout burns out half the ghosts in a man's ribs."]
    ]],
    ["Let me catch my wind before we spar.", [
      [:KAITO, :neutral, "Fair. Wraps are already tied — step onto the stone whenever you're set."],
      { :end => true }
    ]]
  ] },
  [:KAITO, :happy, "Keep this Expert Belt, \\PN. You've outgrown rookie footing. And when we reach Antumbra's Lucent... ask me aloud what I signed at Marrowgate. I won't look away next time."]
], [
  pf_cry.call(:RIOLU),
  [:KAITO, :neutral, "Riolu's ears are up and steady on the ridge wind now. Whatever waits at Lucent, we walk in eyes open."]
])

# 22. IS_YUKI_HEARTH (Act III, Ch11 — Warden Anja / Rimeholt Guide)
pf_reboot_simple_quest(tr, :IS_YUKI_HEARTH, {
  :trial => :ISENMAR, :title => "The Hearth in the Whiteout", :giver => "Rimeholt Guide", :map => 300, :where => "Rimeholt Snowfield",
  :rank => 3, :points => 3, :rec_level => 62, :chapter => 11, :unlock => "badges >= 9", :tags => [:lore, :kindness],
  :summary => "Investigate the Froslass Yuki-onna myth on Lake Rime — discovering a grieving spirit freezing footprints only to steer travellers away from thin crevasses.",
  :steps => { :ask => "Follow the frosted footprints along Lake Rime's ridge and kindle a warm hearth-lantern." },
  :reward => { :items => [[:DAWNSTONE, 1], [:ICYROCK, 1]] }
}, [
  pf_cry.call(:MAMOSWINE),
  [:ANJA, :neutral, "Easy, Mamoswine — plant your tusks into the squall so the wind doesn't peel our hides off. Look at those frosted boot-tracks on Lake Rime's ridge, \\PN."],
  [:ANJA, :sad, "Old Isenmar stories call Froslass the Snow-Woman who freezes lost climbers into trophies. Only I checked every survivor she turned back last winter — every single one was two paces from a hidden ice-crevasse."],
  [:ANJA, :sad, "I let Meridian's heating Lattices crack this lake's bones to keep Rimeholt's cribs warm, and it took a grieving ghost in a whiteout to mark the rotten ice I wouldn't admit was there. Help me light a proper hearth-lantern on the cairn?"]
], [
  { :choice => [:ANJA, :neutral, "Gale's biting straight through my wool. How do we kindle the cairn?"], :cancel => 2, :options => [
    ["Shield the lantern wick beside Mamoswine's flank until it catches bright.", [
      { :se => "Anim/Ice1" },
      pf_cry.call(:FROSLASS),
      [:ANJA, :surprised, "There — amber flame steady against the whiteout! Look past the drift: the Froslass halted five paces off, frost chiming off her sash like glass wind-chimes."],
      [:ANJA, :happy, "She's tracing the safe ridge line with one pale sleeve, then bowing once to our lantern. Not a monster — just a sentinel who lost somebody to the ice long ago."]
    ]],
    ["Trace the safe crossing stones beside her frosted footprints first.", [
      { :se => "Anim/Ice1" },
      pf_cry.call(:FROSLASS),
      [:ANJA, :neutral, "Every single frozen step curves clean around the hollow blue ice... You read her warning before the flame even caught."],
      [:ANJA, :happy, "Look at that — she drifted right up to the cairn and stilled the wind around our match with a single cool breath."]
    ]],
    ["Let's wait a minute for the gust to drop.", [
      [:ANJA, :neutral, "Smart — never fight a Lake Rime squall head-on. Mamoswine and I will hold the lee side till you're ready."],
      { :end => true }
    ]]
  ] },
  pf_cry.call(:FROSLASS),
  [:ANJA, :happy, "Look on the top cairn stone where she bowed: a Dawn Stone and an Icy Rock set neat as an offering. Take both, \\PN. Not every ghost in Velmora means harm — some are just trying to keep the living off thin ice."]
], [
  [:ANJA, :happy, "Ridge cairn's still burning steady above Lake Rime, and not one climber's slipped into a crevasse since. Mamoswine even greets the Froslass with a rumble on evening patrol."]
])

#--- Upgrade ALL 9 Post-Game Tier 2 & Tier 3 Quests into REAL Multi-Bar Legendary Boss Chains! ---
pg_boss_chain = lambda do |qid, intro_lines, battles, win_lines, after_lines, reward_override = nil|
  q = tr.get(qid)
  next if !q
  resolve_seq = []
  battles.each do |em_id, field_id, lead_lines|
    # the lead-in and the field only if it is still to be met (an episode may have settled it: Trials 147)
    met = %w[caught joined won].map { |st| "event_mon(:#{em_id}) != :#{st}" }.join(" && ")
    lead = Array(lead_lines).dup
    lead << { :script => proc { |_ctx| Prismfall::Trials.set_field(field_id) } } if field_id
    resolve_seq << { :if => met, :then => lead }
    resolve_seq << {
      :event_battle => em_id,
      :caught => ["The resonance settles cleanly — #{em_id.to_s.sub(/^PG_/, '')} chose to walk beside you!"],
      :won    => ["The resonance calms as the clash concludes."],
      :lost   => ["It withdraws into the rift — regroup and challenge again whenever you're ready.",
                  { :script => proc { |ctx| ctx[:result] = :bout_lost; raise Prismfall::Trials::Script::Halt } }]
    }
  end
  Array(win_lines).each { |entry| resolve_seq << entry }
  resolve_seq << { :complete => true }
  updated = q.dup
  updated.delete(:id)
  updated[:stub] = false
  updated[:board] = true
  updated[:reward] = reward_override if reward_override
  updated[:scenes] = {
    :offer => Array(intro_lines) + [
      { :accept => true },
      { :run => :resolve }
    ],
    :resolve => resolve_seq,
    :after => Array(after_lines)
  }
  tr.quest(qid, updated)
end

# 23. PG_UBS (Postgame — Ysolde)
pg_boss_chain.call(:PG_UBS,
  [
    pf_cry.call(:CHANDELURE),
    [:YSOLDE, :neutral, "Walk softly, \\PN. My Chandelure's violet flame keeps leaning east — the Glass is mending slowly, and stray things from beyond the sky are slipping through the hairline seams while it knits."],
    [:YSOLDE, :sad, "Morwen used to say a fresh scar itches before it heals. If we leave these rifts open, frightened Ultra Beasts will tear right back into the kingdoms. Will you help me close all eleven?"]
  ],
  [
    [:PG_NIHILEGO, :BLEED, [
      pf_cry.call(:CHANDELURE),
      [:YSOLDE, :neutral, "Hold fast — the Cathedral Glass just trembled! Pale tendrils are pulling straight through the Bleed seam — Nihilego!"]
    ]],
    [:PG_POIPOLE, :BLEED, [
      [:YSOLDE, :surprised, "Wait — one eleventh rift still shimmers, and Chandelure's flame went warm gold instead of cold! Something bright and curious is peeking out with ink on its claws — Poipole!"]
    ]]
  ],
  [
    [:YSOLDE, :happy, "All eleven seams are sealed clean, and the Cathedral lantern finally burns straight upward again."],
    [:YSOLDE, :happy, "Take these Beast Balls and candies, \\PN. The Glass holds steady tonight — and Morwen would have smiled to see how gently you mended it."]
  ],
  [
    [:YSOLDE, :happy, "Not a single draft through Gravenmoor's windows tonight. Chandelure's flame hasn't flickered once since we closed the eleventh rift."]
  ],
  { :items => [[:BEASTBALL, 5], [:EXPCANDYXL, 3]] })

# 24. PG_TAPUS (Postgame — Captain Edda)
pg_boss_chain.call(:PG_TAPUS,
  [
    pf_cry.call(:LAPRAS),
    [:EDDA, :happy, "All aboard, Champion! The quarantine buoy's off the Shardfall Isles at last, and my Lapras has been nudging the Dovetail's starboard hull all morning waiting for open water."],
    [:EDDA, :neutral, "Four compass monoliths sit out past the reef — and four island guardians started ringing their stone bells the night Velmora's sky cleared. Ready to answer 'em, sprog?"]
  ],
  [
    [:PG_TAPUKOKO, :NEON_GRID, [
      { :se => "Anim/Spark" },
      [:EDDA, :surprised, "East Monolith first — hear that dry thunder crack right off my brass rail? Tapu Koko's come down to test your nerve!"]
    ]],
    [:PG_TAPULELE, :MINDSCAPE, [
      [:EDDA, :neutral, "North Monolith — luminous pink scales are drifting clear over the cliffside! Keep your footing against Tapu Lele!"]
    ]],
    [:PG_TAPUBULU, :FLOWER_GARDEN, [
      [:EDDA, :happy, "South Monolith — feel the whole cove thump under your boots? That wooden bell's Tapu Bulu waking the grove!"]
    ]],
    [:PG_TAPUFINI, :WATER_SURFACE, [
      { :se => "Anim/Water1" },
      [:EDDA, :neutral, "West Monolith, last watch — silver sea-mist curling right off the tide pools, same way the Lapras sang in Hallow Strait. Tapu Fini rises!"]
    ]]
  ],
  [
    pf_cry.call(:LAPRAS),
    [:EDDA, :happy, "Four compass monoliths answered, and not a single storm-cloud left over the reef! Even Lapras sang three long notes off the stern for that."],
    [:EDDA, :happy, "Take this Terrain Extender and PP Max from the captain's chest, sprog — the Shardfall Isles are officially open water again."]
  ],
  [
    [:EDDA, :happy, "My ferry runs the Shardfall crossing every clear morning now. Four monoliths stand quiet, and the sea-mist smells sweet again."]
  ],
  { :items => [[:TERRAINEXTENDER, 1], [:PPMAX, 1]] })

# 25. PG_RUIN_QUARTET (Postgame — Sahar & Celestine)
pg_boss_chain.call(:PG_RUIN_QUARTET,
  [
    pf_cry.call(:CLAYDOL),
    [:SAHAR, :deadpan, "Sixteen iron stakes hammered into four kingdoms by King Aurelius's scribes — my Claydol has been rotating counter-clockwise above the Duneholt ledger all week just looking at the rubbings."],
    pf_cry.call(:SYLVEON),
    [:CELESTINE, :neutral, "You know I cannot speak an untruth, \\PN — only phrase kindly. Four old curses still dream beneath Elowen, Isenmar, Ossaria, and Ashkaar, and Sylveon's ribbons tremble whenever their chords drift south."],
    [:SAHAR, :neutral, "Unseal the shrines with us and settle Aurelius's old grievances properly, so no king's spite outlives him."]
  ],
  [
    [:PG_WOCHIEN, :SILKWOOD, [
      [:SAHAR, :neutral, "First shrine — Elowen's mossy tablets are clattering awake in the roots. Hold your ground against Wo-Chien!"]
    ]],
    [:PG_CHIENPAO, :FROZEN_LAKE, [
      { :se => "Anim/Ice1" },
      [:CELESTINE, :sad, "Second shrine — a blade of Isenmar's old bitterness leaps white across the glacier. Answer Chien-Pao cleanly!"]
    ]],
    [:PG_TINGLU, :DESERT, [
      [:SAHAR, :deadpan, "Third shrine — Ossaria's buried bronze vessel groans under the sand. Knock politely, then brace for Ting-Lu!"]
    ]],
    [:PG_CHIYU, :VOLCANIC, [
      [:CELESTINE, :surprised, "Fourth shrine — Ashkaar's four lacquered beads ignite blue! Sing true against Chi-Yu's jealousy!"]
    ]]
  ],
  [
    [:SAHAR, :happy, "Four shrines unsealed, four grudges laid cleanly to rest. Aurelius's long shadow is finally off my dunes."],
    [:CELESTINE, :happy, "Sylveon's ribbons have gone utterly still. Take this Ability Patch and candies, Champion — Velmora sleeps lighter tonight for your grace."]
  ],
  [
    [:SAHAR, :happy, "All four vaults are logged, aired out, and curse-free. First time in ten years Claydol's hovered straight without wobbling."]
  ],
  { :items => [[:ABILITYPATCH, 1], [:EXPCANDYXL, 3]] })

# 26. PG_PARADOX (Postgame — Professor Larch)
pg_boss_chain.call(:PG_PARADOX,
  [
    [:LARCH, :surprised, "Hold my thermos — no, don't drink it, that's double-steeped kelp tea and you'll need your wits! Look into the Shardfall deep crater through my fogged spectacles!"],
    [:LARCH, :neutral, "When the Bleed pulled back, it left two living echoes curled at the bottom of the tidal basin — one out of an impossibly ancient past, one humming from a sleek future far beyond our clocks."],
    [:LARCH, :smug, "Your foreign NULL starter's already tilting its head at the mist. Shall we record both anomalies before my notebook pages warp?"]
  ],
  [
    [:PG_WALKINGWAKE, :WATER_SURFACE, [
      { :se => "Anim/Water1" },
      [:LARCH, :shocked, "Good heavens — look at the crater water parting under clawed feet! A primordial echo walking straight across the tide — Walking Wake!"]
    ]],
    [:PG_IRONLEAVES, :NEON_GRID, [
      { :se => "Anim/Spark" },
      [:LARCH, :surprised, "And answering from the far future — clean plasma blades humming without a trace of Meridian's ugly static! Steady now — Iron Leaves!"]
    ]]
  ],
  [
    [:LARCH, :happy, "Extraordinary! Past and future reconciled in a single afternoon — and not one drop of kelp tea spilled on my sleeve!"],
    [:LARCH, :smug, "Take these Booster Energies and candies, \\PN. Wait until the overseas professors read the footnote on this one."]
  ],
  [
    [:LARCH, :happy, "The Shardfall crater's tide is plain salt water again, and my field monograph is already forty pages past its deadline."]
  ],
  { :items => [[:BOOSTERENERGY, 2], [:EXPCANDYXL, 3]] })

# 27. PG_TAO_TRIO (Postgame — Rook & Sigrun)
pg_boss_chain.call(:PG_TAO_TRIO,
  [
    pf_cry.call(:ROTOM),
    [:ROOK, :happy, "No cameras, no sponsor banners — just my Rotom popping blue sparks off Stormwatch Spire's lightning rods and Tamsin's emerald stitch holding up against the gale! Zekrom's circling the roof, \\PN."],
    pf_cry.call(:SALAMENCE),
    [:SIGRUN, :neutral, "And down in the Wyrmscar, Reshiram's white flame woke my Salamence out of a dead sleep — nearly scorched my flatbread right off the hearth. Truth and ideals are both awake across Velmora."],
    [:SIGRUN, :happy, "Face Zekrom, face Reshiram, and walk into the Frostfang core to meet the frozen husk that waited for both. Earn the DNA Splicers honestly."]
  ],
  [
    [:PG_ZEKROM, :STORMFRONT, [
      { :se => "Anim/Spark" },
      [:ROOK, :happy, "Spire roof first — Rotom's hair would be standing up if it had any! Show Zekrom what your ideals look like without a single Lattice chain!"]
    ]],
    [:PG_RESHIRAM, :DRAGONS_DEN, [
      pf_cry.call(:SALAMENCE),
      [:SIGRUN, :neutral, "Wyrmscar basalt — Salamence just tucked its wings and bowed. Speak true and stand your ground as Reshiram spreads its white wings!"]
    ]],
    [:PG_KYUREM, :FROZEN_LAKE, [
      { :se => "Anim/Ice1" },
      [:SIGRUN, :sad, "Frostfang core... rime's creeping over my boots. Here waits the hollow third that lost both halves — Kyurem!"]
    ]]
  ],
  [
    [:ROOK, :happy, "Unreal! You actually stood toe-to-toe with thunder, fire, and glacier frost without blinking once! Wait till I Rotom-letter Tamsin about that last clash!"],
    [:SIGRUN, :happy, "Truth, ideals, and the frozen husk — weighed and found worthy. Take the DNA Splicers and these PP Maxes, Champion."]
  ],
  [
    [:SIGRUN, :happy, "Stormwatch roof is quiet, Wyrmscar's embers burn clean, and Salamence finally got its flatbread in peace."]
  ],
  { :items => [[:DNASPLICERS, 1], [:PPMAX, 2]] })

# 28. PG_GIRATINA (Postgame — Archseer Dask)
pg_boss_chain.call(:PG_GIRATINA,
  [
    [:DASK, :neutral, "Hold still by the threshold of Vigil's Grave Glass. Look up at the ceiling — your foreign starter's shadow is already walking upside-down above your boots."],
    [:DASK, :sad, "Every Bleed rift in Velmora bled from a single wound that never properly closed. Giratina waits inside the Distortion Core — not as a tyrant, only as a guardian over a tear it could not stitch alone."],
    [:DASK, :neutral, "Remember Antumbra's one rule as you step across the mirror-line: do not look back on the way in."]
  ],
  [
    [:PG_GIRATINA, :INVERSE, [
      { :se => "Anim/HealBell" },
      [:DASK, :neutral, "Gravity has turned sideways — step forward with both eyes ahead! Giratina Origin uncoils across the last wound!"]
    ]]
  ],
  [
    [:DASK, :happy, "Listen... the hairline fracture behind the mirror just drew shut without a sound. No more Bleed rifts will open across Velmora."],
    [:DASK, :neutral, "Take the Griseous Core and this Ability Patch. Even the dark side of the glass knows a steady hand when it meets one."]
  ],
  [
    [:DASK, :happy, "Vigil's Grave Glass reflects right-side-up for the first time in three hundred years. Walk lightly, Champion."]
  ],
  { :items => [[:GRISEOUSCORE, 1], [:ABILITYPATCH, 1]] })

# 29. PG_ZYGARDE (Postgame — Ilsa)
pg_boss_chain.call(:PG_ZYGARDE,
  [
    pf_cry.call(:HATTERENE),
    [:ILSA, :happy, "Notice anything missing, \\PN? No earmuffs today — and my Hatterene isn't bristling once. For the first time in my life, standing by my father's memorial feels quiet instead of loud."],
    [:ILSA, :neutral, "Every green Cell across all seven kingdoms has been drifting onto Valen's stone plinth since dawn, glowing like spring fireflies in the Basilica grass."],
    [:ILSA, :sad, "He carried order like an iron weight because he thought nobody else could bear it. Stand beside me and show Zygarde what order looks like without chains."]
  ],
  [
    [:PG_ZYGARDE, :PRISM_ARENA, [
      { :se => "Anim/HealBell" },
      [:ILSA, :surprised, "Every Cell answered at once — green light pouring straight across the flagstones! Zygarde Complete rises to meet you!"]
    ]]
  ],
  [
    [:ILSA, :happy, "Order without chains, and not a single voice in the garden screaming in fear. Hatterene just leaned its brim softly against my shoulder."],
    [:ILSA, :sad, "...My father called me his little owl at the end. He would have smiled so wide to see Zygarde choose you, \\PN. Take this Ability Patch and candies."]
  ],
  [
    [:ILSA, :happy, "Valen's plinth is warm in the afternoon sun, and the Basilica garden's finally peaceful enough to read a book without earmuffs."]
  ],
  { :items => [[:ABILITYPATCH, 1], [:EXPCANDYXL, 4]] })

# 30. PG_BOX_LEGENDS (Postgame — Professor Larch)
pg_boss_chain.call(:PG_BOX_LEGENDS,
  [
    [:LARCH, :panic, "Don't set your teacup down on the Registry counter — the porcelain's been rattling in three-four time since breakfast! Look at my watch: the second hand's ticking backward!"],
    [:LARCH, :neutral, "Three echoes from distant worlds lingered past the Convergence — ripples of Time, Space, and starving Prism light drawn straight toward the open sky over Velmora."],
    [:LARCH, :smug, "If anyone can steady three visiting myths without breaking my Spire floorboards, it's the fifteen-year-old who wandered off Edda's ferry with a NULL scan and a foreign starter. Ready?"]
  ],
  [
    [:PG_DIALGA, :CRYSTAL_CAVERN, [
      { :se => "Anim/HealBell" },
      [:LARCH, :surprised, "First anomaly — every crystal pendulum in the cavern just froze mid-swing! Steady your breath before Dialga!"]
    ]],
    [:PG_PALKIA, :WATER_SURFACE, [
      { :se => "Anim/Water1" },
      [:LARCH, :surprised, "Second anomaly — the horizon folded inward like wet parchment over the tide! Stand firm against Palkia!"]
    ]],
    [:PG_NECROZMA, :PRISM_ARENA, [
      { :se => "Anim/Spark" },
      [:LARCH, :sad, "Final anomaly — poor thing's drinking every stray beam off the altar out of pure hunger. Answer Necrozma with honest light!"]
    ]]
  ],
  [
    [:LARCH, :happy, "Time ticking forward, horizon flat, prism light clear — and my watch agrees with the Spire clock again!"],
    [:LARCH, :happy, "Take the Adamant Crystal, Lustrous Globe, and these PP Maxes, \\PN. You've just handed Velmora's scholars a century of clean footnotes."]
  ],
  [
    [:LARCH, :smug, "Spire teacups haven't rattled once all afternoon. Now if only Dorian would stop trying to rename my Registry 'The Grand Tour'."]
  ],
  { :items => [[:ADAMANTCRYSTAL, 1], [:LUSTROUSGLOBE, 1], [:PPMAX, 2]] })

# 31. PG_ARCEUS (Postgame — The Eighteen Wardens)
pg_boss_chain.call(:PG_ARCEUS,
  [
    pf_cry.call(:LUCARIO),
    [:KAITO, :neutral, "Look around the Ring, \\PN. All eighteen of us knelt at the pylons again — empty-handed this time. Lucario's standing steady beside my knee, no iron gate between us."],
    pf_cry.call(:TSAREENA),
    [:JUNO, :happy, "Sweetpea's petals finally caught the autumn breeze right on the flagstones! And look at Dorian's Meloetta humming the opening pitch — the exact silver note of your mother's tuning-fork!"],
    [:CORVIN, :sad, "I brought Wenlow's old brass bandage tin up to the rail so he wouldn't miss the view. Go on, \\PN — show the sky what this country grew into."],
    [:CELESTINE, :happy, "Eighteen chords ring free without a single chain or lie. Step onto the Ring where Valen held the door, Champion — Arceus is listening."]
  ],
  [
    [:PG_ARCEUS, :PRISM_ARENA, [
      { :se => "Anim/HealBell" },
      pf_cry.call(:ARCEUS),
      [:ILSA, :happy, "Every pylon just answered in pure harmony — zero static, zero fear! Arceus descends onto the Prism Arena to test the Champion of Velmora!"]
    ]]
  ],
  [
    { :se => "Anim/HealBell" },
    pf_cry.call(:ARCEUS),
    [:SIGRUN, :happy, "Every dragon in Wyrmrest heard that chord clear across the strait! Not a chain in sight — Arceus lowered its head and chose your side of its own free will!"],
    [:DORIAN, :happy, "Standing ovation across seven kingdoms, darling! Take this Master Ball and Ability Patches from all eighteen Wardens — the whole world is yours to walk now."]
  ],
  [
    [:KAITO, :happy, "Eighteen empty pylons, one open sky, and your footing never shook once. Proud to call you Champion, \\PN."]
  ],
  { :items => [[:MASTERBALL, 1], [:ABILITYPATCH, 2]] })
