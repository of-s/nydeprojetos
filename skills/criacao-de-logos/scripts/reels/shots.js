const {chromium}=require('playwright');const D=__dirname;
const K=['flank','paper','stone','app','portrait','poster','icons','pattern','grid','card','wordmark','photo','face','spot','bone','mist','graph','white','bigmono','patternlight','cardwhite','blueprint','wall'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+D+'/reel.html');await p.waitForTimeout(400);
for(const k of K){await p.evaluate(k=>show(k),k);await p.waitForTimeout(250);await p.screenshot({path:D+'/sc/'+k+'.png'});}
await b.close();console.log('ok')})();
