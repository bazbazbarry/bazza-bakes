# Bazza pose builds: the rules sheet

Read this whole sheet before touching any pose. It is the source of truth.
It sits above anything remembered or summarised from an earlier chat.

## 1. Gates (stop if any one fails)
1. **Agreed layouts are final.** If a pose has a file in `layouts/`, that layout IS the composition.
   - Never redraw, re-composite, re-scale or "tidy" it.
   - Never swap in a different base body.
   - Take the scene's positions and props from it as drawn (his SIZE comes from the approved still, see 1c): the jar fills the fridge (#03), the double pillow (#25), the chess angle, game and side pieces (#24).
   - When writing the Gemini prompt, describe what the layout shows. Do not reinterpret it.
2. **No layout? Ask first.** If a pose has no agreed layout, tell Baz before making one. Never assume one is missing: list `layouts/` first.
3. **Approved art only.** Pull from `library/` (see SOURCES.md). Never from rejected takes, old prompts or archive folders.
4. **One pose at a time, one Gemini take at a time.** The Gemini image quota is small.
5. **Show only what passes.**
   - Send the title and the raw Gemini image. No other text.
   - Don't push anything live.
   - Update the pose tracker after each confirmed image.
6. **Don't undo agreed work.** Anything Baz has approved or agreed (an image, a layout, a prop, a scale) stays as it is unless he asks for a change.

## 1a. Prompts are built, never hand-written (30 Dec)
- Every prompt comes from `python3 tools/build_prompt.py <pose>`, which joins:
  - `prompts/MASTER.txt`
  - the pose card in `cards/`
  - the prop registry in `tools/props_registry.py`
  - the tested face wording in the builder
- It numbers the attachments itself and lints the result. It refuses to build if it finds:
  - a contradiction, such as motion strokes, or copying his size from the layout
  - an arm left undescribed
  - the watch off his left wrist
  - an attachment that is never referred to, or a wrong image number
  - an em dash
  - too many words
- To change a prompt, change its card, the master block, the registry or the face library, then rebuild. Never patch prompt.txt.
- After every take, add what Gemini did right or wrong to `LESSONS.md`. Tested wording moves into the builder.

