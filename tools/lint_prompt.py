"""Lint any prompt text with the builder's BANNED list, for hand-made edit prompts too (RULES 17).
  python3 tools/lint_prompt.py prompt.txt"""
import sys,re,importlib.util,os
spec=importlib.util.spec_from_file_location('bp',os.path.join(os.path.dirname(__file__),'build_prompt.py'))
src=open(spec.origin).read();ns={};exec(src[src.index('BANNED = ['):src.index(']',src.index('BANNED = ['))+1].replace('BANNED = [','BANNED=['),{'re':re},ns) if False else None
import ast
start=src.index('BANNED = [');depth=0;i=src.index('[',start)
for j in range(i,len(src)):
    if src[j]=='[':depth+=1
    elif src[j]==']':
        depth-=1
        if depth==0:break
BANNED=eval(src[i:j+1])
t=open(sys.argv[1]).read();t=t[t.index('Pose:'):] if 'Pose:' in t else t;bad=[(p,w) for p,w in BANNED if re.search(p,t,re.I)]
for p,w in bad: print('BANNED',p,':',w)
print('lint ok' if not bad else 'lint FAILED');sys.exit(1 if bad else 0)
