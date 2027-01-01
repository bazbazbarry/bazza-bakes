# What Gemini does with our prompts (keep adding to this)

build_prompt.py uses this list. Each lesson has the wording that works.

## Faces
- **Fails:** pupil positions ("pupil low in the bottom-left corner"). It was ignored three times on #21 and he looked startled or sad.
- **Works:** "eyes squeezed into happy, smiling crescents that look down at ...", plus "eyebrows relaxed, lifted at the outer ends, never raised or pinched in the middle, no worry lines". This gave a real beam on #21 (30 Dec).
- Always say what the brows are NOT doing. Inner-raised brows read as sad.

## Size
- The agreed layouts draw him at about 0.27 to 0.28 of frame height. The approved stills draw him at 0.33 to 0.39.
- Gemini copies size from whichever image it is told to copy. A prompt that says "copy the layout's size" and "match the approved scene's size" gives the smaller figure. On #21 he came out small and upright.
- **Rule:** size comes from the approved still only. The layout gives positions only, and the prompt says its figure is drawn smaller.

## Results log
- 30 Dec, #21 take 3 (first built with the builder): approved. His head was at 0.31 of the frame height, so telling Gemini that size comes from the still worked better than copying the layout (0.30 before). The beaming wording held. The spout still pointed across rather than down, so a pointing direction for a held prop needs a stronger anchor next time.

- 30 Dec, #18 take 1 (first redraw-mode take): everything matched the approved still line for line (hair top, board width and place identical), so redraw mode works. Fail: the new board was drawn thick and tilted towards us, so its back edge rose 4% of the frame above the counter into the green. Fix: a master line that flat props sit wholly inside the magenta strip, and the card asks for the old board's top-down angle.
- 30 Dec, #18 take 2: came back almost pixel for pixel the same as take 1 (board still 4% over the counter edge), so words alone don't move a prop Gemini is copying from an attached picture whose angle differs. Fixed in post instead with tools/flatten_board.py, which squashes only the board down into the strip and leaves everything else untouched. Next time: if a prop's angle must differ from its prop sheet view, expect to fix it in post or say so before the take.
- 30 Dec, #18 diagnosis (RULES 1d): Gemini drew the board exactly as the sheet's front view (height/width 0.235 against the sheet's 0.25 to 0.28, 2 to 3 cm thick edge). The reference was the cause, not the prompt. Base prop fixed, and the builder now fails any flat counter prop that cannot fit the strip.
- 30 Dec, #18 take 3: base-prop fix worked first time (board 0.041 -> 0.002 over the counter). Side effects: a fresh-chat redraw drifts the face (wink lost), and a flattened hole can disappear under another prop. So redraws are now composited onto the approved still, and the board's words say nothing covers its hole.
- 30 Dec, #18 take 4: "handle near the front right corner, blade angled back to the left" came out reversed. Gemini reads front and back loosely; describe placement in frame terms (left, right, higher or lower in the picture), which the counter view makes unambiguous.
- 30 Dec, #22 take 1: the size still leaks its hair (First bite's wild hair came through), so the builder now refuses a size still whose hair differs from the pose's. "Eyes narrowed" reads as sleepy and smug: ask for open, bright eyes with upper lids never drooping. "Hand rests at his chin" became a bored cheek-prop with the elbow on the counter: describe the chin-stroke and forbid propping. The far lens stuck out past his face despite the fill rule, so the master now keeps the far lens inside the face outline.
- 30 Dec, #22 take 2: when Gemini picks a different but natural arrangement that breaks no rule (it swapped which hand held the book, keeping the watch on his left wrist), adopt it in the card rather than spend takes fighting it.
- 30 Dec, #22 take 3: nudging him 6% left and 5% lower in the layout changed nothing. Small layout nudges don't register; variation between neighbouring poses needs a bold layout change.
- 30 Dec, #22 take 4: "left knee raised, pokes a little above the counter" came out as a low bulge at counter height. A seated pose with a raised knee needs the knee drawn at chest height in the layout, with the shin standing up and the arm draped over it (Baz's stool references).
- 30 Dec, #22 takes 4 and 5: two takes on a raised knee behind the counter both failed (a low lump, then thin legs at mid height). The counter strip hides his legs, so leg-led poses fight the system. Avoid them unless the scene shows his legs properly. "Lips pressed together in a thoughtful line" reads as worried; the tested "absorbed" wording stays.
- 30 Dec, #22 take 6: Gemini sizes props from the layout placeholders as much as from the cm figures: a placeholder book drawn smaller than his head gave a 15 cm book. Draw layout placeholders at true relative size. The master "no lettering" line also strips lettering that belongs to a prop (KILNER), so props can now carry a keep exception. A detail asked for in words only (a tape strip) was ignored; drawing it onto the prop image is the lever.
- 30 Dec, #22 take 7: jar drawn about 1.5 times too big. My layout had it at 0.75 of his head (true 0.61) and Gemini reads cm loosely. Now: layouts at true relative size, and prompts say each prop's size against his head.
- 30 Dec, #22 take 8 (Baz's diagnosis): Gemini copies prop sizes from the layout in pixels but draws him at the approved still's size. My layout head placeholder was 0.27 of the frame against his real 0.34, so true-to-placeholder props came out about 25% small (jar 10.5 cm, bowl 22 cm). Layouts are now drawn at true scale, head placeholder included. The original agreed layouts' bowl (445 px) was right against his real head, which is why it never looked wrong there.

