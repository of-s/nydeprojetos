const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:10800,height:1350}});
await p.goto('file://'+process.cwd()+'/carrossel2.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1000);
await p.screenshot({path:'pano.png'});await b.close()})();
