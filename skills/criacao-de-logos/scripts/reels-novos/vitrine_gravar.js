const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});await p.goto(`file://${__dirname}/app.html`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const N=Math.round(12.7*30);for(let i=0;i<N;i++){await p.evaluate(t=>setT(t),i/30);await p.screenshot({path:`fr/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
console.log(N);await b.close();})();
