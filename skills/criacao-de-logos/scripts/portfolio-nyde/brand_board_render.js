const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto(`file://${__dirname}/boards.html`);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>[...document.images].every(i=>i.complete));await p.waitForTimeout(800);
for(let i=1;i<=6;i++)await p.locator('#b'+i).screenshot({path:`out/nyde-brandboard-wmi-0${i}.jpg`,type:'jpeg',quality:92});await b.close();})();
