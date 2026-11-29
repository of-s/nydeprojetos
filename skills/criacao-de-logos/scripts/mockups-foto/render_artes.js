const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1000,height:1200}});
await p.goto(`file://${__dirname}/designs.html`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(const id of ['tag','tote','card1','card2','paper','poster'])await p.locator('#'+id).screenshot({path:`ds-${id}.png`,omitBackground:true});await b.close();})();
