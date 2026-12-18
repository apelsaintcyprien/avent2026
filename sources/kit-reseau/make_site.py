# Fabrique le site hors ligne du kit à partir du site de Saint-Cyprien (index.html du dépôt)
import os, shutil, re
SRC='/home/claude/avent2026/index.html'; OUT='/home/claude/kit/enquete-de-lavent/site'
os.makedirs(OUT+'/fonts',exist_ok=True)
s=open(SRC,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
def resub(pat,b,n=1):
    global s
    s,k=re.subn(pat,b,s,flags=re.S); assert k==n,(pat[:60],k)
# 1. polices locales
FF=[('Fredoka',500),('Fredoka',600),('Fredoka',700),('Poppins',400),('Poppins',500),('Poppins',600)]
css=''.join(f"@font-face{{font-family:'{f}';font-weight:{w};font-style:normal;font-display:swap;src:url(fonts/{f.lower()}-{w}.woff2) format('woff2')}}" for f,w in FF)
resub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>',f'<style>{css}</style>')
for f,w in FF:
    p='/home/claude/affiche/fonts/package/files/' if f=='Fredoka' else '/home/claude/b14/package/files/'
    shutil.copy(f'{p}{f.lower()}-latin-{w}-normal.woff2',f'{OUT}/fonts/{f.lower()}-{w}.woff2')
assert 'http://' not in s.replace('http://www.w3.org','') and 'https://' not in s, re.findall(r'https?://[^"\' )]+',s.replace('http://www.w3.org',''))[:5]
# 2. réglages de l'école à la place des dates en dur
rep('<script>\n','<script>document.write(\'<script src="reglages.js?v=\'+Date.now()+\'" charset="utf-8"><\\/script>\')</script>\n<script>\n')
resub(r'const REVEAL_FINAL="[^\n]*\nconst OPEN_HOUR="[^\n]*\nconst LETTER_HOUR="[^\n]*\n','')
rep('const now=()=>new Date();','''const R=window.REGLAGES||null;
const MOIS=["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"],JRS=["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"];
const fmtJour=iso=>{const [y,m,d]=iso.split("-").map(Number);const dt=new Date(y,m-1,d);return JRS[dt.getDay()]+" "+(d===1?"1er":d)+" "+MOIS[m-1]};
const fmtHeure=iso=>{const t=iso.split("T")[1].split(":");return Number(t[0])+" h"+(t[1]==="00"?"":" "+t[1])};
if(R){DAYS.forEach(d=>{const t=R.temoins[d.n-1];d.date=t.date;d.open=t.ouverture;d.letterAt=d.n===14?R.final:t.lettre;d.jour=fmtJour(t.date);d.moment=t.moment||""})}
const now=()=>new Date();''')
rep('const isOpen=d=>preview||now()>=new Date(d.date+OPEN_HOUR);','const isOpen=d=>preview||now()>=new Date(d.open);')
rep('const letterShown=d=>preview||(d.n===14?now()>=new Date(REVEAL_FINAL):now()>=new Date(d.date+LETTER_HOUR));','const letterShown=d=>preview||now()>=new Date(d.letterAt);')
rep('for(const d of DAYS)if(now()>=new Date(d.date+OPEN_HOUR))t=d.n;','for(const d of DAYS)if(now()>=new Date(d.open))t=d.n;')
rep('next.push(new Date(d.date+OPEN_HOUR),new Date(d.n===14?REVEAL_FINAL:d.date+LETTER_HOUR))','next.push(new Date(d.open),new Date(d.letterAt))')
rep('tip(`Patience ! ${d.n===14?"Le dernier témoin":"Ce témoin"} arrive le ${d.jour}.`)','tip(`Patience ! ${d.n===14?"Le dernier témoin":"Ce témoin"} arrive le ${d.jour}${d.moment?" ("+d.moment+")":""}, à ${fmtHeure(d.open)}.`)')
rep('<div class="k">Jour ${n} · ${esc(d.jour)} · ${esc(d.lieu)}</div>','<div class="k">Témoin ${n} · ${esc(d.jour)}${d.moment?" ("+esc(d.moment)+")":""} · ${esc(d.lieu)}</div>')
rep('Elle s\'affichera ici à 16 h 30."','Elle s\'affichera ici à "+fmtHeure(d.letterAt)+"."')
rep('cur===0?"Rendez-vous le lundi 30 novembre pour rencontrer le premier témoin !"','cur===0?"Rendez-vous le "+DAYS[0].jour+" pour rencontrer le premier témoin !"')
rep('<span class="eb" id="eb">Enquête de l\'Avent 2026</span>','<span class="eb" id="eb">Enquête de l\'Avent</span>')
rep('function init(){\n','function init(){\n  $("eb").textContent="Enquête de l\'Avent"+(R&&R.ecole?" · "+R.ecole:"");\n')
# 3. textes propres à Saint-Cyprien → version universelle
rep("On l'ouvrira le 17 décembre.","On l'ouvrira le dernier jour, devant la crèche.")
rep("Et toute la semaine, au périscolaire, on fabrique de ses mains un petit cadeau pour faire plaisir à une personne de l'école.","Et toute la semaine, on fabrique de ses mains un petit cadeau pour faire plaisir à une personne de l'école.")
rep("Chaque classe répète son chant de Noël pour le temps fort de demain.","Chaque classe répète son chant de Noël pour le grand final.")
rep('texte:"Meuh… Vous voilà enfin ! Cette nuit, il s\'est passé quelque chose d\'extraordinaire… Rendez-vous ce soir à la cantine de Chachon pour découvrir ensemble de quoi il s\'agit…"','texte:"Meuh… Chut… parlez tout doucement. Vous voilà enfin, les enquêteurs ! Cette nuit, il y avait quelqu\'un de tout, tout petit dans ma mangeoire. Mais ce matin… plus personne ! Où est-il passé ? Vous avez vos quatorze lettres ? Alors approchez de la crèche… et ouvrez grand les yeux."')
rep('defit:"Ce soir, au temps fort : on soulève le drap','defit:"Pour le grand final : on soulève le drap')
rep('"Le rideau se lève ce soir, au temps fort, devant la crèche de l\'école…"','"Le rideau se lève au grand final, devant la crèche de l\'école…"')
rep('"Elle est cachée derrière le bœuf : on la découvre ce soir, au temps fort."','"Elle est cachée derrière le bœuf : on la découvre au grand final."')
rep('n===2?"Elle est cachée derrière Père Claude… ou derrière son personnage dans l\'école !":','')
# 4. écran d'attente tant que l'école n'a pas fait ses réglages
rep('addEventListener("hashchange",route);\ninit();','''if(!R){document.body.innerHTML='<div style="min-height:100vh;display:grid;place-items:center;background:#fdf5e4;font-family:Poppins,sans-serif;color:#2b2860;text-align:center;padding:24px"><div style="max-width:560px"><div style="font-family:Fredoka,sans-serif;font-weight:700;font-size:38px;line-height:1.1">Cette enquête n\\'est pas encore réglée</div><p style="font-size:19px;line-height:1.5">Avant de la partager avec les classes, indiquez le nom de l\\'école et les dates.</p><a href="admin.html" style="display:inline-block;margin-top:8px;padding:14px 28px;border-radius:999px;background:#e6a92e;color:#fff;font-family:Fredoka,sans-serif;font-weight:600;font-size:22px;text-decoration:none">Ouvrir les réglages</a><br><a href="../COMMENCER-ICI.html" style="display:inline-block;margin-top:18px;color:#2b2860;font-weight:500">← Retour à l\\'accueil</a></div></div>'}
else{addEventListener("hashchange",route);init();}''')
# prévient la page d'accueil quand une fiche est ouverte (elle masque alors sa roue crantée)
s=s.replace('</body>','<script>(function(){var o=document.getElementById("ov");if(!o||parent===window)return;function t(){try{parent.postMessage({avent:"avent-fiche",open:o.classList.contains("on")},"*")}catch(e){}}new MutationObserver(t).observe(o,{attributes:true,attributeFilter:["class"]});t()})()</script>\n</body>')
open(OUT+'/index.html','w',encoding='utf-8').write(s)
open(OUT+'/reglages.js','w',encoding='utf-8').write('// Réglages de l\'école. Ce fichier est remplacé par celui que produit la page admin.html.\nwindow.REGLAGES=null;\n')
print('site ok',len(s))
