# Story weak spots (2026-12-11)

> **SUPERSEDED (2026-12-26).** An audit of the story before the December reboot. Its method is worth keeping; its findings are about scenes that no longer exist. See `CANON.md` at the repository root.


Reuben: "start looking for parts of the story where the story itself is weak". Read against the canonical lock of
2026-12-10 (story/00-16, scripts 20-44). Method: every foreshadowing seed in `09_MYSTERIES_FORESHADOWING.md` was
checked against the chapter script that has to deliver it (all are there), then every named character's presence
was counted chapter by chapter, to find threads that are set up and then left alone, and relationships that are
told to us but never shown. Counts are mentions in that chapter's script.

Dialogue and scenes are Gemini's; nothing in the story files was changed. Each spot has a suggested fix small
enough to drop into the existing chapter.

## Status (2026-12-13 — Voice-Polished & Ready for Map Staging)

| # | Fix | Where it is now | Status |
|---|---|---|---|
| 1 | Teo finishes Wenlow's round on the Drownings (or, if Teo was lost, Marisol sits with his glass on rest-days now) | `36_SCRIPT_CH17.md`, Map 821 — *Finishing the Round* | **Voice-Polished & Ready for Map Staging** |
| 2 | Juno gives Kestrel the Bride Tree blossom in the Air Halls; Juno's call from Verdance before the war; Kestrel tosses it back to her before K8 (both `S971` branches) | `36_SCRIPT_CH17.md` Map 825 — *The Blossom*; `38_SCRIPT_CH19.md` — *A Message from Verdance*; `39_SCRIPT_CH20.md` (K8) | **Voice-Polished & Ready for Map Staging** |
| 3 | Idris at the Ossuary gate ("Thank you for not obeying me"); Imre at the Antumbra threshold and unveiled at `Dawn on the Athenaeum Steps` | `26_SCRIPT_CH7.md` — *The Prince-Elector*; `32_SCRIPT_CH13.md` — *The Archseer* & *Dawn* | **Voice-Polished & Ready for Map Staging** |
| 4 | Ilsa's letter (Ch15 hand-off, Ch19 delivery, Ilsa integrated at the Rift Oath); Odessa's drawer of unopened moon-sealed letters (Ch12), paid off in Ch17's Moon Market reunion | `34_SCRIPT_CH15.md`, `38_SCRIPT_CH19.md`, `31_SCRIPT_CH12.md`, `36_SCRIPT_CH17.md` | **Voice-Polished & Ready for Map Staging** |
| 5 | Kaito: Center Circular message about the Ossuary's iron doors (Ch7); the refugee gate he won't let them lock (Ch11) | `26_SCRIPT_CH7.md`, `30_SCRIPT_CH11.md` | **Voice-Polished & Ready for Map Staging** |
| 6 | Captain Brisk gets his Lowlight lamplighter motivation; `27_SCRIPT_CH9.md` is now **canon-aligned** with `mapgen/layouts/story_ch9.py` (Sable + Brisk Pit tag pair, while Teo's `:ebb_teo` turn & `:ch9_teo_sable` beam-pin choice remain cleanly preserved) | `27_SCRIPT_CH9.md` & `story_ch9.py` (Map 263 live) | **Voice-Polished & Ready for Map Staging (Live in Ch9)** |
| 7 | Hesper tells the PC what she saw from the lamp room in AF 290 (optional, after `ECHO-1`) | `34_SCRIPT_CH15.md` — *Hesper's Rag* | **Voice-Polished & Ready for Map Staging** |
| 8 | Dorian's *Gilded King* reopening playbill on the Gale Post noticeboard (Ch12); **Nell's closing epilogue beat** lettering the orchard slate beside Juno ("best S in Velmora") | `31_SCRIPT_CH12.md`, `40_SCRIPT_CH21.md` | **Voice-Polished & Ready for Map Staging** |

All 8 weak-spot scenes have been voice-polished in authentic Prismfall register (terse, tactile, zero inline stage directions, every spoken line `<= 145` chars) and are ready for Claude's story-layer map staging. Zero remaining `NEW 2026-12-11` raw drafts in `story/`.

## The weak spots, worst first

### 1. Teo is missing when Wenlow dies (Ch16-17)
Wenlow dies in Interlude IV (Ch16) shielding a child. Wenlow is Teo's childhood dock-friend from Ch4 and the
bible's own relationship web names "Corvin - Wenlow - Teo". Teo appears **0** times in Ch16 and Ch17 and once in
Ch18. Teo can be dead (`:ch9_teo_sable`), but when `TEO_SAVED` is set, the friend who should feel this most is
absent from it, and Corvin carries the grief alone.
**Fix:** a short `TEO_SAVED` scene after Corvin's dawn polaroid: Teo comes down the lift too late, or is on
Ebbmouth's docks when the news arrives and finishes Wenlow's last bandage on a wild Pokémon. One line from Corvin to
Teo closes the triangle.

### 2. The two companions vanish in Act IV's end (Ch16-19)
Juno: 2, 0, 7, 1 mentions in Ch16-19; Kestrel: 0, 1, then K7 in Ch18, 0 in Ch19. The bible's first on-screen
relationship is Juno - Kestrel, and Act V opens on it. Four chapters without them both means Act V's payoff lands
cold.
**Fix:** one shared beat in Ch17 (they meet at Aurelia's edge after Voss names himself heir; Juno is the one who
says what the Fallen/Redeemed Kestrel split will cost) and one call in Ch19 before the war.

### 3. Two of the Seven Crowns have no face
Queen Maelis (21 in Ch10, 11 in Ch18), Thane Eirik (21 in Ch11) and the Dominar Hrothgar (17-21 in Ch9/Ch19) are
characters. **Idris Kassan** (Ossaria) has 3 mentions in the whole script, **Archseer Imre Dask** (Antumbra) 2, and
Ch13 ("Behind the Glass", Antumbra's chapter) mentions Imre once. The Festival and the endings treat all seven
crowns as players.
**Fix:** give each one scene in their own kingdom's chapter: Idris at the Ossuary in Ch7 (he is the one who wants
Sahar's confession buried), Imre at the Ch13 tribunal (the Veiled Synod's verdict is his voice).

### 4. Relationships told, not shown: Ilsa - Sigrun and Odessa - Nyx
- **Ilsa - Sigrun:** seeded in Ch13 (Ilsa 81, Sigrun 23), paid off in Ch19-20. Between them Ilsa is almost absent
  (3, 0, 0, 0, 1 in Ch14-18) and is barely in Sigrun's own chapter (5 in Ch19, against Sigrun's 109).
