import sys, subprocess, importlib, numpy as np, cv2, ezdxf, json
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from lib import *
PW,PH=400,600; K=580/600; MARK=10; T=5.2; SC=4   # page, centre des repères, largeur d'encoche, px/mm
OFF=3.0                                  # marge blanche autour du dessin
FOOT_W,FOOT_H,SLOT_P,SLOT_F=120,70,30,40
WIDTHS={}; NPTS={}; CLOSE_R=15
def foot_poly(x,y):
    import math
    pts=[(x,y+FOOT_H),(x,y+FOOT_H-8)]
    for k in range(0,41):
        a=math.pi*(1-k/40); pts.append((x+FOOT_W/2+math.cos(a)*FOOT_W/2, y+FOOT_H-8-math.sin(a)*(FOOT_H-8)))
    pts+=[(x+FOOT_W,y+FOOT_H)]
    p=Polygon(pts).difference(box(x+FOOT_W/2-T/2,y-1,x+FOOT_W/2+T/2,y+SLOT_F))
    return p
def build(name,fn,oy=None):
    global PW; import math
    W,body,b=fn(); open(f'out/{name}.svg','w').write(svg(W,body))
    subprocess.run(['node','render.js',f'out/{name}.svg',f'out/{name}.png',str(SC)],check=True)
    a=cv2.imread(f'out/{name}.png',cv2.IMREAD_UNCHANGED)[:,:,3]
    m=(a>24).astype(np.uint8)*255; m[int(FIG_H*SC):]=0
    k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(r*SC)+1,)*2)
    m=cv2.copyMakeBorder(m,80,80,80,80,cv2.BORDER_CONSTANT,value=0); m_raw=m.copy()
    m=cv2.dilate(m,k(OFF)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,k(8))
    m=cv2.GaussianBlur(m,(0,0),1.2*SC); m=(m>127).astype(np.uint8)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea)
    fig=Polygon([((x-80)/SC,(y-80)/SC) for x,y in c[:,0,:]]).buffer(0)
    cxb,half=b['cx'],b['half']
    fig=fig.intersection(box(-50,-50,W+50,FIG_H+1))
    from shapely.affinity import scale as _sc
    fig=_sc(fig,K,K,origin=(0,0)); Hs=H*K; cxb,half=cxb*K,half*K
    if oy is None: oy=round((PH-Hs)/2,1)
    shape=unary_union([fig,box(cxb-half,FIG_H*K-.5,cxb+half,Hs)])
    for sx in (-1,1):
        x=cxb+sx*(half-b.get('inset',35)*K); shape=shape.difference(box(x-T/2,Hs-SLOT_P,x+T/2,Hs+1))
    shape=shape.simplify(0.12)
    assert shape.geom_type=='Polygon',shape.geom_type
    from shapely.affinity import translate
    bx0,_,bx1,_=shape.bounds; PW=400; ox=round((PW-(bx1-bx0))/2-bx0,1)
    shape=translate(shape,ox,oy)
    # --- tracé simplifié pour la lame : contour lissé, creux comblés (l'impression ne bouge pas : même ox/oy)
    old=unary_union([shape,box(ox+cxb-half,oy+Hs-SLOT_P-1,ox+cxb+half,oy+Hs)])
    m2=cv2.copyMakeBorder(m_raw,200,200,200,200,cv2.BORDER_CONSTANT,value=0); m2=cv2.dilate(m2,k(4.2)); m2=cv2.morphologyEx(m2,cv2.MORPH_CLOSE,k(CLOSE_R)); m2=cv2.GaussianBlur(m2,(0,0),2.5*SC); m2=(m2>110).astype(np.uint8)
    cs,_=cv2.findContours(m2,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea)
    f2=Polygon([((x-280)/SC,(y-280)/SC) for x,y in c[:,0,:]]).buffer(0).intersection(box(-50,-50,W+50,FIG_H+1))
    f2=_sc(f2,K,K,origin=(0,0))
    s2=unary_union([f2,box(cxb-half,FIG_H*K-.5,cxb+half,Hs)])
    s2=s2.buffer(14,resolution=24).buffer(-14,resolution=24).intersection(box(-99,-99,999,Hs))
    s2=translate(s2,ox,oy)
    miss=old.difference(s2.buffer(0.5)).area
    assert miss<1.0,(name,'le nouveau tracé rogne le dessin',miss)
    s2=s2.simplify(0.3)
    for sx in (-1,1):
        x=ox+cxb+sx*(half-b.get('inset',35)*K); s2=s2.difference(box(x-T/2,oy+Hs-SLOT_P,x+T/2,oy+Hs+1))
    assert s2.geom_type=='Polygon' and not s2.interiors,s2.geom_type
    NPTS[name]=(len(shape.exterior.coords),len(s2.exterior.coords)); shape=s2
    feet_xy=[]
    feet=[foot_poly(x,y).simplify(0.05) for x,y in feet_xy]
    minx,miny,maxx,maxy=shape.bounds
    from shapely.geometry import Point
    assert minx>=14 and maxx<=PW-14 and miny>=8 and maxy<=PH-9,(shape.bounds)
    for mx,my in [(MARK,MARK),(PW-MARK,MARK),(MARK,PH-MARK),(PW-MARK,PH-MARK)]: assert shape.distance(Point(mx,my))>=3+6,(name,shape.distance(Point(mx,my)))
    for f in feet: assert not f.buffer(4).intersects(shape),'pied trop près'
    marks=[(MARK,MARK),(PW-MARK,MARK),(MARK,PH-MARK),(PW-MARK,PH-MARK)]
    # --- DXF (mm, origine en bas à gauche de la page)
    doc=ezdxf.new('R2000'); doc.units=4; msp=doc.modelspace()
    doc.layers.add('DK1',color=1); doc.layers.add('IECHOMARKS',color=5)
    for p in [shape]+feet:
        msp.add_lwpolyline([(x,PH-y) for x,y in list(p.exterior.coords)[:-1]],close=True,dxfattribs={'layer':'DK1'})
    for x,y in marks: msp.add_circle((x,PH-y),3,dxfattribs={'layer':'IECHOMARKS'})
    doc.saveas(f'out/{name}-decoupe.dxf')
    # --- PDF d'impression + aperçu
    inner=open(f'out/{name}.svg').read()
    inner=inner.replace('<svg ',f'<svg x="{ox}" y="{oy}" ',1).replace(f'width="{W}mm" height="{H}mm"',f'width="{W*K:.3f}" height="{H*K:.3f}"')
    feetart=''.join(f'<path d="M{x-3} {y+FOOT_H+3} L{x-3} {y-3} L{x+FOOT_W+3} {y-3} L{x+FOOT_W+3} {y+FOOT_H+3} Z" fill="url(#gSandP)" clip-path="url(#fc{i})"/>' for i,(x,y) in enumerate(feet_xy))
    clips=''.join(f'<clipPath id="fc{i}"><path d="M'+' L'.join(f'{px:.2f} {py:.2f}' for px,py in f.buffer(3).exterior.coords)+' Z"/></clipPath>' for i,f in enumerate(feet))
    mk=''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#000"/>' for x,y in marks)
    def page(cut):
        cutp=''
        if cut:
            for p in [shape]+feet: cutp+='<path d="M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in p.exterior.coords)+' Z" fill="none" stroke="#e6007e" stroke-width=".5"/>'
        return (f'<!doctype html><meta charset="utf-8"><style>@page{{size:{PW}mm {PH}mm;margin:0}}html,body{{margin:0;background:#fff}}</style>'
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {PH}" width="{PW}mm" height="{PH}mm" style="display:block"><defs><linearGradient id="gSandP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ecd3a2"/><stop offset="1" stop-color="#dcbb80"/></linearGradient>{clips}</defs>{feetart}{inner}{mk}{cutp}</svg>')
    open(f'out/{name}-impression.html','w').write(page(False)); open(f'out/{name}-apercu.html','w').write(page(True))
    subprocess.run(['node','render.js',f'out/{name}-impression.html',f'out/{name}-impression.pdf',str(PW),str(PH)],check=True)
    subprocess.run(['node','render.js',f'out/{name}-apercu.html',f'out/{name}-apercu-decoupe.pdf',str(PW),str(PH)],check=True)
    print(name,'ok  planche',PW,'x',PH,' figure',round(maxx-minx),'x',round(maxy-miny),'mm'); WIDTHS[name]=PW
def feet_sheets(n_sheets=2,cols=3,rows=6):
    global PW; PW=400
    gx=(PW-2*14-cols*FOOT_W)/(cols-1); gy=(PH-2*24-rows*FOOT_H)/(rows-1)
    xy=[(round(14+c*(FOOT_W+gx),1),round(24+r*(FOOT_H+gy),1)) for r in range(rows) for c in range(cols)]
    feet=[foot_poly(x,y).simplify(0.05) for x,y in xy]
    marks=[(MARK,MARK),(PW-MARK,MARK),(MARK,PH-MARK),(PW-MARK,PH-MARK)]
    for f in feet:
        from shapely.geometry import Point
        b=f.bounds; assert b[0]>=14 and b[2]<=PW-14 and b[1]>=20 and b[3]<=PH-20,b
        for mx,my in marks: assert f.distance(Point(mx,my))>=3+8,f.distance(Point(mx,my))
    for i,a in enumerate(feet):
        for b in feet[i+1:]: assert a.distance(b)>=6,a.distance(b)
    doc=ezdxf.new('R2000'); doc.units=4; msp=doc.modelspace(); doc.layers.add('DK1',color=1); doc.layers.add('IECHOMARKS',color=5)
    for p in feet: msp.add_lwpolyline([(x,PH-y) for x,y in list(p.exterior.coords)[:-1]],close=True,dxfattribs={'layer':'DK1'})
    for x,y in marks: msp.add_circle((x,PH-y),3,dxfattribs={'layer':'IECHOMARKS'})
    doc.saveas('out/17-pieds-decoupe.dxf')
    clips=''.join(f'<clipPath id="fc{i}"><path d="M'+' L'.join(f'{px:.2f} {py:.2f}' for px,py in f.buffer(3).exterior.coords)+' Z"/></clipPath>' for i,f in enumerate(feet))
    art=''.join(f'<rect x="{x-3}" y="{y-3}" width="{FOOT_W+6}" height="{FOOT_H+6}" fill="url(#gSandP)" clip-path="url(#fc{i})"/>' for i,(x,y) in enumerate(xy))
    mk=''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#000"/>' for x,y in marks)
    def page(cut):
        cutp=''.join('<path d="M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in p.exterior.coords)+' Z" fill="none" stroke="#e6007e" stroke-width=".5"/>' for p in feet) if cut else ''
        return (f'<!doctype html><meta charset="utf-8"><style>@page{{size:{PW}mm {PH}mm;margin:0}}html,body{{margin:0;background:#fff}}</style>'
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {PH}" width="{PW}mm" height="{PH}mm" style="display:block"><defs><linearGradient id="gSandP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ecd3a2"/><stop offset="1" stop-color="#dcbb80"/></linearGradient>{clips}</defs>{art}{mk}{cutp}</svg>')
    open('out/17-pieds-impression.html','w').write(page(False)); open('out/17-pieds-apercu.html','w').write(page(True))
    subprocess.run(['node','render.js','out/17-pieds-impression.html','out/17-pieds-impression.pdf',str(PW),str(PH)],check=True)
    subprocess.run(['node','render.js','out/17-pieds-apercu.html','out/17-pieds-apercu-decoupe.pdf',str(PW),str(PH)],check=True)
    print('pieds ok :',len(feet),'pieds par planche, à imprimer',n_sheets,'fois')
if __name__=='__main__':
    import os,sys; os.makedirs('out',exist_ok=True)
    from rachel import rachel
    import persons
    todo=[('01-rachel',rachel)]+persons.ALL
    for n,f in todo:
        if len(sys.argv)>1 and n not in sys.argv[1:]: continue
        build(n,f)
    if len(sys.argv)==1 or 'pieds' in sys.argv: feet_sheets(); WIDTHS['17-pieds']=400
    for k_,v in NPTS.items(): print(k_,'points',v[0],'->',v[1])
