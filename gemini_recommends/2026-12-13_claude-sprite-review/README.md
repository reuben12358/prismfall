# Sprite review (Claude, 2026-12-13)

Reuben: "look at the sprites and give ur honest feedback about how good/bad they are and improvements that can be
suggested". This covers the new art in `1cefc2ff` and the standing sets: 93 trainer battle sprites
(`graphics/Trainers`), 902 portraits (`graphics/Portraits`), the cast and NPC overworld sheets
(`graphics/Characters`). The PNGs in this folder are the contact sheets I judged from (pixel art scaled with
nearest neighbour; grass and floor backgrounds for the overworld, a dark backdrop where readability matters).

## Verdict

- **Battle sprites: the strongest art in the game.** One hand, one palette logic, believable costumes, clear
  silhouettes. The military sets (Ashkaar, Isenmar, Wardguard, Thornguard), Hrothgar, the Gilder Automaton, Valen,
  Sahar, Bastian and Larch are release quality.
- **Portraits: good, with a few outliers.** Consistent bust framing, emotions that read at a glance, varied
  faces. Valen, Voss, Sigrun and Kaito are excellent.
- **Overworld: competent but generic.** Consistent chibi Gen 5 proportions and clean outlines; the bright-haired
  cast reads well on grass. The dark-clothed cast does not.
- **The new VFX: passable, but thin.** Too few frames and too little change between them for "sakuga".
- **The Kestrel variants are the weakest art in the game**, which hurts because he's the rival.

## Battle sprites (`trainers_front.png`, `zoom_checks.png`)

1. **Every trainer has the same idle, and it's a stretch.** All 93 strips share one pattern: frames 0-4 still, then
   the whole sprite resampled 2 px taller for frames 5-13, same timing for everyone. Resampling pixel art doubles
   rows (Kaito's face in frame 7 loses its eye line), and every trainer breathes in lockstep. Better: per-sprite
   idles built without resampling (move the top rows up 1 px for a shoulder rise), a 1-2 frame hair/cape/coat-tail
   sway, a blink, and different timings per character.
2. **`RIVAL_KESTREL_YOUNG` is the adult sprite with the coat lining recoloured blue.** Same height, face and coat.
   The Mindscape needs a child: shorter, rounder face, kid clothes.
3. **`RIVAL_KESTREL_OVERDRIVE` is the adult plus a 1 px orange/magenta dotted outline and four sparkles.** At battle
   size that reads as a matting fringe or a selection glitch, not a power-up. Change the pose and the coat (torn,
   wind-blown), light the eyes, and paint the aura as a soft shape behind him in one colour (the Unbound purple),
   with a rim light in that colour on his edges.
4. **Dark-on-dark readability.** Nyx, all three Kestrels, Ysolde, Voss, Kroll, the Meridian agents and the Hollow
   grunts are near-black. On a dark battleback only the face survives (see Nyx on the dark panel in
   `zoom_checks.png`), and Underveil, the caves and every night field are dark. Lift the darkest ramp step one
   notch, add a 1 px rim light in a cool or warm accent, or give each one a brighter accent detail.
5. **Style outliers.**
   - `LEADER_CELESTINE` is washed-out lavender covered in single-pixel speckle; it looks downscaled from a painting
     rather than drawn.
   - The imported Festival cameos (Amaria, Garret, Lin, Nova, Shelly, Shiv, Titania) use a brighter, saturated
     anime palette, thinner outlines, different shading and a different scale (Garret is a size larger).
     Repaint them in the house style, or at least share the palette and outline treatment.
   - `PLAYER_E`'s lower face is a solid orange block that reads as a beak or a mask at battle size. Check it
     against the portrait.
   - Rook's pure cyan is the only fully saturated colour in the set; one step down would sit better.

## Portraits (`portraits.png`)

1. **Kestrel and Morwen read as the same person**: same hair, same coat with the red collar, same blue eyes, in the
   portraits and on the overworld. If the resemblance is the point, separate them anyway: hair length or parting,
   eye colour, an accessory.
2. **Juno doesn't match the set**: a tight crop that cuts off the top of her head, and flat cel shading where
   everyone else has rendered shading.
3. Celestine is soft and blurred here too.
4. `SIGRUN_smug` has a stray dark block on her right shoulder (a crop artifact).
5. The "shocked" frames lay a grey band over the eyes; on Kestrel and Morwen it reads like a visor.

## Overworld (`overworld_cast.png`)

1. Kestrel, Voss, Kroll, Sable and Morwen are dark-on-dark and their eyes vanish. Kestrel is the rival and should
   be the one you spot first on a busy map: give him a lighter hair highlight and a bigger red scarf shape.
2. Faces are all the same two-pixel eyes and walk frames barely change. That's normal at this size, but it means
   hair and clothing have to carry identity, so the dark palettes above matter twice over.
3. The imported Festival cameo sheets (Amaria, Garret, Lin, Nova, Shelly, Titania) have bigger heads, softer
   shading and a different frame size from the cast.
4. `ECHO_MORWEN` is identical to `MORWEN`; an echo should be tinted or translucent so the player can tell.

## The new VFX in `1cefc2ff` (`new_vfx.png`, `speedlines.png`)

- **Slash:** clean crescents, but frames 1-3 are nearly the same shape shifted. A slash needs anticipation, a
  smear that grows along the arc, then breaks up and fades.
- **Aura:** two mirrored flame pillars and a floor ring, with small changes between frames. It reads as two
  candles beside the fighter, not an aura around them. Wrap the flame around the silhouette and make it rise
  across the frames.
- **Speedlines:** 1 px lines of equal length and spacing around the border, so they read as a static fringe.
  Anime concentration lines are tapered wedges (thick at the edge, a point inward), vary in length and density,
  change every frame, and converge on the impact point rather than the screen centre.
- **Crater:** fine. A lit rim on the far edge would give it depth.
- **K5 orbs:** fine; readable at size.
- **`act_k5_kestrel_unbound`:** 8 poses in near-black, the face reduced to a dark band, and the poses change too
  little to read at 32x64. Clearer pose silhouettes (arm out vs crouched) and an aura-coloured rim light.

## If you only do four things

1. Redraw Young Kestrel and Overdrive Kestrel (story-critical, the weakest sprites in the game).
2. Replace the shared stretch idle with per-character idles that don't resample.
3. A readability pass on the dark cast: rim lights or lifted ramps, checked against the darkest battlebacks.
4. Bring the imported cameos, Juno's portraits and Celestine into the house style.

To regenerate the contact sheets after changes: `python3 -I` with Pillow, nearest-neighbour scaling, first frame
of each strip (160 px trainer frames, 32x48 overworld frames, 96 px portraits).
