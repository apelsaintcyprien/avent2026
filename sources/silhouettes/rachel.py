from lib import *
def rachel():
    cx=128; W=334; T='#2e8c90'; TD='#236f76'; R='#cf4f40'
    s=''
    # pieds
    s+=sandal(cx-30,FIG_H-14,1)+sandal(cx+30,FIG_H-14,-1)
    # tunique
    body=f'M{cx-48} 176 Q{cx-74} 178 {cx-77} 208 L{cx-92} 514 Q{cx-92} 528 {cx-78} 528 L{cx+78} 528 Q{cx+92} 528 {cx+92} 514 L{cx+77} 208 Q{cx+74} 178 {cx+48} 176 Z'
    s+=f'<clipPath id="cb"><path d="{body}"/></clipPath><path d="{body}" fill="{T}"/><g clip-path="url(#cb)">'
    s+=f'<rect x="{cx-31}" y="170" width="62" height="370" fill="#e3b04b"/>'
    s+=f'<rect x="{cx-31}" y="170" width="5" height="370" fill="#000" opacity=".10"/><rect x="{cx+26}" y="170" width="5" height="370" fill="#000" opacity=".10"/>'
    for y in (222,250,278,306,378,406,434,462,490): s+=f'<circle cx="{cx}" cy="{y}" r="3.4" fill="#b83a30"/>'
    s+=f'<rect x="{cx-100}" y="504" width="200" height="6" fill="#e3b04b" opacity=".9"/>'
    s+=f'<rect x="{cx-100}" y="347" width="200" height="7" fill="#000" opacity=".16" filter="url(#soft1)"/>'
    s+=f'<rect x="{cx-100}" y="326" width="200" height="24" fill="{R}"/>'
    s+=f'<path d="M{cx-100} 332 h200 M{cx-100} 344 h200" stroke="#f1c75b" stroke-width="1.8" stroke-dasharray="5 4" fill="none"/>'
    s+=f'<rect x="{cx-100}" y="160" width="200" height="390" fill="url(#gVolH)"/>'
    s+=f'<ellipse cx="{cx}" cy="186" rx="60" ry="16" fill="#000" opacity=".22" filter="url(#soft)"/></g>'
    # bras gauche (baissé)
    s+=limb([(cx-66,212),(cx-98,392)],34,TD,'#5fb3b3')
    s+=f'<rect x="{cx-116}" y="388" width="34" height="9" rx="3" fill="#e3b04b" transform="rotate(10 {cx-99} 392)"/>'+hand(cx-102,412)
    # loupe + bras droit (levé)
    hx,hy=cx+134,172
    s+=f'<path d="M{hx+2} {hy-6} L{hx+12} {hy-44}" stroke="#8a5a34" stroke-width="9" stroke-linecap="round"/>'
    s+=f'<circle cx="{hx+18}" cy="{hy-78}" r="33" fill="#e4eef2"/><path d="M{hx-2} {hy-92} A26 26 0 0 1 {hx+22} {hy-104}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".9"/>'
    s+=f'<circle cx="{hx+18}" cy="{hy-78}" r="33" fill="none" stroke="#e8b33a" stroke-width="8"/><circle cx="{hx+18}" cy="{hy-78}" r="36.5" fill="none" stroke="#c9952a" stroke-width="1.5"/>'
    s+=limb([(cx+64,214),(cx+116,262),(hx-4,hy+22)],34,TD,'#5fb3b3')
    s+=f'<rect x="{hx-20}" y="{hy+10}" width="34" height="9" rx="3" fill="#e3b04b" transform="rotate(-12 {hx-3} {hy+14})"/>'+hand(hx,hy)
    # capuche
    hood=f'M{cx-63} 150 C{cx-72} 62 {cx-54} 8 {cx} 8 C{cx+54} 8 {cx+72} 62 {cx+63} 150 C{cx+61} 178 {cx+42} 188 {cx+26} 193 Q{cx} 205 {cx-26} 193 C{cx-42} 188 {cx-61} 178 {cx-63} 150 Z'
    s+=f'<path d="{hood}" fill="{R}"/><path d="{hood}" fill="url(#gVol)"/>'
    s+=f'<path d="M{cx-34} 22 Q{cx-8} 12 {cx+18} 18" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".45"/>'
    # visage
    s+=f'<ellipse cx="{cx}" cy="112" rx="43" ry="51" fill="url(#gSkin)"/>'
    s+=f'<clipPath id="cf"><ellipse cx="{cx}" cy="112" rx="43" ry="51"/></clipPath><g clip-path="url(#cf)">'
    s+=f'<path d="M{cx-46} 108 Q{cx-30} 74 {cx} 82 Q{cx+30} 74 {cx+46} 108 L{cx+46} 50 L{cx-46} 50 Z" fill="#5a3824"/>'
    s+=f'<path d="M{cx-44} 92 Q{cx} 44 {cx+44} 92" fill="none" stroke="#e8b33a" stroke-width="7.5"/>'
    for k in range(7):
        import math; a=math.radians(-58+k*19.3); s+=f'<circle cx="{cx+math.sin(a)*40:.1f}" cy="{92-math.cos(a)*22.5+1:.1f}" r="1.7" fill="#fff3d0"/>'
    s+='</g>'
    # écharpe sous le menton
    s+=f'<path d="M{cx-43} 132 Q{cx-40} 166 {cx} 166 Q{cx+40} 166 {cx+43} 132 Q{cx+52} 170 {cx+26} 190 Q{cx} 202 {cx-26} 190 Q{cx-52} 170 {cx-43} 132 Z" fill="#c2473a"/>'
    s+=f'<path d="M{cx-38} 172 Q{cx} 190 {cx+38} 172 M{cx-28} 183 Q{cx} 196 {cx+28} 183" fill="none" stroke="#a5382e" stroke-width="2.6" stroke-linecap="round"/>'
    s+=brows(cx,96)+eyes(cx,113)+cheeks(cx,128)+nose(cx,124)+smile_open(cx,140)
    return W,s+base(cx+4,120,'Rachel',W,'la voisine'),dict(cx=cx+4,half=120)
