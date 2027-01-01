"""#27 guide for the pose-study take (Baz, 1 Jan): take 7 with its fist cleared and NO left hand drawn: his wrist stops under the
watch, and Gemini draws the hand from Baz's anatomy study (library/reference-photos/27/Pose study (clean, for Gemini).jpg), because
every hand drawn into the guide has been copied, good or bad."""
import sys
import numpy as np
from PIL import Image
TAKE = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/8bd55e5e-image.jpg'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/posekit/fixes/27 take 7 fixed.png'
CT = 1251
T = np.array(Image.open(TAKE).convert('RGB')).astype(int)
hy = [1040, 1050, 1060, 1080, 1100, 1120, 1140, 1160, 1180, 1200, 1220, 1240, 1251, 1290]
hx = [1200, 1204, 1211, 1225, 1237, 1249, 1260, 1269, 1277, 1283, 1287, 1290, 1292, 1296]
yy, xx = np.mgrid[0:T.shape[0], 0:T.shape[1]]; hip = np.interp(yy, hy, hx)
zone = (xx > hip + 4.5) & (xx < 1430) & (yy >= 1040) & (yy < CT) & ~((xx >= 1318) & (yy < 1046))
T[zone] = (0, 255, 0)
edge = (xx > hip - 3) & (xx < hip + 8) & (yy >= 1036) & (yy < CT)
T[..., 1] = np.where(edge, np.minimum(T[..., 1], np.maximum(T[..., 0], T[..., 2]) + 15), T[..., 1])
Image.fromarray(T.astype(np.uint8)).save(OUT); print('saved', OUT)
