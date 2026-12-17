import subprocess, sys
sys.path.insert(0,'/home/claude/pc')
from PIL import Image
def make(n):
    src=open('/home/claude/pc/endcard.svg').read()
    assert 'Demain : témoin n°3…' in src
    svg=src.replace('Demain : témoin n°3…',f'Prochain témoin : n°{n+1}…').replace('font-size="116"','font-size="104"')
    open(f'end_{n}.svg','w').write(svg); subprocess.run(['node','/home/claude/sil/render.js',f'end_{n}.svg',f'end_{n}.png','1'],check=True)
    e=Image.open(f'end_{n}.png').convert('RGBA'); bg=Image.new('RGBA',e.size,(250,242,225,255)); bg.alpha_composite(e); e=bg
    for nm,x in (('16-joseph',1010),('15-marie',1110)):
        s=Image.open(f'/home/claude/sil/out/{nm}.png').convert('RGBA'); s=s.crop((0,0,s.width,2200)); s=s.resize((int(s.width*170/2200),170),Image.LANCZOS); e.alpha_composite(s,(x,640))
    return e.convert('RGB')
