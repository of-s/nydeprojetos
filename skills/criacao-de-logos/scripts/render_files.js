// Renderiza os PNG/JPG listados em jobs.json (gerado por gen.py). Uso: node render_files.js caminho/jobs.json
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
for(const j of jobs){const p=await b.newPage({viewport:{width:j.w,height:j.h}});
await p.setContent(`<html><body style="margin:0;background:transparent">${j.html.replace('<svg ','<svg style="display:block;width:'+j.w+'px;height:'+j.h+'px" ')}</body></html>`);
const out=j.file.replace(/\.png$/, j.transparent?'.png':(j.file.includes('foto')?'.jpg':'.png'));
await p.screenshot({path:out,omitBackground:j.transparent,type:out.endsWith('.jpg')?'jpeg':'png',quality:out.endsWith('.jpg')?92:undefined});await p.close()}
await b.close();console.log(jobs.length,'arquivos')})();