- Placement words: say where things go in frame terms (left, right, higher, lower in the picture), never only front and back (#18 take 4).

- Every take: if any attachment changed since his last take, send the full numbered set, 1 to the last, in order, never just the changed ones. If none changed, send nothing and tell him to attach the same images again. Compare build/<pose>/ against the last set sent before deciding.

- Layouts Claude draws are true scale: his head placeholder is drawn at his real drawn size, 0.34 of the frame height from hair to chin (the approved stills), and every prop is sized from it (px per cm = that head height / 23). The card sets true_scale so the prompt tells Gemini to copy sizes from the layout. Why (#22 take 8, spotted by Baz): Gemini copies prop sizes from the layout in pixels but draws him at the approved still's size, so props sized against a small placeholder head come out about 25% small. Before that, and the builder adds each prop's size relative to his head to the prompt (#22 take 7: a jar drawn at 0.75 of his head came out 1.5 times too big).

- 30 Dec, Baz OK'd: props in the agreed layouts rescaled to true size against a 0.34 head (LAYOUT-SCALE-AUDIT.md): #03 fridge and jar x1.65, #23 flour bag x0.75, #26 lame x1.62, #27 spoon replaced by the real 30 cm spoon and mirror ball x1.52, #31 dough round x1.24. The #31 newspaper stays as drawn (rescaling it would cover his head); its size goes in words. Positions and everything else are unchanged; originals in git.

- A prop he owns is drawn from his own item: before building any prop sheet, look in library/reference-photos and the chat for the photo or link he shared of it, and attach it. Never draw a generic version or copy one from an old pose. Learned on Final props 8 (30 Dec): the scraper came from the old shaping pose, not his Lazymi silicone scraper.
- New prop sheets are built too (tools/build_propsheet.py, cards/props_*.py), never hand-written. Next: Final props 8, the pre-shaped dough round (20 cm across, 8 cm tall) and the D-shaped bench scraper, from the approved scraper pose (Baz OK 30 Dec).
- Size reference: a pose whose hair no approved still shares (#25 bed hair) uses no size still; its layout is drawn at true scale and carries his size (scale=None, true_scale=True).

- 30 Dec, sizes set by Claude with Baz's go-ahead: the bowl is 24 cm across (Baz's real bowl is a round glass Pyrex that fits inside his Dutch oven; the approved bowl design stays); the waffle pillows are 45 cm wide so they read as normal pillows at our zoom (75 cm read as a mattress in the true-scale layout).

## 1c. Size (30 Dec)
- The agreed layouts draw him at about 0.27 of frame height. The approved stills draw him at 0.33 to 0.39.
- Size comes from the approved still and the real-size sheet. The layout gives positions, facing and lean only.

## 1d. When a take misses on a prop: reference or prompt? (30 Dec)
Every prop miss gets this diagnosis before the next take, and the answer is logged in LESSONS.md.
1. Measure the prop in the output against its view on the prop sheet (height/width, edge thickness, angle).
2. If the output copies the sheet view's proportions (within about 10%), the reference is the cause. Words cannot fix it: #18 takes 1 and 2 came back pixel for pixel the same after a prompt fix. Fix the base prop once on its final sheet (tools/thin_prop.py for edge thickness and viewing angle, or ask Baz before anything bigger), check it at 2x, commit, then rerun. The fix then holds for every future pose that uses the prop.
3. If the output departs from the sheet view, the prompt is the cause: fix the master block or the card, never a one-off hand edit.
4. A prop fix in post on the output (tools/flatten_board.py) is a last resort, offered to Baz, never the default; he prefers a fresh Gemini take.
5. Before every take, the builder runs a fit check: any flat prop lying on the counter (flat_cm in the registry) must fit inside the 14% magenta strip at his size (head 0.40 of the frame). A prop whose sheet view is too deep or thick fails the build, so step 2 happens before a take is wasted, not after. Props held in his hands go in the card's held list.
Base prop changes: 30 Dec, the navy hardback's white label made much bigger on all three views (Final props 4), so a title set in post can be read at app size. 30 Dec (the thin board now also matches the approved First bite still), wood board (Final props 1) thinned to 1 cm and its front view flattened to a counter view (height/width 0.28 to 0.16); its three-quarter view thinned to match. Original in git history. The LAMPLIG board fails the fit check too and needs the same fix before any pose puts it flat on the counter.

## 1e. Every take teaches the next one (30 Dec)
1. Log every take with tools/take_review.py before giving a verdict: its measurements, what changed against the previous take and against the approved still, and one line of verdict and lesson. The log is TAKES.md.
2. Judge the change made since the last take by how far it moved the failing measurement:
   - Fixed (into range): keep the change as standard. Promote it from the card to the master block, the registry or the base prop, so every future pose gets it without asking.
   - Moved part way: the lever is right but too weak. Strengthen the same lever once.
   - Didn't move: the lever is wrong. Switch lever (words, reference image, base prop, layout) rather than rewording. Two takes that come back the same never get a third try with words.
   - Broke something else: undo that part of the change and log why.
3. Before building any take, read the TAKES.md entries for that pose and for every prop it uses, and carry forward anything already learned.
4. Redraw poses (one change to an approved still): only the changed region is judged. The final image is the approved still with that region copied in from the take (tools/redraw_composite.py), so drift anywhere else, such as his face, never costs a take. Learned on #18 take 3.
5. Before rewording a beat that failed, check the physics: could a real person do it from where things are drawn? For a look, draw his sight line in the layout from his eyes to what he looks at; nothing he holds may cross it. Learned on #22 take 11 (the book blocked his view of the jar, so Gemini lowered the book).
6. Redraws move small features with words (eyes, a head tip), never the body. To move his body (a lean, a hinge), make the move by hand on the approved still as a rough paste-up (library/pasteups/, card option pasteup=True) and have Gemini redraw it clean. Learned on #22 take 14: 'hinge forward from the hips' left him upright and shrank the book.
7. When a pose needs a body change (a lean, a new stance), draw a new true-scale grey wireframe of the pose (head at 0.34 of the frame, props at true size, both arms placed, the sight line checked and shown to Baz only) and run a fresh build from it. Never stack edits on the old take: #22 takes 12 to 16 (redraws and warped paste-ups) never made a lean; the wireframe build (take 17) was approved first time.
8. The size still leaks its pose. Gemini copies how the hands hold things in the size still (#23 takes 1 and 2 held the bags palm-up like the loaf halves in 'Cool enough to cut'). With a true-scale layout, use scale=None (no size still): the layout carries his size. Use a size still only when its pose is close to the new one.
9. Before any new concept goes to a take, answer in writing: what stage is this and what must the image say about it; what does he see from where he stands (draw his view: every set, screen or prop faces the person using it, never the camera); does his silhouette tell the story with no text; is anything in it on the rejected list (tongue out, waiter hold, eyes shut swaying). Then run the SOURCES pre-send test on the built prompt. #23 rise portrait take 1 failed all four (30 Dec).
10. A lesson that applies beyond one pose also goes into LESSONS.md, and if it can be checked automatically, into the builder's lint or fit check.

## 1b. Props come from the final prop sheets, every time
One right version of each prop, picked by Baz 29 Dec. Every prop is drawn as its own prop, kept identical across scenes, never redrawn or invented.
- `Final props 1 Kitchen tools`: kitchen spray bottle (2 angles), natural wood board with rounded corners (2 angles), IKEA LAMPLIG board (2 angles), bread knife (2 angles), butter knives, wooden spoon (2 angles)
- `Final props 2 Kitchen kit`: flour bag (flat top, the one bag), UFO lame (2 angles), square clock (2 angles), mini fridge (2 angles), striped tea towel (2 positions)
- `Final props 3 Chess`: the Printworks Play Chess set, pieces and navy and white board (never brown squares)
- `Final props 4 Rest moments`: waffle pillows (2), waffle throw (#25, folded under him), A3 dot-grid pad and pencil, the hardback book: navy cover with a white label (standing, lying, open, all the same book)
- `Final props 5 Rest moments`: paper sheet and screwed-up ball, phone and AirPods case, plant in pot, mirror ball, his conical plant mister (2 angles)
- `Final props 6 Hero loaf`: whole on the rack, probed, cut halves
- `Master Kilner jar.png`, `Weekend paper (approved layout art).png`
- `reference-photos/` are photos of his real kit to draw from, never props themselves.

- `Final props 7 New kit` (made 30 Dec): the mixing bowl with its polka-dot shower cap (the one bowl, everywhere), the white J-cloth (thin; when folded it stays thin, never towel-thick), his Labour and Wait butter dish closed and open (shallow tray at the bottom, ribbed cover over it), his BA eye mask (white front, navy band), his TempPro (solid navy body) folded and open.

- `Final props 10 Party` (1 Jan, #36): his polka-dot party hat (2 views), the jar's tiny matching hat (2 views), the party horn rolled up and blown out. Same dots as the shower cap. The elastic loops are never drawn in a pose.

Nothing left to make.

Deleted 29 Dec, never use: the old brass plant mister, every other chess set, the plain white boards, plain pillows, plain tea towels and cloths, the old butter dish, the long thin spoon.

A prop not on any sheet: ask Baz before drawing it, then add it to a sheet here.

Scale: every prop is drawn at real size against him using `scale/Real sizes final props.png` (sizes marked "est" await Baz's check) and the other sheets in `scale/` (14 px = 1 cm at layout size, his head 23 cm). The agreed layouts are already at that scale.
`Props and scale overview.jpg` shows every sheet on one page.
## 2. Pre-send test (every take)
See SOURCES.md for the 13-point test:
- scale
- body from an approved scene
- watch on his left wrist
- hands
- happy, specific mood, eyes on the thing
- moustache and lenses
- recurring props identical and true size
- perspective
- physics
- clutter
- rest frame
- no counter line, no Gemini lettering
- stance differs from neighbouring poses

## 3. Per-pose specs
See AGREED.md, checked against the layout in `layouts/`. Where the two differ, **the layout wins**. Flag the difference to Baz.

## 4. Kit
- `library/`: approved character, scenes (also resized to one scale) and prop sheets.
- `layouts/`: agreed layouts, named by pose.
- `tools/`: kit.py and paste.py helpers, plus chess pieces.

The Gemini run recipe is in the bazza-pose-builds skill.

Clone this branch to /home/claude/gem (the helpers use that path).

## Decisions on the layouts (29 Dec, 21:42)
- #22: the book is the navy hardback with the white label (the layout's green was a placeholder). 30 Dec, Baz: scene flipped, him on the right facing left, bowl on the left, so the book's front cover (the half nearest his face) faces us. Then, to differ from #21 (him standing on the right), he sits on a stool a little right of the middle: figure and book moved 6% of the width left and 5% of the height down in the layout. That didn't register (take 3), Take 6 (agreed with Baz 30 Dec): the joke is MOTHER ISSUES on the cover, and he peers over the book and his glasses at his starter jar (the mother) like a posh schoolmaster, far hand holding the arm of his glasses; the Kilner jar stands between the bowl and him with a blank masking-tape strip (MOTHER added in post). Leg poses dropped (takes 4 and 5). Earlier, take 4: on a bar stool at a kitchen island (never low), left foot up so his left knee rises just above the counter, left elbow on that knee for the chin-stroke; the layout adds the knee and the new arm. The layout file is the agreed one mirrored, with the placeholder book left unmirrored so its label sits on the half nearest him; the original is in git history.
- #24: the Printworks set and its navy and white board (the layout's brown squares were a placeholder).
- #25: the white clock from Final props 2 (the layout's black clock was a placeholder). The waffle throw is folded under him.
- #27: the striped tea towel from Final props 2 (the layout's beige towel was a placeholder).
- #23: the flat-top flour bag.

10. His head size (31 Dec, measured): in the approved stills his head, hair to chin, is 0.29 to 0.31 of the frame height. Plans draw
    him and every prop true to each other (head 23 cm), then scale the whole plan by rig.PLAN_SCALE (0.9) so his head lands
    near 0.27 before Gemini grows it a little. Never shrink his head alone: #24 take 14 came out with the bowl 20% too big
    against him (31 Dec). Older true-scale layouts at 367 px (0.34) are too big: check and redraw any of them before use.

11. Watch check (31 Dec, Baz caught it on #24 takes 5 and 6, I missed it): judge which arm is which by his body, never by image side.
    Gemini turns him three-quarters towards us, so in a plan where he faces our right, the arm on our right becomes his LEFT. Before
    any verdict: find his chest and face, work out his left hand, and check the watch is on it. Plans put the watch on the arm Gemini
    will draw as his left, and cards name the image side of each arm.
12. Style check (31 Dec, Baz): compare his face with the approved stills before any verdict: fuller, rounder face, soft simple
    features. Poses with no size still now attach a style sheet of his head and shoulders cut from approved stills
    (library/character/Style approved.jpg).

13. The verdict gate (31 Dec, Baz: how will you stop repeating failures?). Every take goes through tools/take_gate.py before any
    verdict to Baz or in TAKES.md: step 1 measures his head and makes a board (frame with the 0.30 guide, his face beside the
    approved style sheet); step 2 needs an ok or fail on watch (by his body), face, moustache, eyes, lens and action. Failures are
    logged in FAILS.md. A gate that has failed before cannot be logged again without --fix naming a system change (MASTER, rig,
    builder lint, style sheet): a card edit alone does not count. The builder also refuses known bad wording (pursed lips to one
    side, pupils at the very bottom) and any card with the watch arm on our left in a front or three-quarter view.

14. A reference image is copied as drawn (31 Dec, #24 take 11: the exact-game board used diagram glyphs as stand-in pieces and
    Gemini drew those glyphs instead of his Printworks set). Never put placeholder or marker versions of a real prop in any
    attachment; draw it from its approved prop sheet, or leave it out and describe it.

15. THE STAGE: one kitchen, one Bazza (31 Dec, Baz: 'one size that everything is based on ... the same kitchen').
    - Base screen: 375 css px wide (everything is in % of width, so it holds at 393 and 430). The kitchen and the worktop line
      are already one fixed height on every screen.
    - His size: hair top (main mass, not a stray spike) to the bottom of his moustache = 69 css px on the 375 screen (the median
      of the live poses, 31 Dec). Tolerance 6%. Measured once per app image into check/stage.json in the app repo.
    - The bowl: the big glass mixing bowl rim to rim = 1.38 x that (95 css). Tolerance 8%.
    - The scene: everything that must show fits inside the 375 screen with 8 css clear at each side and stays below the top
      8 css, at that size. In a 16:9 take with his head (hair to chin) at 0.30 of the frame, that is about 4.6 head-heights
      wide. The gate prints the scene width on every take; wider means a prop is left out or part off the screen edge, never
      a smaller Bazza.
    - The worktop: his body ends exactly on the app's worktop line, with no stroke of its own (tools/flush_worktop.py in the
      app repo, run on every new image; --check fails on any seam).
    - Checks: python3 check/lineup.py (every pose in the same kitchen), python3 tools/stage.py --check (head, bowl, fit),
      python3 tools/flush_worktop.py --check. A new pose is not done until all three pass.

16. RESOLUTION (31 Dec, Baz: Gemini can give every image at 2x, 2576 or 2688 wide). Always ask for and use the full-size download. The app image must have at least 3 px per css px at its widest (430 screen), or it goes soft on a 3x phone.

17. THE EDIT METHOD: how to change an approved image (31 Dec, Baz: 'learn what went so well ... store that approach').
    Proven on #24 (eye, take 19) and fold 2 (bowl exact first time: 580 px against 581). Use it for any fix to approved
    art (a size, a prop, a gaze), never a fresh rebuild. Why it works: in a one-change edit Gemini keeps everything it is
    not asked to change almost pixel for pixel, and it copies what it is shown; but it does not follow sizes or directions
    given in words or as an outline (fold bowls: asked -15% got -12%, -17% got -24%, -8% got nothing; eye: three worded
    takes, no move).
    1. Base: tools/edit_base.py <pose> puts the approved art on green and magenta at 2x and records its box, size and head.
    2. Measure the target from THE STAGE (RULES 15): his hm, the bowl at 1.38 x hm. Never guess a percentage.
    3. Make the change in pixels at the exact size: tools/paste_resize.py (cut, scale about the foot, keep what hangs in from
       above, --keep what sits over it, --fill what was behind with his white shirt or apron). Rough joins are fine.
       For a gaze: a guide image with the pupil moved by hand and a red dashed sight line, aimed past the target
       (Gemini under-shoots), with 'never draw anything red'.
    4. Attach the paste-up (exact size). Add the approved image for detail only if nothing in it can pull the change back (fold 3: it brought the old bowl size back). If his hands touch the resized thing, say what fills the gap (dough domes higher). The prompt says the sizes and
       places in image 1 are final, names each break to tidy, and lists everything that stays. One task at a time to Baz,
       with only the files that task needs.
    4b. Every hand-made edit prompt is linted: python3 tools/lint_prompt.py prompt.txt (the builder BANNED list). Props are
       named with their props_registry words, never paraphrased (fold 3: "glass bowl" drew it see-through).
    6. Composite: Gemini's redraw lines up pixel for pixel with the approved image, but it can drift things outside the
       change (fold 3: moustache went thin, watch strap went white). So only the changed region (old and new prop, plus
       anything it touches) is taken from the take and blended into the approved image; his face, watch and the rest stay
       the approved pixels. Check the seam at phone size.
    5. Ask for the full-size download (2x). Measure before any verdict: the prop size in px against the target, then
       tools/edit_finish.py (same box, so no CSS change), tools/flush_worktop.py, check/lineup.py, tools/stage.py.
       Only show Baz a take that measures right.

18. GAZE (moved out of MASTER 31 Dec: it was pasted into every prompt, white-queen example and all). When his eyes must
    look at something, the card names the one object and where it sits, and turns his face to it; never a pupil position alone.

19. HEIGHT BEHIND THE COUNTER (31 Dec, Baz): never sink him lower behind the counter to make room (for the nav buttons or anything else). Overlap with the nav buttons is fine; the counter and Bazza positions may be adjusted for every pose together at the end.
- Tracker stills (1 Jan, Baz): always rebuilt by tools/tracker_stills.py from the live app art (its own left, width and worktop offset on a 375 screen) and, for approved stills not live yet, from library/approved-scenes; never a hand-made crop.

- 1 Jan (Baz, #27 take 1): an agreed pose's defining move is the pose. The 29 Dec dance study for #27 lived only in a chat, so the 1 Jan rebuild changed his arms to make room for the tee print and take 1 lost the move. Now: every agreed pose's line in AGREED.md names its move and video plan and ends with 'MUST: phrase | phrase'; the builder fails any card whose pose text is missing a MUST phrase. Reference videos and frames go into library/reference-photos/<pose>/ the day they are shared. When something clashes with the move (a print, a prop), move the other thing, never the move.

- Hands (1 Jan, #27): never draw a hand from scratch for a guide; a drawn hand reads as a blade or floppy fingers and Gemini copies it. Take his own hand from an approved still in a similar shape, cut it out on its own fill and outline, turn, scale (about half his head) and set it (tools/hand_27_approved.py is the pattern).

- 2 Jan (Baz, #36): a few short forehead lines when his brows lift are fine and true to him (he has four himself). Never fail a take for them; only long, deep age lines on a resting face count as older.

- 2 Jan (Baz, #36): props match the app, not centimetres. The stage holds his head at one size; a prop recurring across poses (the jar, the float glass) is drawn at the size the live poses already show it, measured on screen with tools/prop_strip.py before a still goes in. At 375: float glass 39 css tall, 32 wide; jar body (rim to base) about 45 css tall, 43 wide (Feed). True-cm sizing made #36's jar and glass smaller than on the pages either side of it.

- 2 Jan prop audit. Measure a prop with tools/prop_measure.py (from a seed inside its fill, outline to outline, so hands and bodies never merge in) on the tracker stills (375 at 3x, his head at the stage size); tools/prop_audit.py draws the strips for the eye. Standards at 375, from the live poses that agree: Kilner jar 41 css wide (Feed 40.7, Rise 40.0, Day 1 41.7, Day 2 42.3); big bowl 77 to 87 css at its widest (and 1.38 x his head in stage.json); small bowl 38; Dutch oven 97 (Lid off); float glass 32 wide, 39 tall. Off the standard on 2 Jan: Night (s03) jar 26 (-36%, a video pose), Book (s22) jar 31 (-24%) and bowl 62 (-25%), Timer (s12) pot 72 (-25%); #36 take 5 jar 37 (-9%). Strip readings of bowls mislead (different shapes, different rows): Wipe, Paper and the small bowls measured fine. Fix with the RULES 17 paste-up method (tools/pasteup_rescale.py), one pose at a time, with Baz's OK.

## 19. THE FACE RULER (2 Jan)
- Size him by his face, never by his hair. tools/face_ruler.py: F = the geometric mean of moustache width (standard 24.3 css at 375) and brow top to moustache bottom (40.0 css). Leave out a measure something covers. Standard F 1.00, tolerance 6%.
- Why: hair-to-moustache (hm) swings with hair volume, a tipped head, a crouch or a lean. On 2 Jan the live faces ran 0.79 (#18) to 1.24 (#13). Corrected by F, every head in the line-up matches.
- Props: size every prop as its F=1 size times the F of the image it sits in. Never copy a prop's pixels from another page: that copies that page's error (it made the #36 glass match the Float page, where he is 19% big, and made the #22 props 22% too big for him).
- Props at F=1, css at 375: Kilner jar 39.5 wide (Feed, Rise, Day 1, Day 2 agree within 1); big bowl 81 (folds, salt, wipe 81 to 86); float glass 27; small bowl 38. Pot undecided (Timer 70, Lid off 83).
- #22 take 18 (props enlarged) failed for this reason. Take 17, the live art, is right; he is drawn 18% small on screen. The fix is the stage, not new art.
- LIVE 2 Jan (Baz: 'do it once and for all ... seamless, the only thing you react to is the fun of each scene'). F is the MEDIAN of three face measures: lens height (the steadiest: 6% from the other two), brow top to moustache bottom (9%), moustache width (11%). The old hair reading strayed 11%. check/stage.json keeps hm_hair and 'face'; hm = hm_hair x face. After the switch the live faces vary about 6% (was 10%). Readers fail on a tipped or lying head (Tea, Sleep, Night, Bite): read those by eye beside Feed, or rotate the still upright.
- Queued remakes found by the ruler (art, not stage): #26 Art critic (at true size his face runs off the right edge: new layout, him further in; held at its old size till then), Salt bowl 11% small and Peek bowl 23% small against his face, Timer pot 16% smaller than Lid off, #36 Party jar about 20% small.
- Things below the worktop (Baz 2 Jan): a big or deep prop such as the chess board may sit further down, so the title starts lower on that page. That is fine. Not a hard rule, but where possible props sit in a similar position.

## 20. ONE FRAME, ONE MOMENT (2 Jan, agreed with Baz)
- The lens for every frame and line: someone on a work call who has jumped out for two seconds, or has dough on their hands. They open the app, see the image, read the line, do it and get back. The image is part of the message: it has to tell them where they are.
- Audit with tools/pose_audit.py. On 2 Jan: #2 covered 8 moments, #1 6, #34 4, #8 4, and #4, #33, #25, #17 and #42 2 each.
- Three kinds of repeat, three answers:
  1. One frame standing for different moments (e.g. #8 for home, resting, not started and away). Always fix with a NEW IDEA. Queued, in priority order: #61 Writing on the lid (the resting page, opened most), #60 Plan on paper, #54 Levain watch, #57 Squelch, #56 The last scrapings, #59 Sitting on his hands, #65 Where did I put it?, #63 Pouring off the hooch, #66 Postcard.
  2. The same action on days in a row (making a starter). Fix with a VARIANT: keep the pose, change the angle, the expression or one prop detail, with the approved still as the base (RULES 17). Queued: #48, #49 and #50 (rise check and wait, days 6 to 8; #2 keeps day 5), #43 (day 3 wait, of #33), #44 and #45 (discard days 4 and 5, of #34; from day 8 the three take turns), #58 (second night, of #25).
  3. A routine that recurs weekly (the weekly feed, a loaf's first feed, the wake-up feed). Let it repeat: a signature tells you where you are. Dropped: #46, #47, #51 to #53, #55, #62, #64.
- #8 Bored with tea is for home ("Fancy a loaf?") only, once #60, #61 and #66 are in.
- Every new frame still needs a feeling (see #41, dropped because routine doesn't read).
