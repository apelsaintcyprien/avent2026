const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');const K="/tmp/Clé USB école/Enquête de l'Avent";
(async()=>{const b=await chromium.launch();const ext=[],errs=[],miss=[];
 const mk=async(t)=>{const c=await b.newContext({viewport:{width:1366,height:768},timezoneId:'Europe/Paris',locale:'fr-FR',acceptDownloads:true});const p=await c.newPage();
  await p.route('**/*',r=>{const u=r.request().url();if(u.startsWith('file:')||u.startsWith('data:')||u.startsWith('blob:'))r.continue();else{ext.push(u);r.abort()}});
  p.on('pageerror',e=>errs.push(e.message));p.on('requestfailed',r=>{if(!/\.mp4/.test(r.url()))miss.push(r.url())});if(t)await p.clock.install({time:new Date(t)});return [c,p]};
 const U=f=>'file://'+encodeURI(K+'/'+f);
 // 1. page d'accueil : tous les liens pointent vers des fichiers présents
 let [c,p]=await mk();await p.goto(U('COMMENCER-ICI.html'));const links=await p.evaluate(()=>[...document.querySelectorAll('a')].map(a=>a.getAttribute('href')));
 console.log('liens accueil :',links.length,'manquants :',links.filter(h=>!fs.existsSync(K+'/'+h)));await c.close();
 // 2. site non réglé
 [c,p]=await mk();await p.goto(U('site/index.html'));await p.waitForTimeout(300);console.log('non réglé →',await p.evaluate(()=>document.body.innerText.split('\n')[0]));await c.close();
 // 3. réglages : enregistrement par téléchargement (comme Firefox/Safari)
 [c,p]=await mk('2027-09-10T10:00:00+02:00');await p.goto(U('site/admin.html'));await p.evaluate(()=>{delete window.showSaveFilePicker});await p.fill('#ecole',"École Notre-Dame");
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#save')]);await dl.saveAs(K+'/site/reglages.js');console.log('fichier enregistré :',dl.suggestedFilename(),fs.statSync(K+'/site/reglages.js').size,'octets ; message :',(await p.textContent('#donetext')).slice(0,70));await c.close();
 // 4. réouverture des réglages : valeurs reprises
 [c,p]=await mk('2027-09-10T10:00:00+02:00');await p.goto(U('site/admin.html'));console.log('réglages repris :',await p.inputValue('#ecole'),await p.inputValue('#debut'),await p.inputValue('#fin'),'|',await p.textContent('#state'));await c.close();
 // 5. site réglé : chaque fiche s'ouvre, portrait et vidéo présents
 [c,p]=await mk('2027-12-20T10:00:00+01:00');await p.goto(U('site/index.html'));await p.clock.runFor(2000);await p.waitForTimeout(500);
 const res=[];for(let n=1;n<=14;n++){await p.evaluate(n=>{location.hash='jour-'+n},n);await p.waitForTimeout(250);const r=await p.evaluate(async()=>{const v=document.querySelector('#book video');const im=document.querySelector('#book img, #book image');return {t:document.querySelector('#book h2')?.textContent,v:v?v.getAttribute('src'):null}});res.push(r)}
 console.log('fiches :',res.map(r=>r.t).join(' | '));
 const vids=res.map(r=>r.v);console.log('vidéos présentes :',vids.every(v=>v&&fs.existsSync(K+'/site/'+v)),'| portraits :',fs.readdirSync(K+'/site/personnages').length);
 // la vidéo se charge-t-elle vraiment ?
 await p.evaluate(()=>{location.hash='jour-3'});await p.waitForTimeout(400);const meta=await p.evaluate(()=>new Promise(r=>{const v=document.querySelector('#book video');if(v.readyState>=1)return r(v.duration);v.onloadedmetadata=()=>r(v.duration);v.onerror=()=>r('ERREUR');setTimeout(()=>r('délai'),6000);v.load()}));console.log('durée lue pour la vidéo 3 :',meta);
 await c.close();
 console.log('requêtes vers internet :',ext.length?ext:'aucune','| fichiers manquants :',miss.length?miss:'aucun','| erreurs :',errs.length?errs:'aucune');await b.close()})()
