from lib import *
import math
SK={'l':('url(#gSkin)','#c98f66','#f08a8a'),'t':('url(#gSkinT)','#b07a4f','#e07a6a'),'k':('url(#gSkinK)','#4a2f20','#b0584a')}
def shade(h,f):
    r,g,b=[int(h[i:i+2],16) for i in (1,3,5)]
    return '#%02x%02x%02x'%tuple(max(0,min(255,int(c*f))) for c in (r,g,b))
BODY=lambda cx:f'M{cx-48} 176 Q{cx-74} 178 {cx-77} 208 L{cx-92} 514 Q{cx-92} 528 {cx-78} 528 L{cx+78} 528 Q{cx+92} 528 {cx+92} 514 L{cx+77} 208 Q{cx+74} 178 {cx+48} 176 Z'
def robe(cx,coat,panel,belt=None,hem=None,buttons=None,pw=31,uid='b',collar=True):
    b=BODY(cx)
    s=f'<clipPath id="c{uid}"><path d="{b}"/></clipPath><path d="{b}" fill="{coat}"/><g clip-path="url(#c{uid})">'
    if panel:
        s+=f'<rect x="{cx-pw}" y="170" width="{2*pw}" height="370" fill="{panel}"/><rect x="{cx-pw}" y="170" width="5" height="370" fill="#000" opacity=".10"/><rect x="{cx+pw-5}" y="170" width="5" height="370" fill="#000" opacity=".10"/>'
    if buttons:
        for y in range(222,500,28):
            if belt and 310<y<370: continue
            s+=f'<circle cx="{cx}" cy="{y}" r="3.4" fill="{buttons}"/>'
    if hem: s+=f'<rect x="{cx-100}" y="504" width="200" height="6" fill="{hem}" opacity=".9"/>'
    if belt:
        s+=f'<rect x="{cx-100}" y="347" width="200" height="7" fill="#000" opacity=".16" filter="url(#soft1)"/><rect x="{cx-100}" y="328" width="200" height="20" fill="{belt}"/>'
    s+=f'<rect x="{cx-100}" y="160" width="200" height="390" fill="url(#gVolH)"/><ellipse cx="{cx}" cy="184" rx="56" ry="13" fill="#000" opacity=".20" filter="url(#soft)"/></g>'
    return s
def neck(cx,sk): return f'<rect x="{cx-14}" y="148" width="28" height="36" rx="6" fill="{SK[sk][0]}"/><rect x="{cx-14}" y="150" width="28" height="16" fill="#000" opacity=".14"/>'
def face(cx,sk,ears=True,mouth='open',brow='#4a2e1c',iris='#6b4226'):
    f,nz,ch=SK[sk]; s=''
    if ears: s+=f'<circle cx="{cx-43}" cy="118" r="9" fill="{f}"/><circle cx="{cx+43}" cy="118" r="9" fill="{f}"/><circle cx="{cx-43}" cy="118" r="4.5" fill="#000" opacity=".10"/><circle cx="{cx+43}" cy="118" r="4.5" fill="#000" opacity=".10"/>'
    s+=f'<ellipse cx="{cx}" cy="112" rx="43" ry="51" fill="{f}"/>'
    return s, brows(cx,96,col=brow)+eyes(cx,113,iris=iris)+cheeks(cx,128,col=ch)+nose(cx,124,col=nz)+(smile_open(cx,140) if mouth=='open' else smile(cx,140))
def arm_down(cx,side,col,sk,cuff=None,l=392):
    x0,x1=cx+side*66,cx+side*98
    s=limb([(x0,212),(x1,l)],34,col,shade(col,1.5))
    if cuff: s+=f'<rect x="{x1-17}" y="{l-4}" width="34" height="9" rx="3" fill="{cuff}" transform="rotate({-10*side} {x1} {l})"/>'
    return s+hand(x1+side*4,l+20,fill=SK[sk][0])
def arm_hold(cx,side,col,sk,hy=262):
    """bras plié, main levée à hauteur de poitrine (tient un bâton)"""
    hx=cx+side*116
    return limb([(cx+side*64,214),(cx+side*108,322),(hx-side*2,hy+22)],34,col,shade(col,1.5)), hand(hx,hy,fill=SK[sk][0]), hx
def arm_front(cx,side,col,sk,y=356):
    return limb([(cx+side*66,212),(cx+side*86,322),(cx+side*40,y)],34,col,shade(col,1.5))+hand(cx+side*26,y+4,fill=SK[sk][0])
def veil(cx,col,band=None,long=False):
    d=shade(col,.88)
    if long: h=f'M{cx-63} 150 C{cx-72} 62 {cx-54} 8 {cx} 8 C{cx+54} 8 {cx+72} 62 {cx+63} 150 L{cx+70} 250 Q{cx+50} 262 {cx+36} 250 L{cx+30} 196 Q{cx} 208 {cx-30} 196 L{cx-36} 250 Q{cx-50} 262 {cx-70} 250 Z'
    else: h=f'M{cx-63} 150 C{cx-72} 62 {cx-54} 8 {cx} 8 C{cx+54} 8 {cx+72} 62 {cx+63} 150 C{cx+61} 178 {cx+46} 192 {cx+30} 198 Q{cx} 208 {cx-30} 198 C{cx-46} 192 {cx-61} 178 {cx-63} 150 Z'
    s=f'<path d="{h}" fill="{col}"/><path d="{h}" fill="url(#gVol)"/><path d="M{cx-34} 22 Q{cx-8} 12 {cx+18} 18" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".4"/>'
    s+=f'<path d="M{cx-38} 146 Q{cx-30} 190 {cx} 192 Q{cx+30} 190 {cx+38} 146 Z" fill="{d}"/>'
    return s
