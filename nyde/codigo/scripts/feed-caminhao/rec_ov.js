const {chromium}=require('playwright');const fs=require('fs');const D=__dirname;const FPS=30;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+D+'/truck.html');await p.addStyleTag({content:'html,body{background:transparent!important}'});
const [T,EV]=await p.evaluate(()=>{window.NOBG=1;return init()});fs.writeFileSync(D+'/ev.json',JSON.stringify({T,EV}));
fs.rmSync(D+'/ov',{recursive:true,force:true});fs.mkdirSync(D+'/ov');const N=Math.ceil(T*FPS);
for(let i=0;i<N;i++){await p.evaluate(t=>frame(t),i/FPS);await p.screenshot({path:D+'/ov/'+String(i).padStart(4,'0')+'.png',omitBackground:true})}
await b.close();console.log('frames',N)})();
