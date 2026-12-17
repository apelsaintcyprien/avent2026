import random, base64, math, subprocess
F=lambda w:base64.b64encode(open(f'/home/claude/affiche/fonts/package/files/fredoka-latin-{w}-normal.woff2','rb').read()).decode()
FONT=f'<style>@font-face{{font-family:Fredoka;font-weight:500;src:url(data:font/woff2;base64,{F(500)})}}@font-face{{font-family:Fredoka;font-weight:600;src:url(data:font/woff2;base64,{F(600)})}}@font-face{{font-family:Fredoka;font-weight:700;src:url(data:font/woff2;base64,{F(700)})}}text{{font-family:Fredoka}}</style>'
def wrap(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm"><defs>{FONT}<radialGradient id="vg" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#3a2410" stop-opacity=".30"/></radialGradient><filter id="b6"><feGaussianBlur stdDeviation="5"/></filter><filter id="b2"><feGaussianBlur stdDeviation="2"/></filter><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#2a1a08" flood-opacity=".35"/></filter></defs>{body}</svg>'
def render(name,svg,w): open(name+'.svg','w').write(svg); subprocess.run(['node','/home/claude/sil/render.js',name+'.svg',name+'.png','1'],check=True)
W,H=2040,1148   # un peu plus grand que 1920x1080 pour un léger travelling
# ---------- bibliothèque (décor de Père Claude)
random.seed(7); cols=['#b5413a','#2f7a5c','#3f6fa8','#d9a441','#7a4f9e','#8a5a34','#c9742e','#4a8a8a','#9a3a4a','#e3cfa0']
b=f'<rect width="{W}" height="{H}" fill="#f0dcb8"/><rect width="{W}" height="{H}" fill="#e9cf9f" opacity=".5"/>'
b+='<g filter="url(#b2)">'
for sx in (60,1390):
    b+=f'<rect x="{sx}" y="40" width="590" height="{H}" rx="10" fill="#8a5c36"/><rect x="{sx+22}" y="62" width="546" height="{H}" fill="#5f3d22"/>'
    for r in range(5):
        y0=62+r*222; x=sx+30
        while x<sx+540:
            w=random.choice([26,30,34,40,46]); h=random.randint(130,190)
            if random.random()<.1: x+=w; continue
            c=random.choice(cols); b+=f'<rect x="{x}" y="{y0+200-h}" width="{w}" height="{h}" rx="4" fill="{c}"/><rect x="{x+4}" y="{y0+200-h+16}" width="{w-8}" height="6" fill="#fff" opacity=".35"/><rect x="{x+4}" y="{y0+200-h+28}" width="{w-8}" height="3" fill="#fff" opacity=".25"/><rect x="{x}" y="{y0+200-h}" width="5" height="{h}" fill="#000" opacity=".15"/>'
            x+=w+3
        b+=f'<rect x="{sx+14}" y="{y0+200}" width="562" height="22" fill="#8a5c36"/><rect x="{sx+22}" y="{y0+222}" width="546" height="10" fill="#000" opacity=".25"/>'
# fenêtre en ogive au centre
b+=f'<path d="M800 760 L800 330 Q800 130 1020 110 Q1240 130 1240 330 L1240 760 Z" fill="#8a5c36"/><path d="M826 760 L826 336 Q826 160 1020 138 Q1214 160 1214 336 L1214 760 Z" fill="#cfe6f2"/><path d="M826 760 L826 336 Q826 160 1020 138 Q1214 160 1214 336 L1214 760 Z" fill="#fff6c9" opacity=".55"/><path d="M1020 138 V760 M826 420 H1214 M826 600 H1214" stroke="#8a5c36" stroke-width="16"/>'
b+=f'<rect x="700" y="760" width="640" height="30" rx="8" fill="#7a5030"/></g>'
b+=f'<rect y="{H-150}" width="{W}" height="150" fill="#6b4426"/><rect y="{H-150}" width="{W}" height="14" fill="#8a5c36"/>'
b+=f'<path d="M826 150 L1214 150 L1500 {H} L560 {H} Z" fill="#fff3c0" opacity=".16"/><rect width="{W}" height="{H}" fill="url(#vg)"/>'
render('bg_lib',wrap(W,H,b),W)
# ---------- le très vieux livre
k=f'<rect width="{W}" height="{H}" fill="#7a5030"/>'
for i in range(6): k+=f'<rect y="{i*200}" width="{W}" height="196" fill="{"#84583a" if i%2 else "#7c5234"}"/><path d="M0 {i*200+60} Q{W/2} {i*200+90} {W} {i*200+50} M0 {i*200+130} Q{W/2} {i*200+110} {W} {i*200+140}" stroke="#5f3d22" stroke-width="3" fill="none" opacity=".35"/>'
k+=f'<ellipse cx="{W/2}" cy="{H/2+20}" rx="780" ry="470" fill="#fff0b8" opacity=".30" filter="url(#b6)"/>'
bx,by,bw,bh=W/2-330,H/2-400,660,800
k+=f'<g transform="rotate(-4 {W/2} {H/2})" filter="url(#sh)"><rect x="{bx+18}" y="{by+16}" width="{bw}" height="{bh}" rx="14" fill="#efe3c4"/><path d="M{bx+bw+4} {by+40} v{bh-50} M{bx+bw+10} {by+46} v{bh-60}" stroke="#cdbb92" stroke-width="3"/>'
k+=f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="20" fill="#7b2f28"/><rect x="{bx}" y="{by}" width="70" height="{bh}" rx="20" fill="#5e211c"/><rect x="{bx+28}" y="{by+28}" width="{bw-56}" height="{bh-56}" rx="12" fill="none" stroke="#e8b33a" stroke-width="7"/><rect x="{bx+46}" y="{by+46}" width="{bw-92}" height="{bh-92}" rx="8" fill="none" stroke="#e8b33a" stroke-width="2.5" opacity=".8"/>'
for (qx,qy) in [(bx+28,by+28),(bx+bw-28,by+28),(bx+28,by+bh-28),(bx+bw-28,by+bh-28)]: k+=f'<circle cx="{qx}" cy="{qy}" r="20" fill="#e8b33a"/><circle cx="{qx}" cy="{qy}" r="9" fill="#c9952a"/>'
k+=f'<path d="M{W/2+18} {by+200} v330 M{W/2-92} {by+310} h220" stroke="#e8b33a" stroke-width="34" stroke-linecap="round"/><path d="M{W/2+18} {by+200} v330 M{W/2-92} {by+310} h220" stroke="#f6d777" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
k+=f'<text x="{W/2+18}" y="{by+660}" text-anchor="middle" font-size="64" font-weight="600" fill="#e8b33a" letter-spacing="10">LA BIBLE</text>'
k+=f'<path d="M{bx+bw-150} {by+bh-6} v120 l22 -26 l22 26 v-120 Z" fill="#2f6fb0"/><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="20" fill="#fff" opacity=".05"/></g><rect width="{W}" height="{H}" fill="url(#vg)"/>'
render('bg_book',wrap(W,H,k),W)
# ---------- la carte du voyage (les 14 étapes sont ajoutées image par image)
def bez(p0,p1,p2,p3,t): return tuple((1-t)**3*a+3*(1-t)**2*t*b_+3*(1-t)*t*t*c+t**3*d for a,b_,c,d in zip(p0,p1,p2,p3))
segs=[((430,380),(700,260),(760,520),(1000,470)),((1000,470),(1240,420),(1180,700),(1420,650)),((1420,650),(1540,625),(1570,740),(1610,800))]
pts=[bez(*segs[int(min(2.999,u))],min(1,u-int(min(2.999,u)))) for u in [i*3/400 for i in range(401)]]
import numpy as np
d=np.cumsum([0]+[math.dist(pts[i],pts[i+1]) for i in range(400)]); STOPS=[pts[int(np.searchsorted(d,d[-1]*(i+.5)/14))] for i in range(14)]
m=f'<rect width="{W}" height="{H}" fill="#7a5030"/>'
for i in range(6): m+=f'<rect y="{i*200}" width="{W}" height="196" fill="{"#84583a" if i%2 else "#7c5234"}"/>'
m+=f'<g transform="rotate(-1.5 {W/2} {H/2})"><path filter="url(#sh)" d="M250 170 Q640 140 1020 165 Q1420 190 1790 160 Q1815 420 1795 620 Q1780 850 1800 975 Q1400 1000 1020 980 Q620 960 245 990 Q225 760 240 560 Q255 360 250 170 Z" fill="#f6e7c3"/><path d="M250 170 Q640 140 1020 165 Q1420 190 1790 160 Q1815 420 1795 620 Q1780 850 1800 975 Q1400 1000 1020 980 Q620 960 245 990 Q225 760 240 560 Q255 360 250 170 Z" fill="none" stroke="#d2b47a" stroke-width="10"/>'
m+=f'<text x="{W/2}" y="262" text-anchor="middle" font-size="58" font-weight="600" fill="#8a5a2b" letter-spacing="3">La carte du voyage</text>'
for (hx,hy,hs) in [(1280,330,1.0),(700,720,.9),(1000,800,.8)]: m+=f'<path d="M{hx-120*hs} {hy} Q{hx-60*hs} {hy-70*hs} {hx} {hy} Q{hx+70*hs} {hy-90*hs} {hx+150*hs} {hy}" fill="none" stroke="#c9a56a" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
m+='<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts[::4])+'" fill="none" stroke="#b5413a" stroke-width="9" stroke-dasharray="4 22" stroke-linecap="round"/>'
m+=f'<g transform="translate(360 372)"><rect x="-50" y="-34" width="46" height="46" fill="#efe3c4" stroke="#8a5a2b" stroke-width="5"/><rect x="-6" y="-56" width="54" height="68" fill="#efe3c4" stroke="#8a5a2b" stroke-width="5"/><rect x="12" y="-22" width="16" height="34" fill="#8a5a2b"/></g><text x="352" y="446" text-anchor="middle" font-size="44" font-weight="600" fill="#2b2860">Nazareth</text>'
sx,sy=1668,800
m+=f'<path d="M{sx} {sy-52} L{sx+14} {sy-16} L{sx+52} {sy-14} L{sx+22} {sy+10} L{sx+32} {sy+48} L{sx} {sy+26} L{sx-32} {sy+48} L{sx-22} {sy+10} L{sx-52} {sy-14} L{sx-14} {sy-16} Z" fill="#f2b632" stroke="#e0a12a" stroke-width="8" stroke-linejoin="round"/><text x="{sx-20}" y="{sy+110}" text-anchor="middle" font-size="44" font-weight="600" fill="#2b2860">Bethléem</text></g><rect width="{W}" height="{H}" fill="url(#vg)"/>'
render('bg_map',wrap(W,H,m),W)
import json; json.dump(STOPS,open('stops.json','w'))
# ---------- carton titre et carton de fin
t=f'<g filter="url(#sh)"><rect x="321" y="351" width="1278" height="376" rx="42" fill="#2b2860"/></g><circle cx="489" cy="539" r="120" fill="#e6a92e"/><text x="489" y="594" text-anchor="middle" font-size="160" font-weight="700" fill="#fff">2</text><text x="640" y="462" font-size="43" font-weight="500" fill="#f6cd7c" letter-spacing="5">ENQUÊTE DE L\'AVENT</text><text x="636" y="570" font-size="84" font-weight="700" fill="#fff">Père Claude</text><text x="640" y="654" font-size="42" font-weight="500" fill="#f6c48a">Le gardien des vieilles histoires · Nazareth</text>'
render('title',wrap(1920,1080,t),1920)
e=('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9b6dc"/><stop offset=".45" stop-color="#f0c3b4"/><stop offset=".75" stop-color="#f8dfae"/></linearGradient><radialGradient id="sun" cx=".5" cy=".62" r=".45"><stop offset="0" stop-color="#fff3bf" stop-opacity=".95"/><stop offset="1" stop-color="#fff3bf" stop-opacity="0"/></radialGradient></defs>'
 '<rect width="1920" height="1080" fill="url(#sky)"/><rect width="1920" height="1080" fill="url(#sun)"/>'
 '<path d="M0 760 Q480 690 960 760 Q1440 830 1920 740 V1080 H0 Z" fill="#e6b39c"/><path d="M0 860 Q600 800 1100 850 Q1500 890 1920 840 V1080 H0 Z" fill="#e3c48d"/>'
 '<g transform="translate(260 800)"><rect x="-9" y="-70" width="18" height="90" rx="6" fill="#7a5233"/><circle cx="-34" cy="-96" r="52" fill="#8db36a"/><circle cx="30" cy="-110" r="60" fill="#9cc078"/><circle cx="6" cy="-150" r="50" fill="#a8cb86"/><ellipse cx="0" cy="24" rx="70" ry="9" fill="#000" opacity=".12"/></g>'
 '<g fill="#5f8f4f"><path d="M1600 700 q-28 110 0 190 q28 -80 0 -190 Z"/><path d="M1672 760 q-20 80 0 140 q20 -60 0 -140 Z"/></g>'
 '<text x="960" y="330" text-anchor="middle" font-size="56" font-weight="500" fill="#b5413a" letter-spacing="8">ENQUÊTE DE L\'AVENT</text><text x="960" y="480" text-anchor="middle" font-size="116" font-weight="700" fill="#2b2860">Demain : témoin n°3…</text>')
render('endcard',wrap(1920,1080,e),1920)
print('scenes ok')
