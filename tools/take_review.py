"""Measure a Gemini take, compare it with the previous take and the reference, and log it.

Usage: python3 tools/take_review.py <pose> <take no> <output image> [--prev <image>] [--ref <image>] [--prop x0,x1] [--note "..."]

  --prev   the previous take of this pose: what did the change between takes actually move?
  --ref    the approved still (redraw poses): what moved that should not have?
  --prop   the left and right edges of a flat counter prop, as fractions of the width:
           measures how far it sits above the counter strip and how deep it is drawn.

Appends one row to TAKES.md, the take log that RULES 1e reads before every new take.
"""
import sys, os, argparse, datetime
import numpy as np
from PIL import Image

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load(p, size=None):
    im = Image.open(p).convert('RGB')
    if size: im = im.resize(size, Image.LANCZOS)
    return np.asarray(im).astype(int)

def masks(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (r > 200) & (g < 80) & (b > 200), (g > 200) & (r < 80) & (b < 80)

def measure(a, prop=None):
    H, W, _ = a.shape; mag, grn = masks(a); obj = ~mag & ~grn
    ct = int(np.argmax(mag[:, W - 40])); m = {'counter_top': ct / H}
    fig = obj[:ct - 5, int(W * 0.05):]; m['top_of_him'] = np.where(fig.sum(1) > 5)[0].min() / H
    bare = grn[ct - 10] & mag[ct + 10]
    m['line_on_bare_counter_edge'] = int((((a[ct - 4:ct + 4].sum(2) < 300) & ~grn[ct - 4:ct + 4]) & bare[None, :]).sum())
    if prop:
        x0, x1 = int(prop[0] * W), int(prop[1] * W)
        P = obj[int(H * 0.75):, x0:x1]; ys = np.where(P.sum(1) > 20)[0] + int(H * 0.75)
        xs = np.where(obj[ct + 4:, x0:x1].sum(0) > 3)[0]
        m['prop_over_counter'] = (ct - ys.min()) / H
        m['prop_depth_ratio'] = (ys.max() - ys.min()) / max(1, xs.max() - xs.min())
    return m

def diff(a, b):
    """Share of each grid cell that changed, 4 rows by 6 columns."""
    d = (np.abs(a - b).sum(2) > 90)
    H, W = d.shape; out = []
    for i in range(4):
        out.append([d[i*H//4:(i+1)*H//4, j*W//6:(j+1)*W//6].mean() for j in range(6)])
    return np.array(out), d.mean()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pose'); ap.add_argument('take'); ap.add_argument('img')
    ap.add_argument('--prev'); ap.add_argument('--ref'); ap.add_argument('--prop'); ap.add_argument('--note', default='')
    A = ap.parse_args()
    a = load(A.img); H, W, _ = a.shape
    prop = [float(v) for v in A.prop.split(',')] if A.prop else None
    m = measure(a, prop); lines = []
    lines.append('  '.join(f'{k} {v:.3f}' if isinstance(v, float) else f'{k} {v}' for k, v in m.items()))
    for tag, p in (('vs previous take', A.prev), ('vs approved still', A.ref)):
        if not p: continue
        b = load(p, (W, H)); grid, tot = diff(a, b)
        lines.append(f'{tag}: {tot:.3f} of the frame changed; by area (rows top to bottom, 6 columns):')
        for row in grid: lines.append('    ' + ' '.join(f'{v:.2f}' for v in row))
        if prop and tag == 'vs previous take':
            mb = measure(b, prop)
            lines.append(f"  prop over counter {mb['prop_over_counter']:.3f} -> {m['prop_over_counter']:.3f}, "
                         f"depth ratio {mb['prop_depth_ratio']:.3f} -> {m['prop_depth_ratio']:.3f}")
    print('\n'.join(lines))
    log = os.path.join(KIT, 'TAKES.md')
    if not os.path.exists(log):
        open(log, 'w').write('# Take log\nOne entry per Gemini take, written by tools/take_review.py. RULES 1e says how it is used.\n')
    with open(log, 'a') as f:
        f.write(f"\n## #{A.pose} take {A.take} ({datetime.date.today()})\n" + '\n'.join('    ' + l for l in lines) + '\n')
        if A.note: f.write(f'- Verdict and lesson: {A.note}\n')

if __name__ == '__main__':
    main()
