const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');const D=__dirname;
const JOBS=JSON.parse(fs.readFileSync(process.argv[2]));const FPS=30;const OUT=process.argv[3];fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});p.on('pageerror',e=>console.log('ERR',e.message));
for(const j of JOBS){await p.goto('file://'+D+'/anim45.html');await p.waitForTimeout(300);const T=await p.evaluate(([k,o])=>setup(k,o),[j.k,j.o]);
 const dir=D+'/fr45';fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);const N=Math.round((T+(j.hold||1))*FPS);
 for(let i=0;i<N;i++){await p.evaluate(([k,t])=>frame(k,t),[j.k,Math.min(i/FPS,T)]);await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
 execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart "${OUT}/${j.out}.mp4"`);
 execSync(`cp ${dir}/${String(N-1).padStart(4,'0')}.jpg "${OUT}/${j.out}.jpg"`);fs.rmSync(dir,{recursive:true,force:true});console.log('ok',j.out)}
await b.close()})();
