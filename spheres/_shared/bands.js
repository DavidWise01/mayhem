// BANDS · ornament (labelled ornament: changes how numbers look, never what any check computes or seals).
// The house colour key for the 0–360 walk, as given 2026-12-07:
//   {{ orange braces  1 – 119.50 }}   [[ green boxes  119.51 – 239.50 ]]   (( blue osmosis  239.51 – 360.00 ))
// Every plain number from 1 to 360 in a page's prose is wrapped in its band's brackets and colour. Self-check text (#proof) and the ledger are left alone.
(function(){
  'use strict';
  if(window.__BANDS) return; window.__BANDS=1;
  const css=`
  .bd{font-weight:700;white-space:nowrap;border-radius:3px;padding:0 1px}
  .bd .bk{opacity:.55;font-weight:400}
  .bd1{color:#c24e00;background:rgba(255,138,26,.13)}
  .bd2{color:#127a32;background:rgba(58,200,90,.12);box-shadow:inset 0 0 0 1px rgba(18,122,50,.45)}
  .bd3{color:#1440b8;background:linear-gradient(90deg,rgba(58,122,255,.05),rgba(58,122,255,.30),rgba(58,122,255,.05));background-size:200% 100%;animation:bdOsm 3.2s ease-in-out infinite}
  @keyframes bdOsm{0%{background-position:0% 0}50%{background-position:100% 0}100%{background-position:0% 0}}
  .bandkey{position:fixed;right:12px;bottom:12px;z-index:9999;font:12px/1.5 "Courier New",monospace;background:rgba(255,250,240,.94);border:2px solid #2a1a0e;padding:6px 10px;border-radius:6px;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.25)}
  .bandkey b{display:inline-block;min-width:8.5em}
  body.bands-off .bd{color:inherit;background:none;box-shadow:none;animation:none;font-weight:inherit}
  body.bands-off .bd .bk{display:none}
  @media (prefers-reduced-motion:reduce){.bd3{animation:none}}`;
  const st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
  const band=v=>v>=1&&v<=119.50?1:(v>=119.51&&v<=239.50?2:(v>=239.51&&v<=360?3:0));
  const BR={1:['{{','}}'],2:['[[',']]'],3:['((','))']};
  const RX=/(^|[^\w.,\/#])(\d{1,3}(?:\.\d{1,2})?)(?![\d\w]|[.,]\d)/g;
  const SKIP=new Set(['SCRIPT','STYLE','CODE','PRE','SVG','CANVAS','TEXTAREA','INPUT','BUTTON','A']);
  function skipEl(el){ for(let e=el;e&&e!==document.body;e=e.parentElement){ if(SKIP.has(e.tagName)||e.id==='proof'||e.classList.contains('ledger')||e.classList.contains('bd')||e.classList.contains('bandkey')||e.closest&&e.closest('svg')) return true; } return false; }
  function wrap(root){ const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:n=>(!n.nodeValue||!/\d/.test(n.nodeValue)||skipEl(n.parentElement))?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}); const nodes=[]; while(w.nextNode()) nodes.push(w.currentNode);
    let count=[0,0,0,0]; for(const n of nodes){ const s=n.nodeValue; let last=0, out=null; RX.lastIndex=0; let m; while((m=RX.exec(s))){ const v=parseFloat(m[2]), b=band(v); if(!b) continue; if(!out) out=document.createDocumentFragment(); const st0=m.index+m[1].length; out.appendChild(document.createTextNode(s.slice(last,st0))); const sp=document.createElement('span'); sp.className='bd bd'+b; sp.title=['','orange braces · 1–119.50','green boxes · 119.51–239.50','blue osmosis · 239.51–360.00'][b]; sp.innerHTML='<span class="bk">'+BR[b][0]+'</span>'+m[2]+'<span class="bk">'+BR[b][1]+'</span>'; out.appendChild(sp); last=st0+m[2].length; count[b]++; }
      if(out){ out.appendChild(document.createTextNode(s.slice(last))); n.parentNode.replaceChild(out,n); } } return count; }
  function go(){ const c=wrap(document.querySelector('main')||document.body); const k=document.createElement('div'); k.className='bandkey'; k.title='click to switch the bands off or on (ornament)';
    k.innerHTML='<div><b class="bd bd1"><span class="bk">{{</span> 1–119.50 <span class="bk">}}</span></b> '+c[1]+'</div><div><b class="bd bd2"><span class="bk">[[</span> 119.51–239.50 <span class="bk">]]</span></b> '+c[2]+'</div><div><b class="bd bd3"><span class="bk">((</span> 239.51–360.00 <span class="bk">))</span></b> '+c[3]+'</div><div style="opacity:.6">ornament · click to toggle</div>';
    k.onclick=()=>document.body.classList.toggle('bands-off'); document.body.appendChild(k); window.BANDS={band,counts:c}; }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',go); else go();
})();
