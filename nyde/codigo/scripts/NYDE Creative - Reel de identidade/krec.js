const {chromium}=require('playwright');const fs=require('fs');const D=__dirname;const FPS=30;
const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+D+'/kinetic.html');const [T,EV]=await p.evaluate(()=>init());fs.writeFileSync(D+'/kev.json',JSON.stringify({T,EV}));
if(only){for(const t of only){await p.evaluate(t=>frame(t),t);await p.screenshot({path:D+'/kt_'+t+'.jpg',type:'jpeg',quality:80})}await b.close();return}
fs.rmSync(D+'/kfr',{recursive:true,force:true});fs.mkdirSync(D+'/kfr');const N=Math.ceil(T*FPS);
for(let i=0;i<N;i++){await p.evaluate(t=>frame(t),i/FPS);await p.screenshot({path:D+'/kfr/'+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:90})}
await b.close();console.log('frames',N,'T',T)})();
