const {chromium}=require('playwright');const I=require('./icons.js');const fs=require('fs');
const V={claro:['#F7F7F5','#262628','#D6D5D1'],escuro:['#1C1C1D','#ECEBE8','#3A3A3C'],grafite:['#57565A','#F7F7F5','#7A797D']};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});fs.mkdirSync('out',{recursive:true});
for(const [v,[bg,fg,ring]] of Object.entries(V))for(const [k,ic] of Object.entries(I)){
 await p.setContent(`<body style="margin:0;background:${bg}"><svg width="1080" height="1920" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="${bg}"/>
 <circle cx="540" cy="960" r="300" fill="none" stroke="${ring}" stroke-width="3"/>
 <g transform="translate(540 960) scale(3.0) translate(-100 -100)" fill="none" stroke="${fg}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">${ic.d}</g></svg></body>`);
 await p.screenshot({path:`out/nyde-destaque-${v}-${k}.png`});}
await b.close()})();
