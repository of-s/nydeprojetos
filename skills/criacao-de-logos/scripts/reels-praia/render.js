// node render.js pagina.html saida_dir duracao [fps] — grava quadros PNG transparentes
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const [,,page,out,dur,fpsA]=process.argv;const fps=+(fpsA||30);fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/'+page);await p.waitForFunction(()=>window.READY);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>[...document.images].every(i=>i.complete));await p.waitForTimeout(500);
const n=Math.round(dur*fps);for(let i=0;i<n;i++){await p.evaluate(t=>window.setT(t),i/fps);await p.screenshot({path:`${out}/${String(i).padStart(4,'0')}.png`,omitBackground:true});}
await b.close();console.log('quadros',n)})();
