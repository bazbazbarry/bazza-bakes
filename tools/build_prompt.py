#!/usr/bin/env python3
"""Build a Gemini prompt and its numbered attachments for one pose, then lint it.

    python3 tools/build_prompt.py 21        # reads cards/21.py, writes build/21/

Never hand-write or hand-edit a pose prompt. Change the card, the master block,
the prop registry or the expression library, then rebuild. The build fails
loudly if the prompt contradicts itself or the rules.
"""
import sys, os, re, importlib.util, shutil
from PIL import Image
import numpy as np
from scipy import ndimage as ndi

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KIT, 'tools'))
from props_registry import REG

ORD = ['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth']
HAIR = {'everyday':'4 Everyday hair.png','bed':'4 Bed hair.png','wild':'4 Wild hair.png','frazzled':'4 Frazzled hair.png'}
SCALE = {k: f'{k}.jpeg' for k in ['Is it done','Out to cool','Cool enough to cut','First bite']}
SCALE['Out to cool (him only)'] = 'Out to cool (him only).jpeg'   # 1 Jan: the loaf and rack painted out; #31 take 1 copied the loaf in as its dough
# Hair in each size still. Gemini copies hair from it (#22 take 1), so it must match the pose's hair.
SCALE_HAIR = {'Is it done':'everyday','Out to cool':'everyday','Cool enough to cut':'everyday','First bite':'wild','Out to cool (him only)':'everyday'}

