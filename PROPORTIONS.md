# His body proportions (30 Dec)

The head model sheet shows heads and shoulders only, so nothing approved set his body: Gemini invented it on every take, and freehand grey
wireframes fed it the wrong shapes (#24 take 2: bodybuilder shoulders, huge raised arm, short forearm). Measured from the approved stills
(Wiping the counter, Is it done, Reading a therapy book), in head heights (top of hair to chin = 1 head, 23 cm):

| part | heads |
|---|---|
| shoulders, outside edge to edge | 1.35 |
| chest width / depth | 1.15 / 0.6 |
| upper arm, shoulder to elbow | 1.0 |
| forearm, elbow to wrist | 0.95 |
| hand, wrist to fingertip | 0.5 |
| chin to waist | 1.5 |

Rules: the body sheet (once Baz approves it) is attached on every pose. Every wireframe is posed from these lengths (tools/rig.py),
never drawn freehand.

## 31 Dec: under test, the Middle set (Baz asked: would his arms clear his head?)
The table above was measured from the approved stills, which are themselves big-headed and short-armed (whole arm about 2.45 heads;
a real man about 3.3). Baz is testing the Middle set, now rig.P (the old set is rig.P_STILLS):
shoulders 1.7, chest 1.4 / 0.75, upper arm 1.2, forearm 1.05, hand 0.6, chin to waist 1.95 (arm about 2.85 heads).
The counter stays at his waist. On an upright pose, top of hair to counter is about 2.95 heads, so his head is about 0.28 of the
frame height (was 0.34) with the counter top at y 925 of 1080. Leaning poses can stay a little bigger.
Test: body sheet take 3, then a fresh rerun of #22 (Reading a therapy book) from a rig wireframe at this set.

## 31 Dec 06:31: decision, A. The approved proportions above are his standard (rig.P = P_STILLS)
Baz chose to keep the approved stills as they are and build every new pose from the same measured proportions, so he is one
consistent character. The Middle test (#22m takes 1 and 2) failed: each take fixed one thing and broke another. Learned:
- Gemini pulls his head back to the size it knows from the approved art (about 20% bigger than a Middle plan). With plans drawn at
  the approved proportions there is nothing to fight, so no head compensation is needed.
- A forward lean over the counter must not be drawn as a short torso: Gemini reads it as a short man sitting low, the counter at
  his chest. Keep the full chin-to-waist length and show the lean with the head and shoulders forward, as in the approved #22 plan.
- The real failures (#24 take 2 bodybuilder arms) came from freehand wireframes. Every wireframe is posed on tools/rig.py.
- Never use cards/22m.py, the Middle test layout or the body sheet takes: test material only.
