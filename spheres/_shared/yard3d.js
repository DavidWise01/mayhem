/* yard3d.js · Mayhem, yards (v0+63, 2026-12-05). ORNAMENT: a 3D picture of the page's own document.
   Every number shown in the document (#stage), in reading order, rises as a bar off a tilted sheet of the same paper;
   heights are log-scaled so 1 and 1,866 can stand side by side. Nothing is computed here; the page's checks are untouched. */
(function(){
  'use strict';
  function start(){
    const st=document.getElementById('stage'); if(!st||document.getElementById('yard3d')) return;
    const nums=(st.innerText.match(/-?\d[\d,]*(?:\.\d+)?/g)||[]).map(s=>parseFloat(s.replace(/,/g,''))).filter(v=>isFinite(v)).slice(0,48);
    if(nums.length<2) return;
    const fig=document.createElement('figure'); fig.style.cssText='margin:0 0 18px;';
    const c=document.createElement('canvas'); c.id='yard3d'; c.setAttribute('aria-label','the numbers of this document as bars in 3D (ornament)'); c.style.cssText='width:100%;height:300px;display:block;border-radius:6px;box-shadow:0 8px 24px rgba(0,0,0,.25)';
    const cap=document.createElement('figcaption'); cap.style.cssText='font:italic 13px Georgia,serif;margin-top:4px;color:#f6e7df;text-shadow:0 1px 2px rgba(0,0,0,.6)'; cap.textContent='The '+nums.length+' figures in this document, in reading order, as bars on its own paper (log height; ornament).';
    fig.appendChild(c); fig.appendChild(cap); st.parentElement.insertBefore(fig,st);
    let paper='#f6e7df', ink='#5a1e1e'; try{ const cs=getComputedStyle(st.querySelector('section,div,table')||st); const b=cs.backgroundColor; if(b&&!/rgba\(0, 0, 0, 0\)/.test(b)) paper=b; const k=cs.color; if(k) ink=k; }catch(e){}
    const g=c.getContext('2d'); let w=0,h=0; const size=()=>{ const d=Math.min(2,devicePixelRatio||1); w=c.clientWidth||600; h=c.clientHeight||300; c.width=w*d; c.height=h*d; g.setTransform(d,0,0,d,0,0); }; size(); addEventListener('resize',size);
    const mx=Math.max(...nums.map(v=>Math.log10(1+Math.abs(v)))) || 1, N=nums.length;
    const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
    (function L(){ const t=performance.now()/1000, yaw=0.55+0.25*Math.sin(t*0.2), pit=0.6, sc=Math.min(w/6.5,h/3.2);
      const P=(x,y,z)=>{ const X=x*Math.cos(yaw)-y*Math.sin(yaw), Y=x*Math.sin(yaw)+y*Math.cos(yaw); const up=z*Math.cos(pit)+Y*Math.sin(pit), dep=7+Y*Math.cos(pit)-z*Math.sin(pit); const f=7/dep; return [w/2+X*sc*f, h*0.7-up*sc*f, dep]; };
      const gr=g.createLinearGradient(0,0,0,h); gr.addColorStop(0,'#8a2f2f'); gr.addColorStop(1,'#3a1414'); g.fillStyle=gr; g.fillRect(0,0,w,h);
      const sheet=[P(-2.8,-1.2,0),P(2.8,-1.2,0),P(2.8,1.2,0),P(-2.8,1.2,0)]; g.fillStyle=paper; g.beginPath(); sheet.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fill();
      g.strokeStyle='rgba(120,60,60,.25)'; g.lineWidth=1; for(let i=1;i<10;i++){ const a=P(-2.8,-1.2+i*0.24,0), b=P(2.8,-1.2+i*0.24,0); g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); }
      const bars=nums.map((v,i)=>{ const x=-2.6+5.2*(i+0.5)/N, y=0, hh=0.12+1.05*Math.log10(1+Math.abs(v))/mx*(reduce?1:0.85+0.15*Math.sin(t*1.3+i*0.4)); return {x,y,hh,v,d:P(x,y,0)[2]}; }).sort((a,b)=>b.d-a.d);
      const bw=Math.min(0.09,2.4/N);
      for(const B of bars){ const q=(x,y,z)=>P(B.x+x,B.y+y,z); const top=[q(-bw,-bw,B.hh),q(bw,-bw,B.hh),q(bw,bw,B.hh),q(-bw,bw,B.hh)];
        const side=[q(-bw,-bw,0),q(bw,-bw,0),q(bw,-bw,B.hh),q(-bw,-bw,B.hh)], side2=[q(bw,-bw,0),q(bw,bw,0),q(bw,bw,B.hh),q(bw,-bw,B.hh)];
        for(const [F,col] of [[side,'#7a2424'],[side2,'#9a3434'],[top,'#e8b04a']]){ g.fillStyle=col; g.beginPath(); F.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fill(); }
        if(N<=24){ const lab=q(0,0,B.hh+0.12); g.fillStyle='#fff6dc'; g.font='700 11px "Courier New",monospace'; g.textAlign='center'; g.fillText(String(B.v),lab[0],lab[1]); } }
      g.textAlign='left'; g.fillStyle='rgba(255,246,220,.85)'; g.font='italic 13px Georgia,serif'; g.fillText('ornament: the document’s own figures',12,h-10);
      if(!reduce||!L.done){ L.done=true; requestAnimationFrame(L); } })();
  }
  if(document.readyState==='complete') setTimeout(start,400); else addEventListener('load',()=>setTimeout(start,400));
})();
