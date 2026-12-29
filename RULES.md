# Bazza pose builds: the rules sheet

Read this whole sheet before touching any pose. It is the source of truth.
It sits above anything remembered or summarised from an earlier chat.

## 1. Gates (stop if any one fails)
1. **Agreed layouts are final.** If a pose has a file in `layouts/`, that layout IS the composition.
   - Never redraw, re-composite, re-scale or "tidy" it.
   - Never swap in a different base body.
   - Take the scene's position, scale and props from it as drawn: the jar fills the fridge (#03), the double pillow (#25), the chess angle, game and side pieces (#24).
   - When writing the Gemini prompt, describe what the layout shows. Do not reinterpret it.
2. **No layout? Ask first.** If a pose has no agreed layout, tell Baz before making one. Never assume one is missing: list `layouts/` first.
3. **Approved art only.** Pull from `library/` (see SOURCES.md). Never from rejected takes, old prompts or archive folders.
4. **One pose at a time, one Gemini take at a time.** The Gemini image quota is small.
5. **Show only what passes.**
   - Send the title and the raw Gemini image. No other text.
   - Don't push anything live.
   - Update the pose tracker after each confirmed image.
6. **Don't undo agreed work.** Anything Baz has approved or agreed (an image, a layout, a prop, a scale) stays as it is unless he asks for a change.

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

Still to make (one Gemini take each, then add to a sheet):
- White J-cloth, for wiping the counter
- His butter dish: the Labour and Wait glass butter dish, 17 x 10 x 7 cm, clear ribbed glass (photos in reference-photos). Drawn his way: the shallow flat tray is the base with the butter on it, the deeper ribbed half goes over the top as the cover. Draw it closed and open (cover lifted).
- His eye mask: the old British Airways White Company mask (photos in reference-photos). A plain soft oval with a gentle dip over the nose, a narrow bound edge with a stitch line just inside it, a flat black ribbed elastic band across the back, a small white label tab on one side. In line art: white-filled front, navy bound edge and stitch line, navy band. Never the airline-goggle shape with padded eye cups. (The navy mask on the old rest sheet was wrong and is deleted.)
- TempPro thermometer on its own (it is currently only drawn inside the loaf props)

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
- #22: the book is the navy hardback with the white label (the layout's green was a placeholder).
- #24: the Printworks set and its navy and white board (the layout's brown squares were a placeholder).
- #25: the white clock from Final props 2 (the layout's black clock was a placeholder). The waffle throw is folded under him.
- #27: the striped tea towel from Final props 2 (the layout's beige towel was a placeholder).
- #23: the flat-top flour bag.
