const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');const D=__dirname;
const KEYS=process.argv.slice(2);const FPS=30;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
for(const k of KEYS){await p.goto('file://'+D+'/anim.html');await p.waitForTimeout(300);const T=await p.evaluate(k=>setup(k),k);
 const dir=D+'/fr_'+k;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);const N=Math.round((T+0.6)*FPS);
 for(let i=0;i<N;i++){await p.evaluate(([k,t])=>frame(k,t),[k,Math.min(i/FPS,T)]);await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
 execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${D}/nyde-logo-${k}.mp4`);
 execSync(`cp ${dir}/${String(Math.round(N*0.75)).padStart(4,'0')}.jpg ${D}/thumb-${k}.jpg`);
 fs.rmSync(dir,{recursive:true,force:true});console.log('ok',k,N)}
await b.close()})();
