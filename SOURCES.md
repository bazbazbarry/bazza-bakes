# Bazza art: where to pull from
Only pull from library/. Everything there is approved by Baz.
- library/character: head, model sheet, hair references
- library/approved-scenes: approved true-size stills (#16 to #19) and the live app poses (old loaf poses removed: superseded)
- library/props: approved prop sheets (loaf, thermometer, kitchen, rest, textured, new sheet, chess set, UFO lame)
_archive holds rejected takes, old-scale layouts, grey-shape comps and superseded stills. Never use it as a reference.

Build rules (29 Dec):
- Build every new pose as a paste-up from approved art: his body from an approved scene, props from the approved sheets or approved scenes. No grey-shape figures.
- Reuse the product's own props as the app describes them: the mixing bowl from the fold poses, the polka-dot shower cap from the peek pose (the mix step says "Shower cap on").
- Chopping board: the natural wood board with rounded corners (Textured sheet), as approved in First bite. Not the bamboo board.
- Watch on his left wrist. Check both hands match in size, the watch wrist, his scale against an approved scene, and every prop's physics before sending.

## Pre-send test (run on every take before Baz sees it)
Now enforced by tools/take_gate.py (31 Dec): it measures the head and will not log a verdict until every gate below is judged.
Point 1 updated 31 Dec: the approved stills measure 0.29 to 0.31, not 0.33 to 0.39.
1. Scale: head (hair to chin) 0.27 to 0.32 of frame height (approved stills 0.29 to 0.31); broad shoulders; matches the approved scene it came from.
2. Body comes from an approved scene. No grey-shape figures. Check he faces the way the base faces.
3. Watch on his left wrist, and the arm wearing it is the one the prompt names.
4. Hands: both the same size; five digits each; no tucked, doubled, floating or tipless fingers.
5. Face: a strong, specific, happy-leaning mood true to the moment (never startled, confused, tired or sad); eyes visibly on the thing he is dealing with; no gags (tongue out) unless asked.
6. Moustache true to the sheet; lenses white-filled.
7. Props from approved art only, at true size against his head; recurring props identical (bowl + polka-dot shower cap from #21, wooden rounded board, his conical sprayer, Printworks chess set, hero loaf).
8. Perspective: everything on the counter shares the counter's slight high angle; bases level and wholly on the counter; covers follow their rim.
9. Physics: things held are really held; nothing balances on fingertips or floats; how a real person would do it.
10. Clutter: only what tells the moment, with clear space round him.
11. Rest frame for the video (the calm beat before the action).
12. No line along the counter top (strip in post); no lettering by Gemini (Claude sets type).
13. Stance differs from the neighbouring poses in sequence.


LIMBS FIRST (31 Dec, Baz): before any other gate, trace each arm from its shoulder to its hand. It must join the body at a real shoulder and bend only at the elbow and wrist. Then ask of every prop why it is there and whether it is grounded. Mood, face and scale come after.
