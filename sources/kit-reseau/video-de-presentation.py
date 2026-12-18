import subprocess, base64, os
from PIL import Image, ImageDraw, ImageFont
S='/home/claude/kit/src/'; V='/home/claude/kit/enquete-de-lavent/site/videos/'
F=lambda w:base64.b64encode(open(f'/home/claude/affiche/fonts/package/files/fredoka-latin-{w}-normal.woff2','rb').read()).decode()
FONT=f'<style>@font-face{{font-family:Fredoka;font-weight:500;src:url(data:font/woff2;base64,{F(500)})}}@font-face{{font-family:Fredoka;font-weight:600;src:url(data:font/woff2;base64,{F(600)})}}@font-face{{font-family:Fredoka;font-weight:700;src:url(data:font/woff2;base64,{F(700)})}}text{{font-family:Fredoka}}</style>'
def img64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def card(name,body):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920mm" height="1080mm"><defs>{FONT}</defs><rect width="1920" height="1080" fill="#fdf5e4"/>{body}</svg>'
    open(name+'.svg','w').write(svg); subprocess.run(['node','/home/claude/sil/render.js',name+'.svg',name+'.png','1'],check=True)
def row(names,y,h):
    ims=[(n,Image.open(S+f'img/{n}.png')) for n in names]; ws=[int(i.width*h/i.height) for _,i in ims]; tot=sum(ws)+18*(len(ws)-1); x=960-tot/2; s=''
    for (n,i),w in zip(ims,ws): s+=f'<image href="{img64(S+"img/"+n+".png")}" x="{x:.0f}" y="{y}" width="{w}" height="{h}"/>'; x+=w+18
    return s+f'<rect x="{960-tot/2-40:.0f}" y="{y+h-4}" width="{tot+80}" height="26" rx="8" fill="#e3c48d"/>'
T=lambda y,txt,size=64,w=600,fill='#2b2860',ls=0:f'<text x="960" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{w}" fill="{fill}" letter-spacing="{ls}">{txt}</text>'
card('c_titre',T(170,"DE NAZARETH À LA CRÈCHE",40,500,'#b5413a',9)+T(320,"L'enquête de l'Avent",150,700)+T(420,"Un projet clé en main pour vivre l'Avent avec toute l'école",50,500,'#8a5a2b')+row(['06-tobie','01-rachel','04-pecheur','16-joseph','15-marie','05-bourricot','09-gardien','08-elie'],520,440))
card('c_recit',T(330,"Marie et Joseph ont quitté Nazareth.",84,700)+T(460,"Sur leur route, quatorze témoins les ont croisés.",62,500,'#8a5a2b')+row(['16-joseph','15-marie'],560,400))
card('c_usb',T(400,"Sans internet. Sans installation.",104,700)+T(540,"Le dossier s'ouvre depuis une clé USB ou le réseau de l'école.",54,500,'#8a5a2b')+T(680,"L'école règle ses dates une fois, et les classes n'ont plus qu'à ouvrir la carte.",46,500,'#8a5a2b'))
card('c_fin',T(250,"Quatorze témoins. Quatorze lettres.",92,700)+T(380,"Une crèche à découvrir.",92,700,'#b5413a')+row(['02-pere-claude','03-crieur','07-myriam','10-anna','11-etoile','12-aubergiste','13-benjamin','14-boeuf'],470,400)+T(990,"L'enquête de l'Avent · un projet de l'école Saint-Cyprien de Bressuire, à vivre dans votre école",38,500,'#8a5a2b'))
FT=ImageFont.truetype('/home/claude/pc/Fredoka-600.ttf',58)
def caption(text,w=1920,h=1080):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); tw=d.textlength(text,font=FT); x0=960-tw/2-46; x1=960+tw/2+46
    d.rounded_rectangle((x0,44+6,x1,150+6),34,fill=(20,15,40,70)); d.rounded_rectangle((x0,44,x1,150),34,fill=(43,40,96,255)); d.text((960,95),text,font=FT,fill='white',anchor='mm'); return im
