const {chromium}=require('playwright');const fs=require('fs');const D=__dirname;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});fs.mkdirSync(D+'/png',{recursive:true});
for(const f of fs.readdirSync(D+'/html').sort()){await p.goto('file://'+D+'/html/'+f);await p.waitForTimeout(250);
await p.screenshot({path:D+'/png/nyde-post-'+f.replace('.html','.png')});}
// contact sheet
const imgs=fs.readdirSync(D+'/png').filter(x=>x.startsWith('nyde-post')).sort();
await p.setViewportSize({width:1080,height:1800});
await p.setContent('<body style="margin:0;background:#000;display:grid;grid-template-columns:repeat(3,1fr);gap:3px">'+imgs.map(i=>'<img style="width:100%" src="file://'+D+'/png/'+i+'">').join('')+'</body>');
await p.waitForTimeout(500);await p.screenshot({path:D+'/sheet.png',fullPage:true});await b.close()})();
