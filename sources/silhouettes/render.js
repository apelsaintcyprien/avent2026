// node render.js in.svg out.png scale(px/mm)  |  node render.js in.html out.pdf Wmm Hmm
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const [,,src,out,a,b]=process.argv;const br=await chromium.launch();
if(out.endsWith('.png')){const svg=fs.readFileSync(src,'utf8');const m=svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);const sc=+a;const w=Math.round(m[1]*sc),h=Math.round(m[2]*sc);
 const p=await br.newPage({viewport:{width:w,height:h}});await p.setContent(`<body style="margin:0;background:transparent">${svg.replace(/width="[\d.]+mm" height="[\d.]+mm"/,`width="${w}" height="${h}"`)}</body>`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:out,omitBackground:true});}
else{const p=await br.newPage();await p.goto('file://'+require('path').resolve(src));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.pdf({path:out,width:a+'mm',height:b+'mm',printBackground:true});}
await br.close()})()
