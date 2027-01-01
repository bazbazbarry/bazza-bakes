# #36 take 3 (1 Jan 23:05): RULES 17 edit method from take 2 (the crouch and gag landed). tools/pasteup_36_t2.py scales him and
# the horn by 0.82 about the counter so his head is 0.30 of the frame (take 2: 0.37) and slides the jar and glass in; tools/eyes_36_t2.py
# sets First bite's crescent eyes in place of take 2's wide eyes and fills the far lens white. Gemini redraws it clean.
CARD = dict(
 title='It floats: a party for the jar, blowing a party horn at it',
 redraw='36 Take 3 paste-up',
 pasteup=True,
 style_sheet=True,
 crouched=True,
 pasteup_what=("crouched behind the counter blowing a party horn at his jar, made smaller by hand to his usual size, with happy crescent "
               "eyes set in by hand", "everything: his size and place, the crouch, the tilt of his head, his hair, party hat, glasses, "
               "brows, crescent eyes, moustache, both hands (one gripping the counter edge, one holding the horn at his lips, the watch "
               "on that wrist), the party horn, the jar in its tiny matching hat, the glass with the starter floating at the top, and the "
               "framing", "Tidy the eyes so they are drawn in his usual bold line, with no faint marks left around them, and fill any part "
               "of a lens with white; change nothing else."),
 hair='everyday',
 props=['party_horn', 'jar_hat', 'float_glass'],
 held=['party_horn', 'jar_hat'],
 scene=("He has ducked right down behind the counter on the left of the picture, his chin just above the counter edge, exactly as in the "
        "paste-up, blowing {party_horn} straight across at the jar. On the counter to our right stands the master Kilner jar wearing "
        "{jar_hat}, a tiny matching hat to his own, and beside it {float_glass}, the party horn's fringe ending just short of the jar's "
        "hat, and the starter floating at the top of the water, all exactly as in the paste-up. Nothing else is on the counter."),
 right_arm=("His right arm (no watch, on our left) is exactly as in the paste-up: his hand grips the counter's front edge beside his "
            "chin, fingers curled over the edge."),
 left_arm=("His left arm (with the watch on its wrist, on our right) is exactly as in the paste-up: his hand holds the horn just past its "
           "mouthpiece at his lips, fingers wrapped round the tube, the watch on show. Both hands are the same size."),
 face='horn_glee',
 eyes_on='the jar in its tiny hat',
)