## Props
- Gemini thins the line weight on props drawn on their own. Attach a prop with the right weight (the bowl) and say "same bold navy outline".
- Name every colour that matters (TempPro body solid navy, eye mask band navy). Otherwise it draws them white.
- A folded J-cloth comes out like a towel unless the prompt says "thin, never thick like a towel".

## Contradictions that have slipped in
- "Two soft motion strokes" in a pose, against "no motion lines" in the master block.
- Image numbers drifting when the attachment list changes. Never type an ordinal by hand: the builder fills them in.

### #22 take 11
- Words lever exhausted for gaze (takes 9, 10, 11 didn't move it). Before rewording a failed beat, check the physics: can he actually see the thing from where his eyes are? Here the book blocked the jar. Rule: draw a sight line in the layout from his eyes to what he looks at; nothing he holds may cross it.

### #22 take 15
- Gemini copies a paste-up faithfully, so the paste-up must be right. Rotating a flat figure in the picture makes a sideways bend, never a forward lean. A forward lean seen from the front: head lower, a little bigger, tipped towards the target; body stays upright. Show Baz a paste-up before spending a take on it.

### #22 take 17 (approved)
- After five edit takes failed to make a lean, one fresh build from a true-scale grey wireframe of the new pose landed it. A body change gets a new wireframe and a fresh build, never edits of the old take. Paste-ups only for small, flat changes.
- LESSON (31 Dec, #24 takes 4 to 9): Gemini ignores pupil directions when his head is upright; describe the gaze through his head: face turned towards the thing, nose pointing at it, top of the head showing when looking down.
- LESSON (31 Dec, #24 takes 16 to 19): Gemini under-shoots a gaze change. Name the object, mark it on a guide image (red dashed line, never drawn), and aim further than wanted: aiming at the far right pawn gave a look at the middle of the board.
- LESSON (31 Dec, fold bowl fixes): in a one-change edit Gemini keeps everything it is not asked to change almost pixel for pixel, but it does not follow sizes given in words or as an outline: asked for -15% it gave -12% (fold 1), -17% gave -24% and -8% gave 0% (fold 2). Rule: make the change in pixels at the exact measured size (tools/paste_resize.py or a paste-up), and ask Gemini only to redraw the joins, with the approved image attached for detail. Measure every result with tools/stage.py before showing it.
- #03 take 1: I passed a take where his arm reached through a closed-side door and hinge. Gate every limb's path: an arm can't pass through a door, glass, hinge or prop. A door opens away from the side he works from.
- Don't override Baz's read of the face: take 2's 'quietly proud' beat my Bean push; Bean energy means a true, specific mood, not a bigger grin. The reference moustache itself has a scalloped bottom and rounded square ends: judge against the drawing, not the rule's words.
- A smaller object set further back in a box reads as floating in flat line art (no shadow): ground it near the front edge of the surface it stands on, and move the hand to it rather than the object away from the hand.
- #25 take 1, Baz: the worst fault was the arm growing backwards out of the middle of his back, and the random upright pillow. I led with mood and missed the anatomy. Gate order from now: 1 every limb joins at a real shoulder and bends only where a joint can; 2 every prop has a reason to be where it is; only then mood, face and scale.
- Head orientation decides the whole body. A head tipped 90 degrees with the face to camera means a body lying on its side; a sitting sleeper seen from the front shows the crown towards us, the face in profile, shoulders behind. Check the head against the body's position before drawing a layout.
- When a pose has failed three takes on body mechanics, stop redrawing grey layouts: get a real photo of the pose (Baz acting it at his counter) as a pose-only reference, or simplify the pose until the limbs don't overlap.
- #31 take 1 (1 Jan): the size still (Out to cool) has the hero loaf in it, and Gemini drew that loaf as the dough round. A size still must carry nothing that could be copied as a prop: use 'Out to cool (him only)' (loaf and rack painted out) whenever the pose has a loaf-like prop. A prop sheet entry with two views (flat and flexed scraper) gave a bent scraper lying on the counter: attach only the view the pose needs (scraper_flat, dough_rest). His head came out ~28% big (hair to moustache 474 px on a 1449 frame) and the paper too narrow for him: say the paper's width in his heads.
- Physics check for held props (1 Jan, #31): measure the reach from each shoulder to each hand target in the plan before sending; an arm reaches about 2 heads from the shoulder to the grip.