def hair_fringe(cx,col,uid):
    return (f'<clipPath id="h{uid}"><ellipse cx="{cx}" cy="112" rx="43" ry="51"/></clipPath><g clip-path="url(#h{uid})">'
            f'<path d="M{cx-46} 108 Q{cx-30} 74 {cx} 82 Q{cx+30} 74 {cx+46} 108 L{cx+46} 50 L{cx-46} 50 Z" fill="{col}"/></g>')
def band_on_face(cx,col,uid,dots=False):
    s=f'<g clip-path="url(#h{uid})"><path d="M{cx-44} 92 Q{cx} 44 {cx+44} 92" fill="none" stroke="{col}" stroke-width="7.5"/>'
    if dots:
        for k in range(7):
            a=math.radians(-58+k*19.3); s+=f'<circle cx="{cx+math.sin(a)*40:.1f}" cy="{92-math.cos(a)*22.5+1:.1f}" r="1.7" fill="#fff3d0"/>'
    return s+'</g>'
def shoes(cx,col='#7a5233',sk='l',kind='sandal'):
    if kind=='sandal': return sandal(cx-30,FIG_H-14,1,SK[sk][0])+sandal(cx+30,FIG_H-14,-1,SK[sk][0])
    return ''.join(f'<path d="M{cx+s*30-26} {FIG_H-2} Q{cx+s*30-26} {FIG_H-22} {cx+s*30} {FIG_H-22} Q{cx+s*30+26} {FIG_H-22} {cx+s*30+26} {FIG_H-2} Z" fill="{col}"/>' for s in (-1,1))
def scaled(cx,k,s): return f'<g transform="translate({cx*(1-k):.2f} {FIG_H*(1-k):.2f}) scale({k})">{s}</g>'
def staff(x,y0,col='#8a5a34',w=9,y1=None): return f'<path d="M{x} {y0} L{x} {y1 or FIG_H-3}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><path d="M{x-2} {y0+4} L{x-2} {(y1 or FIG_H-3)-4}" stroke="#fff" stroke-width="1.6" opacity=".25"/>'
def cap_hair(cx,col):
    return f'<path d="M{cx-47} 112 C{cx-56} 36 {cx+56} 36 {cx+47} 112 Q{cx+40} 86 {cx+22} 80 Q{cx} 74 {cx-22} 80 Q{cx-40} 86 {cx-47} 112 Z" fill="{col}"/><path d="M{cx-28} 62 Q{cx-6} 52 {cx+16} 58" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".18"/>'

# ---------------------------------------------------------------- personnages
def pere_claude():
    cx=134; W=300; C='#2c2c33'
    s=shoes(cx,'#1d1d22',kind='shoe')+robe(cx,C,None,buttons='#16161a',uid='pc')
    s+=arm_down(cx,-1,'#24242a','k')
    # bras droit plié tenant un livre
    s+=f'<rect x="{cx+18}" y="318" width="62" height="78" rx="5" fill="#8c2f2a"/><rect x="{cx+18}" y="318" width="9" height="78" rx="3" fill="#6f231f"/><path d="M{cx+49} 338 v36 M{cx+38} 350 h22" stroke="#f1c75b" stroke-width="4" stroke-linecap="round"/><rect x="{cx+76}" y="322" width="5" height="70" fill="#f3ead6"/>'
    s+=limb([(cx+66,212),(cx+96,330),(cx+62,372)],34,'#24242a',shade('#24242a',1.6))+hand(cx+50,378,fill=SK['k'][0])
    s+=neck(cx,'k')
    s+=f'<path d="M{cx-22} 172 L{cx+22} 172 L{cx+22} 192 Q{cx} 200 {cx-22} 192 Z" fill="#1d1d22"/><rect x="{cx-9}" y="174" width="18" height="13" rx="2" fill="#fff"/>'
    f,ft=face(cx,'k',brow='#1a1310',iris='#3a2418',mouth='open')
    s+=f
    # barbe (avec ouverture pour la bouche)
    s+=f'<path fill-rule="evenodd" d="M{cx-44} 108 Q{cx-48} 170 {cx} 172 Q{cx+48} 170 {cx+44} 108 Q{cx+38} 128 {cx+24} 130 Q{cx} 124 {cx-24} 130 Q{cx-38} 128 {cx-44} 108 Z M{cx-17} 139 Q{cx} 134 {cx+17} 139 Q{cx+14} 153 {cx} 153 Q{cx-14} 153 {cx-17} 139 Z" fill="#1c1512"/>'
    s+=ft
    for sx in (-1,1): s+=f'<circle cx="{cx+sx*18}" cy="113" r="13.5" fill="#fff" opacity=".12"/><circle cx="{cx+sx*18}" cy="113" r="13.5" fill="none" stroke="#2a2a2e" stroke-width="2.6"/>'
    s+=f'<path d="M{cx-4.5} 112 Q{cx} 108 {cx+4.5} 112 M{cx-31.5} 111 L{cx-43} 108 M{cx+31.5} 111 L{cx+43} 108" fill="none" stroke="#2a2a2e" stroke-width="2.4" stroke-linecap="round"/>'
    s+=f'<path d="M{cx-26} 70 Q{cx-6} 60 {cx+12} 64" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".18"/>'
    return W,s+base(cx,126,'Père Claude',W,'le gardien des vieilles histoires'),dict(cx=cx,half=126,inset=20)

