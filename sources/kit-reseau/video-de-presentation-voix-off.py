# Vidéo de présentation avec voix off : chaque plan est calé sur une phrase, le son des extraits est coupé.
import subprocess
from PIL import Image, ImageDraw, ImageFont
V='/home/claude/kit/enquete-de-lavent/site/videos/'; LEAD=0.4; FPS=30
FT=ImageFont.truetype('/home/claude/pc/Fredoka-600.ttf',58)
def caption(text,w=1920,h=1080):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); tw=d.textlength(text,font=FT); x0=960-tw/2-46; x1=960+tw/2+46
    d.rounded_rectangle((x0,50,x1,156),34,fill=(20,15,40,70)); d.rounded_rectangle((x0,44,x1,150),34,fill=(43,40,96,255)); d.text((960,95),text,font=FT,fill='white',anchor='mm'); return im
# (type, source, [début extrait, légende]) + instant de fin dans l'audio (milieu de la pause qui suit la phrase)
plan=[('still','c_titre.png',3.57),('still','c_recit.png',8.65),
 ('clip',V+'temoin-01.mp4',7.2,"Chaque jour de classe, un témoin se présente en vidéo",14.95),
 ('clip',V+'temoin-05.mp4',4.3,"Quatorze vidéos courtes, sous-titrées",18.25),
 ('clip',V+'temoin-11.mp4',2.4,"De la petite section au CM2",20.23),
 ('still','s_carte.png',23.75),('still','s_fiche.png',28.30),('still','s_carnet.png',31.10),('still','s_print.png',37.38),('still','s_admin.png',39.95),('still','c_usb.png',43.85),('still','c_fin.png',49.60)]
ENC=['-an','-c:v','libx264','-pix_fmt','yuv420p','-r',str(FPS),'-crf','19','-preset','medium']
lst=[]; f0=0
for i,p in enumerate(plan):
    f1=round((p[-1]+LEAD)*FPS); n=f1-f0; dur=n/FPS; f0=f1; name=f'vo{i:02d}.mp4'; fd=min(0.35,dur/6)
    fade=f'fade=t=in:st=0:d={fd:.3f},fade=t=out:st={dur-fd:.3f}:d={fd:.3f},format=yuv420p'
    if p[0]=='still':
        subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate',str(FPS),'-i',p[1],'-frames:v',str(n),'-vf','scale=1920:1080,'+fade]+ENC+[name],check=True)
    else:
        caption(p[3]).save('cap.png')
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(p[2]),'-i',p[1],'-i','cap.png','-filter_complex',f'[0:v]fps={FPS},scale=1920:1080[b];[b][1:v]overlay=0:0,{fade}[v]','-map','[v]','-frames:v',str(n)]+ENC+[name],check=True)
    lst.append(f"file '{name}'"); print(name,n,'images',round(dur,2),'s')
open('list_vo.txt','w').write('\n'.join(lst)); tot=f0/FPS
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list_vo.txt','-i','voix-off.mp3','-filter_complex',f'[1:a]adelay={int(LEAD*1000)}:all=1,apad,atrim=0:{tot},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-ac','2','-movflags','+faststart','video-de-presentation.mp4'],check=True)
print(subprocess.run(['ffprobe','-v','0','-show_entries','format=duration,size:stream=codec_type,duration,nb_frames','-of','csv=p=0','video-de-presentation.mp4'],capture_output=True,text=True).stdout)
