import ezdxf,re,subprocess,glob,os
from shapely.geometry import Polygon
from pypdf import PdfWriter,PdfReader
S='/home/claude/sil/out/'; PW,PH=400,600; A3W,A3H,MG=297,420,10
names=sorted(os.path.basename(f)[:-12] for f in glob.glob(S+'*-decoupe.dxf') if 'pieds' not in f)
shapes={}
for n in names:
    pl=[e for e in ezdxf.readfile(S+n+'-decoupe.dxf').modelspace() if e.dxftype()=='LWPOLYLINE']
    assert len(pl)==1
    p=Polygon([(x,PH-y) for x,y,*_ in pl[0].get_points()]).buffer(0)
    q=p.buffer(3.2,join_style=2).buffer(-3.2,join_style=2)   # comble les deux encoches du socle
    assert q.geom_type=='Polygon' and not q.interiors and 250<q.area-p.area<400,(n,q.area-p.area)
    shapes[n]=q
K=min(min((A3W-2*MG)/(s.bounds[2]-s.bounds[0]),(A3H-2*MG)/(s.bounds[3]-s.bounds[1])) for s in shapes.values())
print('echelle',round(K,4))
w=PdfWriter()
for n in names:
    s=shapes[n]; x0,y0,x1,y1=s.bounds
    h=open(S+n+'-impression.html').read()
    svg=h[h.index('<svg'):]
    svg,c=re.subn(r'<circle cx="[\d.]+" cy="[\d.]+" r="3" fill="#000"/>','',svg); assert c==4,(n,c)
    assert 'r="3" fill="#000"' not in svg
    svg=re.sub(r'^<svg [^>]*>',f'<svg xmlns="http://www.w3.org/2000/svg" x="0" y="0" width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}" overflow="visible">',svg,count=1)
    tx=(A3W-(x1-x0)*K)/2-x0*K; ty=(A3H-MG)-y1*K   # centré, socle posé sur la marge basse
    d='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in s.exterior.coords)+' Z'
    page=(f'<!doctype html><meta charset="utf-8"><style>@page{{size:{A3W}mm {A3H}mm;margin:0}}html,body{{margin:0;background:#fff}}</style>'
          f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {A3W} {A3H}" width="{A3W}mm" height="{A3H}mm" style="display:block">'
          f'<defs><clipPath id="cc"><path d="{d}"/></clipPath></defs><g transform="translate({tx:.3f} {ty:.3f}) scale({K:.5f})"><g clip-path="url(#cc)">{svg}</g><path d="{d}" fill="none" stroke="#555" stroke-width=".55" stroke-dasharray="3 2.4" stroke-linecap="round" stroke-linejoin="round"/></g></svg>')
    open(n+'.html','w').write(page)
    subprocess.run(['node','/home/claude/sil/render.js',n+'.html',n+'.pdf',str(A3W),str(A3H)],check=True)
    r=PdfReader(n+'.pdf'); assert len(r.pages)==1; w.add_page(r.pages[0])
    print(n,'hauteur',round((y1-y0)*K),'mm  largeur',round((x1-x0)*K),'mm')
w.write('personnages-a-decouper-A3.pdf')