def crieur():
    cx=128; W=330; C='#2f7a5c'
    s=shoes(cx)+robe(cx,C,'#e3b04b',belt='#8a5a34',hem='#e3b04b',uid='cr')
    # parchemin dans la main gauche
    s+=arm_down(cx,-1,shade(C,.8),'l')
    s+=f'<g transform="rotate(-18 {cx-104} 412)"><rect x="{cx-112}" y="372" width="18" height="86" rx="9" fill="#f3e6c4"/><rect x="{cx-112}" y="372" width="18" height="10" rx="5" fill="#d9c493"/><rect x="{cx-112}" y="448" width="18" height="10" rx="5" fill="#d9c493"/><rect x="{cx-113}" y="408" width="20" height="7" fill="#b83a30"/></g>'+hand(cx-102,412)
    # trompe dans la main droite levée
    hx,hy=cx+132,196
    s+=f'<g transform="rotate(-28 {hx} {hy})"><path d="M{hx-52} {hy-7} L{hx+34} {hy-26} L{hx+34} {hy+26} L{hx-52} {hy+7} Z" fill="#e8b33a"/><ellipse cx="{hx+34}" cy="{hy}" rx="9" ry="26" fill="#c9952a"/><ellipse cx="{hx+34}" cy="{hy}" rx="5" ry="19" fill="#8a6418"/><rect x="{hx-60}" y="{hy-9}" width="10" height="18" rx="3" fill="#c9952a"/><path d="M{hx-40} {hy-6} L{hx+26} {hy-19}" stroke="#fff" stroke-width="3" opacity=".45" stroke-linecap="round"/></g>'
    s+=limb([(cx+64,214),(cx+112,270),(hx-6,hy+22)],34,shade(C,.8),shade(C,1.4))+hand(hx,hy)
    s+=neck(cx,'l')
    f,ft=face(cx,'l'); s+=f+hair_fringe(cx,'#5a3824','cr')
    # béret rouge, bandeau doré, plume (coiffe posée sur le crâne)
    s+=f'<g transform="translate(0 14)">'
    s+=f'<path d="M{cx+34} 66 Q{cx+52} 22 {cx+80} 8 Q{cx+88} 38 {cx+56} 78 Z" fill="#fbf6ea"/><path d="M{cx+42} 68 Q{cx+60} 34 {cx+78} 12" fill="none" stroke="#d8cdb4" stroke-width="2"/>'
    s+=f'<path d="M{cx-58} 66 C{cx-70} 30 {cx-40} 10 {cx} 10 C{cx+40} 10 {cx+70} 30 {cx+58} 66 Q{cx} 46 {cx-58} 66 Z" fill="#c8473a"/><path d="M{cx-58} 66 C{cx-70} 30 {cx-40} 10 {cx} 10 C{cx+40} 10 {cx+70} 30 {cx+58} 66 Q{cx} 46 {cx-58} 66 Z" fill="url(#gVol)"/><circle cx="{cx}" cy="11" r="5" fill="#a5382e"/>'
    s+=f'<path d="M{cx-43} 86 Q{cx} 62 {cx+43} 86 L{cx+47} 66 Q{cx} 44 {cx-47} 66 Z" fill="#e8b33a"/><circle cx="{cx+40}" cy="72" r="5.5" fill="#2f6fb0" stroke="#c9952a" stroke-width="2"/>'
    s+='</g>'
    return W,s+ft+base(cx+4,120,'Le crieur',W,"de l'empereur"),dict(cx=cx+4,half=120)

def pecheur():
    cx=140; W=318; C='#5f7f9c'
    s=''
    # canne à pêche tenue main droite
    a1,h1,hx=arm_hold(cx,1,shade(C,.8),'l')
    s+=shoes(cx)+robe(cx,C,'#d9c7a0',belt='#7a5233',uid='pe')
    # filet sur l'épaule gauche
    net=f'M{cx-80} 200 Q{cx-40} 196 {cx-20} 230 L{cx-52} 420 Q{cx-84} 430 {cx-100} 400 Z'
    s+=f'<clipPath id="nt"><path d="{net}"/></clipPath><path d="{net}" fill="#b08a55" opacity=".35"/><g clip-path="url(#nt)" stroke="#7a5a30" stroke-width="1.6" fill="none">'
    for k in range(-30,40): s+=f'<path d="M{cx-200+k*14} 180 l160 280 M{cx+40+k*14} 180 l-160 280"/>'
    s+=f'</g><path d="{net}" fill="none" stroke="#7a5a30" stroke-width="3"/>'
    s+=arm_down(cx,-1,shade(C,.8),'l')
    s+=f'<path d="M{hx} 60 L{hx} {FIG_H-3}" stroke="#a9794a" stroke-width="7" stroke-linecap="round"/><path d="M{hx} 60 Q{hx+34} 70 {hx+30} 150" fill="none" stroke="#555" stroke-width="1.4"/>'
    s+=f'<g transform="translate({hx+30} 168) rotate(80)"><path d="M-22 0 Q0 -15 22 0 Q0 15 -22 0 Z" fill="#6fa7c9"/><path d="M-22 0 L-36 -11 L-32 0 L-36 11 Z" fill="#4f88ab"/><circle cx="11" cy="-2" r="2.4" fill="#1d2b3a"/><path d="M-6 -7 Q4 0 -6 7" fill="none" stroke="#4f88ab" stroke-width="1.6"/></g>'
    s+=a1+h1+neck(cx,'l')
    f,ft=face(cx,'l',brow='#b9b3a8'); 
    # keffieh blanc + bandeau bleu
    s+=f'<path d="M{cx-52} 90 C{cx-60} 30 {cx-36} 12 {cx} 12 C{cx+36} 12 {cx+60} 30 {cx+52} 90 L{cx+60} 196 Q{cx+44} 206 {cx+34} 190 L{cx+40} 110 L{cx-40} 110 L{cx-34} 190 Q{cx-44} 206 {cx-60} 196 Z" fill="#f1ece0"/><path d="M{cx-52} 90 C{cx-60} 30 {cx-36} 12 {cx} 12 C{cx+36} 12 {cx+60} 30 {cx+52} 90 L{cx+60} 196 Q{cx+44} 206 {cx+34} 190 L{cx+40} 110 L{cx-40} 110 L{cx-34} 190 Q{cx-44} 206 {cx-60} 196 Z" fill="url(#gVol)" opacity=".7"/>'
    s+=f+f'<path d="M{cx-47} 96 Q{cx} 60 {cx+47} 96 L{cx+50} 70 Q{cx} 34 {cx-50} 70 Z" fill="#f1ece0"/><path d="M{cx-49} 86 Q{cx} 50 {cx+49} 86 L{cx+50} 74 Q{cx} 38 {cx-50} 74 Z" fill="#3f79b8"/>'
    # barbe blanche
    s+=f'<path fill-rule="evenodd" d="M{cx-44} 112 Q{cx-50} 178 {cx} 186 Q{cx+50} 178 {cx+44} 112 Q{cx+38} 130 {cx+22} 131 Q{cx} 124 {cx-22} 131 Q{cx-38} 130 {cx-44} 112 Z M{cx-17} 139 Q{cx} 134 {cx+17} 139 Q{cx+14} 153 {cx} 153 Q{cx-14} 153 {cx-17} 139 Z" fill="#f4f1ea"/><path d="M{cx-30} 160 Q{cx} 176 {cx+30} 160" fill="none" stroke="#d8d2c4" stroke-width="2.4" stroke-linecap="round"/>'
    return W,s+ft+base(cx,122,'Le pêcheur',W,'du Jourdain'),dict(cx=cx,half=122)

