const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/posts2.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
const ids=JSON.parse(require('fs').readFileSync('ids2.json'));require('fs').mkdirSync('out',{recursive:true});
for(const [id] of ids){const e=await p.$('#'+id);await e.screenshot({path:'out/'+id+'.png'})}await b.close()})();
