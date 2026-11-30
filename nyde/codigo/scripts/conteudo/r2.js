const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/fotos2.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);require('fs').mkdirSync('out',{recursive:true});
for(let i=1;i<=6;i++){const id='foto-'+String(i+12).padStart(2,'0');await (await p.$('#'+id)).screenshot({path:'out/'+id+'.png'})}await b.close()})();
