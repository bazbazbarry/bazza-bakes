"""Exact board for #24 (31 Dec, Baz: option A). Gemini could not turn the flat, top-down position diagram into ~27 pieces on an
angled navy board (take 10: extra queens and kings, pieces bunched on one half). So the agreed game is drawn here: every piece on
its square, on his navy and white board, at the plan's angle, white nearest us, the f6 knight lifted (in his hand), and the three
captured pieces beside the board. Pieces are the diagram's own glyphs, recoloured navy and white; Gemini draws them as his
Printworks pieces from the chess set sheet.
Writes library/props/Chess game 24.png (the reference) and returns the drawing for the plan."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
KIT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY=(31,41,74); WHITE=(255,255,255)
D=np.asarray(Image.open(os.path.join(KIT,'layouts','24 Chess position.png')).convert('RGB')).astype(int)
X0,SQ=35,830/8
FILES='abcdefgh'
def cell(sq):                      # the diagram is drawn from black's side: h on the left, rank 1 at the top
    f=FILES.index(sq[0]); r=int(sq[1])-1
    c=7-f; row=r
    return int(X0+c*SQ), int(X0+row*SQ)
def glyph(sq):
    x,y=cell(sq); a=D[y+5:y+int(SQ)-5,x+5:x+int(SQ)-5]   # inset: no square edges
    light=np.abs(a-[255,206,158]).sum(2)<70; dark=np.abs(a-[209,139,71]).sum(2)<70
    grn=(a[...,1]>140)&(a[...,0]<160)&(a[...,2]<120)
    m=~light&~dark&~grn
    out=np.zeros((a.shape[0],a.shape[1],4),np.uint8)
    bright=a.mean(2)>150
    out[...,:3]=np.where(bright[...,None],WHITE,NAVY); out[...,3]=np.where(m,255,0)
    ys,xs=np.where(m); return Image.fromarray(out[ys.min():ys.max()+1,xs.min():xs.max()+1])
SRC={'wK':'g1','wR':'f1','wQ':'d2','wB':'e2','wN':'f3','wP':'a2','bK':'g8','bR':'f8','bQ':'e8','bB':'d7','bN':'f6','bP':'d6'}
G={k:glyph(v) for k,v in SRC.items()}
POS={'g1':'wK','f1':'wR','c1':'wR','a2':'wP','b2':'wP','f2':'wP','g2':'wP','h2':'wP','e2':'wB','d2':'wQ','f3':'wN','c4':'wP','e4':'wP','d5':'wP',
     'g8':'bK','f8':'bR','e8':'bQ','a8':'bR','h7':'bP','g7':'bB','f7':'bP','d7':'bB','b7':'bP','g6':'bP','d6':'bP','e5':'bP','c5':'bP'}
assert sum(v[0]=='w' for v in POS.values())==14 and sum(v[0]=='b' for v in POS.values())==13
def ringed(g,col):
    a=g.split()[3].filter(ImageFilter.MaxFilter(5)); ring=Image.new('RGBA',g.size,col+(0,)); ring.putalpha(a)
    ring.alpha_composite(g); return ring
def draw(canvas, near_left, U=(52,4), V=(18,-12), king_h=88):
    """near_left: screen point of a1's outer corner. U: one file to our right, V: one rank away from us."""
    d=ImageDraw.Draw(canvas)
    P=lambda f,r:(near_left[0]+f*U[0]+r*V[0], near_left[1]+f*U[1]+r*V[1])
    corners=[P(0,0),P(8,0),P(8,8),P(0,8)]
    d.polygon([(x,y+9) for x,y in corners[:2]]+[corners[1],corners[0]],fill=NAVY)       # front edge of the board
    d.polygon([corners[1],(corners[1][0],corners[1][1]+9),(corners[2][0],corners[2][1]+9),corners[2]],fill=NAVY)
    for f in range(8):
        for r in range(8):
            q=[P(f,r),P(f+1,r),P(f+1,r+1),P(f,r+1)]
            d.polygon(q,fill=NAVY if (f+r)%2==0 else WHITE)
    d.line(corners+[corners[0]],fill=NAVY,width=3)
    sc=king_h/G['wK'].height
    for r in range(7,-1,-1):                                  # far ranks first
        for f in range(8):
            sq=FILES[f]+str(r+1)
            if sq not in POS: continue
            g=G[POS[sq]]; g=g.resize((max(1,round(g.width*sc*0.78)),max(1,round(g.height*sc))),Image.LANCZOS)
            g=ringed(g,WHITE if POS[sq][0]=='b' else NAVY); cx,cy=P(f+0.5,r+0.5); canvas.paste(g,(round(cx-g.width/2),round(cy-g.height+4)),g)
    def side(k,x,y):
        g=G[k]; g=g.resize((max(1,round(g.width*sc*0.78)),max(1,round(g.height*sc))),Image.LANCZOS); g=ringed(g,WHITE if k[0]=='b' else NAVY); canvas.paste(g,(round(x-g.width/2),round(y-g.height)),g)
    lx,ly=P(0,4); rx,ry=P(8,4)
    side('bN',lx-1.4*U[0],ly+0.3*abs(V[1])*4)                                    # captured: dark knight on the board's left
    side('wB',rx+0.7*U[0],ry+0.3*abs(V[1])*4); side('wN',rx+1.5*U[0],ry+0.4*abs(V[1])*4)            # captured: light bishop and light knight on its right
    return corners
if __name__=='__main__':
    im=Image.new('RGB',(1100,560),(0,255,0)); draw(im,(170,490),U=(78,8),V=(30,-40),king_h=92)
    im.save(os.path.join(KIT,'library','props','Chess game 24.png')); im.save('/tmp/chessgame.png'); print('ok')


def draw_printworks(canvas, near_left, U, V, pxcm, pos=None, captured=True):
    """The same board with his real Printworks pieces (tools/printworks_sprites.py) at true size: a king is 9 cm tall."""
    d=ImageDraw.Draw(canvas); pos=pos or POS
    SP={k:Image.open(os.path.join(KIT,'library/props/printworks',k+'.png')) for k in ['wK','wQ','wR','wB','wN','wP','bK','bQ','bR','bB','bN','bP']}
    sc=9*pxcm/SP['wK'].height
    P=lambda f,r:(near_left[0]+f*U[0]+r*V[0], near_left[1]+f*U[1]+r*V[1])
    corners=[P(0,0),P(8,0),P(8,8),P(0,8)]
    d.polygon([(x,y+9) for x,y in corners[:2]]+[corners[1],corners[0]],fill=NAVY)
    for f in range(8):
        for r in range(8):
            d.polygon([P(f,r),P(f+1,r),P(f+1,r+1),P(f,r+1)],fill=NAVY if (f+r)%2==0 else WHITE)
    d.line(corners+[corners[0]],fill=NAVY,width=3)
    def put(k,x,y):
        g=SP[k]; g=g.resize((max(1,round(g.width*sc)),max(1,round(g.height*sc))),Image.LANCZOS)
        canvas.paste(g,(round(x-g.width/2),round(y-g.height)),g)
    for r in range(7,-1,-1):
        for f in range(8):
            sq=FILES[f]+str(r+1)
            if sq in pos: cx,cy=P(f+0.5,r+0.5); put(pos[sq],cx,cy+3)
    if captured:
        lx,ly=P(0,2); rx,ry=P(8,2)
        put('bP',lx-0.7*U[0],ly+6); put('bN',lx-1.6*U[0],ly+10)
        put('wB',rx+0.8*U[0],ry+8); put('wN',rx+1.7*U[0],ry+12)
    return corners