# Tested wording first (see LESSONS.md). {target} = what his eyes are on.
FACE = {
 'beaming': ("beaming, really pleased with himself: a big, warm grin with his cheeks pushed up, his eyes squeezed into happy, "
             "smiling crescents that look at {target}, with short crow's feet at their outer corners. His eyebrows are relaxed and "
             "lifted a little at their outer ends; they never rise or pinch together in the middle, and there are no worry lines on "
             "his forehead. Never sad, worried, wistful, wide-eyed, surprised or confused, and never looking at us"),
 'absorbed': ("absorbed and keen, quietly delighted by what he is reading: a small, eager closed-lip smile with the corners "
              "lifted, his eyes open, round and bright behind the glasses with the dot pupils on {target}, his upper eyelids never "
              "drooping or half-closed, his eyebrows relaxed and lifted a little at their outer ends, never raised or pinched in the middle, no worry lines. "
              "Never sleepy, smug, bored, sad or looking at us"),
 # 'studious' failed on #22 take 5 (lips pressed read as worried): don't use without rewording.
 'studious': ("very earnest and studious, keen to look clever, as if reading something deeply profound: his lips pressed together "
              "in a thoughtful line under the moustache, his eyes open and intent on {target} behind the glasses, his upper eyelids "
              "never drooping, his eyebrows relaxed and lifted a little at their outer ends, never raised or pinched in the middle, "
              "no worry lines. Never sleepy, sad, worried, smug or looking at us"),
 'appraising': ("a posh, schoolmasterly look of appraisal, suspicious but amused: his glasses slid a little way down his nose so his "
               "eyes peer over the top of the frames at {target}, his eyes open and bright with the dot pupils on {target}, one "
               "eyebrow lifted a little higher than the other, his chin tucked down a touch, and a small knowing purse of the lips "
               "under the moustache. Never cross, worried, sad or looking at us"),
 'sceptical': ("a curious, sceptical 'hmm, is that what you're up to?': his lips pushed to one side under the moustache in a "
              "wry half-smile, one eyebrow lifted a little higher than the other, his chin tucked down a touch, his eyes open and "
              "bright with the dot pupils on {target}. Curious and amused, never worried, sad, cross or looking at us"),
 # Fresh build from the lean wireframe (#22 take 17)
 # #23 take 2 (Baz OK): smug gym regular admiring his curl
 # #23 piano break: serenading the bowl
 # #23 rise portrait: a deadly serious photographer
 # #24 take 2: deep in the game (Baz: does he look invested?)
 'art_critic': ("a pompous, rubber-faced gallery expert, Mr Bean levels of comic seriousness: his head tipped back and to one side, "
                "his chin pushed right up, his far eye screwed tightly shut, his open eye narrowed and sighting along the pencil at "
                "the sketch, the eyebrow over it cocked high, his lips pushed out into a small, tight, judging pout under a level, "
                "straight moustache: utterly, absurdly solemn about one pencil circle. Never smiling, sad, worried or looking at us"),
 'putt_squint': ("deadly serious and over-committed, like a golfer reading a putt: his face turned to our left along the board; his "
                 "near eye squeezed into a squint as he lines the knight up against its square, his far eye wide open and fixed on the "
                 "board past it, both eyes drawn, never closed; his brows pulled low into a fierce frown of concentration; his lips pushed "
                 "forward in a tight, pained grimace under a level, straight moustache: this game is far harder than he expected. His open "
                 "eye looks along the board to our left, its pupil in the corner nearest the board, never towards us or away from the board. "
                 "Absurdly intense and struggling, beaten by himself, never sad, worried or looking at us"),
 'chess_focused': ("fierce, comic concentration, a man taking on a worthy opponent and losing to himself: his whole face turned down "
                   "towards {target} so his nose points at it; his brows pulled low and close together in hard focus; his eyes narrowed "
                   "and locked on it from under them; his jaw set and his lips pressed tight under a level, straight moustache. Intense, "
                   "determined and wholehearted, desperate to get this move right, never sad, worried, droopy-browed or looking at us"),
   # 31 Dec (Baz, #24 take 10): 'nervous' with brows drawn up in the middle read as sad; he wants pensive, struggling, focused, wanting to win
 'chess_nervous': ("nervously studying the move, holding his breath: his whole face turned down towards {target} so his nose points at it "
                   "and we see a little more of the top of his head, his eyes open, the pupils low in his eyes, looking down at it; his eyebrows lifted and drawn up a little in the middle, never frowning or drawn down; his lips pressed "
                   "together in a tight, held-breath 'hmm', his moustache level and straight. Tense, careful and a little comic, as if one wrong "
                   "move will ruin everything, never sad, cross or looking at us"),   # take 6 (Baz: nervously leaning over and bracing)
 'chess_invested': ("utterly absorbed in the game: his head bowed towards the board, his pupils low in his eyes, looking down at "
                    "{target}; his eyebrows raised in curiosity, one a little higher than the other, never frowning or drawn together; his lips "
                    "pressed together in a long, thoughtful 'hmm', his moustache level and straight. Deep in thought, struggling a little with the move but enjoying it, never "
                    "worried, sad, cross or looking at us"),   # take 4: 'lips pursed to one side' drooped the moustache, 'one eyebrow raised' came out as a frown
 'photographer': ("completely serious about his shoot: his near eye pressed to the back of the camera, his other eye squeezed tight shut "
                  "with that eyebrow pulled down over it, the near eyebrow lifted, and the tip of his tongue poking out under his moustache "
                  "in concentration, his head turned towards {target}. Focused and pleased with himself, never cross, sad or looking at us"),
 'serenade': ("tender and theatrical, a concert pianist serenading his audience of one: his head tilted towards {target}, his eyes "
              "on it, both eyebrows lifted high and soft, a gentle, adoring smile under his moustache. Lost in the music, never "
              "sad, sleepy, eyes closed or looking at us"),
 'gym_smug': ("the smug, delighted face of a gym regular admiring his own curl: chin up, his head turned to {target}, his eyes on it, "
              "one eyebrow cocked higher than the other, a big cheeky grin pushing his cheeks up. Proud and pleased with himself, never "
              "strained, gritted or looking at us"),
 'lean_peer': ("the knowing, sceptical look of a headmistress peering over her glasses, as he leans in: his head lowered and tipped towards "
               "{target}, his face turned towards it, his glasses pulled down to the end of his nose so the top bar of the frames sits below "
               "his pupils, and both pupils in the lower corners of his eyes nearest it, looking over the top of the frames, never through "
               "the lenses; both eyebrows lifted. 'Hmm, is that what you're up to?' Amused and suspicious, never worried, sad, cross or "
               "looking at us. It must be obvious at a glance that he is looking at the Kilner jar, not at the book and not at the polka-dot bowl"),
 # Redraw: hinge at the hips to look down at something low on the counter (#22 take 14, Baz: exaggerate the look over the top)
 'hinge_down_to': ("the same brows, glasses, moustache and mouth as in the approved drawing; his head tips well down and turns a little to our left, "
                   "so his face points down at {target}; his glasses sit low on his nose and both pupils are pushed into the lower corners of his "
                   "eyes on our left, peering down over the top of his glasses at it, both eyebrows lifted. It must be obvious at a glance that he is "
                   "staring down at the Kilner jar on the counter, not at the book and not across at the polka-dot bowl"),
 # Redraw: head tips down to look at something low on the counter (#22 take 13: eyes alone read as looking level, at the bowl)
 'head_down_to': ("the same brows, glasses, moustache and mouth as in the approved drawing, but his head leans forward and tips down, "
                  "chin dropping towards his chest and turned a little to our left, so his face points down at {target}; his glasses sit "
                  "low on his nose and both pupils are pushed into the lower corners of his eyes on our left, looking down over the top "
                  "of his glasses at it. It must be obvious he is looking down at the jar on the counter, not at the book and not across at the bowl"),
 # Redraw of one feature: everything as the still except where his eyes look (#22 take 12, 30 Dec)
 'eyes_only': ("exactly as in the approved drawing, with the same brows, glasses, moustache, mouth and head angle, except his eyes: "
               "both pupils moved hard into the lower corners of his eyes nearest {target}, so it is obvious he is looking sideways and down "
               "at it, over the top of his glasses and not at the book. Both eyes look the same way"),
 'over_glasses': ("the knowing, sceptical look of a headmistress peering over her glasses: his head turned and tipped down towards "
              "{target}, his glasses pulled down to the end of his nose so the top bar of the frames sits below his pupils and his "
              "eyes look clearly over the top of the frames, not through the lenses; both pupils pushed into the corners of his eyes "
              "nearest {target}, so it is obvious he is looking at it and not at the book; both eyebrows lifted. 'Hmm, is that what "
              "you're up to?' Amused and suspicious, never worried, sad, cross or looking at us"),
 'proud': ("puffed-up and proud: chin up, a big cheeky grin, cheeks pushed up, his eyes on {target}, squeezed into happy, smiling crescents (never sleepy half-lids), "
           "his eyebrows lifted at the outer ends, never pinched in the middle. Never strained, sad or looking at us"),
 'stumped': ("happily stumped: lips pursed to one side under the moustache in a puzzled half-smile, one eyebrow lifted higher than "
             "the other, his eyes fixed on {target}. Amused, never worried, sad or cross, and never looking at us"),
 'blissful': ("blissful: his eyes gently closed as happy curved lines, a big open-mouthed smile as if singing along, his eyebrows "
              "lifted and relaxed, never pinched in the middle. Never sad, pained or looking at us"),
 'groove_face': ("deep in the groove, the cheeky, pleased 'this is my song' face people pull when the beat really hits: his eyes "
                 "squeezed shut, his brows (short, thick and gently arched, as in his approved drawings) low and pinched down in the middle (never raised in the middle, never straight bars), his nose scrunched, his lips "
                 "pushed forward in a little pout under his moustache, which stays exactly as in the first attached image, flat and straight "
                 "with square ends, never drooping at the corners, and his chin tucked down a little towards the spoon side. Cool, smug and "
                 "fully committed, never sad, worried, pained, angry or looking at us"),
 'lost_in_music': ("lost in the music, cool and pleased with himself: his eyes gently closed as happy curved lines, a relaxed, "
                   "closed-mouth smile under his moustache, his chin lifted a little and his head tipped with his sway. Never "
                   "singing, sad, pained or looking at us"),
 'job_done': ("a proud parent at the school gate, Mr Bean levels of comic pride: his chin lifted, his head tipped a little to one side, "
             "a big, closed-mouth beam with his cheeks pushed right up, his eyes crinkled into happy crescents on {target}, his "
             "eyebrows high and level, giving it a small approving nod. Never sad, sleepy, worried or looking at us"),
 'out_cold': ("out cold, Mr Bean levels of blissful sleep: his face slack and blissful, his squashed cheek pushing that side of his face up, his mouth open in a small round snore under his level moustache, his eyebrows relaxed and high above the mask. Never frowning or sad"),
 'spy_peek': ("a hopeless secret agent, Mr Bean levels of deadpan: his face perfectly still and serious, his eyebrows raised high, one cocked higher than the other, his eyes slid hard to the corners towards {target} while his head stays facing the paper, peering over its top edge, his mouth hidden behind the paper. Never smiling at us, never worried"),
 'asleep': ("contentedly asleep: his face relaxed under the eye mask, a small happy smile, cheeks soft. Never frowning or sad"),
 # #36 (1 Jan): the party horn for the jar's first float
 'party_blow': ("Mr Bean levels of comic glee, a jazz trumpeter giving it everything: his cheeks blown out huge and perfectly round, "
                "like two balloons, as he blows the horn, his lips pursed tight around its mouthpiece under his moustache, which stays "
                "flat and straight with square ends; his eyebrows shot right up high in delight; his eyes open, bright and gleeful, "
                "crinkled a little at the corners by the puffed cheeks, the dot pupils fixed on {target}. His face stays young, a few "
                "short forehead lines from his lifted brows at most. Never startled, nervous, polite, sad, worried or looking at us"),
 # #36 take 3 (1 Jan): the crescent eyes pasted in from First bite; cheeks asked again, eyes carry the glee if they don't puff
 'horn_glee': ("Mr Bean levels of comic glee, a kid blowing a party horn at his own birthday: his eyes squeezed into happy, smiling "
               "crescents with short crow's feet at their outer corners, exactly as in the paste-up; his eyebrows lifted high; his cheeks "
               "puffed out round as he blows; his lips pursed round the mouthpiece under his moustache, which stays flat and straight "
               "with square ends; his lifted brows put a few short lines across his forehead. Never startled, "
               "wide-eyed, sad, worried or looking at us"),
 'nosy': ("cosy and nosy: a sly, pleased half-smile, his eyebrows lifted at the outer ends, his eyes peering at {target}. Never sad, "
          "worried or looking at us"),
}

