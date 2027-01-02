# #36 take 5 (2 Jan 10:20): from the approved take 4; Baz: the glass and jar are smaller than on the float and Feed pages. tools/pasteup_36_t5.py
# scales the jar and hat 1.1 (Feed's jar width) and swaps in the live float glass at its float-page size; checked with tools/prop_strip.py.
# #36 take 4 (2 Jan): also lifted 160 px behind the counter (Baz 09:45: still low, but more chest, the frame less empty),
# tools/lift_36_t4.py, horn turned down to stay on the jar's hat.
#  RULES 17 from take 3 (size and happy eyes landed). tools/pasteup_36_t3.py shrinks the jar, its hat and the
# glass to true size against his head (take 3 drew them ~20% big) (his forehead lines stay: Baz likes them, he has four himself). Only the jar is
# attached as a prop (its KILNER lettering); the horn, hats and glass are copied from the paste-up, not resized from their sheets.
CARD = dict(
 title='It floats: a party for the jar, blowing a party horn at it',
 redraw='36 Take 5 paste-up',
 pasteup=True,
 style_sheet=True,
 crouched=True,
 crouch_chest=True,   # 2 Jan: raised so the top of his chest shows
 pasteup_what=("crouched behind the counter blowing a party horn at his jar, with the jar and its tiny hat made a little bigger by hand and the "
               "glass swapped by hand for his usual float-test glass, so both match the size they are drawn everywhere else", "everything: his size and place, the crouch, the tilt "
               "of his head, his hair, party hat, glasses, brows, happy crescent eyes, moustache, both hands (one gripping the counter "
               "edge, one holding the horn at his lips, the watch on that wrist), the party horn, the jar in its tiny matching hat, the "
               "glass with the starter floating at the top, and the framing", "Draw the jar and the glass exactly as big as they are in "
               "the paste-up, in his usual bold line, the glass the same tall straight tumbler with the starter floating at the top; "
               "change nothing else."),
 hair='everyday',
 props=['kilner'],
 held=[],
 scene=("He is crouched low behind the counter on the left of the picture, his chest showing above it and his chin about level with "
        "the top of the jar's tiny hat, exactly as in the paste-up, blowing his polka-dot party horn straight across at the jar. On the counter to our right stands {kilner} wearing its "
        "tiny matching hat, a party hat like his own, and beside it the plain glass of water with the starter floating at the top, the party horn's fringe "
        "ending just short of the jar's hat, all exactly as in the paste-up and at exactly the paste-up's sizes. Nothing else is on the counter."),
 right_arm=("His right arm (no watch, on our left) is exactly as in the paste-up: his hand grips the counter's front edge in front of "
            "his chest, fingers curled over the edge."),
 left_arm=("His left arm (with the watch on its wrist, on our right) is exactly as in the paste-up: his hand holds the horn just past its "
           "mouthpiece at his lips, fingers wrapped round the tube, the watch on show. Both hands are the same size."),
 face='horn_glee',
 eyes_on='the jar in its tiny hat',
)
