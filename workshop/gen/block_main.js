// ---- ERIS awake: the ocho, the flowing art, the active filter chip. Uses MAYHEM_SIMS (above, verbatim).
(function(){
  'use strict';
  if(/[?&]thumb=1/.test(location.search)) return;               // thumbnails of this page stay still
  const S=MAYHEM_SIMS, reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const STEW=[
    {n:'I',  name:"Wolfram's Row",     slug:'rule-30',         c:'#00f0ff', pos:0},
    {n:'II', name:"May's Map",         slug:'logistic',        c:'#9dff3a', pos:1},
    {n:'III',name:"Bak's Heap",        slug:'sandpile',        c:'#ffb300', pos:2},
    {n:'IV', name:"Bouton's Table",    slug:'nim',             c:'#ff6a3d', pos:5},
    {n:'V',  name:"Lorenz's Weather",  slug:'lorenz',          c:'#ff2bd6', pos:8},
    {n:'VI', name:"Axelrod's Round",   slug:'dilemma',         c:'#b48cff', pos:7},
    {n:'VII',name:"Lagrange's Arms",   slug:'double-pendulum', c:'#4dd2ff', pos:6},
    {n:'VIII',name:"Langton's Highway",slug:'langton',         c:'#ffe14d', pos:3}];
  // ---- the section, placed under the "Now showing" strip
  const sec=document.createElement('section'); sec.id='eris'; sec.setAttribute('aria-label','ERIS and her eight stewards, live');
  const cells=new Array(9);
  sec.innerHTML='<h2>ERIS and her eight · live</h2><p class="proof" id="erisProof">checking the eight…</p><div class="og"></div>';
  const og=sec.querySelector('.og');
  for(let i=0;i<9;i++){ const s=STEW.find(t=>t.pos===i);
    const el=document.createElement(s?'a':'div'); el.className='oc'+(s?'':' eris');
    if(s){ el.href='spheres/'+s.slug+'.html'; el.style.setProperty('--c',s.c); el.title='Steward '+s.n+' · '+s.name+' — open the sphere'; el.innerHTML='<canvas></canvas><span class="lab">'+s.n+' · '+s.name+'</span><span class="st"></span>'; }
    else { el.style.setProperty('--c','#ffd66a'); el.innerHTML='<canvas></canvas><span class="lab">keeper · ERIS</span><span class="st"></span>'; }
    og.appendChild(el); cells[i]=el; }
  const anchor=document.getElementById('mono'); const host=anchor&&anchor.parentElement;
  if(host) host.insertAdjacentElement('afterend',sec); else (document.querySelector('main')||document.body).prepend(sec);

  // ---- LIT: the eight rules prove themselves before anything runs
  const proof=sec.querySelector('#erisProof');
  let lines;
  try{ lines=S.selfChecks(); }
  catch(e){ proof.innerHTML='<span class="t WALL">FAIL</span> '+String(e.message).replace(/[<&]/g,''); throw e; }
  proof.innerHTML='<span class="t LIT">LIT</span> all eight stewards proved their rule on load <details><summary>show</summary><br>'+lines.map(l=>l.replace(/[<&]/g,'')).join('<br>')+'</details> · <span class="t MODEL">MODEL</span> layout, colours, the apple, the count';

  // ---- canvases
  const ctx=cells.map(el=>{ const c=el.querySelector('canvas'); return {el,c,g:c.getContext('2d'),w:0,h:0,st:el.querySelector('.st')}; });
  function size(){ const d=Math.min(2,devicePixelRatio||1); for(const k of ctx){ const w=k.c.clientWidth||200, h=k.c.clientHeight||150; k.w=w; k.h=h; k.c.width=Math.round(w*d); k.c.height=Math.round(h*d); k.g.setTransform(d,0,0,d,0,0); } }
  size(); addEventListener('resize',()=>{ size(); for(const s of state) s.reset&&s.reset(); });
  const at=s=>ctx[s.pos];
  let count=0; const pulses=[];
  const last=new Array(8).fill(-1e9);
  // one pulse per steward per 1.5 s at most
  function event(i,label){ const now=performance.now(); if(now-last[i]<1500) return; last[i]=now; const s=STEW[i], k=at(s); k.el.classList.add('flash'); setTimeout(()=>k.el.classList.remove('flash'),260); pulses.push({i,t:0,label}); }
  let seed=0x9e3779b9; const R=()=>((seed=(Math.imul(seed^(seed>>>15),2246822507)+0x6d2b79f5)>>>0)/4294967296);

  // ---- the eight, each with reset/step/draw
  const state=[
    (()=>{ const W=96,H=72; let r,img,rows=0; const o={reset(){ r=S.rule30(W); img=new Uint8Array(W*H); rows=0; },
      step(){ const row=r.step(); img.copyWithin(0,W); img.set(row,W*(H-1)); if(++rows%72===0) event(0,'a new triangle'); },
      draw(k){ const g=k.g,cw=k.w/W,ch=k.h/H; g.fillStyle='#04121a'; g.fillRect(0,0,k.w,k.h); g.fillStyle='#00f0ff'; for(let y=0;y<H;y++) for(let x=0;x<W;x++) if(img[y*W+x]) g.fillRect(x*cw,y*ch,cw+.4,ch+.4); k.st.textContent='rule 30 · row '+rows; } }; o.reset(); return o; })(),
    (()=>{ let r,per,x; const o={reset(){ r=2.8; per=1; x=.5; const k=at(STEW[1]); k.g.fillStyle='#0a1404'; k.g.fillRect(0,0,k.w||1,k.h||1); },
      step(){ r+=.0016; if(r>4){ o.reset(); return; } const p=S.period(r)||99; if(p!==per&&(p===2||p===4||p===8||(p===99&&per<99))) event(1,p===99?'chaos':'period '+p); per=p; },
      draw(k){ const g=k.g, X=(r-2.8)/1.2*k.w; g.fillStyle='rgba(157,255,58,.55)'; let v=.5; for(let i=0;i<300;i++) v=S.logistic(r,v); for(let i=0;i<60;i++){ v=S.logistic(r,v); g.fillRect(X,k.h-v*k.h*.92-4,1.2,1.2); }
        g.fillStyle='rgba(10,20,4,.9)'; g.fillRect(0,k.h-20,k.w,20); k.st.textContent='r = '+r.toFixed(3)+' · '+(per>=99?'chaos':'period '+per); } }; o.reset(); return o; })(),
    (()=>{ const W=64,H=48; let p,big=0; const col=['#140b00','#7a3d00','#ff9a00','#fff2b0']; const o={reset(){ p=S.sandpile(W,H); big=0; },
      step(){ for(let i=0;i<3;i++){ const s=p.drop(W>>1,H>>1); if(s>big) big=s; if(s>320) event(2,'avalanche of '+s); } },
      draw(k){ const g=k.g,cw=k.w/W,ch=k.h/H; for(let y=0;y<H;y++) for(let x=0;x<W;x++){ g.fillStyle=col[p.g[y*W+x]]; g.fillRect(x*cw,y*ch,cw+.4,ch+.4); } k.st.textContent='grains '+p.added+' · biggest avalanche '+big; if(p.added>9000) o.reset(); } }; o.reset(); return o; })(),
    (()=>{ let h,turn,wait,wins={perfect:0,random:0},msg=''; const o={reset(){ h=[0,0,0,0].map(()=>3+(R()*7|0)); turn=R()<.5?'perfect':'random'; wait=0; },
      step(){ if(++wait<26) return; wait=0; if(h.every(v=>v===0)){ o.reset(); return; }
        let i,n; if(turn==='perfect'){ [i,n]=S.perfectMove(h); } else { const nz=h.map((v,j)=>[v,j]).filter(a=>a[0]>0); [, i]=nz[R()*nz.length|0]; n=1+(R()*h[i]|0); }
        h[i]-=n; msg=turn+' takes '+n+' from heap '+(i+1);
        if(h.every(v=>v===0)){ wins[turn]++; event(3,turn+' wins'); } turn=turn==='perfect'?'random':'perfect'; },
      draw(k){ const g=k.g; g.fillStyle='#160805'; g.fillRect(0,0,k.w,k.h); const bw=k.w/5; h.forEach((v,j)=>{ for(let t=0;t<v;t++){ g.fillStyle=t%2?'#ff6a3d':'#ffa27a'; g.fillRect(bw*(j+.6),k.h-24-(t+1)*(k.h-50)/10,bw*.7,(k.h-50)/10-2); } });
        k.st.textContent='nim-sum '+S.nimSum(h)+' · perfect '+wins.perfect+' : random '+wins.random; } }; o.reset(); return o; })(),
    (()=>{ let p,tr,ang=0,side=1,lastEv=0; const o={reset(){ p=[1,1,1]; tr=[]; },
      step(){ for(let i=0;i<6;i++){ p=S.lorenzStep(p,.006); tr.push(p); } if(tr.length>1400) tr.splice(0,tr.length-1400); ang+=.004; const s=p[0]>0?1:-1; const now=performance.now(); if(s!==side&&now-lastEv>1500){ lastEv=now; event(4,'lobe switch'); } side=s; },
      draw(k){ const g=k.g; g.fillStyle='rgba(16,2,14,.35)'; g.fillRect(0,0,k.w,k.h); const ca=Math.cos(ang),sa=Math.sin(ang), sc=Math.min(k.w,k.h)/62;
        g.lineWidth=1; g.beginPath(); tr.forEach((q,i)=>{ const X=q[0]*ca-q[1]*sa, Y=q[0]*sa+q[1]*ca, f=1/(1+Y*.008), x=k.w/2+X*sc*f, y=k.h*.9-(q[2]-0)*sc*.9*f; i?g.lineTo(x,y):g.moveTo(x,y); }); g.strokeStyle='#ff2bd6'; g.shadowColor='#ff2bd6'; g.shadowBlur=6; g.stroke(); g.shadowBlur=0;
        k.st.textContent='σ10 ρ28 β8/3 · x '+p[0].toFixed(1)+' z '+p[2].toFixed(1); } }; o.reset(); return o; })(),
    (()=>{ const names=Object.keys(S.STRATS), cols=['#b48cff','#ff5a7a','#7affc8','#ffd166','#6ab7ff','#d0d0d0']; let tot,pairs,pi,rnd=0;
      const o={tick:0,reset(){ tot=Object.fromEntries(names.map(n=>[n,0])); pairs=[]; for(let i=0;i<names.length;i++) for(let j=i+1;j<names.length;j++) pairs.push([names[i],names[j]]); pi=0; rnd++; },
      step(){ if(++o.tick%5) return; if(pi>=pairs.length){ const best=names.reduce((a,b)=>tot[a]>=tot[b]?a:b); event(5,best+' wins round '+rnd); o.reset(); return; } const [a,b]=pairs[pi++]; const [x,y]=S.match(a,b,60,R); tot[a]+=x; tot[b]+=y; },
      draw(k){ const g=k.g; g.fillStyle='#0c0718'; g.fillRect(0,0,k.w,k.h); const mx=Math.max(1,...Object.values(tot)), bh=(k.h-46)/names.length;
        names.slice().sort((a,b)=>tot[b]-tot[a]).forEach((n,i)=>{ g.fillStyle=cols[names.indexOf(n)]; g.fillRect(8,24+i*bh,(k.w-16)*tot[n]/mx,bh-3); g.fillStyle='#0c0718'; g.font='10px ui-monospace,monospace'; g.fillText(n,12,24+i*bh+bh*.7); });
        k.st.textContent='round robin '+rnd+' · match '+pi+' of '+pairs.length; } }; o.reset(); return o; })(),
    (()=>{ let s,tr,flips=0,lastT2=0; const o={reset(){ s=[2.2+R()*.6,0,2.6+R()*.4,0]; tr=[]; flips=0; },
      step(){ for(let i=0;i<8;i++) s=S.dpStep(s,.0025); const t2=Math.atan2(Math.sin(s[2]),Math.cos(s[2])); if(Math.abs(t2)>3&&Math.abs(lastT2)<=3){ flips++; event(6,'the lower arm flips'); } lastT2=t2; },
      draw(k){ const g=k.g, L=Math.min(k.w,k.h)*.22, ox=k.w/2, oy=k.h*.42, x1=ox+L*Math.sin(s[0]), y1=oy+L*Math.cos(s[0]), x2=x1+L*Math.sin(s[2]), y2=y1+L*Math.cos(s[2]);
        tr.push([x2,y2]); if(tr.length>220) tr.shift(); g.fillStyle='rgba(2,10,18,.5)'; g.fillRect(0,0,k.w,k.h);
        g.strokeStyle='rgba(77,210,255,.55)'; g.beginPath(); tr.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y)); g.stroke();
        g.strokeStyle='#e8f6ff'; g.lineWidth=2; g.beginPath(); g.moveTo(ox,oy); g.lineTo(x1,y1); g.lineTo(x2,y2); g.stroke(); g.lineWidth=1; g.fillStyle='#4dd2ff'; for(const [x,y] of [[x1,y1],[x2,y2]]){ g.beginPath(); g.arc(x,y,4,0,7); g.fill(); }
        k.st.textContent='energy '+S.dpEnergy(s).toFixed(3)+' · flips '+flips; } }; o.reset(); return o; })(),
    (()=>{ const W=96,H=72; let a,hw=false; const o={reset(){ a=S.ant(W,H); hw=false; },
      step(){ for(let i=0;i<90;i++) a.step(); if(!hw&&a.steps>10400){ hw=true; event(7,'the highway begins'); } if(a.steps>15000) o.reset(); },
      draw(k){ const g=k.g,cw=k.w/W,ch=k.h/H; g.fillStyle='#141000'; g.fillRect(0,0,k.w,k.h); g.fillStyle='#ffe14d'; for(let y=0;y<H;y++) for(let x=0;x<W;x++) if(a.g[y*W+x]) g.fillRect(x*cw,y*ch,cw+.4,ch+.4);
        g.fillStyle='#ff2bd6'; g.fillRect(a.x*cw-1,a.y*ch-1,cw+2,ch+2); k.st.textContent='step '+a.steps+(hw?' · highway':' · chaos'); } }; o.reset(); return o; })()];

  // ---- ERIS: the golden apple, eight spokes, pulses arriving
  function drawEris(k,t){ const g=k.g, cx=k.w/2, cy=k.h/2, R0=Math.min(k.w,k.h)*.2;
    g.fillStyle='rgba(14,8,24,.5)'; g.fillRect(0,0,k.w,k.h);
    const er=cells[4].getBoundingClientRect();
    STEW.forEach((s,i)=>{ const r=cells[s.pos].getBoundingClientRect(), dx=(r.left+r.width/2)-(er.left+er.width/2), dy=(r.top+r.height/2)-(er.top+er.height/2), a=Math.atan2(dy,dx);
      const ex=cx+Math.cos(a)*k.w, ey=cy+Math.sin(a)*k.h; g.strokeStyle=s.c+'55'; g.lineWidth=1.2; g.beginPath(); g.moveTo(cx+Math.cos(a)*R0*1.15,cy+Math.sin(a)*R0*1.15); g.lineTo(ex,ey); g.stroke(); s._a=a; });
    for(let j=pulses.length-1;j>=0;j--){ const p=pulses[j]; p.t+=.025; const s=STEW[p.i], a=s._a||0, d=(1-p.t)*Math.max(k.w,k.h)*.6+R0*1.1;
      if(p.t>=1){ pulses.splice(j,1); count++; continue; }
      g.fillStyle=s.c; g.shadowColor=s.c; g.shadowBlur=12; g.beginPath(); g.arc(cx+Math.cos(a)*d,cy+Math.sin(a)*d,3.5,0,7); g.fill(); g.shadowBlur=0; }
    const glow=Math.min(1,pulses.filter(p=>p.t>.85).length*.6);
    let gr=g.createRadialGradient(cx,cy,R0*.3,cx,cy,R0*2.4); gr.addColorStop(0,`rgba(255,214,106,${.25+.4*glow})`); gr.addColorStop(1,'rgba(255,214,106,0)'); g.fillStyle=gr; g.fillRect(0,0,k.w,k.h);
    gr=g.createRadialGradient(cx-R0*.35,cy-R0*.35,R0*.1,cx,cy,R0); gr.addColorStop(0,'#fff6c8'); gr.addColorStop(.45,'#ffd23a'); gr.addColorStop(1,'#b06a00'); g.fillStyle=gr; g.beginPath(); g.arc(cx,cy+R0*.05,R0,0,7); g.fill();
    g.strokeStyle='#5a3a10'; g.lineWidth=2; g.beginPath(); g.moveTo(cx,cy-R0*.85); g.quadraticCurveTo(cx+R0*.1,cy-R0*1.2,cx+R0*.05,cy-R0*1.35); g.stroke();
    g.fillStyle='#3ad06a'; g.save(); g.translate(cx+R0*.12,cy-R0*1.15); g.rotate(-.5+Math.sin(t/900)*.15); g.beginPath(); g.ellipse(R0*.25,0,R0*.28,R0*.11,0,0,7); g.fill(); g.restore();
    const sh=(t/2400)%1; g.fillStyle='rgba(255,255,255,.55)'; g.beginPath(); g.ellipse(cx-R0*.4+sh*R0*.2,cy-R0*.35,R0*.22,R0*.1,-.6,0,7); g.fill();
    g.fillStyle='#4a2a00'; g.font=`600 ${Math.max(8,R0*.2)|0}px Georgia,serif`; g.textAlign='center'; g.fillText('ΚΑΛΛΙΣΤΗΙ',cx,cy+R0*.2); g.textAlign='start';
    k.st.textContent='events gathered: '+count+' · the apple is for the fairest'; }

  // ---- run only while the ocho is on screen and the tab is visible
  let onScreen=true; new IntersectionObserver(es=>{ onScreen=es[0].isIntersecting; },{rootMargin:'80px'}).observe(sec);
  let fr=0;
  (function loop(t){ requestAnimationFrame(loop); if(!onScreen||document.hidden) return; fr++; if(reduce&&fr%4) return;
    STEW.forEach((s,i)=>{ state[i].step(); state[i].draw(at(s)); }); drawEris(ctx[4],t); })(0);

  // ---- the keeper's art: lifted into view (CSS above) and set flowing along its own seal-derived field
  (function(){ const cv=document.getElementById('art'); if(!cv||reduce) return; let base=null, parts=[], s0=parseInt(SEAL.slice(0,8),16)>>>0;
    const L=()=>(s0=(s0*1664525+1013904223)>>>0)/4294967296; const h0=L()*360, k1=1+L()*4, k2=1+L()*4;   // the same draws art() made, in the same order
    function snap(){ base=document.createElement('canvas'); base.width=cv.width; base.height=cv.height; base.getContext('2d').drawImage(cv,0,0); parts=[]; for(let i=0;i<160;i++) parts.push({x:Math.random()*innerWidth,y:Math.random()*innerHeight,h:(h0+Math.random()*200)%360,life:Math.random()*200}); }
    setTimeout(snap,300); addEventListener('resize',()=>setTimeout(snap,300));
    const g=cv.getContext('2d'); let f=0;
    (function flow(){ requestAnimationFrame(flow); if(!base||document.hidden||(++f&1)) return; const W=innerWidth,H=innerHeight;
      g.save(); g.setTransform(1,0,0,1,0,0); g.globalAlpha=.06; g.drawImage(base,0,0); g.restore();
      g.lineWidth=1.6;
      for(const p of parts){ const a=Math.sin(p.x/W*k1*6.283)*Math.cos(p.y/H*k2*6.283)*6.283, nx=p.x+Math.cos(a)*2.4, ny=p.y+Math.sin(a)*2.4;
        g.strokeStyle=`hsla(${p.h},100%,70%,.55)`; g.beginPath(); g.moveTo(p.x,p.y); g.lineTo(nx,ny); g.stroke(); p.x=nx; p.y=ny;
        if(--p.life<0||p.x<0||p.y<0||p.x>W||p.y>H){ p.x=Math.random()*W; p.y=Math.random()*H; p.life=120+Math.random()*200; } } })(); })();

  // ---- the filter chips remember which one is on (CHIP itself is v0's, kept and called first)
  if(typeof CHIP==='function'){ const v0chip=CHIP; window.CHIP=CHIP=function(b){ v0chip(b); document.querySelectorAll('#chips button').forEach(x=>x.classList.toggle('on',x===b)); };
    const all=document.querySelector('#chips button[data-c="*"]'); if(all) all.classList.add('on'); }
})();
