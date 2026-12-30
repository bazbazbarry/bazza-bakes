"""Build a Gemini prompt for a new final prop sheet, with numbered attachments, then lint it.
Usage: python3 tools/build_propsheet.py <card>   (cards/<card>.py holds SHEET = dict(title, refs, items))
refs: list of (label, path, crop box or None). items: list of item descriptions, each drawn in two views.
"""
import sys, os, re, importlib.util
from PIL import Image
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORD = ['first','second','third','fourth','fifth','sixth','seventh','eighth']
def main(name):
    spec = importlib.util.spec_from_file_location('c', os.path.join(KIT, 'cards', name + '.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    S = m.SHEET; out = os.path.join(KIT, 'build', name); os.makedirs(out, exist_ok=True)
    for f in os.listdir(out): os.remove(os.path.join(out, f))
    for i, (label, path, box) in enumerate(S['refs']):
        im = Image.open(os.path.join(KIT, path)).convert('RGBA')
        bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg.convert('RGB')
        if box: im = im.crop(box)
        im.thumbnail((1600, 1600)); im.save(os.path.join(out, f'{i+1} {label}.jpg'), quality=92)
    lines = [f"Draw a prop sheet: {S['title']}.",
             f"Style: exactly the style of the {ORD[0]} attached image, one of the approved prop sheets: flat navy line art with white "
             "fill at the same line weight, navy and white only, no grey, shading, texture or colour, on a pure flat green (#00FF00) "
             "background, 16:9, each object drawn whole with clear green around it, nothing touching or overlapping, no lettering, "
             "numbers or labels anywhere."]
    for t in S['items']: lines.append(re.sub(r'\{(\d)\}', lambda mm: ORD[int(mm.group(1)) - 1], t))
    lines.append("Lay the objects out in one row, left to right in the order given, each object's two views side by side, all at the "
                 "same scale as each other so their real sizes compare truly.")
    prompt = '\n\n'.join(lines); open(os.path.join(out, 'prompt.txt'), 'w').write(prompt)
    errs = []
    if re.search('[\u2013\u2014]', prompt): errs.append('em or en dash')
    for i in range(len(S['refs'])):
        if ORD[i] + ' attached image' not in prompt: errs.append(f'attachment {i+1} never referred to')
    if errs: sys.exit('BUILD FAILED\n- ' + '\n- '.join(errs))
    print(f"OK  {name}: {len(S['refs'])} attachments, {len(prompt.split())} words")
    for f in sorted(os.listdir(out)): print('  ', f)
if __name__ == '__main__': main(sys.argv[1])
