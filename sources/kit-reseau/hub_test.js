const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');const K="/tmp/Clé USB école/Enquête de l'Avent";
(async()=>{const b=await chromium.launch();const ext=[],errs=[],miss=[];
 const c=await b.newContext({viewport:{width:1366,height:900},locale:'fr-FR'});const p=await c.newPage();
 await p.route('**/*',r=>{const u=r.request().url();if(u.startsWith('file:')||u.startsWith('data:')||u.startsWith('blob:'))r.continue();else{ext.push(u);r.abort()}});
 p.on('pageerror',e=>errs.push(e.message));p.on('requestfailed',r=>{if(!/\.(mp4|pdf)/.test(r.url()))miss.push(decodeURI(r.url()).split('/').slice(-2).join('/'))});
 const U=f=>'file://'+encodeURI(K+'/'+f);
 await p.goto(U('COMMENCER-ICI.html'));await p.waitForTimeout(500);
 const refs=await p.evaluate(()=>[...new Set([...document.querySelectorAll('[data-open]')].map(e=>e.dataset.open).concat([...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>!h.startsWith('#')),[...document.querySelectorAll('img,video')].map(e=>e.getAttribute('src')).filter(Boolean)))]);
 console.log('fichiers référencés :',refs.length,'| manquants :',refs.filter(h=>!fs.existsSync(K+'/'+h)));
 console.log('menu :',await p.$$eval('.topnav a',e=>e.map(x=>x.textContent)));
 await p.click('.topnav a[data-v="imprimer"]');await p.waitForTimeout(400);console.log('À imprimer :',await p.$$eval('#v-imprimer .doc h3',e=>e.map(x=>x.textContent)));await p.screenshot({path:'src/hub2.png'});
 await p.click('#g-imprimer .doc:last-child');await p.waitForTimeout(400);console.log('visionneuse :',await p.textContent('#vttl'),'|',decodeURI(await p.getAttribute('#vstage iframe','src')));await p.click('#vback');
 await p.click('#back');await p.waitForTimeout(200);console.log('retour →',await p.textContent('#crumb'));
 console.log('internet :',ext.length?ext:'aucune requête','| manquants :',miss.length?miss:'aucun','| erreurs :',errs.length?errs:'aucune');await b.close()})()
