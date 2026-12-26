# Pokémon Prismfall — *The Living Covenant* (v7 Showcase Scriptbook)
## 100%-Pokémon-Native Playable Scenes *(Zero Gadgets · Face-Window Safe: `<= 2` Lines · `<= 95` Chars/Box)*

> **Verification Target:** Zero regional-form lore · Zero sci-fi collar/clamp gadgets · Zero starter-abuse dissonance · Orin Vey draws his very first Poké Ball ONLY in Chapter 20 · Synced to live `052`, `079`, `085`, `018`, `122`, and `137` · Every dialogue box strictly `<= 2` lines and `<= 95` rendered characters!

---

## Scene 1 — Route I (*The Living Covenant*): Orin's 40-Year Sin, *The Eighteen* & Ferrow's Pier

### A. Chapter 20 — `Altar Stage (491)` *(Orin's 40-Year Saltmere Confession & `:ch20_seat` Offer)*
*Setting: The Temple-Arena of the Blessing (`491`). Crucible pylons hum beneath the marble. **Director Orin Vey** stands completely calm—still holding nothing in his hands—when you confront him with Celestine's 40-year Tide Stone fracture logs.*

> **ORIN VEY** *(removing his glasses slowly, voice low and utterly stripped of pretense)*  
> Forty winters ago, Zenith froze dark. I tapped  
> Saltmere's Tide Stone to keep the harbor warm.

> **ORIN VEY**  
> And the Covenant woke. Seventeen Plates stirred  
> because of *me*—I'll cage them before it falls!

> **ORIN VEY** *(offering an open hand — live `:ch20_seat` temptation, still zero Poké Balls)*  
> Stand beside me instead. Frostwick stays warm,  
> no wild range starves, and nobody bleeds today.

> **ORIN VEY** *(when you refuse, drawing his very first Poké Ball of the entire game)*  
> One sheltered cove proves nothing about seventeen  
> leaving. I won't gamble a region on hope!

### B. Chapter 20 — ***The Eighteen* Inter-Team Staging (`EventHandlers.trigger(:prismfall_eighteen_team, i)`)**
*Setting: `Altar Stage (491)` (`field = "none"`, `:PRISM_ARENA` visual backdrop). Seventeen Plates lift from the Crucible's shattered pillars and wheel into three rings around Arceus.*

#### `i == 0` — *Arceus of the Tide* (`Electric, Water, Ice, Ground, Bug, Fairy`)
> **CHAMPION HARLAN** *(shielding his eyes as sea-mist and thunder curl across the marble)*  
> Six Plates stepping forward—sea, frost, loam, spark,  
> wing, and glen. Show it you know the land!

#### `i == 1` — *Arceus of the Eclipse* (`Steel, Poison, Flying, Ghost, Dark, Dragon`)
> **DIRECTOR ORIN VEY** *(on one knee by the ruined pillar, breathless in awe)*  
> Steel, shadow, sky, and wyrm... every storm we feared.  
> It's asking what we do in the dark!

#### `i == 2` — *Arceus of the Dawn* (`Rock, Fire, Grass, Fighting, Psychic, Normal`)
> **TESSA** *(gripping the rail beside Reid and Mila as the blank 18th Stone blazes white)*  
> The last six—and the blank facet at the end!  
> No borrowed miracle left. Just you and your team!

### C. Route I Playable Epilogue — *Early Spring Dusk on `Ferrow's Landing (100)` Pier*
*Setting: One season later (early spring, winter fog lifted from the Hallow Strait). Full player movement restored.*

