# Père Claude : planches de bouche / clignement, rendues en PNG transparent
import sys, subprocess; sys.path.insert(0,'/home/claude/sil')
import lib, persons
from lib import svg, FIG_H
cx=134
def mouth(level):
    def f(cx_,y,w=15,h=11):
        if level==0: return lib.smile(cx_,y+2,w=10,col='#3a2418')
        w_,h_={1:(12,6),2:(14.5,10),3:(15.5,13.5)}[level]
        return lib.smile_open(cx_,y,w=w_,h=h_)
    return f
def eyes_closed(cx_,y,dx=18,r=9.5,iris='',look=(0,0)):
    return ''.join(f'<path d="M{cx_+s*dx-8} {y+1} Q{cx_+s*dx} {y+7} {cx_+s*dx+8} {y+1}" fill="none" stroke="#1a1310" stroke-width="3" stroke-linecap="round"/>' for s in (-1,1))
orig_eyes=lib.eyes
for lv in range(4):
    for bl in (0,1):
        persons.smile_open=mouth(lv); persons.eyes=eyes_closed if bl else orig_eyes
        W,s,_=persons.pere_claude()
        s=s[:s.index('<rect x="'+str(cx-126-3))] if ('<rect x="'+str(cx-126-3)) in s else s   # retire le socle
        open(f'pc_{lv}{bl}.svg','w').write(svg(W,s))
        subprocess.run(['node','/home/claude/sil/render.js',f'pc_{lv}{bl}.svg',f'pc_{lv}{bl}.png','5'],check=True)
print('sprites ok')
