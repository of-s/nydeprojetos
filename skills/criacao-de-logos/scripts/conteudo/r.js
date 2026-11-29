const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/fotos.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);require('fs').mkdirSync('out',{recursive:true});
for(let i=1;i<=12;i++){const id='foto-'+String(i).padStart(2,'0');await (await p.$('#'+id)).screenshot({path:'out/'+id+'.png'})}await b.close()})();
