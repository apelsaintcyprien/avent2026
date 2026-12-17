import sys, subprocess, numpy as np, json, os
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/home/claude/pc')
LIEU={1:"Nazareth",3:"Nazareth",4:"Vallée du Jourdain",5:"Au bord du fleuve",6:"Le campement",7:"Jéricho",8:"Le désert",9:"Jérusalem",10:"Marché de Jérusalem",11:"Route de Bethléem",12:"Bethléem",13:"Les champs",14:"La crèche"}
W,H=1920,1080; FS=W*H*3
def endcard(n):
    import scenes_end
    return scenes_end.make(n)
def frames(src,count=None):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',src]+(['-frames:v',str(count)] if count else [])+['-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    while True:
        b=p.stdout.read(FS)
        if len(b)<FS: break
        yield np.frombuffer(b,np.uint8).reshape(H,W,3)
    p.stdout.close(); p.wait()
def gray(a): return a[:,:,0]*.3+a[:,:,1]*.59+a[:,:,2]*.11
def process(n,src,dst,end=True):
    N=int(subprocess.run(['ffprobe','-v','0','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip())
    first=[f.copy() for f in frames(src,240)]
    if n==1: rect=(205,150,720,196); gold=(105,110,175,180)
    else:    rect=(636,600,1594,664); gold=(420,470,560,610)
    gx0,gy0,gx1,gy1=gold
    def goldfrac(f):
        r=f[gy0:gy1,gx0:gx1].astype(int); return ((abs(r[:,:,0]-230)<22)&(abs(r[:,:,1]-169)<24)&(abs(r[:,:,2]-46)<40)).mean()
    gf=[goldfrac(f) for f in first]; ref=int(np.argmax(gf))
    full=[i for i,g in enumerate(gf) if g>gf[ref]*.985]; ref=full[len(full)//2] if n!=1 else 70
    x_0,y_0,x_1,y_1=rect; old=first[ref][y_0:y_1,x_0:x_1].astype(float)
    g=gray(old); txt=g>g.min()+0.45*(g.max()-g.min()); navy=np.median(old[~txt],axis=0)
    cols=np.where(txt.sum(0)>0)[0]; wold=cols[-1]-cols[0]+1; tx0=x_0+cols[0]
    oldtext=LIEU[n]+' · '+DATE[n]
    for s_ in range(30,60):
        if ImageFont.truetype('Fredoka-500.ttf',s_).getlength(oldtext)>=wold: break
    font=ImageFont.truetype('Fredoka-500.ttf',s_)
    xd=int(tx0+font.getlength(LIEU[n])+5)-x_0          # début de la partie « · date » dans le rectangle
    cm=txt.sum(0)>0; runs=[]; st_=None                  # le point médian « · » : petit groupe de colonnes isolé
    for c in range(len(cm)+1):
        v=cm[c] if c<len(cm) else False
        if v and st_ is None: st_=c
        if not v and st_ is not None: runs.append((st_,c-1)); st_=None
    lw=font.getlength(LIEU[n]); dots=[r for r in runs if r[1]-r[0]<=10 and r[0]-cols[0]>lw*0.8 and txt[:,r[0]:r[1]+1].sum(0).max()<=12]
    if dots: xd=dots[0][0]-4
    assert not txt[:,max(0,xd-3):xd+1].any(),(n,'la coupe tombe sur une lettre')
    D=np.zeros_like(old); D[:,xd:]=navy-old[:,xd:]
    ENDF=81; ec=np.asarray(endcard(n),np.uint8) if end else None; cream=np.array((250,242,225),float)
    # transparence du carton : projection sur le texte du carton (nom + ligne du lieu)
    def proj(rc):
        q0,r0,q1,r1=rc; gg=gray(first[ref][r0:r1,q0:q1].astype(float)); T=gg-gg.mean(); TT=(T*T).sum()
        return lambda f:(lambda gi:float(((gi-gi.mean())*T).sum()/TT))(gray(f[r0:r1,q0:q1].astype(float)))
    fend=174
    if n!=1:
        pn=proj((636,430,1560,590)); pd=proj(rect); PN=[pn(f) for f in first]
        EST=[(pn(f)+pd(f))/2 for f in first]; fs=ref
        while fs+1<len(first) and EST[fs+1]>0.94: fs+=1
        FADE=12.0; fend=fs+12
        def alpha(f,i):
            if i<ref: return float(np.clip(pd(f),0,1))
            return float(np.clip(1-(i-fs)/FADE,0,1))
    else:
        st=first[ref][150:196,0:900].astype(int); nm=(abs(st-navy.astype(int)).max(2)<30).sum(0); EDGE_REF=int(np.where(nm>=14)[0][-1])
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','medium','-c:a','copy','-movflags','+faststart',dst],stdin=subprocess.PIPE)
    last=None; creamf=np.full((H,W,3),(250,242,225),float)
    for i,f in enumerate(frames(src)):
        if end and i>=N-ENDF:
            k=(i-(N-ENDF))/ENDF
            o=last*(1-min(1,k/0.18))+ec*min(1,k/0.18) if k<0.18 else ec.astype(float)
            if k>0.86: t=(k-0.86)/0.14; o=o*(1-t)+creamf*t
            enc.stdin.write(o.astype(np.uint8).tobytes()); continue
        if i<=fend:
            if n==1:
                st=f[150:196,0:900].astype(int); nm=(abs(st-navy.astype(int)).max(2)<34).sum(0); cs=np.where(nm>=12)[0]
                if len(cs)>40:
                    edge=int(cs[-1]); dx=edge-EDGE_REF; a0=max(0,x_0+xd+dx-2); a1=edge-12
                    if a1-a0>4:
                        f=f.copy(); fill=np.median(f[y_0:y_1,max(0,edge-26):edge-10].reshape(-1,3),axis=0)
                        f[y_0+2:y_1,a0:a1]=fill.astype(np.uint8)
            else:
                a=alpha(f,i)
                if a>0.004: f=f.copy(); f[y_0:y_1,x_0:x_1]=np.clip(f[y_0:y_1,x_0:x_1].astype(float)+a*D,0,255).astype(np.uint8)
        if i==N-ENDF-1: last=f.astype(float)
        enc.stdin.write(f.tobytes())
    enc.stdin.close(); enc.wait()
    print(n,'ok  ref',ref,'fin du carton',fend,'police',s_,' frames',N)
DATE={1:"lundi 30 novembre",3:"mercredi 2 décembre",4:"jeudi 3 décembre",5:"vendredi 4 décembre",6:"lundi 7 décembre",7:"mardi 8 décembre",8:"mercredi 9 décembre",9:"jeudi 10 décembre",10:"vendredi 11 décembre",11:"lundi 14 décembre",12:"mardi 15 décembre",13:"mercredi 16 décembre",14:"jeudi 17 décembre"}
if __name__=='__main__':
    os.makedirs('out',exist_ok=True)
    for a in sys.argv[1:]:
        n=int(a); src='boeuf-long.mp4' if n==14 else f'/home/claude/avent2026/videos/temoin-{n:02d}.mp4'
        process(n,src,f'out/temoin-{n:02d}.mp4')
