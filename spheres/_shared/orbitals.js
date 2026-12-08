/* orbitals.js — v0+81 · 2026-12-08 · APPENDED INSTRUMENT (nothing on the host page edited; its seal covers name|slug|blurb and is untouched).
   "Make the orbital clouds interactive: a picker on the centre page for 1s, 2s, 2p, 3s, 3p and 3d, each with its node surfaces."
   Clouds are sampled live from |ψ|² (rejection sampling, new seed each pick, never baked). Node surfaces are drawn from the roots of each ψ.
   Self-check: every orbital has n − 1 nodes (radial + angular), ψ is zero on every drawn node surface, and a point off the nodes is NOT zero
   (the known-bad input that must make noise). Drag to turn; it also turns on its own. */
(function(){
  const ORB={ // ψ(r, cosθ) in units of a₀, unnormalised; radial and angular node lists
    '1s':{f:(r,c)=>Math.exp(-r), L:5, n:1, rad:[], ang:[]},
    '2s':{f:(r,c)=>(2-r)*Math.exp(-r/2), L:13, n:2, rad:[2], ang:[]},
    '2p':{f:(r,c)=>r*c*Math.exp(-r/2), L:13, n:2, rad:[], ang:[0]},
    '3s':{f:(r,c)=>(27-18*r+2*r*r)*Math.exp(-r/3), L:24, n:3, rad:[(9-3*Math.sqrt(3))/2,(9+3*Math.sqrt(3))/2], ang:[]},
    '3p':{f:(r,c)=>(6-r)*r*c*Math.exp(-r/3), L:24, n:3, rad:[6], ang:[0]},
    '3d':{f:(r,c)=>r*r*(3*c*c-1)*Math.exp(-r/3), L:22, n:3, rad:[], ang:[1/Math.sqrt(3),-1/Math.sqrt(3)]}};
  function selfCheck(){ const out=[]; let ok=true; for(const [k,o] of Object.entries(ORB)){ const cnt=o.rad.length+o.ang.length; let mx=0, worst=0;
      for(let i=0;i<200;i++){ const r=.2+i*.1, c=Math.cos(i*.37); mx=Math.max(mx,Math.abs(o.f(r,c))); }
      for(const R of o.rad) for(const c of [-.9,-.3,.2,.7]) worst=Math.max(worst,Math.abs(o.f(R,c)));
      for(const c of o.ang) for(const r of [.5,1.5,4,9]) worst=Math.max(worst,Math.abs(o.f(r,c)));
      const off=Math.abs(o.f(o.L*.11+.37,.61)); const good=cnt===o.n-1&&worst<=1e-9*mx&&off>1e-6*mx; ok=ok&&good; out.push(k+': '+cnt+' node'+(cnt===1?'':'s')+(good?' ✓':' ✗')); }
    return {ok, line:out.join(' · ')}; }
  function sample(o,N,seed){ let s=seed>>>0; const rr=()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; let mx=0; const L=o.L;
    for(let i=0;i<5000;i++){ const x=(rr()*2-1)*L,y=(rr()*2-1)*L,z=(rr()*2-1)*L,r=Math.hypot(x,y,z)+1e-9,v=o.f(r,z/r); mx=Math.max(mx,v*v); }
    const P=[]; let t=0; while(P.length<N&&t<600000){ t++; const x=(rr()*2-1)*L,y=(rr()*2-1)*L,z=(rr()*2-1)*L,r=Math.hypot(x,y,z)+1e-9,v=o.f(r,z/r); if(rr()*mx<v*v) P.push([x/L,y/L,z/L,v>=0]); } return P; }
  function build(){ const host=document.querySelector('main')||document.body; const sec=document.createElement('section'); sec.id='orbitalpicker';
    sec.style.cssText='margin:24px 0;padding:18px 20px;border-radius:10px;background:radial-gradient(ellipse at 50% 30%,#0e5a6e,#062a36 70%);color:#e8fbff;font:15px/1.5 Georgia,serif;box-shadow:0 0 30px rgba(58,200,232,.35)';
    sec.innerHTML='<div style="font:700 12px ui-monospace,monospace;letter-spacing:.25em;color:#ffd06a">v0+81 · APPENDED INSTRUMENT · THE ORBITAL PICKER</div>'+
      '<div style="margin:10px 0;padding:12px 14px;background:#fffdf6;color:#062a36;border:3px solid #ffd06a;border-radius:6px;font-size:16px"><b>Like you\'re five:</b> Pick an orbital and see the electron\'s cloud for that state, made of thousands of dots, thickest where the electron is most likely to be. The gold see-through shapes are <b>nodes</b>: places the electron is never, ever found. Every orbital in shell n has exactly n − 1 of them: spheres, flat sheets, or cones. Drag the picture to turn it.</div>'+
      '<div id="orbbtns" style="margin:8px 0"></div><canvas id="orbcv" width="900" height="560" style="width:100%;max-width:900px;display:block;margin:0 auto;border-radius:8px;background:radial-gradient(circle,#0a4a5c,#04202a);touch-action:none;cursor:grab"></canvas>'+
      '<div id="orbinfo" style="font:13px ui-monospace,monospace;margin-top:8px;color:#bfefff"></div><div id="orbcheck" style="font:13px ui-monospace,monospace;margin-top:4px"></div>';
    host.appendChild(sec); const sc=selfCheck(); const ck=sec.querySelector('#orbcheck'); ck.textContent=(sc.ok?'LIT · ':'DEAD · ')+'self-check: n − 1 nodes each, ψ = 0 on every drawn node surface, nonzero off them · '+sc.line; ck.style.color=sc.ok?'#7aff9a':'#ff7a7a'; window.ORBITALS_CHECK=sc;
    const cv=sec.querySelector('#orbcv'), g=cv.getContext('2d'), W=cv.width, H=cv.height; let cur='1s', pts=[], yaw=.6, pitch=.35, drag=null, seed=(Date.now()&0xffff)+1;
    const bt=sec.querySelector('#orbbtns'); Object.keys(ORB).forEach(k=>{ const b=document.createElement('button'); b.textContent=k; b.style.cssText='margin:3px 6px 3px 0;padding:6px 14px;border-radius:16px;border:2px solid #ffd06a;background:#062a36;color:#ffd06a;font:700 15px ui-monospace,monospace;cursor:pointer'; b.onclick=()=>pick(k); bt.appendChild(b); });
    function pick(k){ cur=k; seed=(seed*7919+13)>>>0; pts=sample(ORB[k],2600,seed); const o=ORB[k]; [...bt.children].forEach(b=>{ b.style.background=b.textContent===k?'#ffd06a':'#062a36'; b.style.color=b.textContent===k?'#062a36':'#ffd06a'; });
      sec.querySelector('#orbinfo').textContent=k+' · n = '+o.n+' · radial nodes: '+(o.rad.length?o.rad.map(x=>x.toFixed(3)+' a₀').join(', '):'none')+' · angular nodes: '+(o.ang.length?o.ang.map(c=>c===0?'the plane z = 0':'a cone at '+(Math.acos(Math.abs(c))*180/Math.PI).toFixed(2)+'°').join(', '):'none')+' · total '+(o.rad.length+o.ang.length)+' = n − 1 · cyan ψ > 0, pink ψ < 0'; }
    const P3=([x,y,z])=>{ const cy=Math.cos(yaw), sy=Math.sin(yaw), cp=Math.cos(pitch), sp=Math.sin(pitch); const X=x*cy-y*sy, Y0=x*sy+y*cy, Y=Y0*cp-z*sp, Zz=Y0*sp+z*cp, k=3/(3+Y); return [W/2+X*k*230, H/2-Zz*k*230, Y]; };
    function ring(pts3,col,w){ g.strokeStyle=col; g.lineWidth=w; g.beginPath(); pts3.forEach((p,i)=>{ const q=P3(p); i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); }); g.stroke(); }
    function draw(){ if(!drag) yaw+=.004; g.clearRect(0,0,W,H); const o=ORB[cur];
      const sorted=pts.map(p=>[p,P3(p)]).sort((a,b)=>b[1][2]-a[1][2]); for(const [p,q] of sorted){ g.fillStyle=p[3]?'rgba(90,230,255,.75)':'rgba(255,120,190,.75)'; g.fillRect(q[0],q[1],2.2,2.2); }
      g.globalAlpha=.85; for(const R of o.rad){ const r=R/o.L; for(const ax of [0,1,2]){ const P=[]; for(let a=0;a<=6.3;a+=.08){ const v=[0,0,0]; v[ax]=r*Math.cos(a); v[(ax+1)%3]=r*Math.sin(a); P.push(v); } ring(P,'#ffd06a',2); } }
      for(const c of o.ang){ if(c===0){ for(let i=-4;i<=4;i++){ ring([[i/4*.9,-.9,0],[i/4*.9,.9,0]],'rgba(255,208,106,.6)',1); ring([[-.9,i/4*.9,0],[.9,i/4*.9,0]],'rgba(255,208,106,.6)',1); } } else { const s=Math.sqrt(1-c*c); for(const h of [.25,.5,.75,.95]){ const P=[]; for(let a=0;a<=6.3;a+=.08) P.push([h*s*Math.cos(a),h*s*Math.sin(a),h*c]); ring(P,'#ffd06a',1.6); } for(let a=0;a<6.3;a+=.785) ring([[0,0,0],[.95*s*Math.cos(a),.95*s*Math.sin(a),.95*c]],'rgba(255,208,106,.5)',1); } }
      g.globalAlpha=1; g.fillStyle='#ff9a3a'; const n0=P3([0,0,0]); g.beginPath(); g.arc(n0[0],n0[1],4,0,7); g.fill(); requestAnimationFrame(draw); }
    cv.addEventListener('pointerdown',e=>{ drag=[e.clientX,e.clientY,yaw,pitch]; cv.setPointerCapture(e.pointerId); }); cv.addEventListener('pointerup',()=>drag=null);
    cv.addEventListener('pointermove',e=>{ if(!drag) return; yaw=drag[2]+(e.clientX-drag[0])*.01; pitch=Math.max(-1.4,Math.min(1.4,drag[3]+(e.clientY-drag[1])*.01)); });
    pick('1s'); draw(); }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',build); else build();
})();