def kid(name,role,coat,panel,sk,hair,prop,uid,k=.86):
    cx=128; W=300
    s=shoes(cx,sk=sk)+robe(cx,coat,panel,belt='#7a5233',uid=uid)
    s+=arm_down(cx,-1,shade(coat,.8),sk)
    a1,h1,hx=arm_hold(cx,1,shade(coat,.8),sk)
    s+=prop(hx)+a1+h1+neck(cx,sk)
    f,ft=face(cx,sk,brow='#2a1a12' if sk!='l' else '#4a2e1c'); s+=hair(cx,'back')+f+hair(cx,'front')+ft
    return W,scaled(cx,k,s)+base(cx,112,name,W,role),dict(cx=cx,half=112)
def tobie():
    def hair(cx,w): return cap_hair(cx,'#5a3824') if w=='front' else ''
    def prop(hx): # maillet de menuisier
        return f'<path d="M{hx} 150 L{hx} 330" stroke="#a9794a" stroke-width="10" stroke-linecap="round"/><rect x="{hx-34}" y="126" width="68" height="40" rx="7" fill="#8a5a34"/><rect x="{hx-34}" y="126" width="68" height="40" rx="7" fill="url(#gVol)"/><path d="M{hx-22} 126 v40 M{hx+22} 126 v40" stroke="#6b4426" stroke-width="2"/>'
    return kid('Tobie',"l'apprenti de Joseph",'#8a6240','#eadcbc','l',hair,prop,'to')
def elie():
    def hair(cx,w):
        if w=='back': return f'<ellipse cx="{cx}" cy="84" rx="47" ry="42" fill="#2a1d18"/>'+''.join(f'<circle cx="{cx+math.cos(math.radians(a))*46:.1f}" cy="{92-math.sin(math.radians(a))*44:.1f}" r="15" fill="#2a1d18"/>' for a in range(-10,200,21))
        return f'<path d="M{cx-45} 102 Q{cx-44} 56 {cx} 56 Q{cx+44} 56 {cx+45} 102 Q{cx+30} 76 {cx+14} 82 Q{cx} 72 {cx-14} 82 Q{cx-30} 76 {cx-44} 100 Z" fill="#2a1d18"/>'
    def prop(hx): return staff(hx,96,'#9a6a3c',8)
    return kid('Élie','le petit chevrier','#b5553a','#f1ece0','t',hair,prop,'el')

def myriam():
    cx=128; W=300; C='#5e9a52'; V='#e08a2e'
    s=shoes(cx,sk='t')+robe(cx,C,'#e3b04b',hem='#e3b04b',uid='my')
    s+=veil(cx,V,long=True)
    # panier de dattes tenu devant
    s+=arm_front(cx,-1,shade(C,.8),'t',y=372)+arm_front(cx,1,shade(C,.8),'t',y=372)
    for i,(dx,dy) in enumerate([(-30,0),(-10,-6),(12,-5),(32,0),(-20,-14),(2,-17),(22,-13)]): s+=f'<ellipse cx="{cx+dx}" cy="{372+dy}" rx="11" ry="7.5" fill="{"#6b3a22" if i%2 else "#834a2a"}" transform="rotate({-20+i*13} {cx+dx} {372+dy})"/>'
    s+=f'<path d="M{cx-52} 372 L{cx+52} 372 L{cx+40} 420 Q{cx} 428 {cx-40} 420 Z" fill="#c99a55"/><path d="M{cx-50} 384 Q{cx} 392 {cx+50} 384 M{cx-46} 400 Q{cx} 408 {cx+46} 400" fill="none" stroke="#a37a3c" stroke-width="2.4"/><rect x="{cx-56}" y="366" width="112" height="10" rx="5" fill="#b3853f"/>'
    s+=hand(cx-50,392,fill=SK['t'][0])+hand(cx+50,392,fill=SK['t'][0])
    s+=neck(cx,'t'); f,ft=face(cx,'t',ears=False); s+=f+hair_fringe(cx,'#6b3a22','my')+band_on_face(cx,'#c8473a','my')
    s+=f'<circle cx="{cx-45}" cy="136" r="5" fill="#f1c75b"/><circle cx="{cx+45}" cy="136" r="5" fill="#f1c75b"/>'
    return W,s+ft+base(cx,118,'Myriam',W,'la marchande de dattes'),dict(cx=cx,half=118)

