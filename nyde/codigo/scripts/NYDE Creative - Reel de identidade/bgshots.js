const {chromium}=require('playwright');const D=__dirname;
const K=['paper','stone','photo','pattern','grid','spot','bigmono','cardwhite','wall','face','patternlight','poster'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+D+'/reel.html');await p.waitForTimeout(400);
for(const k of K){await p.evaluate(k=>{show(k);document.querySelectorAll('.lg,.sm').forEach(e=>e.remove());const g=document.querySelector('#s > div[style*="left:270px"]');if(g)g.remove()},k);await p.waitForTimeout(200);await p.screenshot({path:D+'/bg/'+k+'.jpg',type:'jpeg',quality:90});}
await b.close();console.log('ok')})();
