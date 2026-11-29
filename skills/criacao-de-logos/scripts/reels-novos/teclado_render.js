const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(`file://${__dirname}/t.html`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
await p.locator('#kp').screenshot({path:'kp.png'});for(let i=0;i<10;i++)await p.locator('#L'+i).screenshot({path:`L${i}.png`,omitBackground:true});
await p.locator('#E0').screenshot({path:'E0.png'});await p.locator('#E1').screenshot({path:'E1.png'});await b.close();})();
