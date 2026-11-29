const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/posters.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
require('fs').mkdirSync('out',{recursive:true});
for(let i=1;i<=10;i++){const e=await p.$('#p'+i);await e.screenshot({path:'out/p'+i+'.png'});}
await b.close()})();
