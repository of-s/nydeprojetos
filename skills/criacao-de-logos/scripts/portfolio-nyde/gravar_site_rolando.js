const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
async function rec(hash,name,frames,maxY,hold=30){const dir='rec/'+name;require('fs').mkdirSync(dir,{recursive:true});
 const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});await p.goto('file:///home/user/wmi/index.html'+hash);await p.waitForTimeout(3500);
 const H=await p.evaluate(()=>document.documentElement.scrollHeight-innerHeight);const Y=Math.min(maxY,H);
 for(let i=0;i<frames;i++){let t=Math.max(0,Math.min(1,(i-hold)/(frames-hold*2)));const e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
  await p.evaluate(y=>window.scrollTo(0,y),Math.round(e*Y));await p.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:88});}
 await p.close();console.log(name,H);}
await rec('#home','site',270,3600);await rec('#admin','painel',240,1400);await b.close();})();
