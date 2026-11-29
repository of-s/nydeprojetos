const {chromium}=require('playwright');const D=__dirname;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
await p.goto('file://'+D+'/mk.html');await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>mosaic());await p.waitForTimeout(400);await p.screenshot({path:D+'/png/mosaico.png'});await b.close()})();