BANNED = [
    (r'eyebrows lifted in the middle', 'brows lifted in the middle read as worry, not affection (#03 take 1)'),
    (r'glass (mixing )?bowl|clear glass look|big glass bowl', 'the mixing bowl is drawn plain solid white (props_registry): "glass" makes Gemini draw it see-through (fold 3, 31 Dec)'),
 (r'pursed to one side', 'lips pursed to one side: drooped the moustache (#24 takes 3 and 5)'),
 (r'very bottom of his eyes', 'pupils at the very bottom: Gemini left his eyes blank (#24 take 7)'),
 (r'\btongue\b', 'tongue out: rejected by Baz twice (19:03 and 22:47 on 30 Dec); SOURCES 5 says no gags unless asked'),

 (r'[\u2014\u2013]', 'em or en dash'),
 (r'motion (stroke|line)s?(?!;)', 'motion strokes in a pose (the master block bans motion lines)'),
 (r'(copy|match)[^.]{0,40}(its|the layout\'?s?) size', 'copying his size from the layout'),
]

def rel(cm):
    """Size relative to his head (23 cm hair to chin): Gemini reads cm loosely but follows comparisons to his head (#22 take 7)."""
    m = re.match(r'(?:about )?(\d+(?:\.\d+)?) cm (tall|wide|long)', cm)
    if not m: return ''
    r = float(m.group(1)) / 23
    word = {'tall': 'tall', 'wide': 'wide', 'long': 'long'}[m.group(2)]
    if 0.9 <= r <= 1.1: return ', about the height of his head' if word == 'tall' else f', about as {word} as his head is tall'
    return f', about {r:.1f} times the height of his head, {"smaller" if r < 1 else "bigger"} than his head'

