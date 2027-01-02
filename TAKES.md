# Take log
One entry per Gemini take, written by tools/take_review.py. RULES 1e says how it is used.

## #18 take 1 (2026-12-30)
    counter_top 0.864  top_of_him 0.093  line_on_bare_counter_edge 0  prop_over_counter 0.041  prop_depth_ratio 0.248
    vs approved still: 0.048 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.04 0.00 0.00
        0.00 0.00 0.04 0.05 0.02 0.00
        0.00 0.00 0.03 0.03 0.09 0.01
        0.18 0.37 0.22 0.01 0.02 0.01
- Verdict and lesson: fail: board drawn as the sheet's thick front view, 4% over the counter. Next lever tried: words.

## #18 take 2 (2026-12-30)
    counter_top 0.863  top_of_him 0.092  line_on_bare_counter_edge 1  prop_over_counter 0.041  prop_depth_ratio 0.273
    vs previous take: 0.037 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.04 0.00 0.00
        0.00 0.00 0.05 0.06 0.02 0.00
        0.00 0.00 0.04 0.04 0.10 0.02
        0.11 0.17 0.13 0.04 0.05 0.03
      prop over counter 0.041 -> 0.041, depth ratio 0.248 -> 0.273
    vs approved still: 0.050 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.02 0.00 0.00
        0.00 0.00 0.03 0.03 0.02 0.00
        0.00 0.00 0.03 0.04 0.09 0.01
        0.19 0.39 0.23 0.03 0.04 0.04
- Verdict and lesson: fail, didn't move: 0.041 over the counter both takes. Words were the wrong lever; the reference was the cause. Switched lever: base prop thinned and flattened (RULES 1d).

## #18 take 3 (2026-12-30)
    counter_top 0.863  top_of_him 0.093  line_on_bare_counter_edge 1  prop_over_counter 0.002  prop_depth_ratio 0.186
    vs previous take: 0.052 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.04 0.00 0.00
        0.00 0.00 0.05 0.08 0.02 0.00
        0.00 0.00 0.04 0.03 0.09 0.01
        0.20 0.37 0.24 0.03 0.04 0.02
      prop over counter 0.041 -> 0.002, depth ratio 0.273 -> 0.186
    vs approved still: 0.035 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.04 0.00 0.00
        0.00 0.00 0.04 0.08 0.02 0.00
        0.00 0.00 0.03 0.03 0.09 0.01
        0.12 0.19 0.14 0.02 0.02 0.02

## #18 take 3 (2026-12-30)
    counter_top 0.863  top_of_him 0.093  line_on_bare_counter_edge 1  prop_over_counter 0.002  prop_depth_ratio 0.186
    vs previous take: 0.052 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.04 0.00 0.00
        0.00 0.00 0.05 0.08 0.02 0.00
        0.00 0.00 0.04 0.03 0.09 0.01
        0.20 0.37 0.24 0.03 0.04 0.02
      prop over counter 0.041 -> 0.002, depth ratio 0.273 -> 0.186
    vs approved still: 0.035 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.04 0.00 0.00
        0.00 0.00 0.04 0.08 0.02 0.00
        0.00 0.00 0.03 0.03 0.09 0.01
        0.12 0.19 0.14 0.02 0.02 0.02
- Verdict and lesson: board FIXED by the base-prop lever: 0.041 -> 0.002 over the counter in one take, so the thin board is now standard. New issues: (1) fresh chat redraw lost the approved wink and changed his mouth (face cell 0.08 changed); (2) the flattened hanging hole sits half under the knife handle and reads as a tail. Process change: redraw poses now keep the approved still and take only the changed region from the take (tools/redraw_composite.py), so face drift can't cost a take. Card note for any board+knife scene: the knife lies clear of the hole.

## #18 take 4 (2026-12-30)
    counter_top 0.863  top_of_him 0.092  line_on_bare_counter_edge 1  prop_over_counter 0.002  prop_depth_ratio 0.204
    vs previous take: 0.031 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.04 0.00 0.00
        0.00 0.00 0.05 0.08 0.02 0.00
        0.00 0.00 0.03 0.03 0.09 0.01
        0.07 0.16 0.12 0.02 0.03 0.01
      prop over counter 0.002 -> 0.002, depth ratio 0.186 -> 0.204
    vs approved still: 0.038 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.02 0.00 0.00
        0.00 0.00 0.03 0.03 0.02 0.00
        0.00 0.00 0.03 0.03 0.09 0.02
        0.14 0.24 0.17 0.03 0.03 0.03

## #18 take 4 (2026-12-30)
    counter_top 0.863  top_of_him 0.092  line_on_bare_counter_edge 1  prop_over_counter 0.002  prop_depth_ratio 0.204
    vs previous take: 0.031 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.04 0.00 0.00
        0.00 0.00 0.05 0.08 0.02 0.00
        0.00 0.00 0.03 0.03 0.09 0.01
        0.07 0.16 0.12 0.02 0.03 0.01
      prop over counter 0.002 -> 0.002, depth ratio 0.186 -> 0.204
    vs approved still: 0.038 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.02 0.00 0.00
        0.00 0.00 0.03 0.03 0.02 0.00
        0.00 0.00 0.03 0.03 0.09 0.02
        0.14 0.24 0.17 0.03 0.03 0.03
- Verdict and lesson: hole FIXED (fully clear) and knife diagonal FIXED; board still in the strip. Diagonal came out reversed (handle back right, blade front left) and the handle runs just past the board's back edge. Lesson: front/back words get misread; give directions in frame terms (left, right, higher, lower in the picture). Composited onto the approved still.

## #22 take 1 (2026-12-30)
    counter_top 0.856  top_of_him 0.146  line_on_bare_counter_edge 2
- Verdict and lesson: fail. Passed: layout positions, navy book with blank label, watch on left wrist, size (head about 0.37), bowl and cap match approved #21. Failed: (1) wild hair copied from the size still (First bite) instead of everyday: the size still leaks hair, so the builder now requires the size still's hair to match the pose's; (2) 'eyes narrowed' gave sleepy half-lids and a smug, bored look: absorbed wording rewritten with open bright eyes; (3) 'hand rests at his chin' became a cheek prop with elbow on the counter, which reads bored: arm now says chin-stroke, elbow tucked in, never propping his head; (4) far lens sticks out past his face with green showing, despite the fill rule: lever switched to geometry, the far lens stays inside the outline of his face.

## #22 take 2 (2026-12-30)
    counter_top 0.856  top_of_him 0.050  line_on_bare_counter_edge 2
    vs previous take: 0.329 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.19 0.05 0.54 0.11 0.00
        0.00 0.71 0.43 0.77 0.49 0.00
        0.10 0.63 0.54 0.90 0.69 0.14
        0.09 0.29 0.41 0.30 0.40 0.12
- Verdict and lesson: near pass, a big step up from take 1. Fixed in one take: everyday hair (size-still lint worked), open bright eyes (new absorbed wording worked), chin-stroke (no propping), far lens filled, and the flip made the front cover and label wide and square on. Left: Gemini swapped the arms (book in his right hand, watch hand stroking his chin), which reads naturally and keeps the watch on show, so adopted rather than fought; eyebrows a touch high; and the staging twins #21 (him standing right, bowl left). Next take: seated a little right of centre, arms as Gemini drew them.

## #22 take 3 (2026-12-30)
    counter_top 0.856  top_of_him 0.050  line_on_bare_counter_edge 0
    vs previous take: 0.075 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.03 0.00 0.00
        0.00 0.00 0.27 0.22 0.04 0.00
        0.05 0.13 0.38 0.31 0.15 0.00
        0.04 0.10 0.01 0.04 0.01 0.01
