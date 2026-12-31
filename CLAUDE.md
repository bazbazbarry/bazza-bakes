# Working on Bazza Bakes

Baz is a creative director. Precision and system thinking are expected on every page, every time, not only the page he mentions.

## Before you change a page
- Treat it as the next page after the one the person has just come from. Same edge, same title size, same place on the screen, same button.
- Read THE SYSTEM: the last `<style id="system">` block in `index.html`. It holds the type scale, edges, spacing, buttons, arrows and rule colour. Use it. If something new is needed, change the system, not one page.
- Test each page with this in mind: messy hands, short on time, just stepped out of a call. Say only what is needed right now. One tomato button.

## Rules that are easy to break
- The red dot means "the app needs you" and only sits with: Do this now, Take a look, Quick question. Nothing to do means no dot.
- Any time shown for a loaf is when it is ready to eat: out of the oven plus 3 hours (`fmtE`, `EAT`). Never show the oven time as the finish.
- Nothing is ever promised that needs someone up between 22:00 and 07:00.
- The starter's record is worked out from what really happened (`reconcile`). Never write a feed to it directly.
- After mixing, feeding what's left in the jar is its own page (`leftFor`). It gives way when the salt is due.
- Making a starter: ask how much it grew when the next feed is due, never straight after feeding.
- No pop-ups to confirm things. No em dashes.
- Lines break where the sentence breaks. Check the longest real wording, and the smallest phone.

## Before you push
Every change: run `node --check` on the scripts and screenshot each page you changed at 375 wide. Look at the pictures.

The full check takes about ten minutes, so ask Baz before running it, and suggest it only at significant points: a new page or flow, a change to THE SYSTEM, or a batch of changes across many pages. Don't run it for art swaps or small copy changes.
    python3 check/check.py
It opens every page and sheet at 375, 393 and 430 wide and measures them against the system. When it runs, it must pass. Then look at the pictures in `check/out`: the check finds what is wrong, not what is ugly.
A new page or state goes in `check/states.py` in the same change.

Any Bazza art change (a new pose, a new image, a resize): one kitchen, one Bazza.
    python3 check/lineup.py && python3 tools/stage.py --check && python3 tools/flush_worktop.py --check
His head (hair to the bottom of the moustache) is 69 px on a 375 screen in every pose, the big bowl 1.38 times that, and his body
ends on the worktop line with no stroke of its own. Measure a new image into `check/stage.json` before it goes in. Needs Python with playwright, numpy and pillow.

Pushing to `main` puts it live (Vercel).
