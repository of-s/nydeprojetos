// Croqui de estilista (busto alongado) em SVG: traço de pincel, aquarela na roupa, joias em prata.
(function(){
const INK='#2B2A27',SD='#6E7273',SL='#F6F7F6',SKIN='#EAD8C8';
// silhueta do corpo (ombros caídos, pescoço longo)
const BODY='M178 256 C150 266 100 272 72 294 C54 310 46 350 44 640 L356 640 C354 350 346 310 328 294 C300 272 250 266 222 256 Z';
const CONT='M178 256 C150 266 100 272 72 294 C54 310 46 350 44 640 M222 256 C250 266 300 272 328 294 C346 310 354 350 356 640';
// abertura de pele de cada decote (o resto do corpo é roupa)
const OPEN={
 v:'M120 150 L280 150 L252 262 L200 404 L148 262 Z',
 redondo:'M120 150 L280 150 L250 262 Q200 336 150 262 Z',
 cavado:'M120 150 L280 150 L262 276 Q258 398 200 402 Q142 398 138 276 Z',
 tomara:'M0 0 L400 0 L400 640 L312 640 Q306 520 304 404 Q200 384 96 404 Q94 520 88 640 L0 640 Z',
 ombro:'M0 0 L400 0 L400 346 Q200 390 0 346 Z',
 gola:'',
 halter:'M0 0 L186 0 L186 240 Q164 330 110 432 Q102 540 100 640 L0 640 Z M400 0 L214 0 L214 240 Q236 330 290 432 Q298 540 300 640 L400 640 Z',
 camisa:'M150 150 L250 150 L232 262 L200 344 L168 262 Z'
};
const DET={
 v:'M118 380 Q128 470 122 600 M282 380 Q272 470 278 600',
 redondo:'M118 380 Q128 470 122 600 M282 380 Q272 470 278 600 M160 272 Q200 330 240 272',
 cavado:'M150 420 Q200 440 250 420 M118 400 Q128 480 122 600',
 tomara:'M100 418 Q200 400 300 418 M140 470 Q146 540 138 630 M262 470 Q256 540 264 630',
 ombro:'M40 380 Q200 426 360 380 M60 356 q10 30 0 34 M100 366 q10 30 0 34 M140 374 q10 30 0 34 M180 378 q10 30 0 34 M220 378 q10 30 0 34 M260 374 q10 30 0 34 M300 366 q10 30 0 34 M340 356 q10 30 0 34',
 gola:'M184 186 Q200 192 216 186 M182 204 Q200 210 218 204 M181 222 Q200 228 219 222 M180 240 Q200 246 220 240 M120 380 Q130 470 124 600 M280 380 Q270 470 276 600',
 halter:'M200 300 L200 420 M150 470 Q160 540 152 630 M250 470 Q240 540 248 630',
 camisa:'M200 344 L200 640 M193 380 a3.5 3.5 0 1 0 .1 0 M193 440 a3.5 3.5 0 1 0 .1 0 M193 500 a3.5 3.5 0 1 0 .1 0 M193 560 a3.5 3.5 0 1 0 .1 0'
};
const GOLA='M180 172 C178 200 178 236 176 258 L224 258 C222 236 222 200 220 172 Q200 180 180 172 Z';
const CAMISA_GOLA='M178 250 L146 272 L170 312 L200 344 L168 262 Z M222 250 L254 272 L230 312 L200 344 L232 262 Z';
// traço de pincel: linha principal + rastro leve deslocado
const br=(d,w,o=1)=>`<path d="${d}" stroke="${INK}" stroke-width="${w}" opacity="${o}"/><path d="${d}" stroke="${INK}" stroke-width="${w*.45}" opacity="${o*.3}" transform="translate(1.1 .7)"/>`;
// prata: contorno escuro + brilho
const sv=(d,w)=>`<path d="${d}" stroke="${SD}" stroke-width="${w}"/><path d="${d}" stroke="${SL}" stroke-width="${w*.35}" opacity=".9"/>`;
const svf=(d)=>`<path d="${d}" fill="url(#prata)" stroke="${SD}" stroke-width="1.8"/>`;
function pts(d,n){const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',d);const s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.appendChild(p);document.body.appendChild(s);const L=p.getTotalLength();const r=[];for(let i=1;i<n;i++){const q=p.getPointAtLength(L*i/n);r.push([q.x,q.y])}s.remove();return r}
const COL={
 aroV:()=>sv('M181 226 Q191 236 200 252 Q209 236 219 226',3.4)+`<circle cx="200" cy="254" r="3.2" fill="url(#prata)" stroke="${SD}" stroke-width="1.4"/>`,
 ondulada:()=>{let d='M180 234';for(let i=0;i<6;i++)d+=` q3.33 ${i%2?-5:5} 6.67 0`;return sv(d,3.2)},
 concha:()=>sv('M176 258 Q200 330 224 258',1.8)+svf('M200 318 l-15 24 q15 9 30 0 z')+`<path d="M200 318 l-8 24 M200 318 l0 26 M200 318 l8 24" stroke="${SD}" stroke-width="1.3"/>`,
 veneziano:(g)=>{const d=g?'M170 262 Q200 470 230 262':'M174 258 Q200 380 226 258';return sv(d,1.4)+pts(d,g?24:17).map(([x,y])=>`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="3.6" fill="url(#prata)" stroke="${SD}" stroke-width="1.2"/>`).join('')},
 placa:()=>sv('M175 257 Q200 352 225 257',1.8)+`<rect x="191" y="330" width="18" height="28" rx="3" fill="url(#prata)" stroke="${SD}" stroke-width="1.8"/><path d="M195 336 l10 0" stroke="${SL}" stroke-width="1.4"/>`
};
const BRI={
 gota:(x,y)=>sv(`M${x} ${y} l0 8`,1.8)+svf(`M${x} ${y+8} q-12 22 0 38 q12 -16 0 -38 z`)+`<path d="M${x-3} ${y+30} q1 6 4 8" stroke="${SL}" stroke-width="1.6"/>`,
 leque:(x,y)=>svf(`M${x} ${y+2} l-17 28 q17 9 34 0 z`)+`<path d="M${x} ${y+2} l-9 30 M${x} ${y+2} l0 32 M${x} ${y+2} l9 30" stroke="${SD}" stroke-width="1.3"/>`,
 argolas:(x,y,s)=>sv(`M${x} ${y} a11 11 0 1 0 .1 0`,3)+sv(`M${x+s*1} ${y-34} q${s*8} 4 ${s*6} 16`,3),
 piercing:(x,y,s)=>`<circle cx="${x}" cy="${y+3}" r="3.6" fill="url(#prata)" stroke="${SD}" stroke-width="1.2"/>`+sv(`M${x+s*1} ${y-36} q${s*9} 6 ${s*5} 20`,3)+`<circle cx="${x+s*5}" cy="${y-20}" r="3" fill="url(#prata)" stroke="${SD}" stroke-width="1.1"/>`
};
function hair(t){
 const H='#3A3330';
 if(t==='cachos'){let s=`<path d="M146 112 C120 70 150 14 200 16 C252 14 282 70 254 112 C262 140 270 160 262 176 C240 150 250 90 200 70 C150 90 160 150 138 176 C130 160 138 140 146 112 Z" fill="${H}" opacity=".12"/>`;
  const c=[[200,26],[168,34],[232,34],[146,60],[254,60],[136,96],[264,96],[140,134],[260,134],[146,164],[254,164],[186,48],[214,48]];
  c.forEach(([x,y],i)=>{s+=`<path d="M${x-8} ${y} c0 -12 16 -12 16 0 c0 10 -12 10 -11 2" stroke="${INK}" stroke-width="${1.3+(i%3)*.3}" fill="none" opacity=".8"/>`});return s}
 if(t==='solto') return `<path d="M148 116 C138 60 168 30 204 30 C246 30 268 66 254 120 C262 196 268 250 296 316 C270 300 252 270 246 230 C240 180 244 120 232 90 C214 66 182 70 166 96 C156 140 162 210 150 256 C142 286 128 304 108 318 C138 270 140 190 148 116 Z" fill="${H}" opacity=".13"/>`+br('M148 116 C138 60 168 30 204 30 C246 30 268 66 254 120 C262 196 268 250 296 316',1.8)+br('M148 116 C140 190 138 270 108 318',1.8)+br('M200 32 C176 50 168 74 166 98 M228 44 C244 80 246 160 258 240 M160 70 C150 140 152 220 128 296',1,.55);
 return `<path d="M148 118 C140 70 168 40 204 40 C246 40 266 76 254 120 C248 92 232 70 200 66 C170 68 152 92 148 118 Z" fill="${H}" opacity=".14"/><ellipse cx="204" cy="28" rx="26" ry="20" fill="${H}" opacity=".14"/>`+br('M148 118 C140 70 168 40 204 40 C246 40 266 76 254 120',1.8)+br('M180 30 C178 6 230 4 230 28 C232 46 196 50 182 40',1.6)+br('M190 22 q14 -8 30 4 M188 34 q16 6 34 -4 M162 82 Q186 56 228 60 M152 104 Q166 76 202 66',1,.55)+br('M236 46 q12 -2 18 8',1,.5);
}
window.croqui=function(o){
 const id=o.id,op=OPEN[o.dec],gola=o.dec==='gola',cor=o.cor||'#565A3A';
 let s=`<svg viewBox="0 0 400 640" width="${o.w}" height="${o.w*1.6}" fill="none" stroke-linecap="round" stroke-linejoin="round" style="overflow:visible">
 <defs>
 <filter id="aq${id}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="4" seed="${o.seed||3}"/><feDisplacementMap in="SourceGraphic" scale="16"/></filter>
 <filter id="bd${id}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter>
 <filter id="ink${id}"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="1" seed="7"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>
 <linearGradient id="prata" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F5F4"/><stop offset=".45" stop-color="#C9CCCC"/><stop offset=".7" stop-color="#9DA1A2"/><stop offset="1" stop-color="#E4E6E5"/></linearGradient>
 <linearGradient id="fd${id}" x1="0" y1="0" x2="0" y2="1"><stop offset=".72" stop-color="#fff"/><stop offset=".98" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <mask id="fade${id}" maskUnits="userSpaceOnUse" x="-40" y="-40" width="480" height="720"><rect x="-40" y="-40" width="480" height="720" fill="url(#fd${id})"/></mask>
 <mask id="mk${id}" maskUnits="userSpaceOnUse" x="-40" y="-40" width="480" height="720"><rect x="-40" y="-40" width="480" height="720" fill="#fff"/>${op?`<path d="${op}" fill="#000"/>`:''}</mask>
 <clipPath id="op${id}"><path d="${op||'M0 0'}"/></clipPath>
 <clipPath id="bo${id}"><path d="${BODY}"/></clipPath>
 </defs><g mask="url(#fade${id})">`;
 const HEAD='M200 46 C236 46 254 76 252 112 C250 146 232 172 200 178 C168 172 150 146 148 112 C146 76 164 46 200 46 Z';
 // pele
 s+=`<path d="${HEAD} M184 166 C186 200 184 230 178 258 L222 258 C216 230 214 200 216 166 Z" fill="${SKIN}" opacity=".55" filter="url(#aq${id})"/>`;
 if(op) s+=`<path d="${BODY}" fill="${SKIN}" opacity=".55" clip-path="url(#op${id})" filter="url(#aq${id})"/>`;
 s+=`<ellipse cx="174" cy="146" rx="12" ry="7" fill="#D9A69A" opacity=".25" filter="url(#bd${id})"/><ellipse cx="226" cy="146" rx="12" ry="7" fill="#D9A69A" opacity=".25" filter="url(#bd${id})"/>`;
 // roupa em aquarela (preenchimento + borda que acumula tinta)
 let g=`<path d="${BODY}" fill="${cor}" opacity=".26" filter="url(#aq${id})"/><path d="${BODY}" stroke="${cor}" stroke-width="7" opacity=".14" filter="url(#bd${id})"/>`;
 if(gola) g+=`<path d="${GOLA}" fill="${cor}" opacity=".3" filter="url(#aq${id})"/>`;
 s+=`<g mask="url(#mk${id})">${g}</g>`;
 if(o.dec==='camisa') s+=`<path d="${CAMISA_GOLA}" fill="${cor}" opacity=".32" filter="url(#aq${id})"/>`;
 s+=hair(o.hair);
 // traços
 s+=`<g filter="url(#ink${id})">`;
 s+=br('M200 46 C236 46 254 76 252 112 C250 146 232 172 200 178 C168 172 150 146 148 112 C146 80 160 56 182 49',2);
 s+=br('M150 110 q-9 10 1 24 M250 110 q9 10 -1 24',1.5);
 s+=br('M166 120 Q177 127 188 121 M212 121 Q223 127 234 120',1.8)+br('M168 123 l-3 4 M174 125 l-2 5 M226 125 l2 5 M232 123 l3 4',1,.7)+br('M164 106 Q176 99 190 104 M210 104 Q224 99 236 106',1.2,.55);
 s+=br('M202 128 Q197 146 204 154 Q200 157 196 155',1.2,.7);
 s+=`<path d="M187 165 Q194 160 200 163 Q206 160 213 165 Q200 176 187 165 Z" fill="#B47F76" opacity=".6"/>`+br('M187 165 Q200 168 213 165',1,.8);
 if(!gola) s+=br('M184 166 C186 200 184 230 178 258',1.9)+br('M216 166 C214 200 216 230 222 258',1.9);
 else s+=br(GOLA,2)+`<path d="${DET.gola.split(' M120')[0]}" stroke="${INK}" stroke-width="1" opacity=".45"/>`;
 s+=br(CONT,2.1);
 if(op&&!['ombro','tomara','halter'].includes(o.dec)) s+=`<g clip-path="url(#op${id})">`+br('M150 278 Q170 286 190 282 M210 282 Q230 286 250 278',1,.4)+`</g>`;
 if(['ombro','tomara'].includes(o.dec)) s+=br('M140 300 Q166 308 190 302 M210 302 Q234 308 260 300',1,.4);
 if(op) s+=`<g clip-path="url(#bo${id})">`+br(op,2.2)+`</g>`;
 if(o.dec==='camisa') s+=br(CAMISA_GOLA,1.8);
 if(DET[o.dec]&&!gola) s+=`<path d="${DET[o.dec]}" stroke="${INK}" stroke-width="1" opacity=".42"/>`;
 else if(gola) s+=`<path d="M120 380 Q130 470 124 600 M280 380 Q270 470 276 600" stroke="${INK}" stroke-width="1" opacity=".42"/>`;
 s+=`</g></g>`;
 (o.colares||[]).forEach(c=>s+=COL[c](gola));
 if(o.brinco) s+=BRI[o.brinco](151,132,-1)+BRI[o.brinco](249,132,1);
 return s+'</svg>'};
})();
