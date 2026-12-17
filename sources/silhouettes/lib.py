# Silhouettes en pied pour la crèche — bibliothèque commune (unités : mm)
import base64, os
BASE_H = 50          # hauteur du socle imprimé
FIG_H = 550          # hauteur du personnage (tête-pieds)
H = FIG_H + BASE_H   # 600 mm
FONT = base64.b64encode(open('/home/claude/affiche/fonts/package/files/fredoka-latin-600-normal.woff2','rb').read()).decode()
FONT_EXT = base64.b64encode(open('/home/claude/affiche/fonts/package/files/fredoka-latin-ext-600-normal.woff2','rb').read()).decode()

DEFS = '''
<linearGradient id="gSkin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6d6b2"/><stop offset="1" stop-color="#e6b98e"/></linearGradient>
<linearGradient id="gSkinD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9a877"/><stop offset="1" stop-color="#c48f5f"/></linearGradient>
<radialGradient id="gVol" cx=".32" cy=".22" r=".95"><stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".20"/></radialGradient>
<linearGradient id="gVolH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".20"/><stop offset=".22" stop-color="#fff" stop-opacity=".10"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".24"/></linearGradient>
<linearGradient id="gSkinT" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6b78a"/><stop offset="1" stop-color="#cf9a6c"/></linearGradient>
<linearGradient id="gSkinK" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#80583f"/><stop offset="1" stop-color="#5f3f2c"/></linearGradient>
<linearGradient id="gSand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ecd3a2"/><stop offset="1" stop-color="#dcbb80"/></linearGradient>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="soft1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.6"/></filter>
'''

def eyes(cx, y, dx=18, r=9.5, iris='#6b4226', look=(0,0)):
    s = ''
    for sx in (-1, 1):
        x = cx + sx*dx
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/><circle cx="{x+look[0]}" cy="{y+look[1]}" r="{r*.68}" fill="{iris}"/><circle cx="{x+look[0]}" cy="{y+look[1]}" r="{r*.36}" fill="#2a1a12"/><circle cx="{x+look[0]-r*.25}" cy="{y+look[1]-r*.28}" r="{r*.2}" fill="#fff"/>'
    return s

def brows(cx, y, dx=18, col='#4a2e1c', w=3.2, tilt=3):
    return (f'<path d="M{cx-dx-9} {y+tilt} Q{cx-dx} {y-4} {cx-dx+9} {y}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{cx+dx-9} {y} Q{cx+dx} {y-4} {cx+dx+9} {y+tilt}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')

def cheeks(cx, y, dx=27, r=8, col='#f08a8a'):
    return ''.join(f'<circle cx="{cx+s*dx}" cy="{y}" r="{r}" fill="{col}" opacity=".45" filter="url(#soft)"/>' for s in (-1,1))

def nose(cx, y, col='#c98f66'):
    return f'<path d="M{cx+1} {y-9} Q{cx-5} {y+3} {cx+3} {y+4}" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/>'

def smile_open(cx, y, w=15, h=11):
    return (f'<path d="M{cx-w} {y} Q{cx} {y-3} {cx+w} {y} Q{cx+w*.7} {y+h} {cx} {y+h} Q{cx-w*.7} {y+h} {cx-w} {y} Z" fill="#8c2b33"/>'
            f'<path d="M{cx-w+2.5} {y+.3} Q{cx} {y-2.2} {cx+w-2.5} {y+.3} L{cx+w-4} {y+3.6} Q{cx} {y+2.4} {cx-w+4} {y+3.6} Z" fill="#fff"/>'
            f'<ellipse cx="{cx}" cy="{y+h-2.6}" rx="{w*.45}" ry="2.8" fill="#e98b8b"/>')

def smile(cx, y, w=11, col='#8c4a3a'):
    return f'<path d="M{cx-w} {y} Q{cx} {y+8} {cx+w} {y}" fill="none" stroke="{col}" stroke-width="2.8" stroke-linecap="round"/>'

def limb(pts, w, col, hi=None):
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
    s = f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    if hi:
        s += f'<path d="{d}" fill="none" stroke="{hi}" stroke-width="{w*.22}" stroke-linecap="round" stroke-linejoin="round" opacity=".55" transform="translate({-w*.18} {-w*.12})"/>'
    return s

def hand(x, y, r=16, fill='url(#gSkin)'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#gVol)" opacity=".7"/>'

def sandal(x, y, flip=1, skin='url(#gSkin)'):
    return (f'<ellipse cx="{x}" cy="{y}" rx="25" ry="10.5" fill="{skin}"/>'
            f'<path d="M{x-25} {y+4} Q{x} {y+15} {x+25} {y+4} L{x+25} {y+8} Q{x} {y+18} {x-25} {y+8} Z" fill="#7a5233"/>'
            f'<path d="M{x-12*flip} {y-9} Q{x-4*flip} {y} {x-10*flip} {y+9}" fill="none" stroke="#7a5233" stroke-width="4.5" stroke-linecap="round"/>'
            f'<path d="M{x+8*flip} {y-10} Q{x+15*flip} {y} {x+9*flip} {y+9}" fill="none" stroke="#7a5233" stroke-width="4.5" stroke-linecap="round"/>')

def base(cx, half, name, W, role=''):
    """Socle imprimé (avec 3 mm de fond perdu) + nom + rôle."""
    y0 = FIG_H
    t = (f'<text x="{cx}" y="{y0+24}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="21" fill="#2b2860">{name}</text>'
         f'<text x="{cx}" y="{y0+40}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="11.5" fill="#8a5a2b">{role}</text>') if role else \
        f'<text x="{cx}" y="{y0+BASE_H*.5+8.5}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="25" fill="#2b2860">{name}</text>'
    return (f'<rect x="{cx-half-3}" y="{y0}" width="{2*half+6}" height="{BASE_H+3}" fill="url(#gSand)"/>'
            f'<path d="M{cx-half-3} {y0} h{2*half+6} v4 h-{2*half+6} Z" fill="#fff" opacity=".35"/>'+t)

def svg(W, body, extra_defs=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm"><defs>{DEFS}{extra_defs}'
            f'<style>@font-face{{font-family:Fredoka;font-weight:600;src:url(data:font/woff2;base64,{FONT_EXT}) format("woff2");unicode-range:U+0100-02BA,U+0152-0153}}'
            f'@font-face{{font-family:Fredoka;font-weight:600;src:url(data:font/woff2;base64,{FONT}) format("woff2");unicode-range:U+0000-00FF,U+2018-201D}}</style></defs>{body}</svg>')