#### 1. Ferrow's Porch — Tessa & Ellis *(If `!Tallies.tessa_splits?` + Quiet Gesture #2)*
*[Ellis sits on the porch steps beside his worn six-slot Poké Ball case. For the first time in five years since Crownhaven's finals broke his nerve, the brass latch clicks open.]*

> **ELLIS** *(lifting a dust-free Poké Ball with a quiet grin)*  
> Saw your quarterfinal on the dock screen, Tess.  
> You didn't flinch once when the lights hit.

> **TESSA** *(nudging your shoulder, hiding a smile)*  
> Don't get smug. Ferry docks in ten, and next circuit  
> I'm not stopping at the quarters.

*(Ending **1D — The Empty Ring** Override — Ellis's 6-Ball case stays latched shut on Ferrow's Porch:)*
> **ELLIS** *(quietly watching the empty boards behind you)*  
> You beat every trainer on the board, kid. Funny—  
> doesn't look like anybody waited to see it.

#### 2. Pier Bollard — Reid & Mina *(If `reid_arc == :redeemed`)*
> **REID** *(skipping a flat stone across the surf, laughing softly)*  
> Losing in Lumen burned like fire. Showing up in  
> that blizzard was the first time I felt strong.

> **MINA** *(tugging your sleeve, grinning)*  
> Tell him I pick my own starter this spring!  
> He's still acting like my bodyguard!

#### 3. Odessa's Gale Post Satchel — Modular Epilogue Letters *(Sample Variations)*
- **Postmark: VERDANCE (Ending 1A — *The Living Migration*):** *From **Juno** — "When the Meadow Plate broke into migrating flocks, Prism Falls turned to clear mist. Ordinary Swellow nested right in the wet cliff before dusk."*
- **Postmark: FROSTWICK (Ending 1B — *The Eighteenth Altar*):** *From **Mila** — "That late winter without borrowed heat bit deep—roofs groaned, drifts buried the lanes. Half of Saltmere hauled firewood up the pass before dawn."*
- **Postmark: HALLOW STRAIT (Ending 1C — *The Borrowed Crown*):** *From **Tessa**, written from the outbound deck of the Dovetail — "You stayed up on that spire so the rest of us could still have roads to walk. Don't turn into Orin while our backs are turned."*
- **Postmark: FERROW'S PIER (Ending 1E — *The Eighteenth Door*):** *Spoken by **Tessa**, catching your sleeve as kids whisper your name along the rail:*

> **TESSA** *(tugging your jacket back toward the salt breeze)*  
> You took that breach solo so none of us bled.  
> Just don't you dare turn into a statue on me.

---

## Scene 2 — Route II (*The Weight of the Sums*): Ch 5 Ossuary Reckoning & Glass Dunes Mirror Duels

### A. Chapter 5 — `Ossuary of Dunes (624/625)` *(Butterfly #1 — Orin Opens His Real Ledger!)*
*Setting: Torchlit Unown murals deep beneath Duneholt. Matching Dr. Solis's pre-blackout rubbings to your Ch 2 trail (`:ch2_moths == :proof` or `:tessa_ch2 == :ledger`), you and **Roman** confront **Director Orin Vey** directly—still holding zero Poké Balls.*

> **ORIN VEY** *(sliding his private seismic ledger across the stone altar without flinching)*  
> Yes—I tapped Saltmere's Tide Stone forty years  
> ago, and Kyogre's sea-floor is already groaning.

> **ORIN VEY** *(meeting your eyes calmly, zero villain theatrics)*  
> Don't preach from a campfire. Step inside my  
> boots and see if kindness saves a single town!

*[Seven chapters later in `Palace of Glass (349)`, watching you stand beside Orin and Roman, **Champion Harlan** speaks softly:]*

> **CHAMPION HARLAN** *(gazing straight through you with quiet grief)*  
> Look at Orin's eyes, kid. That isn't your foe—  
> you're staring at yourself thirty years ahead.

### B. Chapter 20 — `The Glass Dunes (926)` *(Mirror Duel **2A** vs. Orin & Roman)*
*Setting: Miles of cooling emerald glass stretch beneath clearing dawn sky (`:GLASS_DUNES` Mirror Glass stage). Zekrom and Reshiram circle free overhead. After defeating Orin Vey (`Lv 100`, his first Poké Balls!), **Roman** steps between you and the unlocked Plate crates.*

> **ROMAN** *(eyes locked hard onto yours across the bottle-green ridge)*  
> Three days ago this was sand. Hand those Plates  
> back, and seven kingdoms bleed all over again.

> **TESSA** *(stepping beside you, voice razor-sharp and furious)*  
> Lock them behind Marshal steel and you finished  
> Orin's Crucible for him—with a shinier coat!

> **ROMAN** *(hand on Kingambit's Ball)*  
> Then prove it! Beat me right here on the glass—  
> and swear you'll live with an unchained sky!

### C. Chapter 20 — `The Glass Dunes (926)` *(Mirror Duel **2B** vs. Mila)*
*Setting: Same cooling emerald glass—if you decided Orin and Roman were right all along. **Mila** steps alone onto the ridge between your team and the crates, wind whipping her Frostwick scarf.*

> **MILA** *(voice trembling, refusing to give an inch of ground)*  
> You stood in my gran's kitchen and swore no stamp  
> owns a town's sky. Look at what you built!

> **MILA** *(wiping sleet-bright tears and raising her Poké Ball)*  
> Orin calls it safety. I call it a cage with  
> prettier coats. Lock Velmora's sky through me!

---

## Scene 3 — Route III (*The Shelter Behind the Glass*): `Prism Falls (681)` & `Mirror Mere (742)`

### A. Chapter 9 — `Lucent (340)` Fractured Overlook *(Scripted Transit: `681` → `594` → `756` → `752` → `742` → `743` → `755` → `340`)*
*Setting: Hairline purple cracks spiderweb Lucent's inverted sand-sky. Beside **Ysolde's** lantern shivers a wounded, mirror-scarred wild Shuppet. **Ilana** stands beside **Ilsa** and **Ysolde**, her silver Directorate coat lying at her boots.*

> **YSOLDE** *(shielding the flickering Shuppet from a drifting mirror-spark)*  
> Giratina folded Antumbra to take the blow.  
> For twenty years, Harlan's Zygarde held the seam.

> **ILSA** *(earmuffs hanging at her throat, voice raw)*  
> Lumen's thoughts were loud enough—now our shelter  
> cries through the glass. And it's tearing!

> **ILANA** *(holding up the sealed 300-year Accord protocol, zero smooth mask left)*  
> I grew up in Gravenmoor. Once cracks reach Elowen,  
> Crownhaven's standing order is to blast!

### B. Chapter 20 — `Mirror Mere (742)` Silver Bridge *(Champion Harlan's Triage Stand — `:MIRROR_ARENA`)*
*Setting: Cracked mirror-water beneath a split twilight sky. Orin Vey and Hollis lie defeated on the bank. **Champion Harlan** blocks the silver bridge alone, his scarred Zygarde Complete towering silently behind him.*

> **HARLAN** *(voice painfully soft, zero anger)*  
> My partner bled its Cells twenty years to keep  
> that glass shut. Now it's cracking into Elowen.

> **ILSA** *(holding the trembling Shuppet against her coat)*  
> We're a living kingdom, Harlan—and every Pokémon  
> in Ysolde's hospice never asked for your debt.

> **HARLAN** *(closing his eyes one beat, then raising Zygarde's Ball)*  
> I know, Ilsa. That's the part I carry forever.  
> Show me a bond worth risking six kingdoms' sky!

---

## Scene 4 — Route IV (*The Silent Grass* — The Ruin Route): Zero Gadgets, Pure Dread

### A. Chapter 12 — `Lucent (340)` Silver Hallway *(Ilsa's Freeze — Reads YOUR Mind, Not Your Party!)*
*Setting: Broad daylight. Mila laughs two paces ahead; Reid checks his map. Passing **Ilsa**, she stops dead, pulls off her earmuffs, and backs against the mirrored wall.*

> **ILSA** *(voice trembling, staring straight through your eyes)*  
> Wait... don't step closer. Your friends' minds are  
> loud with worry for this whole region...

> **ILSA** *(whispering in pure, skin-crawling dread)*  
> Why is yours completely still—like someone  
> counting pieces on a board?

### B. Chapter 14 — `Gravenmoor Lantern Hospice (384)` *(Covert Stage — Ghost-Types Recoil From YOU)*
*Setting: Candlelit sanctuary. No sci-fi device—only the stolen Mind & Stone Plates tucked coldly in your case. Every resting Ghost-type shrinks quietly behind the cots as **Ysolde** steps in front of a shivering Litwick.*

> **YSOLDE** *(gazing straight into your eyes without blinking)*  
> They don't fear rage, child. They fear someone  
> who looks at living things and sees only weight.

### C. Chapter 15 — `Cogsworth Strade Works (403)` *(Playable Roman POV Unmasking!)*
*Setting: Controlling **Roman** on the steel catwalk after auditing Magnus's missing Iron Plate relays. Amber alarms spin. You catch **YOUR OWN SILENT PROTAGONIST** tearing Cogsworth's Iron Plate bare-handed out of the Crucible!*

> **ROMAN** *(stepping straight into your path, jaw locked hard)*  
> Magnus's missing relays... the stripped core...  
> You smiled at camp while bleeding Velmora dry!

> **ROMAN** *(snapping Kingambit's Ball from his belt as Hollis seals the floor)*  
> Not even lying anymore? Fine—Magnus is waiting  
> at his vault, and you're not leaving this walk!

### D. Chapter 16 — `Underveil - Lantern Tiers (420)` *(High-Bond Ruin: Reid's Breakdown!)*
*Setting: Wet lantern-lit stone arch in Underveil (`420`). Tessa, Mila, and Roman stand behind him—yet **Reid** steps forward alone, voice breaking over the dark sea-mist.* *(Sample shown for `:ch8_reids_bridge == :cover` + `:ch11_broadcast == :spare`; box 1 swaps modularly to cite ONLY `:cover`, ONLY `:spare`, or your `:people >= 4` acts of care across Lumen/Verdance/Frostwick so Reid never references an unmade choice!)*

> **REID** *(fists shaking at his sides, staring straight into your face)*  
> On that bridge, you lied to Tessa for me. On the  
> air, you kept my name clean for Mina's sake!

> **REID** *(voice cracking into a desperate plea)*  
> Was ANY of that real—or were we just the easiest  
> friends on the road to keep quiet?!

*(`[CHOICE — HIGH-BOND RUIN TRACK SWITCH]:` `"You were useful, Reid."` → shatters Reid & locks **4A** · `"Stay out of my way, Reid."` *(hesitate one beat)* → plants **4B Pull-Back**!)*
*(Minutes later inside `Drowned Cathedral of Aurel 429`, **`:ZOROARK_CATHEDRAL`** rises wearing the faces of Roman, Tessa, Reid, and Mila—snapping **Vex's** nerve so completely he flees Underveil's `Sump Docks 424` for good!)*

### E. Chapter 20 — `Altar Stage (491)` *(Director Orin Vey + All Four Rivals Against YOU!)*
*Setting: Empty Temple-Arena (`491`) under a pitch-black eclipse. Waiting shoulder-to-shoulder for YOU are **Director Orin Vey**, **Reid**, **Tessa**, **Mila**, and **Roman**.*

> **ORIN VEY** *(folding his glasses slowly, drawing his very first Poké Ball)*  
> I broke the Covenant out of fear. You tore it  
> apart just to stand above everyone who loved you.

> **TESSA** *(eyes fierce, voice raw with betrayal)*  
> I kept my guard up five years after Ellis broke.  
> The first person I dropped it for—was *you*.

> **ORIN VEY** *(voice iron-cold)*  
> Step forward, then. Show what a Champion looks  
> like when every heart in Velmora bars your way.

### F. Ending `4A` (*The Silent Grass*) vs. Ending `4B` (*The Unforgiven Dawn*)

#### 1. Ending `4A` — *THE SILENT GRASS* *(Playable Pier Epilogue `100` → Closes With NO Post-Game!)*
*Setting: Gray, windless noon on `Ferrow's Landing (100)` Pier. Zero dark throne. You defeated your friends, Orin, Harlan, and Arceus's own revocation of Velmora. As your sprite walks forward, every Wingull bolts into the mist, Krabby vanish into stone cracks, and the tall grass beside Ferrymen's Mile hangs dead still (`"The tall grass won't stir."`). Behind a half-shut door, a Growlithe pulls **Mina** softly back inside. **Dr. Solis** stands beside the last outbound cutter, snapping her silver clipboard shut.*

> **DR. SOLIS** *(checking her flat-lined ecology log with hushed, clinical chill)*  
> You out-muscled every Warden, every friend, and  
> Arceus itself. Not a wild cry left in Velmora.

> **DR. SOLIS** *(glancing once at the empty sky before stepping aboard the cutter)*  
> Funny... even the Wingull avoid my ledger now.  
> Keep your quiet kingdom. My work here is done.

#### 2. Ending `4B` — *THE UNFORGIVEN DAWN* *(Basilica Clash vs. Dr. Solis → Cold Rain on `The Coronation Road 893`)*
*Setting: Moments after you throw your stolen Plates down onto the wet stone of `Processional Plaza (495)`—Champion Harlan halts Zygarde at the doors as **Dr. Solis** snaps in furious disgust before you face Orin Vey and *The Eighteen* inside `491`:*

> **DR. SOLIS** *(snapping a Poké Ball off her coat, eyes burning with cold rage)*  
> Seventeen Plates in your grasp—and you throw them  
> down for guilt? Fine—I'll take them myself!

*Setting (Afterward — Cold Gray Rain Outdoors on `The Coronation Road 893`): The freed Plates rise into storm clouds. Mila walks past without a word; Reid cannot meet your eyes. Ten paces down the wet stone, **Tessa** stops in the rain.*

> **TESSA** *(arms folded tight, voice raw and steady)*  
> I don't forgive you. Dropping those Plates won't  
> erase what you did to Reid—or what we trusted.

> **TESSA** *(glancing once at your soaked coat before turning south)*  
> Just... stay in the daylight where I can see you.  
> Don't you dare walk back into the dark.
