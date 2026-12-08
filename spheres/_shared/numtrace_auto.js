/* numtrace_auto.js — v0+83 · 2026-12-08 · APPENDED NOTE (nothing on the host page edited; its seal covers name|slug|blurb and is untouched).
   "Retrofit the trace": an automatic number trace (retro_trace.js) for shelves built before the number gate existed.
   Every number on the page is put in a bin by matching it, to the digits shown, against what the page's code prints:
   own (counted) · from elsewhere on the shelf (where, and the value) · not computed anywhere (an input, parameter, name, or unchecked) ·
   typed into the check's printed text. No tolerance bands: a 15% version matched coincidences and was dropped. */
(function(){
  function run(){ const slug=(location.pathname.split('/').pop()||'').replace('.html',''); fetch('numtrace_auto.json').then(r=>r.json()).then(d=>{ const P=d.pages[slug]; if(!P) return;
      const host=document.querySelector('main')||document.body, box=document.createElement('details'); box.id='numtraceauto';
      box.style.cssText='margin:18px 0;padding:12px 16px;border:2px dashed #8a7a3a;border-radius:8px;background:#fdfbf2;color:#2a240e;font:14px/1.5 Georgia,serif';
      const by=b=>P.items.filter(x=>x.bin===b), sh=by('shelf'), no=by('none'), ty=by('typed-in-check');
      let h='<summary style="cursor:pointer;font:700 12px ui-monospace,monospace;letter-spacing:.15em">v0+83 · NUMBER TRACE (AUTOMATIC) · '+P.own+' printed by this page\'s code · '+sh.length+' from elsewhere · '+no.length+' not computed · '+ty.length+' typed into the check</summary>';
      h+='<p style="margin:8px 0"><b>Like you\'re five:</b> this page was made before the rule that every number must come from the computer\'s own working. A program has now gone through it: '+P.own+' of its numbers match what the page\'s code prints. The rest are listed below so a person can check them: some come from elsewhere on this shelf, some are things that go in (a measurement, a choice, a name), and some were typed straight into the code\'s sentences.</p>';
      const row=(it,note)=>'<tr style="border-top:1px solid #e6dfbf"><td style="padding:3px 8px;white-space:nowrap"><b>'+it.typed+'</b></td><td style="padding:3px 8px">'+it.where+'</td><td style="padding:3px 8px">'+note+'</td></tr>';
      if(P.items.length){ h+='<table style="border-collapse:collapse;font:13px ui-monospace,monospace;width:100%">'; for(const it of sh) h+=row(it,'computed '+it.computed+' by '+it.from); for(const it of no) h+=row(it,'<span style="color:#8a5a0a">not computed anywhere on this shelf: an input, parameter or name, or unchecked</span>'); for(const it of ty) h+=row(it,'<span style="color:#8a5a0a">typed into the check\'s own printed sentence (before the gate)</span>'); h+='</table>'; }
      h+='<p style="margin:8px 0 0;font:12px ui-monospace,monospace;color:#6a5a2a">Matching is to the digits shown, no tolerance. Figures of two digits or fewer can match by coincidence; those are marked weak. Method: '+d.method+'. Stamp '+d.stamp+'. Shelf totals: '+JSON.stringify(d.totals)+'.</p>';
      box.innerHTML=h; host.appendChild(box); window.NUMTRACE_AUTO={slug,own:P.own,shelf:sh.length,none:no.length,typed:ty.length}; }).catch(()=>{}); }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',run); else run();
})();
