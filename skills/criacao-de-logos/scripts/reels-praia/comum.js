// utilidades comuns dos 3 reels
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), ease=x=>1-Math.pow(1-cl(x),3), eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const back=x=>{x=cl(x);const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const prog=(t,a,d)=>cl((t-a)/d);
const IG=`<svg viewBox="0 0 64 64" width="100%" height="100%"><defs><linearGradient id="igg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FEDA75"/><stop offset=".35" stop-color="#FA7E1E"/><stop offset=".6" stop-color="#D62976"/><stop offset=".8" stop-color="#962FBF"/><stop offset="1" stop-color="#4F5BD5"/></linearGradient></defs><g fill="none" stroke-width="5"><rect class="igs" x="6" y="6" width="52" height="52" rx="15" stroke="#fff"/><circle class="igs" cx="32" cy="32" r="12" stroke="#fff"/></g><circle class="igf" cx="47" cy="17" r="3.6" fill="#fff"/></svg>`;
function igColor(el,k){el.querySelectorAll('.igs').forEach(s=>s.setAttribute('stroke',k>0?'url(#igg)':'#fff'));el.querySelectorAll('.igf').forEach(s=>s.setAttribute('fill',k>0?'url(#igg)':'#fff'))}
// final: logo, ícone do Instagram e @ (o ícone acende colorido e volta ao branco)
function fim(t,t0){const e=document.getElementById('fim');if(!e)return;const k=prog(t,t0,.5);e.style.opacity=k;
 document.getElementById('fimdark').style.opacity=.78*k;
 const lg=document.getElementById('fimlogo');lg.style.opacity=prog(t,t0+.15,.5);lg.style.transform=`translateY(${(1-ease(prog(t,t0+.15,.6)))*30}px)`;
 const ic=document.getElementById('fimig');const s=back(prog(t,t0+.5,.45));ic.style.transform=`scale(${s})`;ic.style.opacity=prog(t,t0+.5,.2);
 igColor(ic,(t>t0+1.0&&t<t0+2.1)?1:0);
 const at=document.getElementById('fimat');at.style.opacity=prog(t,t0+.75,.4);at.style.transform=`translateY(${(1-ease(prog(t,t0+.75,.5)))*20}px)`}
const FIM=`<div id="fimdark" style="position:absolute;inset:0;background:#0A2433;opacity:0"></div><div id="fim" style="position:absolute;inset:0;opacity:0">
<img id="fimlogo" src="a/wmibeachwear-logo-branco.svg" style="position:absolute;left:50%;margin-left:-230px;top:600px;width:460px">
<div id="fimig" style="position:absolute;left:50%;margin-left:-62px;top:1010px;width:124px;height:124px">${IG}</div>
<p id="fimat" style="position:absolute;left:0;right:0;top:1165px;text-align:center;font:400 40px Jost;letter-spacing:.06em;color:#fff;margin:0">@wmibeachwear_</p></div>`;