def anna():
    cx=128; W=300; C='#7a4f9e'
    s=shoes(cx)+robe(cx,C,'#d9c7a0',belt='#e3b04b',hem='#e3b04b',uid='an')
    s+=veil(cx,'#6b4391',long=True)
    s+=arm_down(cx,-1,shade(C,.8),'l')
    # étoffes pliées sur le bras droit
    s+=limb([(cx+66,212),(cx+88,326),(cx+36,356)],34,shade(C,.8),shade(C,1.4))
    for i,c in enumerate(['#c8473a','#e3b04b','#3f79b8']): s+=f'<path d="M{cx+14+i*2} {336+i*3} h{66} q8 0 8 8 v{96-i*20} q0 8 -8 8 h-{66} q-8 0 -8 -8 v-{96-i*20} q0 -8 8 -8 Z" fill="{c}" transform="translate({i*16-8} 0)"/>' if False else ''
    s+=f'<rect x="{cx+6}" y="338" width="78" height="112" rx="8" fill="#c8473a"/><rect x="{cx+6}" y="338" width="78" height="76" rx="8" fill="#e3b04b"/><rect x="{cx+6}" y="338" width="78" height="42" rx="8" fill="#3f79b8"/><path d="M{cx+6} 372 h78 M{cx+6} 406 h78" stroke="#000" stroke-width="2" opacity=".15"/><path d="M{cx+16} 440 v10 M{cx+30} 440 v10 M{cx+44} 440 v10 M{cx+58} 440 v10 M{cx+72} 440 v10" stroke="#a5382e" stroke-width="3" stroke-linecap="round"/>'
    s+=hand(cx+30,352)
    s+=neck(cx,'l'); f,ft=face(cx,'l',ears=False); s+=f+hair_fringe(cx,'#5a3824','an')+band_on_face(cx,'#e8b33a','an')
    return W,s+ft+base(cx,118,'Anna',W,'la tisserande'),dict(cx=cx,half=118)

def gardien():
    cx=128; W=312; R='#b83a30'
    a1,h1,hx=arm_hold(cx,1,'#8f2c25','t')
    # cape derrière
    s=f'<path d="M{cx-70} 190 Q{cx-112} 330 {cx-104} 520 L{cx+104} 520 Q{cx+112} 330 {cx+70} 190 Z" fill="#8f2c25"/>'
    s+=shoes(cx,sk='t')+robe(cx,R,'#9aa3ad',belt='#7a5233',uid='ga')
    # cuirasse : lames
    s+=f'<g clip-path="url(#cga)"><path d="M{cx-31} 236 h62 M{cx-31} 262 h62 M{cx-31} 288 h62 M{cx-31} 314 h62" stroke="#6f7781" stroke-width="2.4"/>'+''.join(f'<rect x="{cx-33+i*12}" y="350" width="10" height="46" rx="4" fill="#7a5233"/>' for i in range(6))+'</g>'
    s+=arm_down(cx,-1,'#8f2c25','t')
    s+=f'<path d="M{hx} 46 L{hx} {FIG_H-3}" stroke="#8a5a34" stroke-width="8" stroke-linecap="round"/><path d="M{hx} 4 L{hx+13} 44 L{hx} 56 L{hx-13} 44 Z" fill="#c3cad2"/><path d="M{hx} 4 L{hx} 56" stroke="#8d96a0" stroke-width="2"/>'
    s+=a1+h1+neck(cx,'t'); f,ft=face(cx,'t',ears=False); 
    # casque
    s+=f'<path d="M{cx-26} 26 Q{cx} -6 {cx+26} 26 L{cx+20} 34 L{cx-20} 34 Z" fill="#c8473a"/>'
    s+=f'<path d="M{cx-52} 150 Q{cx-58} 110 {cx-50} 84 L{cx-36} 96 L{cx-36} 150 Q{cx-44} 160 {cx-52} 150 Z" fill="#9aa3ad"/><path d="M{cx+52} 150 Q{cx+58} 110 {cx+50} 84 L{cx+36} 96 L{cx+36} 150 Q{cx+44} 160 {cx+52} 150 Z" fill="#8a939d"/>'
    s+=f+f'<path d="M{cx-52} 92 C{cx-56} 40 {cx-30} 24 {cx} 24 C{cx+30} 24 {cx+56} 40 {cx+52} 92 Q{cx} 66 {cx-52} 92 Z" fill="#aab3bd"/><path d="M{cx-52} 92 C{cx-56} 40 {cx-30} 24 {cx} 24 C{cx+30} 24 {cx+56} 40 {cx+52} 92 Q{cx} 66 {cx-52} 92 Z" fill="url(#gVol)"/>'
    s+=f'<path d="M{cx-53} 94 Q{cx} 66 {cx+53} 94 L{cx+52} 82 Q{cx} 54 {cx-52} 82 Z" fill="#e8b33a"/>'
    return W,s+ft+base(cx+2,120,'Le gardien',W,'de la porte'),dict(cx=cx+2,half=120)