def still(name,src,text,crop=None):
    im=Image.open(src).convert('RGBA')
    if crop: im=im.crop(crop)
    bg=Image.new('RGBA',(1920,1080),(253,245,228,255)); k=min(1920/im.width,1080/im.height); im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS); bg.alpha_composite(im,((1920-im.width)//2,(1080-im.height)//2))
    if text: bg.alpha_composite(caption(text))
    bg.convert('RGB').save(name+'.png')
still('s_carte',S+'v_carte.png',"Une carte du voyage qui se débloque jour après jour")
still('s_fiche',S+'v_fiche2.png',"Une énigme par cycle, un défi, une lettre")
still('s_carnet',S+'v_carnet.png',"Les lettres forment peu à peu un message mystère")
still('s_admin',S+'v_admin2.png',"Chaque école règle ses dates : tout s'adapte")
# planche des impressions
subprocess.run(['pdftoppm','-r','50','-png','-singlefile','/home/claude/kit/enquete-de-lavent/a-imprimer/planche-des-personnages-A4.pdf','pp1'],check=True)
subprocess.run(['pdftoppm','-r','37','-png','-singlefile','/home/claude/kit/enquete-de-lavent/a-imprimer/affiche-de-la-route-A3.pdf','pp2'],check=True)
subprocess.run(['pdftoppm','-r','36','-png','-f','9','-l','10','/home/claude/kit/enquete-de-lavent/a-imprimer/affiches-des-temoins-A3-recto-verso.pdf','pp3'],check=True)
bg=Image.new('RGBA',(1920,1080),(253,245,228,255)); H_=560
ims=[Image.open(f).convert('RGBA') for f in ('pp2.png','pp1.png','pp3-09.png','pp3-10.png')]; ims=[i.resize((int(i.width*H_/i.height),H_),Image.LANCZOS) for i in ims]
x=(1920-sum(i.width for i in ims)-44*3)//2
for i in ims:
    sh=Image.new('RGBA',(i.width+16,i.height+16),(90,60,20,50)); bg.alpha_composite(sh,(x-2,326)); bg.alpha_composite(i,(x,320)); x+=i.width+44
print('largeur occupée',x); bg.alpha_composite(caption("Affiches, personnages à découper, pions : tout s'imprime en A3 ou A4")); bg.convert('RGB').save('s_print.png')
ENC=['-c:v','libx264','-pix_fmt','yuv420p','-r','30','-crf','19','-preset','medium','-c:a','aac','-b:a','160k','-ar','48000','-ac','2']
def seg_still(name,png,dur):
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t',str(dur),'-i',png,'-f','lavfi','-t',str(dur),'-i','anullsrc=r=48000:cl=stereo','-vf',f'scale=1920:1080,fade=t=in:st=0:d=0.4,fade=t=out:st={dur-0.4}:d=0.4,format=yuv420p']+ENC+['-shortest',name],check=True)
def seg_clip(name,src,ss,dur,text):
    caption(text).save('cap.png')
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(dur),'-i',src,'-i','cap.png','-filter_complex',f'[0:v][1:v]overlay=0:0,fade=t=in:st=0:d=0.35,fade=t=out:st={dur-0.35}:d=0.35,format=yuv420p[v];[0:a]afade=t=in:st=0:d=0.25,afade=t=out:st={dur-0.3}:d=0.3[a]','-map','[v]','-map','[a]']+ENC+[name],check=True)
plan=[('still','c_titre.png',5),('still','c_recit.png',5.5),
 ('clip',V+'temoin-01.mp4',7.2,8.0,"Chaque jour de classe, un témoin se présente en vidéo"),
 ('clip',V+'temoin-05.mp4',4.3,6.3,"Quatorze vidéos courtes, sous-titrées"),
 ('clip',V+'temoin-11.mp4',2.4,5.8,"De la petite section au CM2"),
 ('still','s_carte.png',4.5),('still','s_fiche.png',4.5),('still','s_carnet.png',4.5),('still','s_print.png',5.5),('still','s_admin.png',5),('still','c_usb.png',6),('still','c_fin.png',6.5)]
lst=[]
for i,p in enumerate(plan):
    n=f'seg{i:02d}.mp4'
    if p[0]=='still': seg_still(n,p[1],p[2])
    else: seg_clip(n,p[1],p[2],p[3],p[4])
    lst.append(f"file '{n}'")
open('list.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','-movflags','+faststart','video-de-presentation.mp4'],check=True)
print(subprocess.run(['ffprobe','-v','0','-show_entries','format=duration,size','-of','csv=p=0','video-de-presentation.mp4'],capture_output=True,text=True).stdout)