- **Odessa - Nyx:** Nyx is effectively only in her own gym chapter (88 in Ch17; 3 in Ch9, 3 in Ch12). Odessa has
  Ch12. They are listed among the six blossoming relationships, but they never share a scene before Ch17.
**Fix:** a middle beat for each: Ilsa writes to Sigrun from Lucent in Ch15 (the PC carries it), and Ilsa stands at
Sigrun's oath in Ch19. Nyx turns up in Odessa's Ch12 (the dead-letter route runs through Underveil), so Ch17 is a
reunion, not an introduction.

### 5. Kaito's secret has a seed and a payoff, and nothing between
Kaito: 72 in the prologue chapters, then 0-1 through Ch3-8, 31 in Ch9, 0 in Ch10-12, 57 in Ch13 (Marrowgate),
then 0-1 until Ch20. The bible calls Marrowgate his "80-hour secret", but on screen it sleeps for long stretches.
**Fix:** two light touches: his Sawk turns up guarding a gate in Ch7 (Duneholt), and a letter in Ch11 where he
asks the PC whether the Thaw's refugees are being kept behind iron (his flinch, now as a question).

### 6. A Hollow admin with no story: Brisk
Brisk is a Hollow Admin with a full team (Ariados ace) and one mention each in the prologue, Ch4 and Ch5. Thistle
(14 in Ch3, 20 in Ch14) carries the Hollow; Brisk is a name on a trainer card.
**Fix:** give Brisk one job the player sees: the Hollow's quartermaster who sells the PC out in Ch12 or the one who
argues with Thistle about the Sump Raid in Ch16, or fold the fight into Thistle's.

### 7. Hesper's dropped rag (mystery #4) never gets her own payoff
Hesper drops her lamp-rag when she sees the PC (prologue), has her own chapter beat in Ch4 (17), then 1-3 mentions
for the rest of the game. Morwen's sacrifice is revealed in Ch15 (the Cathedral echo), but Hesper, who recognised
the PC on the first day, never says what she knew.
**Fix:** a short Ch15 follow-up at Ferrow's lighthouse (optional is fine): "I saw you once, on Edda's ferry, in
Morwen's coat."

### 8. Minor
- **Nell** (the child Juno shields in Ch9) is in Ch9, 10 and 13, then gone. One line in the endings would close it.
- **Dorian** (Gym 2, and the man with the banned play, mystery #11) is nearly absent from Ch3-19 (0-3 a chapter)
  until Ch20. A Ch12 Lumen poster for *The Gilded King*'s reopening would keep the play alive between.

## What is strong
Every Act I seed in the checklist is in its script. Mysteries #2, #3, #8, #13 and #14 are carried chapter after
chapter (Sabine Kroll in Ch6, 12, 13, 16, 17; the telemetry in Ch6, 9, 13, 14, 17, 19). Ch13, Ch16, Ch20 and Ch21 are
the densest scripts and have the most going on.
