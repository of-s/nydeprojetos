const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/posts.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const ids=JSON.parse(require('fs').readFileSync('ids.json'));require('fs').mkdirSync('out',{recursive:true});
for(const id of ids){await (await p.$('#'+id)).screenshot({path:'out/'+id+'.png'})}await b.close()})();
