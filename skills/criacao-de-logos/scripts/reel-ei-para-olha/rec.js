const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/reel.html');await p.evaluate(()=>window.ready);require('fs').mkdirSync('f',{recursive:true});
const fps=30,D=14;const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
const ts=only||[...Array(fps*D).keys()].map(i=>i/fps);
for(let k=0;k<ts.length;k++){await p.evaluate(t=>frame(t),ts[k]);const el=await p.$('canvas');await el.screenshot({path:only?`f/t${ts[k]}.png`:`f/${String(k).padStart(4,'0')}.png`,type:'png'})}
await b.close()})();