def items(sheet):
    a = np.asarray(Image.open(os.path.join(KIT, 'library/props', sheet + '.jpg')).convert('RGB')).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = (g - np.maximum(r, b)) > 40
    mag = (r > 110) & (b > 110) & (g < 205) & ((r - g) > 25)
    m = ndi.binary_opening(~green & ~mag, iterations=2)
    lab, k = ndi.label(ndi.binary_dilation(m, iterations=25))
    sz = ndi.sum(m, lab, range(1, k + 1))
    bx = [s for s, z in zip(ndi.find_objects(lab), sz) if z > 1500]
    bx = sorted(bx, key=lambda s: (round(s[0].stop / 300), s[1].start))
    return [(s[1].start, s[0].start, s[1].stop, s[0].stop) for s in bx]

def prop_image(key):
    p = REG[key]
    if 'file' in p:
        im = Image.open(os.path.join(KIT, 'library/props', p['file'])).convert('RGBA')
        bg = Image.new('RGBA', im.size, (0, 255, 0, 255)); bg.alpha_composite(im); return bg.convert('RGB')
    sheet = Image.open(os.path.join(KIT, 'library/props', p['sheet'] + '.jpg')).convert('RGB')
    bx = items(p['sheet']); crops = []
    for i in p['items']:
        x0, y0, x1, y1 = bx[i]; crops.append(sheet.crop((max(0, x0 - 20), max(0, y0 - 20), x1 + 20, y1 + 20)))
    W = sum(c.width for c in crops) + 40 * (len(crops) - 1); H = max(c.height for c in crops)
    out = Image.new('RGB', (W, H), (0, 255, 0)); x = 0
    for c in crops: out.paste(c, (x, H - c.height)); x += c.width + 40
    return out

def save(im, path, mx=1600):
    im = im.convert('RGB'); im.thumbnail((mx, mx)); im.save(path, quality=88)

