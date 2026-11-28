const {chromium}=require('playwright');const D=__dirname;
const K=['paperCard','rock','gridLight','gridDark','badge','tote','glass','glow','app','gradient','tag','end'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+D+'/r3.html');await p.waitForTimeout(400);
for(const k of K){await p.evaluate(k=>show(k),k);await p.waitForTimeout(250);await p.screenshot({path:D+'/sc/'+k+'.png'});}
await b.close();console.log('ok')})();
