# #22 prop fix (2 Jan prop audit, Baz: 'big ones first'): the approved still with the bowl scaled 1.25 (to the 1.38-head bowl
# standard) and the jar 1.24 (to the jar the other live poses draw), tools/pasteup_rescale.py. Gemini only redraws it clean.
# The bowl is copied from the paste-up, not its sheet (take 3 of #36: a prop sheet attached to a paste-up got resized).
CARD = dict(
 title='Reading a self-help book while the dough rests, eyeing his starter',
 redraw='22 Props to the app standard',
 pasteup=True,
 style_sheet=True,
 pasteup_what=("exactly as approved, with only the polka-dot bowl and the jar made bigger by hand so they match the size they are drawn "
               "everywhere else, and the book label and the jar tape left blank", "everything: his size and place, his lean, his face, glasses, brows, moustache and hair, both arms and "
               "hands, the watch, the open book, the jar with its tape, the polka-dot bowl and the framing", "Draw the bowl and the jar "
               "exactly as big as they are in the paste-up, in his usual bold line, tidy any faint marks round them, and change nothing else."),
 hair='everyday',
 props=['book', 'kilner_tape'],
 held=['book'],
 scene=("He stands behind the counter a little right of the middle, bent forward and leaning in towards his starter, exactly as in the "
        "paste-up. He has been reading {book} about mother issues and has just looked up over the top of his glasses at his starter, "
        "{kilner_tape}, standing on the counter on our left, its lid clipped shut, its masking tape facing us, blank, with nothing written on it. The book's label is blank too. On the far left stands the "
        "polka-dot capped bowl. Both are exactly the size they are in the paste-up."),
 right_arm=("His right arm (no watch) is exactly as in the paste-up: low by his side on our left, his right hand holding the bottom of the "
            "open book at the counter's edge."),
 left_arm=("His left arm (with the watch on its wrist) is exactly as in the paste-up: raised on our right, his left hand pinching the "
           "outer corner of his glasses frame, pulling them down his nose, the watch showing."),
 face='lean_peer',
 eyes_on='the starter jar on our left',
)