def build(pose):
    spec = importlib.util.spec_from_file_location('card', os.path.join(KIT, 'cards', f'{pose}.py'))
    card = importlib.util.module_from_spec(spec); spec.loader.exec_module(card); C = card.CARD
    errs = []
    need = ['title', 'hair', 'props', 'scene', 'right_arm', 'left_arm', 'face', 'eyes_on'] + ([] if C.get('redraw') else ['layout'])
    if not C.get('redraw') and 'scale' not in C: errs.append('card is missing scale (set scale=None only with true_scale=True)')
    if C.get('scale') is None and not C.get('redraw') and not C.get('true_scale'): errs.append('scale=None needs a true_scale layout')
    for f in need:
        if f not in C: errs.append(f'card is missing {f}')
    # 31 Dec #26 take 1 (Baz: 'feeling unique per frame'): a shared face reads as the same stock grin. Each pose owns its face.
    import glob, re as _re
    for f in glob.glob(os.path.join(KIT, 'cards', '*.py')):
        other = os.path.basename(f)[:-3]
        if other in (str(pose),) or 'REJECTED' in open(f).read()[:400]: continue
        if _re.match(r'\d+', other) and _re.match(r'\d+', str(pose)) and _re.match(r'\d+', other).group(0) == _re.match(r'\d+', str(pose)).group(0): continue   # variants of the same pose (27, 27p)
        m = _re.search(r"face\s*=\s*'([^']+)'", open(f).read())
        if m and m.group(1) == C.get('face'): errs.append(f"face '{C.get('face')}' is already used by card {other}: give this pose its own face (unique per frame)")
    if errs: sys.exit('\n'.join(errs))
    out = os.path.join(KIT, 'build', str(pose)); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    att = [('Character head', Image.open(os.path.join(KIT, 'library/character/1 Character head front.png'))),
           ('Model sheet', Image.open(os.path.join(KIT, 'library/character/2 Model sheet clean.jpg'))),
           (('Paste-up' if C.get('pasteup') else 'Approved still' if C.get('redraw') else 'Layout'),
            Image.open(os.path.join(KIT, 'library/pasteups' if C.get('pasteup') else 'library/approved-scenes', C['redraw'] + '.jpeg')) if C.get('redraw')
            else Image.open(os.path.join(KIT, 'layouts', C['layout'] + '.png'))),
           (f"{C['hair'].capitalize()} hair", Image.open(os.path.join(KIT, 'library/character', HAIR[C['hair']]))),
           ] + ([] if (C.get('redraw') or C.get('scale') is None) else [('His size', Image.open(os.path.join(KIT, 'library/approved-scenes/normalised', SCALE[C['scale']])))])
    # 31 Dec (Baz, #24 takes 5 and 6): with no approved still attached, his face drifted gaunt, long and older. Poses without a size
    # still carry a style sheet of his head and shoulders cut from approved stills (no poses, props or lettering in it).
    style_slot = None
    if (not C.get('redraw') and C.get('scale') is None) or C.get('style_sheet'):   # style_sheet: 1 Jan, #27 (his look held on a new pose)
        style_slot = len(att); att.append(('Style', Image.open(os.path.join(KIT, 'library/character/Style approved.jpg'))))
    slot = {}
    for k in C['props']:
        if k not in REG: errs.append(f'prop {k} is not in the registry'); continue
        slot[k] = len(att); att.append((k.replace('_', ' ').capitalize(), prop_image(k)))
    # 1 Jan (#27, Baz): an anatomy study of the move, for the shape of the body and the hand Gemini could not get from words or guides
    study_slot = None
    if C.get('pose_study'):
        study_slot = len(att); att.append(('Pose study', Image.open(os.path.join(KIT, C['pose_study']))))
    if errs: sys.exit('\n'.join(errs))
    master = open(os.path.join(KIT, 'prompts/MASTER.txt')).read().strip()
    if C.get('redraw') and C.get('pasteup'):
        # Body moves can't be asked for in words in a redraw (#22 take 14: 'hinge forward' left him upright and shrank the book).
        # The move is made by hand on the approved still as a rough paste-up, and Gemini redraws it clean.
        what = C.get('pasteup_what', ("with his upper body tilted forward by hand", "his lean, head angle, face, glasses, moustache, the book, "
                   "both arms and hands, watch, hair, props and framing", "Smooth out the rough joins at his waist and apron so his body bends "
                   "naturally forward at the hips behind the counter."))
        lp = (f"Paste-up: the {ORD[2]} attached image is a rough paste-up of this exact scene, made from a drawing of him {what[0]}. "
              f"Redraw it as one clean, finished drawing, copying exactly {what[1]}, all at the same size and place. {what[2]}")
        if study_slot is not None:
            lp += (f"\n\nPose study: the {ORD[study_slot]} attached image is an anatomy study of this dance move, drawn from another man, "
                   "unclothed, in sepia pencil. Use it only for the shape of the move: the lean of his body, his hips pushed out, the tilt "
                   "of his head, and above all his left arm, wrist and hand, shown large on its right. Never copy its style, face, hair, "
                   "microphone, muscles, shading or lack of clothes: he stays exactly as described here, fully dressed, in his own flat navy line.")
        master = master.replace('{LAYOUT_PARA}', lp).format(HEAD=ORD[0], SHEET=ORD[1], HAIR=ORD[3], SCALE=ORD[2])
    elif C.get('redraw'):
        lp = (f"Redraw: the {ORD[2]} attached image is an approved drawing of this exact scene. Redraw it exactly, line for line: the "
              "same body, pose, both arms and hands, watch, face, expression, hair, glasses, moustache, props and framing, all at exactly "
              "the same size and place. Change only what the pose below says to change.")
        master = master.replace('{LAYOUT_PARA}', lp).format(HEAD=ORD[0], SHEET=ORD[1], HAIR=ORD[3], SCALE=ORD[2])
    else:
        if C.get('true_scale'):
            # Layouts drawn at true scale (head placeholder 0.34 of the frame, props sized from it): #22 take 8 showed Gemini
            # copies prop sizes from the layout in pixels while drawing him at the approved still's size.
            lp = (f"Layout: the {ORD[2]} attached image is the agreed plan for this scene, drawn at true size. Copy from it where he "
                  "stands, which way he faces, how he leans, where each prop sits and how big everything is: his head and every prop "
                  "are drawn at their real sizes against each other. Its grey shapes only mark him; never draw grey shapes.")
        else:
            lp = (f"Layout: the {ORD[2]} attached image is the agreed plan for this scene. Copy from it where he stands, which way he faces, "
                  "how he leans and where each prop sits, left to right. Its grey shapes are only placeholders that mark his position; they "
                  "are drawn smaller than he really is, so never copy his size from them, and never draw grey shapes.")
        if C.get('layout_study'):
            # 1 Jan (#27, Baz): the pose is an anatomy study of the move, placed in the scene. Copy the pose only.
            lp = (f"Layout: the {ORD[2]} attached image is the agreed plan for this scene: an anatomy study of the exact dance move, drawn "
                  "from another man, unclothed, in sepia pencil, placed where he stands, with the props already where they go. Copy his pose "
                  "from it exactly: the lean of his whole body, his hips pushed out, the tilt of his head, both arms, both wrists and both "
                  "hands, and where each sits against his body. Never copy its style, face, hair, muscles, shading, proportions, size or "
                  "lack of clothes: he keeps his own face, build and clothes as described here, in his own flat navy line.")
        if C.get('scale') is None:
            # No size still (none exists with this pose's hair): the true-scale layout carries his size (#25, 30 Dec)
            import re as _re
            master = _re.sub(r"Size: his size and build come from the \{SCALE\} attached image, an approved drawing of him: draw him exactly that big in the frame,",
                             "Size: his size comes from the true-scale plan (the {LAYOUT} attached image): draw him exactly as big as it shows,", master)
            master = master.replace('{LAYOUT}', ORD[2])
        master = master.replace('{LAYOUT_PARA}', lp).format(HEAD=ORD[0], SHEET=ORD[1], HAIR=ORD[3], SCALE=ORD[4] if C.get('scale') is not None else '')

    if style_slot is not None:
        a0 = 'Style: flat navy line art'
        assert a0 in master, 'master style wording changed'
        master = master.replace(a0, f"Style: draw him exactly as he is drawn in the {ORD[style_slot]} attached image, which shows his head and "
                                "shoulders cut from approved scenes: the same face shape and fullness in the cheeks, soft simple features, eye and glasses "
                                "shapes, hair, line weight and level of detail, never gaunter, older or more detailed. Use it for how he is "
                                "drawn only, never its expressions, poses, hands or props. Flat navy line art", 1)
    if C.get('crouched'):   # 31 Dec, #24 'reading a putt': only his head, shoulders and hands show above the counter
        a0 = 'He is behind the counter, seen from the waist up,'
        assert a0 in master, 'master counter wording changed'
        master = master.replace(a0, ('He is crouched low behind the counter, so only his head, shoulders, the top of his chest and his hands show above it;' if C.get('crouch_chest') else 'He is crouched down low behind the counter, so only his head, shoulders and hands show above it;') + ' his head is drawn at his usual size, so crouched this low he sits in the lower part of the frame with plenty of empty green above him, which is deliberate: never zoom in or enlarge him to fill the frame, and keep his shoulders and both arms wholly inside it,', 1)
    if C.get('colour_exception'):
        # A prop that carries the story in its own colour (Baz, 1 Jan: the Flour Times on FT salmon); everything else stays navy and white.
        a0 = 'navy and white only: no grey, shading, texture, colour or motion lines'
        assert a0 in master, 'master style wording changed'
        master = master.replace(a0, 'navy and white only, with one exception, ' + C['colour_exception'] + ': no grey, shading, texture, other colour or motion lines', 1)
    if C.get('outfit'):
        # A pose with its own clothes (#27, Baz 1 Jan: apron off on a break, a blank tee that Claude prints on after). Replaces the
        # master's everyday outfit; the watch stays.
        a0 = 'Rolled-up collared shirt and apron,'
        assert a0 in master, 'master outfit wording changed'
        master = master.replace(a0, C['outfit'] + ',', 1)
    if C.get('stands_tall'):
        # Poses where he stands tall on purpose (#23 gym curl): drop the master's 'leaning in, never upright' so it can't fight the pose.
        a0 = 'leaning in close over the counter, never slim, small, far back or upright'
        assert a0 in master, 'master size wording changed'
        master = master.replace(a0, 'never slim, small or far back')
    if C.get('soft_build'):
        # 1 Jan (#27 takes 2 and 3): standing square to us, 'broad, chunky shoulders and a deep chest' gave a linebacker (shoulders 1.95
        # heads against the approved 1.35). Upright poses hold his build to the approved drawings instead.
        a0 = 'with broad, chunky shoulders and a deep chest, never slim, small or far back'
        assert a0 in master, 'master build wording changed (soft_build needs stands_tall first)'
        master = master.replace(a0, 'with the same soft, rounded shoulders and build as in his approved drawings, his shoulders only about one and a third times as wide as his head is tall, never broad, square or muscly, and never small or far back', 1)
        master = master.replace('his head is in proportion to his broad shoulders and body', 'his head is in proportion to his shoulders and body', 1)
    if C.get('seated'):
        # Bar stool at a kitchen island (Baz, 30 Dec): sitting about as high as standing, never low.
        a0 = "He is behind the counter, seen from the waist up"
        assert a0 in master, 'master wording for the waist-up view changed'
        master = master.replace(a0, "He sits on a tall bar stool behind the counter, as at a kitchen island, so he is about as high in "
                                    "the frame as when standing, never low; seen from the waist up")
    keeps = [REG[k]['keep'] for k in C['props'] if REG[k].get('keep')]
    if keeps:
        a0 = "No lettering, numbers or logos anywhere."
        assert a0 in master
        master = master.replace(a0, "No lettering, numbers or logos anywhere, except " + " and ".join(dict.fromkeys(keeps)) +
                                ", which stays exactly as drawn in its attached image.")
    def propref(m):
        k = m.group(1)
        if k not in slot: errs.append(f'{{{k}}} used in the card but not in its props list'); return k
        p = REG[k]; return f"{p['words']} (the {ORD[slot[k]]} attached image; {p['cm']}{rel(p['cm'])})"
    body = []
    for f in ['scene', 'right_arm', 'left_arm', 'extra']:
        if C.get(f): body.append(re.sub(r'\{(\w+)\}', propref, C[f]))
    if C['face'] == 'as_still':
        body.append(f"His face: exactly as in the {ORD[2]} attached image.")
    else:
        body.append('His face: ' + FACE[C['face']].format(target=C['eyes_on']) + '.')
    body.append(f"Hair: his {C['hair']} hair, as in the {ORD[3]} attached image. Everything rests flat and grounded on the counter, "
                "with only the props named here on it. Charming and in proportion, never flamboyant.")
    prompt = master + '\n\n' + f"Pose: {C['title']}.\n\n" + '\n\n'.join(body) + '\n'

    # ---- lint ----
    if not C.get('redraw') and C.get('scale') is not None and SCALE_HAIR.get(C['scale']) != C['hair']:
        ok = [k for k, v in SCALE_HAIR.items() if v == C['hair']]
        errs.append(f"size still '{C['scale']}' has {SCALE_HAIR.get(C['scale'])} hair but the pose has {C['hair']} hair; use one of {ok}")
    # Fit check (RULES 1d): a flat prop lying on the counter must fit inside the magenta strip at his size.
    # Gemini copies the prop sheet's view, so the sheet's first view sets how deep the prop will be drawn.
    HEAD, ROOM = 0.40, 0.124
    for k in C['props']:
        fc = REG[k].get('flat_cm')
        if not fc or k in C.get('held', []): continue
        sh = REG[k]['sheet']; x0, y0, x1, y1 = items(sh)[REG[k]['items'][0]]
        c = np.asarray(Image.open(os.path.join(KIT, 'library/props', sh + '.jpg')).convert('RGB'))[y0:y1, x0:x1].astype(int)
        ys, xs = np.where(~((c[..., 1] > 170) & (c[..., 0] < 140)))
        ratio = (ys.max() - ys.min()) / (xs.max() - xs.min())
        need = fc * HEAD / 23 * ratio
        if need > ROOM:
            errs.append(f'fit: {k} would be drawn {need:.3f} of the frame deep but the counter strip holds {ROOM}; '
                        f'its sheet view is too deep or thick (height/width {ratio:.2f}). Fix the base prop (tools/thin_prop.py, RULES 1d), '
                        f'or list it in the card\'s held list if it is not lying on the counter')
    pose_text = '\n'.join(body)
    # 1 Jan (Baz, #27): the agreed move must survive every rebuild. AGREED.md's line for this pose lists MUST phrases; all must be in the card.
    num = re.match(r'\d+', str(pose)).group(0)
    for line in open(os.path.join(KIT, 'AGREED.md')).read().splitlines():
        if line.startswith(f'- #{num} ') and 'MUST:' in line:
            for ph in [x.strip() for x in line.split('MUST:')[1].split('|') if x.strip()]:
                if ph.lower() not in (pose_text + C.get('outfit', '')).lower(): errs.append(f"agreed move: '{ph}' (AGREED.md MUST for #{num}) is missing from the card")
    if C.get('body') == 'middle':   # 31 Dec: Middle proportions under test (PROPORTIONS.md); older stills are big-headed and short-armed
        old1 = "Normal adult proportions: his head is in proportion to his broad shoulders and body, exactly as on the model sheet, never oversized."
        old2 = "from the top of his hair to his chin about a third of the frame height"
        if old1 not in prompt or old2 not in prompt: errs.append('body=middle: template wording changed')
        prompt = prompt.replace(old1, "Real adult proportions, exactly as in the plan: his head is smaller against his body than in older drawings of him, never big; his shoulders are about 1.7 times his head height wide; his arms are long, the forearm almost as long as the upper arm, and hanging straight his fingertips would reach the middle of his thighs.")
        prompt = prompt.replace(old2, "from the top of his hair to his chin a little under a third of the frame height, exactly as in the plan")
    for pat, why in BANNED:
        if re.search(pat, pose_text, re.I) or (why.startswith('em') and re.search(pat, prompt)): errs.append(f'banned: {why}')
    if not re.search(r'\bright (arm|hand)\b', C['right_arm'], re.I): errs.append('right_arm must say what his right arm/hand does')
    if not re.search(r'\bleft (arm|hand)\b', C['left_arm'], re.I): errs.append('left_arm must say what his left arm/hand does')
    if 'watch' in C['right_arm'].lower() and 'no watch' not in C['right_arm'].lower(): errs.append('watch is on the right arm')
    if 'watch' not in C['left_arm'].lower(): errs.append('left_arm must mention the watch on that wrist')
    # Watch side (31 Dec, Baz caught it twice): facing us or three-quarters, his left arm is always on OUR RIGHT, whichever way he turns.
    if not C.get('back_or_profile'):
        if re.search(r'on our left', C['left_arm']): errs.append('left_arm (watch) is on our left: facing us or three-quarters his left arm is on our right; set back_or_profile=True only for a back or true profile view')
        if re.search(r'on our right', C['right_arm']): errs.append('right_arm is on our right: facing us or three-quarters his right arm is on our left')
    used = set(re.findall(r'the (\w+) attached image', prompt))
    for i, (name, _) in enumerate(att):
        if ORD[i] not in used: errs.append(f'attachment {i+1} ({name}) is never referred to')
    for o in used:
        if o not in ORD[:len(att)]: errs.append(f'prompt refers to the {o} attached image but only {len(att)} are attached')
    n = len(prompt.split())
    if n > 1700: errs.append(f'prompt too long: {n} words')
    if errs: sys.exit('BUILD FAILED\n- ' + '\n- '.join(errs))

    names = []
    for i, (name, im) in enumerate(att):
        fn = f'{i+1} {name}.jpg'; save(im, os.path.join(out, fn)); names.append(fn)
    open(os.path.join(out, 'prompt.txt'), 'w').write(prompt)
    open(os.path.join(out, 'attach.txt'), 'w').write('\n'.join(names) + '\n')
    print(f"OK  #{pose} {C['title']}: {len(att)} attachments, {n} words\n" + '\n'.join('  ' + x for x in names))

if __name__ == '__main__':
    build(sys.argv[1])
