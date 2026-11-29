const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const errs=[];
async function shot(hash,name,vp,scroll=0,full=false){const p=await b.newPage({viewport:vp,deviceScaleFactor:2});p.on('pageerror',e=>errs.push(name+': '+e.message));
await p.goto('file:///home/user/wmi/index.html'+hash);await p.waitForTimeout(3500);if(scroll)await p.evaluate(y=>window.scrollTo(0,y),scroll);await p.waitForTimeout(1200);
await p.screenshot({path:'shots/'+name+'.png',fullPage:full});await p.close();}
const m={width:390,height:844};
await shot('#home','home',m);await shot('#home','home2',m,900);await shot('#home','home3',m,1800);
await shot('#plp','plp',m);await shot('#pdp','pdp',m);await shot('#admin','admin',m);await shot('#admin','admin2',m,700);
await shot('#home','desk',{width:1440,height:900});await shot('#admin','admdesk',{width:1440,height:900});
console.log(errs);await b.close();})();
