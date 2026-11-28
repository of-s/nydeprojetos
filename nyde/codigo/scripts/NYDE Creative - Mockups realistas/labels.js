const {chromium}=require('playwright');const D=__dirname;
const L=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:200}});
for(const [k,t,sz,w,ls] of L){require('fs').writeFileSync(D+'/l.html',`<html><head><style>@font-face{font-family:Jost;src:url(jost.woff2) format('woff2');font-weight:100 900}body{margin:0;background:transparent}div{font-family:Jost;font-weight:${w};font-size:${sz}px;letter-spacing:${ls}em;text-transform:${['t1','t2'].includes(k)?'none':'uppercase'};color:#F7F7F5;text-align:center;line-height:200px;white-space:nowrap}</style></head><body><div>${t}</div></body></html>`);await p.goto('file://'+D+'/l.html');
 await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(80);await p.screenshot({path:D+'/lab/'+k+'.png',omitBackground:true});}
await b.close()})();