def aubergiste():
    cx=128; W=340; C='#e9e4da'
    s=shoes(cx)+robe(cx,C,'#b83a30',belt='#7a5233',uid='au')
    s+=arm_down(cx,-1,'#cfc8ba','l')
    # pancarte COMPLET tenue main droite levée
    hx,hy=cx+124,236
    s+=f'<path d="M{hx} {hy-70} L{hx} {hy+40}" stroke="#8a5a34" stroke-width="8" stroke-linecap="round"/>'
    s+=f'<g transform="rotate(-6 {hx} {hy-96})"><rect x="{hx-66}" y="{hy-128}" width="128" height="52" rx="7" fill="#fbf6ea" stroke="#b83a30" stroke-width="4"/><text x="{hx-2}" y="{hy-93}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="23" fill="#b83a30">COMPLET</text></g>'
    s+=limb([(cx+64,214),(cx+110,300),(hx-4,hy+22)],34,'#cfc8ba','#ffffff')+hand(hx,hy)
    s+=neck(cx,'l'); f,ft=face(cx,'l',mouth='none')
    s+=f'<ellipse cx="{cx-44}" cy="100" rx="9" ry="14" fill="#6b4a36"/><ellipse cx="{cx+44}" cy="100" rx="9" ry="14" fill="#6b4a36"/>'+f
    s+=f'<path d="M{cx-12} 66 Q{cx} 60 {cx+12} 66" fill="none" stroke="#6b4a36" stroke-width="3" stroke-linecap="round"/><path d="M{cx-26} 74 Q{cx-8} 64 {cx+10} 68" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".3"/>'
    ft=brows(cx,96)+eyes(cx,113)+cheeks(cx,128)+nose(cx,124)
    ft+=f'<path d="M{cx} 137 Q{cx-12} 130 {cx-26} 138 Q{cx-14} 146 {cx} 140 Q{cx+14} 146 {cx+26} 138 Q{cx+12} 130 {cx} 137 Z" fill="#5a3824"/><path d="M{cx-8} 147 Q{cx} 152 {cx+8} 147" fill="none" stroke="#8c4a3a" stroke-width="2.6" stroke-linecap="round"/>'
    return W,s+ft+base(cx+4,120,"L'aubergiste",W,'de Bethléem'),dict(cx=cx+4,half=120)

def lamb(x,y,k=1):
    s=f'<g transform="translate({x} {y}) scale({k})">'
    for lx in (-22,-8,10,24): s+=f'<rect x="{lx-4}" y="20" width="9" height="30" rx="4" fill="#4a3a30"/>'
    for (bx,by,r) in [(-26,0,20),(-6,-10,22),(16,-8,22),(34,2,18),(-10,12,20),(14,14,20)]: s+=f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#fbf7ee"/>'
    s+=f'<circle cx="8" cy="6" r="34" fill="url(#gVol)" opacity=".5"/>'
    s+=f'<ellipse cx="-44" cy="-12" rx="17" ry="20" fill="#4a3a30"/><ellipse cx="-60" cy="-22" rx="9" ry="5" fill="#4a3a30" transform="rotate(-30 -60 -22)"/><ellipse cx="-28" cy="-24" rx="9" ry="5" fill="#4a3a30" transform="rotate(30 -28 -24)"/>'
    for bx in (-52,-40,-46): s+=f'<circle cx="{bx}" cy="-31" r="8" fill="#fbf7ee"/>'
    s+=f'<circle cx="-50" cy="-13" r="4.2" fill="#fff"/><circle cx="-38" cy="-13" r="4.2" fill="#fff"/><circle cx="-49.5" cy="-12.5" r="2.2" fill="#1d1512"/><circle cx="-37.5" cy="-12.5" r="2.2" fill="#1d1512"/><path d="M-48 -2 Q-44 2 -40 -2" fill="none" stroke="#e9a0a0" stroke-width="2" stroke-linecap="round"/>'
    return s+'</g>'
def benjamin():
    cx=118; W=334; C='#8a6240'
    a1,h1,hx=arm_hold(cx,1,shade(C,.8),'t')
    s=shoes(cx,sk='t')+robe(cx,C,'#eadcbc',belt='#5a3a22',uid='be')
    s+=arm_down(cx,-1,shade(C,.8),'t')
    s+=f'<path d="M{hx} {FIG_H-3} L{hx} 60 Q{hx} 22 {hx+24} 22 Q{hx+46} 22 {hx+46} 48 Q{hx+46} 62 {hx+34} 64" fill="none" stroke="#a9794a" stroke-width="9" stroke-linecap="round"/>'
    s+=a1+h1+neck(cx,'t'); f,ft=face(cx,'t',ears=False)
    kf=f'M{cx-52} 90 C{cx-60} 30 {cx-36} 12 {cx} 12 C{cx+36} 12 {cx+60} 30 {cx+52} 90 L{cx+62} 200 Q{cx+46} 212 {cx+34} 196 L{cx+40} 110 L{cx-40} 110 L{cx-34} 196 Q{cx-46} 212 {cx-62} 200 Z'
    s+=f'<path d="{kf}" fill="#efe6d2"/><path d="{kf}" fill="url(#gVol)" opacity=".7"/>'+f
    s+=f'<path d="M{cx-47} 96 Q{cx} 60 {cx+47} 96 L{cx+50} 70 Q{cx} 34 {cx-50} 70 Z" fill="#efe6d2"/><path d="M{cx-49} 86 Q{cx} 50 {cx+49} 86 L{cx+50} 76 Q{cx} 40 {cx-50} 76 Z" fill="#8a5a34"/>'
    s+=ft+lamb(cx+158,FIG_H-52,1.0)
    return W,s+base(cx+44,150,'Benjamin',W,'le berger'),dict(cx=cx+44,half=150)

