import numpy as np, json, math, subprocess, os
from PIL import Image, ImageDraw, ImageFont
FPS=30; TA=29.81; NA=int(round(TA*FPS)); HOLD=180; END=81
a=np.fromfile('a.raw',dtype=np.int16).astype(float)/32768; n=16000//FPS
env=np.array([np.sqrt((a[i*n:(i+1)*n]**2).mean()) for i in range(len(a)//n)]); env=np.convolve(env,[.2,.6,.2],'same')
lvl=np.clip(env/np.percentile(env,90),0,1)
def mouth(f):
    if f>=len(lvl): return 0
    v=lvl[f]; return 0 if v<.10 else 1 if v<.38 else 2 if v<.72 else 3
SUBS=[(0.00,1.50,"Bonjour les enquêteurs !"),(1.62,3.45,"Je suis le Père Claude."),(3.66,6.85,"On m'a dit que vous cherchiez\ndeux voyageurs partis de Nazareth…"),
(7.12,9.15,"Leur histoire, je la connais bien :"),(9.30,12.85,"elle est racontée dans un très,\ntrès vieux livre, que je lis souvent."),(13.02,13.95,"Mais chut…"),
(14.10,17.50,"je ne vais pas tout vous dévoiler,\nsinon ce ne serait plus une enquête !"),(17.88,21.10,"Je vous confie plutôt ceci :\nla carte de leur voyage."),(21.24,22.10,"Regardez bien :"),
(22.22,25.85,"il y a quatorze étapes, et à chaque\nétape, un témoin vous attend."),(26.00,28.20,"Ouvrez grand les yeux\net les oreilles…"),(28.33,29.75,"Bonne route, les enquêteurs !")]
FONT=ImageFont.truetype('Poppins-SemiBold.ttf',50); FN=ImageFont.truetype('Fredoka-700.ttf',34)
def pill(im,text):
    lines=text.split('\n'); d=ImageDraw.Draw(im); w=max(d.textlength(l,font=FONT) for l in lines); Hh=94 if len(lines)==1 else 160
    x0=960-w/2-44; x1=960+w/2+44; y1=1031; y0=y1-Hh
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+6,x1,y1+6),26,fill=(40,25,10,50)); im.alpha_composite(sh)
    d=ImageDraw.Draw(im); d.rounded_rectangle((x0,y0,x1,y1),26,fill=(250,242,231,255))
    for k,l in enumerate(lines): d.text((960,y0+14+35+k*66),l,font=FONT,fill=(42,39,96),anchor='mm')
L=lambda f:Image.open(f).convert('RGBA')
BG={k:L(f'bg_{k}.png') for k in ('lib','book','map')}; TITLE=L('title.png'); ENDC=L('endcard.png')
PC={(m,b):L(f'pc_{m}{b}.png').crop((70,150,1270,1500)) for m in range(4) for b in (0,1)}   # tête centrée (x=600 dans le sprite)
STOPS=json.load(open('stops.json'))
# Marie et Joseph au loin sur le carton de fin
for nm,x in (('16-joseph',1010),('15-marie',1110)):
    s=L(f'/home/claude/sil/out/{nm}.png'); s=s.crop((0,0,s.width,2200)); s=s.resize((int(s.width*170/2200),170),Image.LANCZOS); ENDC.alpha_composite(s,(x,640))
def bg(kind,u):            # u : 0→1, léger travelling
    dx=int(20+80*u); dy=int(34-10*u) if kind!='lib' else 34
    return BG[kind].crop((dx,dy,dx+1920,dy+1080)).copy()
def pc_frame(f,t,u):
    im=bg('lib',u)
    bl=1 if (f%118) in (60,61,62,63) or (f%241) in (150,151,152) else 0
    sp=PC[(mouth(f),bl)]; bob=int(round(4*math.sin(t*2.1)))
    im.alpha_composite(sp,(960-600,60+bob))
    return im
def map_frame(f,t,u):
    im=bg('map',u); d=ImageDraw.Draw(im); dx=int(20+80*u); dy=int(34-10*u)
    ca,sa=math.cos(math.radians(-1.5)),math.sin(math.radians(-1.5))
    for i,(x,y) in enumerate(STOPS):
        t0=22.25+i*0.215
        if t<t0: break
        s=min(1,(t-t0)/0.18); s=1+0.25*math.sin(s*math.pi) if s<1 else 1
        X=1020+(x-1020)*ca-(y-574)*sa-dx; Y=574+(x-1020)*sa+(y-574)*ca-dy; r=27*s
        d.ellipse((X-r,Y-r+3,X+r,Y+r+3),fill=(90,60,30,70)); d.ellipse((X-r,Y-r,X+r,Y+r),fill=(230,169,46),outline=(255,250,235),width=4)
        d.text((X,Y-1),str(i+1),font=FN,fill=(43,40,96),anchor='mm')
    return im
SC=[(0,7.05,'pc'),(7.05,12.95,'book'),(12.95,17.70,'pc'),(17.70,25.92,'map'),(25.92,99,'pc')]
XF=0.30
def scene(f,t):
    def one(i):
        s0,s1,k=SC[i]; u=min(1,max(0,(t-s0)/max(.1,min(s1,TA+6)-s0)))
        return pc_frame(f,t,u) if k=='pc' else map_frame(f,t,u) if k=='map' else bg('book',u)
    i=max(j for j in range(len(SC)) if t>=SC[j][0]); im=one(i)
    if i>0 and t<SC[i][0]+XF: im=Image.blend(one(i-1),im,(t-SC[i][0])/XF)
    return im
HG=Image.new('RGBA',(120,120),(0,0,0,0)); d=ImageDraw.Draw(HG); d.ellipse((4,4,116,116),fill=(58,53,69,235))
d.line((38,30,82,30),fill='white',width=7); d.line((38,90,82,90),fill='white',width=7); d.polygon([(42,33),(78,33),(60,60)],outline='white',width=5); d.polygon([(60,60),(78,87),(42,87)],fill=(241,199,91),outline='white',width=5)
os.makedirs('fr',exist_ok=True)
proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-i','a.mp3','-map','0:v','-map','1:a','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-af','apad','-shortest','-movflags','+faststart','temoin-02.mp4'],stdin=subprocess.PIPE)
N=NA+HOLD+END; keep=[30,75,120,250,330,420,480,560,640,700,740,800,890,1000,1080,1140]
for f in range(N):
    t=f/FPS
    if f<NA+HOLD:
        im=scene(f,t)
        if t<3.1:                      # carton titre : décor seul derrière, puis Père Claude apparaît
            base=bg('lib',min(1,t/7.05)); k=min(1,max(0,(t-2.45)/0.55)); im=Image.blend(base,im,k)
            tc=TITLE.copy(); al=1 if t<2.35 else max(0,1-(t-2.35)/0.45); 
            if al<1: tc.putalpha(tc.getchannel('A').point(lambda v:int(v*al)))
            im.alpha_composite(tc)
        if f<8: im=Image.blend(Image.new('RGBA',im.size,(250,242,225,255)),im,(f+1)/9)
        for s0,s1,tx in SUBS:
            if s0<=t<s1: pill(im,tx)
        if f>=NA:                      # pause de 6 s : sablier + barre
            p=(f-NA)/HOLD; im.alpha_composite(HG,(1776,936)); ImageDraw.Draw(im).rectangle((0,1068,int(1920*p),1080),fill=(241,199,91))
    else:
        k=(f-NA-HOLD)/END; last=scene(NA+HOLD-1,(NA+HOLD-1)/FPS)
        im=Image.blend(last,ENDC,min(1,k/0.18)) if k<0.18 else ENDC.copy()
        if k>0.86: im=Image.blend(im,Image.new('RGBA',im.size,(250,242,225,255)),(k-0.86)/0.14)
    rgb=im.convert('RGB'); proc.stdin.write(rgb.tobytes())
    if f in keep: rgb.resize((480,270)).save(f'fr/{f:04d}.jpg')
proc.stdin.close(); proc.wait(); print('frames',N,N/FPS)
