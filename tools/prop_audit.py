"""Prop scale audit (Baz 2 Jan): every recurring prop across the live poses, cropped from the tracker stills (each pose as it sits
in the app: a 375 screen at 3x, his head at the stage size, the worktop on one line) and set side by side with grid lines every
10 css px above the worktop, so any prop drawn bigger or smaller than its others shows at a glance.
  python3 tools/prop_audit.py   -> review/prop-audit/<prop>.png"""
from PIL import Image, ImageDraw, ImageFont
T='/home/claude/tracker/a/'; OUT='/home/claude/posekit/review/prop-audit/'; WT=737; UP=420; DN=50
F=ImageFont.truetype('/home/claude/posekit/tools/Fraunces-Bold.ttf',24); f2=ImageFont.truetype('/home/claude/posekit/tools/Fraunces-Bold.ttf',16)
P={
 'Kilner jar':[('Feed','01',396,610),('Rise','02',374,550),('Sleep','03',230,358),('Book','22',422,556),('Day 1','32',362,526),('Day 2','33',350,526),('Party','36',768,908),
               ('Bin (held)','34',242,404),('Kill (held)','35',146,322),('Pong (held)','40',230,406),('Fridge','42',374,502)],
 'Big bowl':[('Rest','05',170,488),('Salt','06',218,524),('Fold','07',230,550),('Poke','09',194,514),('Peek','11',122,452),('Wipe','21',56,344),('Book','22',74,322),
             ('Fold 1','37',230,538),('Fold 2','38',230,526),('Fold 3','39',242,548)],
 'Small bowl':[('Fold 1','37',86,238),('Fold 2','38',40,214),('Fold 3','39',80,238)],
 'Pot':[('Timer','12',146,370),('Lid off','15',134,548)],
 'Loaf and dough':[('Shape','10',242,512),('Score','14',242,478),('Cool','17',314,538),('Cut 2','19',638,838),('Scrape','30',362,596),('Paper','31',98,274)],
 'Board':[('Cut','18',110,526),('Cut 2','19',602,992)],
 'Glass':[('Float','04',320,480),('Party','36',970,1100)],
}
for name,items in P.items():
    tiles=[(lab,i,Image.open(T+f's{i}.webp').convert('RGB').crop((x0,WT-UP,x1,WT+DN))) for lab,i,x0,x1 in items]
    W=sum(t.width for *_,t in tiles)+16*len(tiles)+60; H=UP+DN+50
    o=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(o); x=60
    for lab,i,t in tiles:
        o.paste(t,(x,50)); d.text((x+4,4),lab,font=F,fill=0); d.text((x+4,30),'s'+i,font=f2,fill=(90,90,90))
        for gx in range(x,x+t.width,30): d.line((gx,50+UP-6,gx,50+UP+6),fill=(0,0,0),width=1)   # 10 css ticks along the worktop
        x+=t.width+16
    for k in range(0,UP//30+1):                    # a line every 10 css (30 px at 3x) above the worktop
        y=50+UP-k*30; d.line((50,y,W,y),fill=(0,0,0) if k==0 else (150,150,150),width=2 if k==0 else 1)
        if k%2==0: d.text((4,y-10),f'{k*10}',font=f2,fill=(60,60,60))
    o.save(OUT+name+'.png'); print(name,o.size)