def marie():
    cx=128; W=300; C='#f3efe6'; V='#3f79b8'
    s=shoes(cx)
    # manteau bleu derrière
    s+=f'<path d="M{cx-66} 180 Q{cx-108} 330 {cx-102} 522 L{cx+102} 522 Q{cx+108} 330 {cx+66} 180 Z" fill="#356aa3"/>'
    s+=robe(cx,C,None,belt=None,hem='#e8b33a',uid='ma')
    s+=f'<g clip-path="url(#cma)"><path d="M{cx-100} 170 L{cx-46} 170 Q{cx-62} 350 {cx-60} 540 L{cx-100} 540 Z" fill="{V}"/><path d="M{cx+100} 170 L{cx+46} 170 Q{cx+62} 350 {cx+60} 540 L{cx+100} 540 Z" fill="{V}"/><rect x="{cx-100}" y="160" width="200" height="390" fill="url(#gVolH)"/></g>'
    s+=veil(cx,V,long=True)
    # mains jointes sur le cœur
    s+=limb([(cx-66,212),(cx-82,312),(cx-22,330)],34,'#356aa3','#6fa0d6')+limb([(cx+66,212),(cx+82,312),(cx+22,330)],34,'#356aa3','#6fa0d6')
    s+=hand(cx-9,326,15)+hand(cx+9,326,15)
    s+=neck(cx,'l'); f,ft=face(cx,'l',ears=False,mouth='closed'); s+=f+hair_fringe(cx,'#6b4a36','ma')
    return W,s+ft+base(cx,118,'Marie',W),dict(cx=cx,half=118)

def joseph():
    cx=128; W=312; C='#9a6a3c'
    a1,h1,hx=arm_hold(cx,1,shade(C,.8),'l')
    s=shoes(cx)+robe(cx,C,'#eadcbc',belt='#5a3a22',uid='jo')
    s+=f'<g clip-path="url(#cjo)"><path d="M{cx-31} 170 v370 M{cx+31} 170 v370" stroke="#7b9a55" stroke-width="7"/></g>'
    s+=arm_down(cx,-1,shade(C,.8),'l')
    s+=staff(hx,70,'#8a5a34',9)+a1+h1+neck(cx,'l')
    f,ft=face(cx,'l',mouth='closed'); s+=f+cap_hair(cx,'#5a3824')
    s+=f'<path d="M{cx-44} 110 Q{cx-48} 172 {cx} 176 Q{cx+48} 172 {cx+44} 110 Q{cx+38} 130 {cx+22} 132 Q{cx} 126 {cx-22} 132 Q{cx-38} 130 {cx-44} 110 Z" fill="#5a3824"/>'
    ft=brows(cx,96)+eyes(cx,113)+cheeks(cx,128)+nose(cx,124)+f'<path d="M{cx-11} 142 Q{cx} 150 {cx+11} 142" fill="none" stroke="#f3d9c0" stroke-width="3" stroke-linecap="round"/>'
    return W,s+ft+base(cx+2,120,'Joseph',W),dict(cx=cx+2,half=120)

def beast(kind):
    cx=165; W=330
    if kind=='ane': C,CD,MZ,name,role='#9a9aa0','#7f7f86','#ece9e3','Bourricot',"l'âne"
    else: C,CD,MZ,name,role='#8a5a3a','#6f4428','#e2b184','Le bœuf','de la crèche'
    s=''
    # queue
    s+=f'<path d="M{cx+92} 440 Q{cx+140} 430 {cx+132} 492" fill="none" stroke="{CD}" stroke-width="9" stroke-linecap="round"/><ellipse cx="{cx+131}" cy="500" rx="9" ry="15" fill="#3a3030"/>'
    # pattes arrière
    for sx in (-1,1):
        s+=f'<ellipse cx="{cx+sx*84}" cy="{FIG_H-30}" rx="40" ry="30" fill="{CD}"/><path d="M{cx+sx*84-34} {FIG_H-12} Q{cx+sx*84} {FIG_H-22} {cx+sx*84+34} {FIG_H-12} L{cx+sx*84+30} {FIG_H-1} L{cx+sx*84-30} {FIG_H-1} Z" fill="#3a3030"/>'
    # corps
    s+=f'<ellipse cx="{cx}" cy="405" rx="104" ry="138" fill="{C}"/><clipPath id="bb{kind}"><ellipse cx="{cx}" cy="405" rx="104" ry="138"/></clipPath><g clip-path="url(#bb{kind})">'
    s+=f'<ellipse cx="{cx}" cy="450" rx="56" ry="90" fill="#fff" opacity=".22"/>'
    if kind=='ane':
        s+=f'<path d="M{cx-120} 300 Q{cx} 348 {cx+120} 300 L{cx+120} 352 Q{cx} 400 {cx-120} 352 Z" fill="#c8473a"/><path d="M{cx-120} 312 Q{cx} 360 {cx+120} 312 M{cx-120} 340 Q{cx} 388 {cx+120} 340" fill="none" stroke="#f1c75b" stroke-width="5"/>'
    s+=f'<ellipse cx="{cx}" cy="405" rx="104" ry="138" fill="url(#gVol)"/></g>'
    # pattes avant
    for sx in (-1,1):
        x=cx+sx*40
        s+=f'<rect x="{x-21}" y="400" width="42" height="{FIG_H-400-1}" rx="18" fill="{C}"/><rect x="{x-21}" y="400" width="42" height="{FIG_H-400-1}" rx="18" fill="url(#gVolH)"/><path d="M{x-21} {FIG_H-22} h42 v12 q0 9 -9 9 h-24 q-9 0 -9 -9 Z" fill="#3a3030"/>'
    # tête
    hy=178
    if kind=='ane':
        for sx in (-1,1): s+=f'<g transform="rotate({sx*13} {cx+sx*44} {hy-50})"><ellipse cx="{cx+sx*44}" cy="{hy-104}" rx="23" ry="68" fill="{C}"/><ellipse cx="{cx+sx*44}" cy="{hy-98}" rx="11" ry="48" fill="#e7b9b0"/></g>'
    else:
        for sx in (-1,1):
            s+=f'<path d="M{cx+sx*52} {hy-52} Q{cx+sx*112} {hy-62} {cx+sx*104} {hy-128} Q{cx+sx*82} {hy-92} {cx+sx*44} {hy-78} Z" fill="#f4eedd"/><path d="M{cx+sx*52} {hy-52} Q{cx+sx*112} {hy-62} {cx+sx*104} {hy-128}" fill="none" stroke="#cfc4a8" stroke-width="3" opacity=".7"/>'
            s+=f'<ellipse cx="{cx+sx*84}" cy="{hy-22}" rx="26" ry="15" fill="{CD}" transform="rotate({sx*-18} {cx+sx*84} {hy-22})"/><ellipse cx="{cx+sx*86}" cy="{hy-21}" rx="14" ry="7" fill="#e7b9b0" transform="rotate({sx*-18} {cx+sx*86} {hy-21})"/>'
    head=f'M{cx-70} {hy} C{cx-74} {hy-72} {cx-40} {hy-96} {cx} {hy-96} C{cx+40} {hy-96} {cx+74} {hy-72} {cx+70} {hy} C{cx+86} {hy+30} {cx+84} {hy+96} {cx} {hy+98} C{cx-84} {hy+96} {cx-86} {hy+30} {cx-70} {hy} Z'
    s+=f'<path d="{head}" fill="{C}"/><clipPath id="bh{kind}"><path d="{head}"/></clipPath><g clip-path="url(#bh{kind})">'
    s+=f'<ellipse cx="{cx}" cy="{hy+62}" rx="84" ry="52" fill="{MZ}"/>'
    if kind!='ane': s+=f'<path d="M{cx-20} {hy-100} Q{cx} {hy-58} {cx+20} {hy-100} Z" fill="#f4eedd"/>'
    s+=f'<path d="{head}" fill="url(#gVol)"/></g>'
    if kind=='ane': s+=f'<path d="M{cx-22} {hy-86} Q{cx-10} {hy-116} {cx} {hy-92} Q{cx+10} {hy-116} {cx+22} {hy-86} Q{cx} {hy-70} {cx-22} {hy-86} Z" fill="#4a4a50"/>'
    s+=eyes(cx,hy-12,dx=28,r=12,iris='#2b2860')+brows(cx,hy-36,dx=28,col='#3a3030',w=4)
    s+=f'<ellipse cx="{cx-22}" cy="{hy+44}" rx="7" ry="10" fill="#3a3030" opacity=".75"/><ellipse cx="{cx+22}" cy="{hy+44}" rx="7" ry="10" fill="#3a3030" opacity=".75"/>'
    s+=smile_open(cx,hy+68,w=22,h=15)
    return W,s+base(cx,140,name,W,role),dict(cx=cx,half=140)
