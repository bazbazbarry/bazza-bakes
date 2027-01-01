# #27 take 5: the paste-up (RULES 17). Take 4 is him in his own shirt; his right arm was moved by hand to the BRITs key frame
# (tools/pasteup_27.py) and Gemini redraws it clean, only tidying the joins.
CARD = dict(
 redraw='27 move paste-up',
 pasteup=True,
 pasteup_what=("in this scene, with his right arm moved by hand into the dance move", "his face, expression, glasses, moustache, hair, "
               "shirt, tie, both arms and hands, the spoon, the watch, the mirror ball and sparkles, the apron, the phone and AirPods case, "
               "and the framing", "Smooth out only the rough joins around his right shoulder, sleeve, elbow and forearm, where the arm was "
               "cut and moved, so it becomes one natural arm: the rolled sleeve on his upper arm angling down and out from his shoulder to his "
               "elbow, and his forearm rising almost straight up from the elbow to his hand beside his head. Fill the gaps in his sleeve and "
               "at his shoulder, and leave out any stray marks or leftover lines on the green."),
 title='A disco break while the lid is off, twirling a wooden spoon',   # no name in the title: it could end up written on the blank tee
 scale='Out to cool (him only)',
 true_scale=True,
 hair='everyday',
 stands_tall=True,   # he stands and sways, singing: the master's 'leaning in, never upright' would fight it
 # 1 Jan (Baz, after take 3): his own rolled-sleeve collared shirt, apron off, with the striped tie: his usual self, and the same white
 # shirt and striped tie as the BRITs performance the move comes from. The tee and its print are parked.
 outfit=("Tonight he has taken his apron off for a break: he wears his usual white collared shirt with the sleeves rolled up and no "
         "apron, its top button undone, and a slim tie with navy and white diagonal stripes, its knot loosened a little below his open "
         "collar, hanging down the middle of his chest as a tie normally does, at a slight angle to our right from his sway, never "
         "across his chest like a sash"),
 soft_build=True,
 props=['spoon', 'mirror_ball', 'phone'],
 held=['spoon'],
 scene=("He is behind the counter left of the middle, facing us, standing tall and square to us, his shoulders and arms exactly the width and lengths shown in the plan, and leaning a little to our left in his sway, as in the plan, "
        "lost in his own private disco. High above on our right hangs {mirror_ball} on a thin cord from the top edge of the frame, "
        "well clear of his hair, with a few small four-point sparkles around it. A small white AirPod sits in the ear we can see. "
        "On the counter on our left lies his apron, the same plain apron he always wears, just taken off and dropped in a soft, loose "
        "heap about 40 cm across, nearly twice as wide as his head is tall, its neck loop and ties trailing, lying flat inside the magenta strip. On the counter on our right lies {phone}, flat "
        "inside the magenta strip. Nothing else is on the counter."),
 right_arm=("His right arm (no watch, on our left) is in a cool, pared-back pop-star dance move, shaped like a V as in the plan: his upper "
            "arm angles down and out from his shoulder to his elbow, which sits out to our left at about the height of his chest, and his "
            "forearm angles back up and in, so his hand is up beside his head, between his ear and his jaw, a hand's width from his face. "
            "In his fingers he holds {spoon} upright, a third of the way up its handle, the bowl up in the air and leaning a little outwards, "
            "just about to twirl it round like a microphone; the spoon is out to the side, never at his mouth."),
 left_arm=("His left arm (with the watch on its wrist, on our right) is the other half of the move: the back of his hand rests on his "
           "hip, above his belt line and well above the counter, his wrist bent and his fingers pointing back, and his elbow out wide to "
           "our right, the watch showing on his wrist. He has only these two hands: one holding the spoon up out to the side, one on his hip, "
           "and no other hand anywhere. Both hands are the same size."),
 face='lost_in_music',
 eyes_on='nothing: his eyes are closed',
)
