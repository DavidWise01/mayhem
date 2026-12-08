/* numtrace.js — v0+82 · 2026-12-08 · APPENDED NOTE (nothing on the host page edited; its seal covers name|slug|blurb and is untouched).
   "Make the Schrödinger shelf's numbers traceable too." Lists every number on this page that the number gate found typed by hand
   rather than printed by code, says what each one is, and for each derived result shows the value recomputed in code (make_numtrace_sc.js). */
(function(){
  function run(){ const slug=(location.pathname.split('/').pop()||'').replace('.html',''); fetch('numtrace.json').then(r=>r.json()).then(d=>fetch('../../mayhem.json').then(r=>r.json()).catch(()=>null).then(m=>{
      let n=null; const shelf=m&&m.schrodinger_2026_12_07; if(shelf){ const e=shelf.find(x=>x.path&&x.path.endsWith('/'+slug+'.html')); if(e) n=String(e.n).padStart(2,'0'); }
      const items=n&&d.items[n]; const host=document.querySelector('main')||document.body; const box=document.createElement('details'); box.id='numtrace';
      box.style.cssText='margin:18px 0;padding:12px 16px;border:2px dashed #1a98b8;border-radius:8px;background:#f2fbfd;color:#0e2a33;font:14px/1.5 Georgia,serif';
      if(!items){ box.innerHTML='<summary style="cursor:pointer;font:700 12px ui-monospace,monospace;letter-spacing:.15em">v0+82 · NUMBER TRACE · this page: no hand-typed numbers found</summary>'; host.appendChild(box); return; }
      const der=items.filter(x=>x.kind==='derived'), okc=der.filter(x=>x.ok).length;
      let h='<summary style="cursor:pointer;font:700 12px ui-monospace,monospace;letter-spacing:.15em">v0+82 · NUMBER TRACE · '+items.length+' typed number'+(items.length>1?'s':'')+' on this page · '+der.length+' derived, '+okc+' agree with the code</summary>';
      h+='<p style="margin:8px 0"><b>Like you\'re five:</b> this page was made before a new rule that every number must come straight from the computer\'s own working. So here is every number on it that was typed in by hand, what kind of number it is, and, for the ones that were worked out, the computer\'s own answer to compare.</p><table style="border-collapse:collapse;font:13px ui-monospace,monospace;width:100%">';
      for(const it of items){ h+='<tr style="border-top:1px solid #bfe6ef"><td style="padding:4px 8px;white-space:nowrap"><b>'+it.typed+'</b></td><td style="padding:4px 8px">'+it.kind+'</td><td style="padding:4px 8px">'+it.what+'</td><td style="padding:4px 8px;white-space:nowrap">'+(it.kind==='derived'?('code: '+it.computed+' '+(it.ok?'<span style="color:#0a8a3a">✓ agrees to the digits shown</span>':'<span style="color:#c82a2a">✗ disagrees</span>')):'')+'</td></tr>'; }
      h+='</table><p style="margin:8px 0 0;font:12px ui-monospace,monospace;color:#3a6a78">Inputs, parameters, formula coefficients, names and counts are listed, not recomputed: they are what goes in. Gate: numguard.js, per page. Stamp '+d.stamp+'.</p>';
      box.innerHTML=h; host.appendChild(box); window.NUMTRACE={page:n,items:items.length,derived:der.length,agree:okc}; })).catch(()=>{}); }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',run); else run();
})();
