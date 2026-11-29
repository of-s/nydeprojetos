const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});
await p.goto('file:///home/user/wmi/index.html#home');await p.waitForTimeout(3500);
let n=0;const taps=[];const shot=async()=>{await p.screenshot({path:`fr/f${String(n).padStart(4,'0')}.jpg`,type:'jpeg',quality:88});n++;};
const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
for(let i=0;i<36;i++)await shot();
const y1=await p.evaluate(()=>{const g=document.getElementById('home-grid');return g.getBoundingClientRect().top+scrollY-150;});
for(let i=0;i<=50;i++){await p.evaluate(y=>scrollTo(0,y),Math.round(ease(i/50)*y1));await shot();}
for(let i=0;i<10;i++)await shot();
const sc=await p.evaluate(()=>{let g=document.getElementById('home-grid');let e=g;while(e&&e.scrollWidth<=e.clientWidth)e=e.parentElement;window.__sc=e;return e?[e.scrollWidth,e.clientWidth,e.id||e.className]:null;});console.log('scroller',sc);
const maxL=Math.min(520,sc?sc[0]-sc[1]:0);
for(let i=0;i<=45;i++){await p.evaluate(x=>{window.__sc.scrollLeft=x},Math.round(ease(i/45)*maxL));if(i<30&&i%1==0)taps.push([n,null]);await shot();}
for(let i=0;i<=30;i++){await p.evaluate(x=>{window.__sc.scrollLeft=x},Math.round((1-ease(i/30))*maxL*0.45+maxL*0.55*(1-0)));await shot();}
for(let i=0;i<12;i++)await shot();
// toca num card visível
const r=await p.evaluate(()=>{const cs=[...document.querySelectorAll('#home-grid .card a')];const vw=innerWidth;for(const a of cs){const q=a.getBoundingClientRect();if(q.left>10&&q.right<vw-10)return [q.left+q.width/2,q.top+q.height*0.35];}const q=cs[1].getBoundingClientRect();return [q.left+q.width/2,q.top+q.height*.35];});
taps.push([n,r]);for(let i=0;i<8;i++)await shot();
await p.mouse.click(r[0],r[1]);await p.waitForTimeout(1200);await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(600);
for(let i=0;i<40;i++)await shot();
const y2=await p.evaluate(()=>document.getElementById('st-m').getBoundingClientRect().top+scrollY-420);
for(let i=0;i<=35;i++){await p.evaluate(y=>scrollTo(0,y),Math.round(ease(i/35)*y2));await shot();}
for(let i=0;i<8;i++)await shot();
for(const id of ['st-m','sb-m']){const m=await p.evaluate(id=>{const q=document.getElementById(id).getBoundingClientRect();return[q.left+q.width/2,q.top+q.height/2]},id);
taps.push([n,m]);for(let i=0;i<6;i++)await shot();await p.click('#'+id);for(let i=0;i<10;i++)await shot();}
const a=await p.evaluate(()=>{const q=document.getElementById('atc').getBoundingClientRect();return[q.left+q.width/2,q.top+q.height/2]});
taps.push([n,a]);for(let i=0;i<6;i++)await shot();await p.click('#atc');await p.waitForTimeout(400);
for(let i=0;i<70;i++)await shot();
fs.writeFileSync('taps.json',JSON.stringify(taps.filter(t=>t[1])));console.log('frames',n);await b.close();})();
