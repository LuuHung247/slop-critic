# Motion, editing, 3D: what a single frame hides

Every frame of a generated clip can look right and the clip can still be bad: "What breaks is the motion style: the physics of how a drawing moves" (craft-037). So never review a video from one still. If you only have a still, review the still and say nothing about the movement.

Get frames first: `ffmpeg -i CLIP -vf fps=6 OUTDIR/%03d.png` for an overview, then every frame of the one second that matters. Write down times, and give them in the text.

## Animation

| Question | What goes wrong | Real case |
|---|---|---|
| Does it prepare? | A hand-drawn kick first pulls back the other way. Generated moves start from nothing, and one leads into the next without force | craft-058, craft-036 |
| Does it have weight? | A bouncing ball with smooth arcs that never squashes and never bounces: "just a circle floating around the page" | craft-033 |
| Is the spacing chosen? | A person favours one pose. The machine spaces evenly, and the result is "linear and flat" | craft-056, craft-057 |
| Does anything lag behind? | After a turn, hair and skirt must go on moving. Pigtails swing, the fringe stays still; or everything stops with the body | craft-054 |
| Does the solid stay solid? | Watch the ear while the head turns. Limbs grow and shrink. A leg comes forward under a skirt that stays flat | craft-054 |
| Which arm is in front? | In a walk the back arm suddenly jumps to the front | craft-034 |
| Do the lips say it? | Without the shapes for M, EE, AH, OO it is "generic lipflap" | craft-035 |
| Is there one rhythm? | Characters on ones, falling logs on twos. The cadence drifts between hand-drawn and digital easing | craft-057, craft-037 |
| Sharp, melted, sharp? | The key drawings are crisp, the frames between them have melting eyes and mouths; in play this is a fine shiver | craft-055 |

The deeper blow: smoothness is not animation. Limited animation leaves frames out on purpose, so that a move snaps. A machine that fills every gap has removed the decision.

## Camera and editing

- **A camera without mass.** A slow, smooth push that never starts, never settles, never corrects. A dolly has inertia, a hand breathes (craft-047).
- **Five, five, five, five.** Clips used whole, so all shots last the same. Editing is a short beat, a long hold, three fast cuts, a breath (craft-046). Measure the shots before you say it.
- **Light that moves house between shots.** Name the key light in shot one and find it in shot two.
- **What does the cut know?** What does this shot tell that the last one did not?
- **Watch a conversation without sound.** At each cut, point to where the other person stands (film-052). Two people who should face each other often look the same way, "like strangers waiting for the same bus" (film-026).
- **The action happens twice.** Pause on the last frame before the cut: how far has the hand got? Then look at the first half-second after it (film-053).
- **What did they cut around?** A king snatches a paper in a handful of jump cuts, because the machine could not do the grab (film-003).
- **Count across the cut.** Wheels, logos, buttons, the side of the railing, the lamp, the colour of the balloon (film-030, film-029, film-028, film-023). One advertising lorry was short or long "depending on the timecode you stop at".
- **Cause before effect.** The sink bursts a second before the spell is fired; a fall that should knock her down reads as dead (film-061). In a fight: do the blows reach (film-029), and could a stranger say who won (film-027)?
- **Shown to the lens.** A wrist is turned to the camera so that we can read the watch. The camera should be a bystander, "not a display stand" (film-050).
- **List the lamps.** Before you judge the light, name every source in the room. Three small lamps and an evenly soft picture do not go together (film-050). A close-up in which the light on the face never turns hard is a preset (film-038).
- **Dark as a hiding place.** Is the shadow telling something, or does it cover half a face because half a face has half as much to get wrong (film-057)?

## 3D models

Turn it. The front view is what fools you; at 35 and 90 degrees the ear, jaw and nape fall apart (craft-077). Then:

- Take the texture off. Is there a form, or "some vague, blobby shape" with folds painted on it (craft-078)?
- Are light and shadow painted into the texture? Is there an underside (craft-023)?
- Look where nobody looks: inside a fold, an armpit, an inner corner (craft-078).
- Compare with the drawing it was made from: mushrooms without the skirt under the cap (craft-020), a seat without the stops of its hinge (craft-027).
- Look at the grip: palm, then handle, then fingers in front. A sword that floats over the fist has lost the last layer. From the far side a shield shows its straps, not its painted face (film-065).
- Does the wear have a cause? Every chip and stain needs a story, or it is a texture slapped on (film-018).
- For printing: are edges lumpy that should be sharp (film-059), and does the file close? One spaceship passed the maker's own check and still needed repair (film-043).
- Make the figure squat. Clothes that were fine while standing are pierced by the thighs (craft-048).

## Traps

- Animating on twos, held poses, smears and off-model frames are craft. A smear frame looks horrible as a still and right in motion. Judge it at full speed first.
- Compression and frame-rate conversion also cause shiver and doubled edges.
- A slow even push can be a gimbal. Hair that ignores gravity can be the style of the show. Ask whether the clip keeps its own rule.
- Motion capture is even and smooth too, and it is not AI.
