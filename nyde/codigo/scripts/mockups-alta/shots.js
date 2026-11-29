const {chromium}=require('playwright');const D=__dirname;
const K=['logo','fan','tote','browser','box','cards','tumbler','phone'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+D+'/mk.html');await p.evaluate(()=>document.fonts.ready);
for(const k of K){await p.evaluate(k=>show(k),k);await p.waitForTimeout(250);await p.screenshot({path:D+'/png/'+k+'.png'});}
await b.close();console.log('ok')})();
