const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');const K="/tmp/Clé USB école/Enquête de l'Avent";
(async()=>{const b=await chromium.launch();const ext=[],errs=[],miss=[];
 const c=await b.newContext({viewport:{width:1366,height:820},locale:'fr-FR'});const p=await c.newPage();
 await p.route('**/*',r=>{const u=r.request().url();if(u.startsWith('file:')||u.startsWith('data:')||u.startsWith('blob:'))r.continue();else{ext.push(u);r.abort()}});
 p.on('pageerror',e=>errs.push(e.message));p.on('requestfailed',r=>{if(!/\.(mp4|pdf)/.test(r.url()))miss.push(decodeURI(r.url()).split('/').slice(-2).join('/'))});
 const U=f=>'file://'+encodeURI(K+'/'+f);
 await p.goto(U('COMMENCER-ICI.html'));await p.waitForTimeout(500);
 // tous les fichiers référencés existent
 const refs=await p.evaluate(()=>[...new Set([...document.querySelectorAll('[data-open]')].map(e=>e.dataset.open).concat([...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>!h.startsWith('#')),[...document.querySelectorAll('img,video')].map(e=>e.getAttribute('src')).filter(Boolean),[...document.querySelectorAll('video[poster]')].map(e=>e.getAttribute('poster'))))]);
 console.log('fichiers référencés :',refs.length,'| manquants :',refs.filter(h=>!fs.existsSync(K+'/'+h)));
 console.log('accueil : étapes =',await p.$$eval('#v-accueil .step h2',e=>e.map(x=>x.textContent)));
 console.log('flèche retour visible à l\'accueil :',await p.isVisible('#back'));
 await p.screenshot({path:'src/hub1.png'});
 await p.click('.topnav a[data-v="imprimer"]');await p.waitForTimeout(300);console.log('→ À imprimer :',await p.$$eval('#v-imprimer .doc h3',e=>e.length),'cartes ; retour visible :',await p.isVisible('#back'));await p.screenshot({path:'src/hub2.png'});
 await p.click('#v-imprimer a.doc');await p.waitForTimeout(300);console.log('→ personnages :',await p.$$eval('#v-personnages .doc',e=>e.length),'cartes ; titre :',await p.textContent('#crumb'));await p.screenshot({path:'src/hub3.png'});
 await p.click('#back');await p.waitForTimeout(300);console.log('retour → ',await p.textContent('#crumb'));
 await p.click('#g-imprimer button.doc');await p.waitForTimeout(600);console.log('visionneuse ouverte :',await p.isVisible('#viewer'),'|',await p.textContent('#vttl'),'| iframe :',decodeURI(await p.getAttribute('#vstage iframe','src')).split('/').pop());await p.screenshot({path:'src/hub4.png'});
 await p.keyboard.press('Escape');await p.waitForTimeout(200);console.log('Échap ferme :',!(await p.isVisible('#viewer')));
 await p.goto(U('COMMENCER-ICI.html')+'#documents');await p.waitForTimeout(300);await p.click('#g-documents button.doc');await p.waitForTimeout(500);console.log('vidéo dans la visionneuse :',await p.$eval('#vstage video',v=>v.getAttribute('src')));await p.click('#vback');
 // retours depuis les réglages et l'écran d'attente
 await p.goto(U('site/admin.html'));console.log('réglages → lien retour :',await p.getAttribute('.backlink','href'),fs.existsSync(K+'/site/'+await p.getAttribute('.backlink','href')));
 await p.click('.backlink');await p.waitForTimeout(300);console.log('  mène à :',await p.title());
 await p.goto(U('site/index.html'));await p.waitForTimeout(300);console.log('écran d\'attente :',(await p.evaluate(()=>document.body.innerText)).replace(/\n+/g,' | '));
 console.log('internet :',ext.length?ext:'aucune requête','| manquants :',miss.length?miss:'aucun','| erreurs :',errs.length?errs:'aucune');await b.close()})()