def ane(): return beast('ane')
def boeuf(): return beast('boeuf')
def etoile():
    cx=180; W=360; cy=195; R=158; r=78
    pts=[]
    for k in range(10):
        a=math.radians(-90+k*36); rr=R if k%2==0 else r; pts.append(f'{cx+math.cos(a)*rr:.1f} {cy+math.sin(a)*rr:.1f}')
    d='M'+' L'.join(pts)+' Z'
    s=f'<defs><linearGradient id="gBeam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9a0"/><stop offset="1" stop-color="#fff6d6"/></linearGradient><radialGradient id="gStar" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#fff0a6"/><stop offset=".55" stop-color="#fbd04e"/><stop offset="1" stop-color="#eeaa2c"/></radialGradient></defs>'
    s+=f'<path d="M{cx-58} {cy+40} L{cx+58} {cy+40} L{cx+112} {FIG_H} L{cx-112} {FIG_H} Z" fill="url(#gBeam)"/>'
    for (x,y,q) in [(cx-50,400,9),(cx+38,372,7),(cx+62,470,10),(cx-70,500,7),(cx+4,455,6),(cx-12,520,8)]:
        s+=f'<path d="M{x} {y-q} Q{x+q*.18} {y-q*.18} {x+q} {y} Q{x+q*.18} {y+q*.18} {x} {y+q} Q{x-q*.18} {y+q*.18} {x-q} {y} Q{x-q*.18} {y-q*.18} {x} {y-q} Z" fill="#f2b632"/>'
    s+=f'<path d="{d}" fill="#e3a12a" stroke="#e3a12a" stroke-width="30" stroke-linejoin="round"/><path d="{d}" fill="url(#gStar)" stroke="url(#gStar)" stroke-width="18" stroke-linejoin="round"/>'
    s+=f'<path d="M{cx-18} {cy-118} Q{cx-30} {cy-70} {cx-78} {cy-52}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".5"/>'
    for sx in (-1,1): s+=f'<ellipse cx="{cx+sx*26}" cy="{cy-4}" rx="9" ry="12" fill="#3a2a1a"/><circle cx="{cx+sx*26-3}" cy="{cy-9}" r="3.4" fill="#fff"/><circle cx="{cx+sx*44}" cy="{cy+20}" r="11" fill="#f08a6a" opacity=".5" filter="url(#soft)"/>'
    s+=f'<path d="M{cx-17} {cy+22} Q{cx} {cy+18} {cx+17} {cy+22} Q{cx+12} {cy+40} {cx} {cy+40} Q{cx-12} {cy+40} {cx-17} {cy+22} Z" fill="#8c2b33"/><ellipse cx="{cx}" cy="{cy+35}" rx="8" ry="4" fill="#e98b8b"/>'
    return W,s+base(cx,130,"L'étoile",W,'sur la route de Bethléem'),dict(cx=cx,half=130)
ALL=[('02-pere-claude',pere_claude),('03-crieur',crieur),('04-pecheur',pecheur),('05-bourricot',ane),('06-tobie',tobie),('07-myriam',myriam),('08-elie',elie),('09-gardien',gardien),('10-anna',anna),('11-etoile',etoile),('12-aubergiste',aubergiste),('13-benjamin',benjamin),('14-boeuf',boeuf),('15-marie',marie),('16-joseph',joseph)]