- Verdict and lesson: pass on everything that matters (everyday hair, open keen face, chin-stroke, watch on the left wrist, label wide and blank, bowl matches #21, size 0.32). But the seated, more central change didn't move at all: his figure came back in exactly the same place as take 2 (x 0.500 to 0.792, top 0.050); only the book moved. A 5 to 6% nudge in the layout is too small to register. Lesson: to make a pose differ from a neighbour, change it boldly in the layout (other side, clearly lower, different posture), not by a few percent. An identical figure across takes can also mean the same Gemini chat was reused.

## #22 take 4 (2026-12-30)
    counter_top 0.856  top_of_him 0.050  line_on_bare_counter_edge 2
    vs previous take: 0.105 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.04 0.00 0.00
        0.00 0.03 0.58 0.15 0.05 0.00
        0.08 0.27 0.34 0.23 0.13 0.00
        0.04 0.12 0.22 0.20 0.02 0.01
- Verdict and lesson: partial: bar stool height right (not low), front cover square on with the bigger label, face and watch right. Knee pose wrong: drawn as a low bulge at counter height like sitting on the floor. Baz's references: foot up on the stool seat, knee pulled up to chest height, forearm draped over the knee, hand to chin. Next: layout knee raised to chest height with the shin standing up behind the counter edge, forearm across the knee top; book moved left clear of the knee; studious 'profound' face.

## #22 take 5 (2026-12-30)
    counter_top 0.856  top_of_him 0.050  line_on_bare_counter_edge 3
    vs previous take: 0.090 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.02 0.00 0.00
        0.00 0.05 0.58 0.17 0.03 0.00
        0.04 0.11 0.39 0.23 0.14 0.00
        0.02 0.07 0.19 0.09 0.02 0.00
- Verdict and lesson: fail. Knee came up but at mid height with thin, spindly legs; the arm isn't draped over the knee (hand to chin from the side); the studious wording gave a worried downturned mouth. Third take on a leg pose behind the counter without success. Lesson: the counter strip hides his legs, so any pose built on legs has to float a knee above the counter and Gemini can't make that read; avoid leg-led poses behind the counter, or show the legs properly. 'Studious' face wording fails: lips pressed reads as worried; keep 'absorbed'.

## #22 take 6 (2026-12-30)
    counter_top 0.856  top_of_him 0.065  line_on_bare_counter_edge 50
- Verdict and lesson: partial. The jar idea and glasses gesture landed; bowl 26.5 cm and jar 13.5 cm measure true against his head (22 px per cm). Fails: the book came out about 15 cm tall (should be 24, as tall as his head) because the layout placeholder book was drawn smaller than his head; the KILNER lettering was dropped because the master says no lettering anywhere; the tape strip was ignored (words only); the mouth turned down reads worried. Fixes: layout book now head-sized and raised to just under his eyes; prop lettering kept by a registry 'keep' exception; the tape is drawn onto a jar variant image (reference lever); new 'sceptical' face.

## #22 take 7 (2026-12-30)
    counter_top 0.857  top_of_him 0.070  line_on_bare_counter_edge 0
    vs previous take: 0.208 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.31 0.21 0.00
        0.00 0.00 0.11 0.63 0.38 0.01
        0.15 0.26 0.50 0.46 0.46 0.20
        0.17 0.21 0.43 0.10 0.22 0.17
- Verdict and lesson: near pass on story and face (sceptical look, glasses gesture, KILNER kept, tape strip ready for MOTHER, watch right). Scale fail: jar about 20.5 cm tall against his 23 cm head (should be 14), bowl 28 cm (right), book about 19.5 cm (should be 24). Cause: my layout drew the jar at 0.75 of his head height (true 0.61), and Gemini reads cm figures loosely. Fix: layouts drawn at true relative size from the cm figures, and the builder now gives every prop's size relative to his head as well as in cm.

## #22 take 8 (2026-12-30)
    counter_top 0.856  top_of_him 0.050  line_on_bare_counter_edge 24
    vs previous take: 0.251 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.34 0.19 0.00
        0.00 0.00 0.45 0.58 0.39 0.01
        0.21 0.33 0.64 0.70 0.58 0.21
        0.19 0.20 0.47 0.15 0.23 0.17
- Verdict and lesson: scale fail the other way: jar about 10.5 cm, bowl about 22 cm against his 23 cm head. Baz spotted the cause: Gemini copies prop sizes in pixels from the layout but draws him at the approved still's size (head about 0.34 of the frame), while my layout's head placeholder was only 0.27. Props drawn true to the small placeholder come out about 25% small. Fix: layout head placeholder drawn at his real drawn size (0.34 of frame height) and every prop sized from that.

## #22 take 9 (2026-12-30)
    counter_top 0.856  top_of_him 0.050  line_on_bare_counter_edge 37
    vs previous take: 0.164 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.05 0.07 0.00
        0.00 0.00 0.41 0.23 0.37 0.10
        0.33 0.26 0.58 0.15 0.17 0.07
        0.30 0.37 0.37 0.09 0.01 0.00
- Verdict and lesson: scale FIXED by the true-scale layout: jar 13.2 cm, bowl 27.5 cm, book 23 cm against his head, all within 6%. Keep true-scale layouts as standard. Left: the tape sat low on the jar (Baz wants it diagonal across the middle over KILNER: jar variant redrawn); he looks through his glasses, not over them (new over_glasses face says the top bar sits below his pupils); the book sits beside his face, not over his lower face (Baz's references: eyes just over the top of a square-on book). Gemini again put the watch hand on the glasses and the other hand on the book: adopted.

## #22 take 10 (2026-12-30)
    counter_top 0.856  top_of_him 0.050  line_on_bare_counter_edge 18
    vs previous take: 0.174 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.08 0.08 0.00
        0.00 0.00 0.50 0.46 0.46 0.10
        0.22 0.20 0.50 0.53 0.23 0.07
        0.17 0.28 0.23 0.04 0.01 0.01
- Verdict and lesson: close. Book now square on over his lower face, cover prominent, over-the-glasses gesture and watch right, scale held. Fails (Baz): the label was drawn flat, out of perspective with the cover (fixable when I set the title, and the prompt now asks for it in the cover's perspective); tape a little low (jar image tape raised); gaze ambiguous, he could be reading the book (face now has pupils pushed into the corners towards the jar and his head turned to it; jar moved closer to him in the layout).

## #22 take 11 (2026-12-30)
    counter_top 0.857  top_of_him 0.050  line_on_bare_counter_edge 20
    vs previous take: 0.125 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.08 0.03 0.00
        0.00 0.00 0.19 0.31 0.22 0.00
        0.34 0.25 0.28 0.20 0.18 0.00
        0.16 0.30 0.35 0.08 0.02 0.01
- Verdict and lesson: fail, a step back on the story. Gains kept: label now in the cover's perspective, tape diagonal across the middle over KILNER, scale holds (jar about 13.3 cm, bowl about 22.5 cm, book about 21 cm against his head). Lost: the book dropped below his moustache, he looks down through his lenses at the book, not over them at the jar; moustache drifted droopy/walrus; forehead lines added. Cause found: physics, not words. From his eyes, the line of sight down to a jar on the counter passes straight through the book when the book covers his lower face, so Gemini can't draw the gaze and resolves it by lowering the book. Gaze words have now failed three takes (9 to 11): switch lever to the layout. Proposed fix (needs Baz's OK, agreed layout): book shifted to our right so its top-left corner sits just under his near eye, head turned to our left peeking past that corner at the jar.

## #22 take 12 (2026-12-30)
    counter_top 0.856  top_of_him 0.049  line_on_bare_counter_edge 53
    vs previous take: 0.016 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.03 0.01 0.00
        0.00 0.00 0.00 0.06 0.03 0.00
        0.01 0.01 0.03 0.02 0.02 0.00
        0.03 0.02 0.07 0.01 0.01 0.01
- Verdict and lesson: redraw held (1.6% of the frame changed, now at full size, so take 12 becomes the base). Pupils moved sideways but stayed level, so he reads as looking across at the bowl, not down at the jar (Baz). Far lens still green. Eyes alone can't aim that steeply (the jar is about 57 degrees below his eye line): switch lever to the head, which tips forward and down towards the jar (take 13).

## #22 take 13 (2026-12-30)
    counter_top 0.856  top_of_him 0.052  line_on_bare_counter_edge 47
    vs previous take: 0.026 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.19 0.04 0.00
        0.00 0.00 0.00 0.13 0.10 0.00
        0.01 0.00 0.02 0.01 0.05 0.00
        0.02 0.01 0.03 0.01 0.01 0.00
- Verdict and lesson (take 13): the head-tip lever moved it part way (2.6% changed, head only): glasses lower, eyes over them, looking down-left, far lens now white. Still not clearly on the jar. Baz: hinge forward at the hips to exaggerate. Lever moved part way, so strengthen the same lever once, boldly (only bold changes register): his upper body hinges forward and down towards the jar, head about half a head lower. Take 13 becomes the base.

## #22 take 14 (2026-12-30)
    counter_top 0.856  top_of_him 0.052  line_on_bare_counter_edge 55
    vs previous take: 0.035 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.02 0.00 0.00
        0.00 0.00 0.11 0.37 0.04 0.00
        0.01 0.00 0.07 0.11 0.03 0.00
        0.02 0.01 0.03 0.01 0.01 0.00
- Verdict and lesson (take 14): fail. 3.5% changed: he stayed upright (head in the same place), the book came out smaller, lower and tilted, and its label vanished. Words can't move his body in a redraw. Switch lever to a picture: take 13's figure rotated 16 degrees forward about his hips by hand as a rough paste-up, redrawn clean (take 15).
- Verdict and lesson (take 15): the paste-up lever works (Gemini copied it faithfully), but my paste-up was wrong: rotating the flat drawing about his hips bent him sideways, not forward. A forward hinge seen from the front reads as the head dropping lower and coming towards us, tipped to the jar, with the body upright. Gaze: eyes over the glasses to our left but level, still not clearly on the jar; far lens green again. Paste-up B: take 13, head and glasses hand tipped 12 degrees towards the jar about the neck, whole figure 6% bigger and sunk 110 px lower and 70 px left (forward and down, not sideways). Shown to Baz before spending a take.

## #22 take 16 (2026-12-30)
    counter_top 0.857  top_of_him 0.161  line_on_bare_counter_edge 32
    vs previous take: 0.128 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.04 0.55 0.11 0.00
        0.00 0.00 0.17 0.71 0.42 0.00
        0.01 0.00 0.15 0.50 0.17 0.00
        0.02 0.01 0.05 0.14 0.01 0.01
- Verdict and lesson (take 16): fail, skewed. Gemini copied paste-up F faithfully, including the shear I used to fake the waist hinge. Why #22 stopped converging after take 13: (1) every take since 11 edits one upright, front-on drawing; words can only move small features, and warping a flat drawing can only skew it, while a forward lean is a 3D change (head drops and comes forward, torso shortens). (2) Each correction stacked on the last take, inheriting its flaws. (3) The frame is tight: with his head lowered, a head-height book held below his chin no longer fits above the counter, so Gemini shrinks or skews the book or keeps him upright. Fix: back to a fresh build from a true-scale wireframe layout of the pose (grey shapes, no line art to copy), with the lean drawn as form, the book dipping behind the counter edge, the raised forearm behind the book's top corner, and a sight line from his eyes to the jar checked clear of the book (shown to Baz only).

## #22 take 17 (2026-12-30)
    counter_top 0.857  top_of_him 0.221  line_on_bare_counter_edge 38
    vs previous take: 0.196 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.54 0.11 0.00
        0.00 0.00 0.20 0.74 0.54 0.00
        0.10 0.05 0.20 0.62 0.54 0.06
        0.09 0.04 0.17 0.47 0.23 0.00

## #22 take 17f (2026-12-30)
    counter_top 0.858  top_of_him 0.221  line_on_bare_counter_edge 13
- Verdict (take 17): APPROVED by Baz 21:12, as is. The fresh build from the lean wireframe worked first time: real forward lean, head lowered towards the jar, big book turned counter clockwise with its label in perspective, scale true (head 0.33 of the frame, jar about 14 cm). Post (tools/finish_22_titles.py): far lens filled white, MOTHER ISSUES set on the label and MOTHER on the jar tape in Fraunces Bold as drawn, mapped to each surface's slant; counter line stripped. Lesson: when edits of a take stop converging, go back to a fresh build from a true-scale wireframe of the new pose rather than editing further.

## #props_scraper take 1 (2026-12-30)
    counter_top 0.000  top_of_him 0.150  line_on_bare_counter_edge 0

## #23 take 1 (2026-12-30)
    counter_top 0.857  top_of_him 0.130  line_on_bare_counter_edge 0

## #23 take 2 (2026-12-30)
    counter_top 0.857  top_of_him 0.130  line_on_bare_counter_edge 1
    vs previous take: 0.071 of the frame changed; by area (rows top to bottom, 6 columns):
        0.00 0.00 0.00 0.01 0.01 0.00
        0.00 0.00 0.31 0.17 0.03 0.00
        0.00 0.01 0.19 0.26 0.22 0.32
        0.00 0.01 0.00 0.00 0.15 0.01
- Verdict (#23 take 2): fail. Two bags and the face moved the right way, but he still holds both bags palm-up like a waiter, no curl, no bicep, watch hidden; bowl about 27 cm. Cause found: the size still 'Cool enough to cut' shows him holding two loaf halves palm-up, and Gemini copies that hold. Take 3: no size still (true-scale layout carries his size), and a dumbbell grip in words: fist clenched round the bag, fingers over the top, knuckles to us, bicep flexed.
- Verdict (#23 piano take 1): fail (Baz). Keys drawn as a flat band with no perspective, short arms and odd proportions, and the story says nothing. Concept dropped: our camera is front-on at counter height, so anything set into the counter strip can only draw as a flat band, and the bread link needed text we can't show. Lesson: test a concept's readability in the camera we have before building; if the joke needs a caption, it isn't idea-led enough.
- Verdict (#23 rise portrait take 1): fail (Baz). Scale measures true (head 0.35, bowl 24 cm, bag 21 cm, sheet 29 cm) but reads insane: the set fills the left at full height while he is a crouched head at the far right, and the camera came out 8 cm. The paper backdrop faces us, not him, so he could never see the bowl against it (my wireframe's error). Tongue out was banned in SOURCES 5 and rejected by Baz earlier; I put it in the face. And the picture does not say what stage this is. Root cause: five concepts in an hour, each built straight to a take without the pre-send test. Now: tongue is a builder lint; RULES 9 is a written pre-flight for every new concept.
- Verdict (#24 take 2): better on the knight grip (pinched at its head), the lean and the captured pieces (two light, one dark), but his body reads wrong (Baz): bodybuilder shoulders, a huge raised arm, a short reaching forearm, a torso too wide and deep. Root cause found: the "model sheet" has heads and shoulders only, no body, so nothing approved sets his body proportions; Gemini invents them, and my freehand grey wireframes (sausage arms, a slab torso) feed it the wrong ones. Fix proposed: an approved body sheet measured in head units from the approved stills, and wireframes posed from a measured rig.
- Verdict (body sheet take 1): fail, measured. Head 1 = 144 px (front view): torso chin to waist 2.0 heads (target 1.5), upper arm 0.7 and forearm 0.8 (target 1.0 and 0.95), hands 0.3 (target 0.5), shoulders 1.6 (target 1.35); view 4 barely leans. Numbers in words don't register; switch lever to a picture: a measured plan of the four views drawn with tools/rig.py (layouts/Body sheet plan.png), attached as the sixth image (take 2).
- Measured (body sheet take 2, front view, head = 1): arms shoulder to fingertip about 1.65 heads (upper 0.7, forearm 0.64, hand 0.28), shoulders 1.4, chin to waist 1.8. Baz: does his head look big? Yes: arms up, his fingertips would clear his hair by about half a head. The approved stills themselves have arms of about 2.45 heads (a real man about 3.3), so measuring from them locked in a big-headed, short-armed mascot. Arms-up comparison at three settings in build/Arms up test.png; Baz to choose.
- Body sheet take 3 sent (31 Dec 05:40): Middle set, three upright views cut at mid-thigh, approved scenes used for clothes and line only.
- Body sheet take 3 (31 Dec 06:10), measured on the front view, head = 1: whole arm about 1.85 (upper 0.8, forearm 0.58, hand 0.48), shoulders 1.48, top of hair to mid-thigh 3.4; head 0.26 of the sheet height against 0.22 in the plan. Arms up, fingertips would clear his hair by about 0.65 heads (take 2: 0.5; Middle target about 1.5). Looks clearly more natural than take 2, but Gemini drew the head bigger than the plan and squeezed the body to fit. Next: take 4 drops the three approved scenes (they carry the short arms) and describes the clothes in words; one change only, so we learn what moved it.
- Body sheet take 4 (31 Dec 06:12), front view, head = 1: whole arm 2.03 (upper 0.97, forearm 0.54, hand 0.51), shoulders 1.6, head still 0.26 of the sheet. Arms up, fingertips clear his hair by about 0.84 heads. Dropping the approved scenes helped (arm 1.85 to 2.03, shoulders 1.48 to 1.6). The forearm is now the outlier: half its target, the cuff eats it and the wrists sit too high. Gemini ignores numbers but may follow body landmarks, so take 5 adds them (elbows at the waist, wrists at the top of the legs, fingertips at the apron hem), one change only. Same 3 attachments.
- Body sheet take 5 (31 Dec 06:17), front view, head = 1: whole arm 2.07 (upper 0.96, forearm 0.56, hand 0.56), shoulders 1.69 (on target), head 0.25 of the sheet. Arms up, clears his hair by about 0.87 heads. The landmark words did not move the forearm: Gemini's rolled cuff sits mid-arm and the forearm stays half length. Plateau after 4 takes (1.65, 1.85, 2.03, 2.07). Not attached to poses: it would pull scenes back to short forearms. Scenes copy the wireframe far better (take 17), so the Middle set is now tested in a scene: #22m.
- #22m take 1 sent (31 Dec): approved #22 card on a new rig wireframe at the Middle set ('22 Therapy book (Middle test)'), head 320 px (0.30 of the frame), no size still, body='middle' wording. The agreed #22 layout and still are untouched.
- #22m take 1 (31 Dec 06:24): fail. Head 0.36 of the frame against 0.30 in the plan (+23%; the body sheet was +18%), so Gemini enlarges his head about 20% over any plan, while the arms came out close to the Middle lengths (forearm about 1 head). Face aged and worried, not amused; book drawn white, not navy; the long torso tipped sideways reads as falling over. Lesson: a hinge forward towards the counter foreshortens the torso; it is not a sideways tilt. Take 2: head drawn 20% small in the plan (265 for 320), book 0.9, book navy in the plan, waist further left so the torso is shorter and less tipped. Same prompt.
- #22m take 2 (31 Dec 06:28): fail, but the head correction worked: head 0.28 of the frame (target 0.30; take 1 was 0.36), book navy. New faults: arms swapped against the card (glasses hand on our left, book hand on our right; the watch is still on his left wrist), almost no lean, and he sits low with the counter at his chest (chin to counter about 1.05 heads against 1.95), because the foreshortened torso in the plan read as a short man, not a lean. Book about 1.3 times his head (target 1.04). Expression stern rather than amused. Two reruns, each fixing one thing and breaking another; neither beats the approved #22. Decision for Baz: which proportions are the standard.
- #24 take 3 pre-flight (31 Dec): stage = dough resting, he fills the wait with chess against himself and is stumped by his own move. He sees the board from where he stands (the board faces him and us at the prop sheet's three-quarter angle). Silhouette: bent over the board, one hand lifting a knight high, the other scratching his head: reads as "stuck on a move" with no text. Nothing rejected (no tongue, no waiter hold, eyes open). Wireframe now posed on tools/rig.py at the approved proportions: full chin-to-waist length tipped 30 degrees (a bigger sideways tip reads as falling over), head bowed to the knight, knight base at y 735 against piece tops at 800, a 65 px gap of green. Captures as agreed. Far arm: elbow out to our left, hand at the back of his head, watch. Near arm: elbow down by the board, forearm rising to the knight. Old take 2 layout kept as ALT.
- #24 take 3 (31 Dec 06:37): not approvable, but the big fixes landed: watch hand scratching his head, knight pinched by its head and lifted with a clear gap above the pieces, captures right, board and bowl right. Faults: head 0.40 of the frame. Measured against the approved stills (Wiping the counter 0.31, Is it done 0.29, Reading a therapy book 0.31), so the 0.34 used in true-scale plans was itself too big, and Gemini grew it again (+17%). Also: eyes look level to our right, not down at the knight; brows drawn together (cross); moustache droops at one end (from 'lips pursed to one side'); far lens shows green past his cheek; stands fairly upright. Fix, as a system change: plans draw his body at 0.30 of the frame and his head at 0.85 of that (rig.HEAD_DRAW); MASTER says 'a little under a third, never bigger'; chess face reworded. #24 take 4 with lean 33, head bowed 24 degrees.
- #24 take 4 plan: props also scaled by 325/367 about their bases, so board, pieces and bowl stay true to his new head size (a head change must always rescale the props too).
- #24 take 4 (31 Dec 06:41): head 0.33 of the frame (take 3 0.40, target 0.30), lean and eyeline close. Baz: the right hand and its interaction aren't convincing; wants thinking and struggling. Touch-move idea rejected as too niche; keep the knight raised mid-move. Take 5: right hand palm down, knight held by its neck hanging straight below the fingertips, no finger pointing out; left hand (watch) on his chin instead of scratching his head; HEAD_DRAW 0.85 to 0.8.
- #24 take 5 not run. Baz: hand on chin is duplicative; left hand on the side instead, nervously leaning over and bracing himself. Take 6: left hand (watch) planted flat on the counter left of the captured pieces, face 'chess_nervous'.
- #24 take 5 (run before the brace change, 31 Dec 06:48): best hands so far: knight held by its neck, palm down, hanging straight, clear gap; left hand on chin with the watch. Head 0.32 of the frame (target 0.30). Faults: moustache droops at its right end; eyes look level to our right, not down at the knight; far lens shows green (post fix); forehead lines. Hand on chin was Baz's own call to replace (duplicative); take 6 (braced) is the live take.
- Baz (06:50): watch on the wrong wrist in takes 5 and 6, and the style is off. Both missed by me. Watch: Gemini drew him three-quarters towards us, so the braced or chin hand on our left was his right, wearing the watch (takes 3 and 4 likely had the same fault). Style: face long, gaunt and older against the rounder, softer approved face, because no approved still was attached. Take 7: knight in his left hand (watch) on our right, right hand braced on our left, style sheet attached, moustache and gaze wording from the take 6 fixes. RULES 11 and 12 added.
- #24 take 7 (31 Dec 06:56): regression. Watch now right (knight hand, his left). But no eyes drawn behind the lenses (the 'pupils at the very bottom, white above' wording blanked them), moustache droops harder, face still long with forehead lines (style sheet did not hold), head 0.34. Pattern across takes 3 to 7: every take with him turned to OUR RIGHT has the drooping far end of the moustache and the long face; the approved stills that work all turn him to our left or front (#22, Is it done, Wiping the counter). Proposal to Baz: mirror the #24 composition so he stands on the right facing left.
- #24 take 8 (31 Dec, Baz OK to mirror): plan mirrored: he stands on the right turned to our left, as in the approved stills; knight in his right hand on our left; left hand (watch) braced on the counter on our right; captured light pieces now on the board's right, the dark knight on its left; bowl far left. Gaze wording back to the simple line (take 7's wording blanked his eyes). Process change (Baz frustrated at take count): one change per take, and before any verdict check his left wrist by his body, his face against the approved stills, the moustache and his head size.
- GATE #24 take 7 (31 Dec 07:01): head 0.34. FAIL: face (long, lined, older than the style sheet); moustache (far end droops); eyes (no eyes drawn); head (0.34 of the frame)
- GATE #24 take 8 (31 Dec 07:02): head 0.30. FAIL: face (forehead lines, longer chin than the style sheet); action (stands to the side of the board and reaches across it, torso tipped sideways: unrealistic lean and position (Baz)). System fix: rig plans: board straight in front of him, lean drawn as head and shoulders forward and down over it, never a sideways tip or reach across; face: attach the approved #22 still (same leaning-in pose) as the size and style still instead of the cut-out style sheet
- #24 take 9 (31 Dec 09:10, Baz OK, keep the board at its angle, no deep hinge): plan redrawn on tools/wireframe_24_square.py: square behind the board, lean 8, head tipped down 14, right hand lifting the knight over the board's left half (gap 82 px), left hand (watch) braced flat right of the board. stands_tall wording. Only the plan changed.
- GATE #24 take 9 (31 Dec 09:35): head 0.30. FAIL: eyes (looks ahead past the knight; head upright, not tipped down as the plan shows). System fix: tools/build_prompt.py chess_nervous: gaze set by the whole face turning down so his nose points at the knight, not by pupils alone (LESSONS)
- GATE #24 take 10 (31 Dec 09:42): head 0.28. FAIL: face (reads sad: brows drawn up in the middle (my 'nervous' wording), not pensive and determined (Baz)); props (board does not follow the agreed position: extra dark queens and kings, an extra knight on the board, pieces bunched on the left half, right half nearly empty; captures right). System fix: build_prompt FACE chess_focused: brows low and together in hard focus, eyes narrowed, jaw set; card 24 uses it
- #24 take 11 (31 Dec 09:43): Baz chose option A. The agreed game is now drawn square by square (tools/chess_board_24.py -> library/props/Chess game 24.png, attachment 7), replacing the flat diagram; the plan's board is drawn from the same script. Face chess_focused (Baz: pensive, struggling, wanting to win, not sad). Two changes, both from Baz's notes on take 10. If the board is still too fussy for Gemini, fall back to a believable middle game (Baz).
- GATE #24 take 11 (31 Dec 09:48): head 0.28. FAIL: eyes (looks past the board (Baz)); props (pieces copied from my marker glyphs, not his Printworks set (Baz); the reference was the cause); action (standing tall, not low and inspecting; lost the Mr Bean energy (Baz)). System fix: props: the game reference drew pieces as diagram glyphs and Gemini copied them, so references must show his real pieces or none (RULES 14); eyes and action: relayout with his eyes down at board level (proposed to Baz)
- #24 take 12 (31 Dec 09:50, Baz yes): rethink 'reading the board like a putt': crouched behind the counter, chin almost on it, eyes level with the piece tops, knight held up in front of his near eye like a sight, left hand (watch) gripping the counter edge; believable middle game from the Printworks sheet (exact-game reference dropped, RULES 14); builder option crouched=True; face putt_squint. Plan: tools/wireframe_24_putt.py. The frame has a lot of green above him: deliberate, it shows how low he has sunk.
- GATE #24 take 12 (31 Dec 09:53): head 0.46. FAIL: eyes (open eye's pupil looks to our right, away from the board); action (his shoulder runs off the right edge of the frame); head (0.46 of the frame). System fix: tools/reframe.py: shrinks a zoomed take to the standard head size with flat chroma padding (unusable here: his shoulder runs off the frame); crouched-pose framing put to Baz
- #24 take 13 (31 Dec 09:57, Baz): standard scale (B) with the empty green stated as deliberate in the crouched wording; raised a little (chin 0.45 head above the counter); Printworks pieces described in the chess registry words for every pose (take 12 drew ordinary crowned, battlemented pieces); captures corrected to the agreed game's four (I had missed the dark pawn) with an explicit full set of 32; face: pained grimace, open eye along the board.
- GATE #24 take 13 (31 Dec 10:01): head 0.28. FAIL: props (pieces still ordinary crowned and battlemented, not Printworks; bowl too far away (Baz)). System fix: library/props/Printworks pieces.png: the approved line-up cut large from Final props 3 and attached as its own reference (registry printworks_pieces); plan: bowl moved 150 px in
- GATE #24 take 14 (31 Dec 10:05): head 0.26. FAIL: props (bowl 1.2 times his head (should be about 1.0); pieces still ordinary, not Printworks); head (0.26 of the frame). System fix: rig HEAD_DRAW 1.0 + PLAN_SCALE 0.9 (heads and props true to each other); Printworks sprites stand on the plan's board (tools/printworks_sprites.py, chess_board_24.draw_printworks)
- GATE #24 take 15 (31 Dec 11:04): head 0.27. FAIL: props (bowl 1.37 times his head height wide (plan had it true); Printworks pieces now right); head (0.27 of the frame). System fix: tools/resize_prop.py: shrink an isolated prop on flat chroma about its base, offered to Baz (RULES 1d); next plans draw the bowl about 20% under true size, since Gemini grows it
- #24 APPROVED by Baz (31 Dec 11:10): take 15. Finished by tools/finish_24.py: bowl to 1.15 times his head height wide (approved #22 1.06, #21 1.24), far lens filled white, specks in the knight filled, counter line stripped, soft key without fringes for the app. Variant B moves the open eye's pupil down onto the board (Baz asked); A/B choice with Baz. App preview on branch pose-24-preview only (never main): rest of bulk (pre not due) shows bzchess. At 98% width his head reads about 20% under the one Bazza scale, because the scene is wider than the phone; without the bowl it is still about 15% under.
- #24 app (31 Dec 11:27, Baz: one scale, locked): the app cut drops the bowl (scene 4.2 head-heights, fits the stage) so his head matches fold 3 and pre-shape; the master still keeps the bowl. Eye B redone: Gemini's own pupil and its lid stroke moved together 3 px towards the board, so they stay joined. RULES 15 (app stage) and the gate's stage check added.
- #24 take 16 (31 Dec 14:45, Baz): eye B (pixel redraw) rejected, reverted to A. Final pass through Gemini with take 15 attached, the only change his gaze down at the board, carried through his head (nose to the board, LESSONS 49) plus the pupil.
- GATE #24 take 16 (31 Dec 14:57): head 0.29. FAIL: eyes ( pupil in the lower-left corner reads as looking past the board's near-left edge; needs the white queen mid-board (Baz)). System fix: MASTER.txt: GAZE rule, name the object he looks at and where it is, turn his face to it, never a pupil position alone
- #24 take 16 (14:56): only the head changed (diff: bowl 0.2%, board 0.7%, head 26%), head tip better, pupil read as past the board's near-left edge. Take 17: same base (take 15), gaze named on the white queen mid-board (Baz), MASTER GAZE rule added.
- #24 take 17 (15:00): pupil unchanged, still at the knight. Take 18 (Baz, re-aimed 15:03 two white pieces right: the white rook mid-board, line clear of his forearm): image 2 guide with the pupil moved by hand (856,449, low, just left of the middle) and a red dashed sight line to the white queen. Note: in the flat picture that line passes behind his raised forearm; if Gemini still resists, aim at the white king (clear of the arm).
- #24 take 18 (15:08): hand-placed pupil + dashed line to the white rook. Gemini moved the pupil only a little, still reads left. Take 19 (Baz): go extreme, line almost straight down to the furthest-right white pawn on the board (787,672), pupil bottom-centre in the guide.
- GATE #24 take 19 (31 Dec 15:10): head 0.29. PASS
- #24 take 19 (15:10): extreme aim (furthest-right white pawn) worked: pupil at the bottom of the eye, reads as looking down at the board. Rest identical to take 15 (board, bowl, hands, body unchanged; 2x resolution). Gate PASS. LESSON: to move a pupil, aim past where you want it; Gemini under-shoots by about two pieces.
- #24 APPROVED FINAL (31 Dec 15:25): take 19 at full size, live. App cut: bowl at Gemini's size on the left, partly off screen. finish_24 and chess_app_cut now work at any size (positions written at 1344, scaled).
- Fold 1 bowl fix (31 Dec 15:30): base rebuilt from the live cut-out on green/magenta at 2x (tools/edit_base.py), guide with the bowl outlined at 0.85 about its foot. One-change Gemini edit like #24 take 19.
- Folds 2 and 3 bowl fixes prepared the same way (tools/bowl_guide.py: fold 2 at 0.83, fold 3 at 0.86). Fold 1 done (bowl +4% of standard), on preview.
- Fold 2 takes 1 and 2 (15:37): take with both base and guide shrank the bowl to 0.76 (asked 0.83, Gemini overshoots), 10% under standard; take 2 barely changed (0.97). Retake at a 0.92 outline. flush_worktop now also clears faint grey stroke remains (lum<232).
- Fold 2 take 3 (15:39, outline at 0.92): bowl unchanged (698 px). Gemini either ignores a small change or overshoots. Using take 1 (bowl 10% under) for now.
- Fold 2 exact (15:45): paste-up method, bowl 580 px against a 581 target, joins clean. Live on preview. Fold 3 paste-up made the same way (k 0.867), with his apron filled white behind the old bowl.
- Fold 3 exact take 1 (16:03): Gemini put the bowl back to full size (595 px against 484) and drew a counter line. Two causes: image 2 (the approved image) carried the old bowl, and his hands rest on the dough at the rim, so a smaller bowl left them unsupported and Gemini grew the bowl to meet them. Retake: paste-up only, dough allowed to dome above the rim under his hands, no counter line. LESSON: when hands touch the resized prop, say what fills the gap; send the approved image only when the change can't pull from it.
- Fold 3 exact take 2 (16:06): bowl at the right size (480 against 484) but drawn see-through: my prompts had paraphrased it as 'glass'; the registry says plain white bowl. Banned 'glass bowl' in the builder; tools/lint_prompt.py lints hand-made edit prompts. Retake with the registry words.
- Fold 3 exact take 3 (16:08): bowl right and solid, but the moustache went thin and outlined and the watch strap white (no character reference attached). Fixed by compositing: take 3's bowl and dough region blended into the approved image (lines up exactly, shift 0). Bowl 505 against 505. Fold 1 exact paste-up made, paste-up only, to composite after.
- Fold 1 exact (16:13): same drift (moustache thin, strap white), composited the bowl region into the approved image (shift 0). Bowl +1%. All three folds exact on preview.
- #26 take 1 (17:05): head 0.33 (just big), scene 5.4 wide, pencil misses the page, stock 'man presents a sign' grin. Baz: expression and energy not Bean, not unique. Proposed a new beat before retaking.
- GATE #26 take 1 (31 Dec 17:05): head 0.33. FAIL: face ( generic beaming grin shared with #21); action ( pencil misses the page; presenting a sign); head (0.33 of the frame). System fix: tools/build_prompt.py: refuses a face another card uses (unique per frame)
- #26 replanned (17:06, Baz yes): 'the art critic', both arms out to our left, pad at arm's length, pencil upright like a painter measuring, far eye shut. Scene 4.53 head-heights (fits the stage). Own face 'art_critic'.
- #26 take 3 prep (18:15): Baz approves take 2 as fallback. Discarded sketches read as bums (oval + arc on the edge): sheets redrawn as small copies of the pad page. Pencil fist at eye level, exactly three balls, Bean dialled up (lean back like a gallery expert, rubber-faced pout, cocked brow).
- #26 take 3 (18:18): head 0.27, scene 4.2, more Bean physically, but both eyes screwed shut (not sighting), plain fist on the pencil, sheet sketches read as no-entry signs, pad big (A3 to scale, Baz: a bit big). Fix by edit method: paste-up with the pad at A4 (the sheets torn from it are A4) scaled about his hand, near eye drawn open, sheet scores redrawn curved; guide with the sight line.
- GATE #26 take 4 (31 Dec 18:24): head 0.27. FAIL: head (0.27 of the frame). System fix: edit method: pad at A4, open eye and sheet scores fixed by paste-up
- #26 fix take (18:23): pad A4, near eye open along the pencil, thumb along the shaft (reads a little like a thumbs-up), sheet scores now copies of the pad's. No drift (hair 1%, apron 0.4%). Title 'The perfect score' set in Caveat SemiBold on the pad's title line, navy. Candidate saved.
- #26 LIVE (18:28, Baz): A4 pad, title over two lines, lowered 220 px so his head clears the menu button; stage.py now checks the nav buttons. Baz: no preview branch needed in general, push straight live.
- #26 (19:08, Baz): never lower him behind the counter to clear the nav buttons; overlap is fine, counter and Bazza positions can be adjusted for all at the end. Restored.
- GATE #03 take 1 (31 Dec 19:18): head 0.38. FAIL: face ( brows up in the middle read as worried, not tender); head (0.38 of the frame). System fix: tools/build_prompt.py: tender face rewritten, brows lifted in the middle banned
- #03 take 1 (19:18): composition and hands good (watch on his left wrist, holding the door; right hand settling the jar through the door side), fridge true to him. Face read worried (brows up in the middle). Head 0.375 but props in proportion. Fix: one-change edit of the expression.
- #03 take 1 REJECTED by Baz: arm passes through the door/hinge; stock upright staging; face anxious. Face-only fix withdrawn.
- #03 v2 (19:24): story changed with Baz to 'job done, see you next bake': door hinged on the LEFT, wide open (fridge ref mirrored in build/03; mini fridge doors are reversible), left hand patting the lid, right hand on the fridge top, face job_done. Layout redrawn with his OK.
- GATE #03 take 2 (31 Dec 19:27): head 0.38. FAIL: face ( mild smile, chin tucked, not Bean pride); moustache ( wavy, tapered, drooping ends); head (0.38 of the frame). System fix: edit method: face-only edit with the character head for the moustache; composite the face back
- #03 take 2 (19:27): staging right (left hinge, left hand on lid, right hand on top, lean in), props true (fridge 1.25 head, jar 0.65), flush worktop, watch left. Fails: moustache wavy/tapered, beam too mild. Fix: face-only edit, composite face back.
- #03 edit 1 (19:31): beam much better; moustache came back a sleek tapered swoosh (worse). Pasted the character-head moustache in (tools/moustache_paste.py), sending for joins-only tidy.
- #03 (19:33) Baz: prefers take 2's quiet pride and its moustache (my paste made it worse; edit 1 face rejected). Jar measured 0.79 of hm vs 0.65 in feed2: ~15% big. Shrunk 0.87 about the lid (hand stays), jar now stands at the back of the fridge floor. Joins tidy next, then composite the jar/hand region into take 2.
- #03 joins tidy (20:37): Gemini redrew the jar tall and slim (not the master jar). Swapped the approved prop-sheet master jar back in at 0.66 hm under his hand (tools/jar_swap_03.py); face unchanged from take 2. Jar width now matches feed2 within 5%.
- #03 (21:10) Baz: jar floated at the back. Now stands on the floor near the front (base 1224), his traced hand lowered 35 px onto the lid, tapering to 0 at the wrist (tools/jar_ground_03.py). Same 0.66 hm jar from the prop sheet.
- #03 final pass (21:18): watch dial correct (dashes, two hands, crown, navy strap), jar same size and place, lines now match the scene's weight, base on the floor; face unchanged (line jitter only). Accepted whole.
- #25 take 1 (21:33): reads as swimming / grabbing for the alarm, not asleep. Head upright (the agreed layout's head is upright too), left arm flung at the clock, right arm flung over the back pillow, strained mouth. Props true (clock navy). Needs a layout change: Baz to decide.
- #25 take 2 (22:01): right idea, waist up good. Fails: tall arched back with a bend at the hip (reads standing), near shoulder far out to the right so the watch arm reads long and odd. My layout drew the tall hump and wide shoulders. Layout: low compact back, shoulders close to the neck.
- #25 take 3 (22:08): makes no physical sense (Baz): his whole body lies along the counter like a bed. Cause: my layout laid his head over sideways with the face to camera; with that head, the only body that fits is one lying on its side. Real 'asleep at the counter' from the front: head down with the cheek on the pillow, face turned in profile, the top of the head towards us, shoulders hunched up behind it, forearms on the counter in front.
- #25 (22:10) Baz prefers the side view (face and open mouth seen). Layout: side-on, sitting, torso 1.5 heads slanting up from hips just below the counter edge; words now say how the back meets the counter.
- #25 (22:13) diagonal agreed with Baz: on a bar stool facing the counter, turned ~40 degrees to our left, forearms folded on the counter cradling the panda, head down on the pillow turned to us.
- #25 take 5 (22:17): wrong all over (Baz): him small against the props, arms different sizes, joints and resting weight wrong, clock floating. Five takes tonight on a pose with a lying head, two arms round a held toy and a turned body: my grey layouts can't describe that well enough and Gemini fills the gaps badly. Next: a real reference photo of the pose, or a simpler pose.
- #25 (22:18) option two: classic asleep on folded arms, panda sitting up beside him keeping watch; nothing wrapped round anything; panda and clock bases inside the counter strip.
- #25 take 6 (22:23) Baz: 'like we've lost every rule'. Narrow child-like shoulders, stiff stick arms, panda sitting not lying, head on its shoulder, no squashed cheek, no Bean, figure lost low in the frame. Six takes tonight, the concept changed every round, layouts drawn live, and the shared prompt boilerplate (leaning in close, never upright, seen from the waist up, absorbed in what he is doing) fights a sleeping pose. Stop generating; fix from the closest take (take 2) with the edit method, or park.
- #25 edit 1 (22:29): back lowered, earplug in, clock turned; Baz: right side now a straight wall below the elbow, upper arm short against a long forearm, hand big and gripping over the edge, panda not squashed, clock 3/4 width left and less angle. Edit 2: elbow marked on the counter (red circle), back slope guide, words for hand, squash and clock.
- #25 edit 2 (22:32): regressed. Back dome back up at its original height (the edits never lowered the top, only the right side), elbow not on the red circle: the watch arm is one straight stick from shoulder to hand, hand still big and over the pillow edge, clock not moved. Root anatomy fault since take 2: the near arm comes out of the far end of his back; facing left, his near shoulder should sit just behind his head. Word edits keep drifting.
- #25 paste-up (22:40): near arm moved to his real shoulder behind the panda (dx -235), elbow on the counter at the right, forearm back across the panda to the hand on the pillow; back cut to a low dome ending at 2100; clock 105 px left. tools/pasteup_25_arm.py. Shown to Baz before any tidy.
- #25 A (22:47, Baz worked it with Gemini): behind the counter, natural fold, near arm from the real shoulder, elbow down, hand relaxed on the pillow, earplug. Finished in pixels: clock swapped for the approved angled clock with its side squeezed (turns a little towards him), counter-top line cleared on bare counter (tools/finish_25A.py). B (lying on the counter): a man lying full length is ~7.5 heads, more than the frame; anything that fits shrinks his legs or folds him into a kneeling bum-up pose. Only works bleeding off the right edge.
- #25 (22:51) A2: Gemini edit of Baz's A for his real hands (day 1 crops) and the clock (half width left, a gentle turn, sitting on the counter). B2: paste-up of Baz's B with a grey true-size lower body running off the right edge (bleed right agreed by Baz), stool and extra counter edges cleared.
- #25 B3 (22:56): B2 base, A2's hand joined at the wrist (edges within 4 px, B keeps its watch), A2's gently turned clock 45 px further left, counter line cleared (tools/finish_25B.py). A2 kept as the sitting alternative.
- #25 B4 prepared (22:59): limbs checked first on B3 (upper arm ~360, forearm ~370, from the real shoulder; legs stacked lying on his side; apron bow at the waist). Changes: palm flat on top of the pillow, clock half its width left. Composite only the hand and clock back into B3.
- #25 B4 (23:02): clock moved, palm flatter but Baz wants it on its outside edge: little-finger side on the counter, palm leaning softly into the pillow's side. B5: hand-only edit.
- #25 B6 (23:06): B5's hand on its outside edge joined into B4 at the wrist (B5 drifted 27k px elsewhere, not taken). Hand ~270 px wrist to fingertip, about 0.55 of his head, in line with approved hands. Fingers straighter than loosely curled; no visible dent in the pillow.
- #25 B7 (23:09): fingers loosely curled, tips tucked; pillow grid curves round the hand. Taken into B6: the pillow front and hand (x 900 to 1576, y 1046 down), so the grid stays continuous; B7's other drift not taken. Candidate: library/approved-scenes/Out cold on the counter.png
- #31 (23:40) redrawn at THE STAGE size with Baz's go-ahead to run the agreed idea through the latest checks: paper true size 75 x 34 cm (folded broadsheet, as the art), dough 20 x 8, scraper 15 x 11 lying flat; him moved left so the paper fits the frame; his sight line measured clear of the paper's top-left corner; right hand moved down the paper's left edge, out of his line of sight; paper held a hand's width above the counter. Card built (stands_tall), face spy_peek (unique). Old plan in layouts/ALT.
- #31 paper redesigned (1 Jan) against a real FT Weekend: folded open so we see back page (left) and front page (right); front: skyline teasers, masthead band (weekend edition has no briefing panel), World Starters box, lead with picture and a front-page chart, basement story; back: Levain (Lex) column, story with jar picture, Starters and valuations jar table. Drawn in the scene's navy line art with bars for words (tools/paper_31.py); Claude sets FLOUR TIMES and the few words that read at phone size afterwards.
- #31 paper v2 (1 Jan, Baz): upright, FT salmon (the one colour exception, card colour_exception), finished art by Claude at 50 px/cm with real type (Fraunces + Fira Sans) and drawn illustrations, laid onto Gemini's paper in post with his hands kept on top. Levain = the Lex column.
- #31 paper v3 (1 Jan, Baz): Knead to Know replaces Levain; bowl stands on its shadow, dough over the rim, the polka-dot shower cap slipping off, 8pm to 8am +75% measure; Starters & valuations = Bubble 100 index + markets table of 8 different jars with sparklines; FT teal up, claret down; every stack set by measured ink gaps from one scale (10/18/28/44/64), one body baseline grid, tracked caps, teaser baselines shared. Date fixed to Sat 2 Jan 2027.
- #31 paper pictures (1 Jan): lead = Gemini take 3 (cap hooked on the right rim, flipped open at true size; paste-up method after take 1 copied my rough plan and take 2 had the cap at half size); jar = take 1 first time. Both keyed onto the picture salmon by tools/lead_pic_31.py, callouts in FT teal with level leaders, one left edge.
- #31 take 1 (10:09): fail. Dough drawn as the baked hero loaf (copied from the size still), scraper bent, head ~28% big, head above the paper's middle not its left corner, forehead worry lines. Fixed: him-only size still, single-view props, head position and paper width in heads, smooth forehead.
- #31 take 2 (10:20): fail. Dough and scraper right, head size right (hair to moustache 0.26 of frame), but a stock upright pose with a generic face and the paper at his chest. Cause mine: the prompt asked for a 41 cm paper resting on the counter AND its top under his nose, which a standing man can't do; take 1 squeezed it by making him big, take 2 dropped the nose. Fix: he has ducked down low behind the paper, the paper hides him from the nose down; my 'smooth forehead, never alarmed' line removed (it flattened the face).
- #31 take 3 (10:27): gag works (ducked, peering over the top-left corner, eyes on the dough), dough raw, scraper flat, watch right; head within 8% of the size still, paper within 10% of true size. Fail: a dead-flat rectangle of a paper, copied from my plan, which drew it as a flat board. Plan redrawn: pages angled in to a dipping fold, top edge sagging, right corner lifted, two loose sheets behind; prompt says real thin newsprint, never a board.
- #31 take 4 (11:10): fail on limbs. Three hands (a second one on the right edge) and his left arm stretched across the whole paper to the far corner: my plan asked his head to be at the left end and his left hand at the far right corner, which no arm reaches. Plan now: left hand on the top edge three quarters across at a comfortable reach, the free corner flopping; only two hands, said outright. Loose sheets now run down to the counter (Baz). Paper print is meant to be a blur: the finished Flour Times is laid on in post.
- #31 take 5 (11:17): pass on limbs (two hands, right on the left edge, left over the top edge at a real reach; watch on his left wrist), paper physics (fold nearest us, sheets, floppy corner), props (raw dough, flat scraper), head size (0.159 of frame, standard 0.158). Finished by tools/final_31.py: the Flour Times warped onto each page (Coons patch), hands kept on top, back sheets deeper salmon, counter line cleared, dough shrunk from 27.5 to 20 cm. Open: moustache ends droop; he peeks round the side with his whole face showing rather than hiding below the nose.
- #31 clean-up (11:31): Gemini redrew the mock-up cleanly (moustache chevron, outlines, fold, sheets, dough back to 20 cm) but swapped our fonts for lookalikes and garbled all small print. Our paper laid back onto its page shapes (final_31.py clean): the candidate.
- #31 LIVE (1 Jan 11:57): bench rest (nx shape, not due), img/bazza-paper.png v2, Gemini clean-up of take 5 chosen over my re-laid paper (Baz: mine lacked the page curve); tracker updated.
- LIVE 1 Jan: #16 bzdone2, #17 bzcool2 (cool due + cooling wait), #18 bzcut2, #19 bzbite (outcome great/good), #21 bzwipe (f1 not due), #22 bzbook (f2 not due). app_cut pads art deeper than W/9. Full check 166 states x 3 widths passes after the system fix (full-width .secs button 60 px).
- #27 take 1 (1 Jan 17:10): FAIL. Baz: the pose ignores the dance move he studied with videos for this scene and its video plan; scale, arms and body feel wrong; apron tiny. Gate: head about 0.34 of the frame (asked for a little under a third); polo collar not a crew neck; tie laid as a sash across the chest (the print area); raised forearm long; hip fist stiff at the counter line; apron about 18 cm. Cause: the dance study is in no kit file (AGREED, BUILD-CARDS, RULES, TAKES, tracker), so the 1 Jan plan rebuilt the 30 Dec layout's static hold. Fix: get the move from Baz, write it into AGREED before the next plan.
- #27 take 2 (1 Jan 17:30): FAIL (Baz: doesn't feel like him, body and limbs). Move now right (spoon up and out, hand on hip, tie down the middle). Causes: stands_tall dropped the master's lean, so he stands bolt upright and square, the one thing he never does (every approved still leans in close, shoulders rounded); standing tall shows about 1.4 heads of flat white tee, a box; head about 0.28 of the frame against the size still's 0.36, so he reads small and far back; the rig's straight tubes came back as pipe arms (right upper arm vertical like a wave, hip hand a stiff fist, wrist not bent). Next: lean him in like the approved stills (grooving in towards us), hips and shoulders tilted into the move, elbows and wrists articulated in the plan and the words.
- #27 take 3 (1 Jan 17:43): FAIL (Baz: not the same person; body and stature). Near copy of take 2: the V arm wording did not move the right arm, and the width line did not narrow him. Measured: head 0.28 of the frame, shoulders 1.95 heads across (approved stills 1.35). Words have stopped moving Gemini on this pose. What makes him him in every approved still: his rolled-sleeve collared shirt and apron, narrow soft shoulders, a head big against his body. A blank tee plus standing upright plus the master's 'broad, chunky shoulders' gives a generic big-bodied man. No more word-only takes on #27: next is a paste-up from approved art (RULES 17), or his own shirt.
- #27 take 4 (1 Jan 17:51): his own shirt and soft_build worked: it is him. Baz: pose can be tighter to Harry's body position. Against the key frame: spoon hand at mouth level and close to his cheek (Harry: ear level, well out), forearm leaning in about 40 deg (Harry: near vertical). Words have not moved this arm in three takes, so take 5 is a paste-up (tools/pasteup_27.py): take 4's right arm cut at the cuff, raised 10 deg about the shoulder, forearm, hand and spoon turned 28 deg out about the elbow (hand at ear level about 1.3 heads out, forearm near vertical); gaps filled; card 27p asks Gemini only to tidy the joins.
- #27 (1 Jan 18:14) Baz shared two BRITs stills (saved in library/reference-photos/27). Read against them: take 4's arms already match (mic fist up by the cheek, elbow down and out; hand on hip, elbow out); the ear-level arm in paste-up A was further from the stills, so it is dropped. What take 4 lacks: the S body line (upper body leaning to the mic side, hip-side shoulder higher, hips out the other way), the head tipped to the mic with chin tucked, the groove face (eyes squeezed, brows down, pout), and the index finger pointing up. Take 5 is paste-up B (tools/pasteup_27b.py: figure turned 6 deg about his waist, head 5 deg more about his neck) with the face and finger changed in words (card 27p, face groove_face).
- #27 take 5 (1 Jan 18:21): lean and head tip landed, index finger up. Baz: the hip hand is wrong: in the stills it lies flat against the hip, fingers down, wrist bent, and that sets the wrist and elbow energy; also the AirPods case looks bad, only one AirPod shows, and the phone should be playing music. Gate: face went sad and worried with a drooping moustache (the pout read as a frown). Take 6 is paste-up C (tools/pasteup_27c.py): 4 deg more lean and 3 deg more head tip, the fist replaced by a flat hand fingers down, an AirPod in each ear, Claude's phone (player mid-song) and case (tools/props_27.py); groove_face rewritten (brows pinched down, nose scrunched, cheeky and smug, moustache flat) and the redraw told to redraw the face fresh.

- #27 take 6 (paste-up C, side-on hand): Gemini ignored the paste-up hand (fist, straight wrist) and drew the case upright against the flat phone; it also lost most of the lean and the brows rose in the middle again. Fixed in pixels on the take (tools/fix_27_t6.py): the side-on hand in the take's own line, and props_27.airpods_case_flat in the phone's view. Lesson: Gemini will not copy a rough hand; draw hands final in the take's line and lay them on after.
- #27 take 7 guide (pasteups/27 energy paste-up.png): take 6 + Claude's side-on hand and flat case (fix_27_t6.py), the groove face in the face's own frame (fix_27_face.py: brows pinched down about 24 deg against the head tilt, flat square-ended moustache, pout), whole figure leaned 11 deg with no separate head turn (the rectangular head mask sliced his face), apron loop and near-ear AirPod put back (fix_27_finish.py). If Gemini loses the hand again, lay fix_27_t6.py's hand onto its take.
- #27 take 7: lean, case, framing good; Gemini drew a fist a third time. Hand drawn by Claude as finished art on the take (tools/fix_27_t7.py): hip line as its inner edge, little-finger side with wrist bend, palm heel, knuckle, finger, tip above the counter. Rule from here: Gemini will not draw this hand; lay it on after every take.
- #27 take 9 (ring and little fingers guide) still wrong; Baz supplied an anatomy pose study of the move. The guide now leaves the left hand out and Gemini draws it from the cleaned study (7th attachment, builder option pose_study). The study shows the back of the hand to camera, palm on the hip: AGREED updated to follow it.
- #27 take 10 (card 27s, study layout): the pose landed (Baz: drastically better) but his look drifted to Harry: head about 350 px against 400 to 470 approved, narrower, gaunter face, slim long-limbed body, thin line. Fixed in pixels: figure scaled 1.15 about the waist (pasteup_27_scale.py), take 7 head (his face, flat moustache, approved-base brows) set on the neck (pasteup_27_head.py); card 27f carries his style sheet (builder style_sheet). Lesson: a layout from another person gives the pose, never the person; follow it with a paste-up that puts his approved head and size back.
- #27 take 11 (card 27f, study paste-up): clearly him again (face, flat moustache, size) with the move; lost the lean (upright, head square on: my 30 deg head turn over-corrected). Leaned 8 deg as one piece in pixels (pasteup_27b, head 0), apron loop restored. Still to judge: brows read cross, spoon forearm heavy.
- Rule (Baz, 1 Jan): pixel edits are mocks for Gemini, never finals. lean_mock_27.py replaces pasteup_27b for leans: torso-only carry-down, no hole fills round the arms, counter line excluded.

- #27 video take 1 (1 Jan 22:14): FAIL. Baz: not the move, the spoon arm does nothing, no twist/loop. Seen: the hip hand left the hip and flung out at 0.5 to 0.8 s; spoon arm static; body barely sways. Cause: the prompt asked for small wrist flicks and 'a little' everywhere, and never described Harry's arm loop. Fix: the arm loop written as the lead action (over the head and back to the ear), movements written big, the hip hand locked first.
- #27 video take 2 (1 Jan 22:17): FAIL but close. The arm loop happened (0.3 to 1.0 s, fist up over his head and back to the ear) but 'lasso' drew a rope loop, and the knee bounce and hip bump brought his leg up over the counter (2.5 to 3.0 s). Fix: no 'lasso', no knees; no lines or trails; nothing below the belt ever shows. Storyboard idea: no. In the Gemini app more than one image switches video to Ingredients (pictures used for look, not movement, and the first frame is no longer locked).
- #27 video take 3 (1 Jan 22:24): FAIL. The watch arm did the loop instead of the spoon arm (0.3 to 1.0 s, off the hip and over his head), then he froze in the lean. Baz: living in the same lean forever is unnatural. Fix: the arms named by what they hold (the watch arm / the spoon arm); he dances the whole clip: the loop, then a steady sway where the lean is only the low point of each beat, ending on the start pose to loop. Exception to the 4 s motion then calm rule for #27 (the still is mid-dance, so stillness reads frozen).
- GATE #36 take 1 (01 Jan 22:50): head 0.42. FAIL: face (older and lined (cheek and forehead lines), wide startled eyes, no puffed cheeks); eyes (looking straight ahead, not down at the jar); props (the hat's elastic drawn as a string down his face); action (stands upright and back, not leaning in; stiff and polite, not Bean (head 0.29 hair to chin; the tool read the hat tip)); head (0.42 of the frame). System fix: tools/build_prompt.py: party_blow face rewritten (trumpeter's balloon cheeks, brows shot up, gleeful crinkled eyes, smooth young face, never startled or polite); props_registry.py: hats no longer say 'elastic' (naming it drew it); layouts/36 redrawn as a crouch at the jar's eye level (Baz's choice) with crouched=True
- GATE #36 take 2 (01 Jan 22:56): head 0.60. FAIL: face (wide startled eyes again, cheeks not puffed, forehead and cheek lines); lens (the far lens sticks out past his cheek, see-through); action (the crouch and gag land, but he is about 20% too big (head 0.37 hair to chin under the hat)); head (0.60 of the frame). System fix: tools/pasteup_36_t2.py + tools/eyes_36_t2.py: lever switched from words to the RULES 17 edit method (scaled to 0.30, First bite's crescent eyes set in, far lens filled); build_prompt.py: horn_glee face for the paste-up take
- GATE #36 take 3 (02 Jan 09:36): head 0.49. FAIL: face (happy crescent eyes landed, but three age lines on his forehead and the cheeks still not puffed); props (jar and glass about 20% big against him (jar 0.73 of his head, true 0.61; glass 0.53, true 0.43)); head (0.49 of the frame). System fix: tools/pasteup_36_t3.py: props shrunk to true size and forehead lines lifted in pixels; card 36c attaches only the jar, so the horn, hats and glass are copied from the paste-up and not resized from their prop sheets
- GATE #36 take 4 (02 Jan 10:07): head 0.30. PASS. System fix: tools/take_gate.py: --top for poses where a hat sits over his hair (the gate read the pompom as his hair top on takes 1 to 4)
- GATE #36 take 5 (02 Jan 10:24): head 0.30. PASS

- #22 take 18 (2 Jan): FAIL, props too big for him (jar 49 css and bowl 93 css at his face size, against 39.5 and 81). My paste-up matched props to Feed screen pixels while he is drawn 18% small in Book. Lesson: RULES 19, the face ruler.
