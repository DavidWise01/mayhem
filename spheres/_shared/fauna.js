/* fauna.js · Mayhem shared bestiary (v0+61, 2026-12-05). ORNAMENT: these are drawings, not measurements.
   A water bear (tardigrade): a barrel body in segments, a head with eyespots, a tube snout with a round mouth,
   four pairs of stubby legs (the last pair pointing back), four claws on every leg.
   A diatom: a glass box in two halves (a pillbox for centric forms, a boat for pennate ones), its valve face
   etched with ribs (costae) and rows of pores (areolae), a girdle band round the middle.
   Two renderers share one anatomy: canvas (any page with a project(p)->{x,y,depth} function) and three.js.
   Nothing here touches a page's self-check: the checks count placed bodies and roles, which are kept. */
(function(){
  'use strict';
  const V=(x,y,z)=>({x,y,z});
  const add=(a,b,k)=>V(a.x+b.x*k,a.y+b.y*k,a.z+b.z*k);
  function frame(h){ let fx=h&&h.x||1, fz=h&&h.z||0; const n=Math.hypot(fx,fz)||1; fx/=n; fz/=n; return {f:V(fx,0,fz), r:V(-fz,0,fx), u:V(0,1,0)}; }
  function at(c,F,s,a,b,cc){ return add(add(add(c,F.f,a*s),F.u,b*s),F.r,cc*s); }
  function shade(hex,k){ const m=/^#?([0-9a-f]{6})$/i.exec(hex||''); if(!m) return hex; const n=parseInt(m[1],16); let r=n>>16,g=n>>8&255,b=n&255;
    const f=v=>Math.max(0,Math.min(255,Math.round(k>0?v+(255-v)*k:v*(1+k)))); return '#'+((1<<24)|(f(r)<<16)|(f(g)<<8)|f(b)).toString(16).slice(1); }

  /* ---------- anatomy (body length 1, facing +a, up +b, right +c) ---------- */
  const SEG=[[-0.38,0.150],[-0.21,0.185],[-0.03,0.200],[0.15,0.188],[0.30,0.160]];
  const HEAD=[0.44,0.04,0.125], SNOUT=[0.56,0.02,0.055];
  const LEGA=[0.24,0.07,-0.11,-0.33];
  function legPts(i,s,t){ const a=LEGA[i], rear=i===3, sw=0.035*Math.sin(t*5+i*1.7+(s>0?Math.PI:0));
    return {root:[a,-0.06,s*0.13], knee:[a+(rear?-0.06:0.01)+sw*0.5,-0.14,s*0.19], tip:[a+(rear?-0.11:0.025)+sw,-0.2,s*0.21]}; }

  /* ---------- canvas: water bear ---------- */
  function bear2D(ctx,P,o){
    o=o||{}; const c=o.c, s=o.size||0.4, F=frame(o.h), t=o.t!=null?o.t:performance.now()/1000;
    const fill=o.fill||'#e9b48c', ink=o.ink||'#2a1a10', style=o.style||'fill', lw=o.lw||Math.max(1.2,ctx.canvas.height*0.0022);
    const prims=[];
    const ball=(p,r,col,kind)=>{ const W=at(c,F,s,p[0],p[1],p[2]); const S=P(W); if(!S) return; const U=P(add(W,F.u,r*s)); if(!U) return;
      prims.push({k:'ball',d:S.depth,x:S.x,y:S.y,R:Math.max(1,Math.hypot(U.x-S.x,U.y-S.y)),col,kind}); };
    SEG.forEach((g,i)=>ball([g[0],0.02,0],g[1],fill,'seg'+i));
    ball(HEAD,HEAD[2],shade(fill,0.06),'head');
    ball(SNOUT,SNOUT[2],shade(fill,-0.08),'snout');
    for(let i=0;i<4;i++) for(const sd of [-1,1]){ const L=legPts(i,sd,t);
      const pts=[L.root,L.knee,L.tip].map(q=>at(c,F,s,q[0],q[1],q[2])), S=pts.map(P); if(S.some(v=>!v)) continue;
      const U=P(add(pts[0],F.u,0.06*s)); const w=U?Math.max(1.5,Math.hypot(U.x-S[0].x,U.y-S[0].y)*1.5):3;
      prims.push({k:'leg',d:(S[0].depth+S[2].depth)/2+0.0001,S,w,col:shade(fill,-0.05)});
      const claws=[]; for(let k=0;k<4;k++){ const sp=(k-1.5)*0.022; const q=L.tip; const a=at(c,F,s,q[0]+sp,q[1]-0.005,q[2]); const b=at(c,F,s,q[0]+sp*1.5+0.025,q[1]-0.04,q[2]+sd*0.02); const A=P(a),B=P(b); if(A&&B) claws.push([A,B]); }
      prims.push({k:'claw',d:S[2].depth-0.0001,claws}); }
    for(const sd of [-1,1]){ const W=at(c,F,s,HEAD[0]+0.04,HEAD[1]+0.06,sd*0.065); const S=P(W); if(S) prims.push({k:'eye',d:S.depth-0.0002,x:S.x,y:S.y,R:Math.max(1.2,lw*0.9)}); }
    { const W=at(c,F,s,SNOUT[0]+0.045,SNOUT[1],0); const S=P(W); if(S) prims.push({k:'mouth',d:S.depth-0.0003,x:S.x,y:S.y,R:Math.max(1.2,lw*1.1)}); }
    prims.sort((a,b)=>b.d-a.d);
    ctx.save(); ctx.lineCap='round'; ctx.lineJoin='round'; ctx.setLineDash([]); ctx.globalAlpha=1;
    for(const p of prims){
      if(p.k==='leg'){ ctx.beginPath(); ctx.moveTo(p.S[0].x,p.S[0].y); ctx.quadraticCurveTo(p.S[1].x,p.S[1].y,p.S[2].x,p.S[2].y);
        if(style!=='pen'){ ctx.strokeStyle=ink; ctx.lineWidth=p.w+lw*1.6; ctx.stroke(); ctx.strokeStyle=p.col; ctx.lineWidth=p.w; ctx.stroke(); } else { ctx.strokeStyle=ink; ctx.lineWidth=lw; ctx.stroke(); } }
      else if(p.k==='claw'){ ctx.strokeStyle=ink; ctx.lineWidth=Math.max(1,lw*0.8); for(const [A,B] of p.claws){ ctx.beginPath(); ctx.moveTo(A.x,A.y); ctx.lineTo(B.x,B.y); ctx.stroke(); } }
      else if(p.k==='ball'){ ctx.beginPath(); ctx.arc(p.x,p.y,p.R,0,6.2832);
        if(style==='pen'){ ctx.strokeStyle=ink; ctx.lineWidth=lw; ctx.stroke(); continue; }
        if(style==='poster'||style==='flat'){ ctx.fillStyle=p.col; ctx.fill(); ctx.strokeStyle=ink; ctx.lineWidth=lw; ctx.stroke(); continue; }
        const g=ctx.createRadialGradient(p.x-p.R*0.35,p.y-p.R*0.45,p.R*0.1,p.x,p.y,p.R); g.addColorStop(0,shade(p.col,0.45)); g.addColorStop(0.55,p.col); g.addColorStop(1,shade(p.col,-0.28));
        ctx.fillStyle=g; ctx.fill(); ctx.strokeStyle=ink; ctx.lineWidth=lw; ctx.stroke();
        if(p.kind&&p.kind.startsWith('seg')){ ctx.beginPath(); ctx.arc(p.x,p.y,p.R*0.72,-2.4,-0.9); ctx.strokeStyle=shade(p.col,-0.35); ctx.lineWidth=Math.max(1,lw*0.7); ctx.stroke(); } }
      else if(p.k==='eye'||p.k==='mouth'){ ctx.beginPath(); ctx.arc(p.x,p.y,p.R,0,6.2832); ctx.fillStyle=ink; ctx.fill(); }
    }
    ctx.restore(); return prims.length;
  }

  /* ---------- canvas: centric diatom (pillbox frustule) ---------- */
  function diatom2D(ctx,P,o){
    o=o||{}; const c=o.c, R=o.R||0.36, H=o.H||R*0.42, N=o.costae||28, ink=o.ink||'#24343a', glass=o.glass||'#cfeff0', alpha=o.alpha!=null?o.alpha:0.55,
      spin=o.spin||0, lw=o.lw||Math.max(1,ctx.canvas.height*0.0016), half=o.half||'all';
    const ring=(rad,y,n)=>{ const out=[]; for(let i=0;i<=n;i++){ const a=spin+i/n*6.2832; const S=P(V(c.x+Math.cos(a)*rad,c.y+y,c.z+Math.sin(a)*rad)); if(!S) return null; out.push(S);} return out; };
    const poly=(pts,fs,ss,al)=>{ ctx.beginPath(); pts.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y)); ctx.closePath(); if(fs){ ctx.globalAlpha=al; ctx.fillStyle=fs; ctx.fill(); } if(ss){ ctx.globalAlpha=Math.min(1,al+0.35); ctx.strokeStyle=ss; ctx.lineWidth=lw; ctx.stroke(); } };
    const bot=ring(R,-H/2,64), top=ring(R,H/2,64); if(!bot||!top) return 0;
    ctx.save(); ctx.lineCap='round'; ctx.setLineDash([]);
    if(half!=='front'){
      poly(bot,shade(glass,-0.12),ink,alpha*0.7);
      const q=[]; for(let i=0;i<64;i++) q.push({d:(bot[i].depth+bot[i+1].depth)/2,p:[bot[i],bot[i+1],top[i+1],top[i]]});
      q.sort((a,b)=>b.d-a.d); const mid=(bot[0].depth+bot[32].depth)/2;
      for(const e of q) if(e.d>=mid) poly(e.p,shade(glass,-0.05),null,alpha*0.5);
    }
    if(half!=='back'){
      const q=[]; for(let i=0;i<64;i++) q.push({d:(bot[i].depth+bot[i+1].depth)/2,p:[bot[i],bot[i+1],top[i+1],top[i]]});
      const mid=(bot[0].depth+bot[32].depth)/2; for(const e of q) if(e.d<mid) poly(e.p,glass,null,alpha*0.35);
      const gird=ring(R*1.003,0,64); if(gird){ ctx.globalAlpha=0.8; ctx.beginPath(); gird.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y)); ctx.strokeStyle=ink; ctx.lineWidth=lw*0.8; ctx.stroke(); }
      poly(top,glass,ink,alpha*0.55);
      const cen=P(V(c.x,c.y+H/2,c.z)), probe=P(V(c.x+R,c.y+H/2,c.z)); const pr=cen&&probe?Math.hypot(probe.x-cen.x,probe.y-cen.y)/R:1;
      const scr=pr*R, NN=Math.max(6,Math.min(N,Math.round(scr*1.1)));
      ctx.globalAlpha=0.85; ctx.strokeStyle=ink;
      for(let i=0;i<NN;i++){ const a=spin+(i+0.5)/NN*6.2832; const A=P(V(c.x+Math.cos(a)*R*0.2,c.y+H/2,c.z+Math.sin(a)*R*0.2)), B=P(V(c.x+Math.cos(a)*R*0.97,c.y+H/2,c.z+Math.sin(a)*R*0.97)); if(A&&B){ ctx.lineWidth=lw*0.7; ctx.beginPath(); ctx.moveTo(A.x,A.y); ctx.lineTo(B.x,B.y); ctx.stroke(); } }
      ctx.fillStyle=ink;
      if(scr>=16) for(let k=0;k<5;k++){ const rr=R*(0.3+k*0.155); const m=Math.round(N*(0.6+k*0.2)); for(let i=0;i<m;i++){ if(i%Math.max(1,Math.round(m/N))!==0&&k<1) continue; const a=spin+(i/m)*6.2832+(k%2)*0.5/m*6.2832; const S=P(V(c.x+Math.cos(a)*rr,c.y+H/2,c.z+Math.sin(a)*rr)); if(!S) continue; ctx.globalAlpha=0.55; ctx.beginPath(); ctx.arc(S.x,S.y,Math.max(0.8,R*0.022*pr*(0.8+k*0.1)),0,6.2832); ctx.fill(); } }
      const an=ring(R*0.16,H/2,24); if(an){ ctx.globalAlpha=0.9; ctx.beginPath(); an.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y)); ctx.lineWidth=lw; ctx.stroke(); }
      if(top.length>8){ ctx.globalAlpha=0.6; ctx.strokeStyle='#ffffff'; ctx.lineWidth=lw*1.4; ctx.beginPath(); for(let i=40;i<52;i++){ const p=top[i]; i===40?ctx.moveTo(p.x,p.y):ctx.lineTo(p.x,p.y);} ctx.stroke(); }
    }
    ctx.restore(); return 1;
  }

  /* ---------- canvas: pennate diatom (boat valve with raphe and striae) ---------- */
  function pennate2D(ctx,P,o){
    o=o||{}; const c=o.c, L=o.L||0.5, Wd=o.W||L*0.28, H=o.H||L*0.18, F=frame(o.h), ink=o.ink||'#24343a', glass=o.glass||'#d8f0d0', alpha=o.alpha!=null?o.alpha:0.6, lw=o.lw||Math.max(1,ctx.canvas.height*0.0016), NS=o.striae||22;
    const hw=x=>Wd*Math.pow(Math.max(0,1-(x/L)*(x/L)),0.85);
    const pt=(x,y,z)=>P(add(add(add(c,F.f,x),F.u,y),F.r,z));
    const out=y=>{ const A=[]; for(let i=0;i<=40;i++){ const x=-L+i/40*2*L; const S=pt(x,y,hw(x)); if(!S) return null; A.push(S);} for(let i=40;i>=0;i--){ const x=-L+i/40*2*L; const S=pt(x,y,-hw(x)); if(!S) return null; A.push(S);} return A; };
    const top=out(H/2), bot=out(-H/2); if(!top||!bot) return 0;
    ctx.save(); ctx.setLineDash([]); ctx.lineCap='round';
    const poly=(pts,fs,al)=>{ ctx.beginPath(); pts.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y)); ctx.closePath(); ctx.globalAlpha=al; ctx.fillStyle=fs; ctx.fill(); ctx.globalAlpha=Math.min(1,al+0.35); ctx.strokeStyle=ink; ctx.lineWidth=lw; ctx.stroke(); };
    poly(bot,shade(glass,-0.15),alpha*0.6); poly(top,glass,alpha*0.6);
    ctx.strokeStyle=ink; ctx.globalAlpha=0.8;
    for(let k=1;k<NS;k++){ const x=-L+k/NS*2*L; const w=hw(x)*0.92; if(w<Wd*0.12) continue; for(const sd of [-1,1]){ const A=pt(x,H/2,sd*Wd*0.08), B=pt(x,H/2,sd*w); if(A&&B){ ctx.lineWidth=lw*0.7; ctx.beginPath(); ctx.moveTo(A.x,A.y); ctx.lineTo(B.x,B.y); ctx.stroke(); } } }
    for(const sd of [-1,1]){ const A=pt(sd*L*0.08,H/2,0), B=pt(sd*L*0.86,H/2,0); if(A&&B){ ctx.lineWidth=lw*1.3; ctx.beginPath(); ctx.moveTo(A.x,A.y); ctx.lineTo(B.x,B.y); ctx.stroke(); } }
    const n=pt(0,H/2,0); if(n){ ctx.beginPath(); ctx.arc(n.x,n.y,Math.max(1.5,lw*1.8),0,6.2832); ctx.fillStyle=ink; ctx.fill(); }
    ctx.restore(); return 1;
  }

  /* ---------- three.js: water bear (keeps body/head/snout, 8 role 'leg', role 'nose') ---------- */
  function bear3(THREE,belly,hide,s){
    s=s||1; const bear=new THREE.Group(); const L=0.62*s;
    const sph=(r,w,h)=>new THREE.SphereGeometry(r,w||22,h||16);
    let body=null;
    SEG.forEach((g,i)=>{ const m=new THREE.Mesh(sph(g[1]*L,24,18),i===2?belly:hide); m.position.set(g[0]*L+0.03*L,0.02*L,0); m.scale.set(0.9,0.86,1.0); bear.add(m); if(i===2) body=m;
      const band=new THREE.Mesh(new THREE.TorusGeometry(g[1]*L*0.9,g[1]*L*0.06,6,28),hide); band.rotation.y=Math.PI/2; band.position.copy(m.position); band.position.x+=g[1]*L*0.42; band.scale.set(1,0.86,1); if(i<4) bear.add(band); });
    body.position.x=0;
    const head=new THREE.Mesh(sph(HEAD[2]*L,20,14),hide); head.position.set(HEAD[0]*L,HEAD[1]*L,0); bear.add(head);
    const snout=new THREE.Mesh(new THREE.CylinderGeometry(SNOUT[2]*L*0.7,SNOUT[2]*L,0.12*L,14),hide); snout.rotation.z=-Math.PI/2; snout.position.set(SNOUT[0]*L,SNOUT[1]*L,0); snout.userData.role='nose'; bear.add(snout);
    const eyeM=new THREE.MeshStandardMaterial({color:'#1a0f0a',roughness:0.3});
    for(const sd of [-1,1]){ const e=new THREE.Mesh(sph(0.018*L,8,6),eyeM); e.position.set((HEAD[0]+0.05)*L,(HEAD[1]+0.07)*L,sd*0.07*L); bear.add(e); }
    const mouth=new THREE.Mesh(new THREE.TorusGeometry(SNOUT[2]*L*0.55,0.008*L,6,16),eyeM); mouth.rotation.y=Math.PI/2; mouth.position.set((SNOUT[0]+0.062)*L,SNOUT[1]*L,0); bear.add(mouth);
    const clawM=new THREE.MeshStandardMaterial({color:'#3a2418',roughness:0.4});
    for(let i=0;i<8;i++){ const sd=i<4?-1:1, k=i%4, P=legPts(k,sd,0);
      const r0=new THREE.Vector3(P.root[0]*L,P.root[1]*L,P.root[2]*L), r1=new THREE.Vector3(P.tip[0]*L,P.tip[1]*L,P.tip[2]*L);
      const len=r0.distanceTo(r1); const leg=new THREE.Mesh(new THREE.CylinderGeometry(0.045*L,0.065*L,len,10),hide);
      leg.position.copy(r0).add(r1).multiplyScalar(0.5); leg.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),r1.clone().sub(r0).normalize());
      leg.userData.role='leg'; bear.add(leg);
      const foot=new THREE.Mesh(sph(0.05*L,10,8),hide); foot.position.copy(r1); bear.add(foot);
      for(let c=0;c<4;c++){ const cl=new THREE.Mesh(new THREE.ConeGeometry(0.012*L,0.06*L,6),clawM); cl.position.set(r1.x+(c-1.5)*0.022*L+0.02*L,r1.y-0.03*L,r1.z+sd*0.015*L); cl.rotation.z=Math.PI*0.75; cl.rotation.x=sd*0.3; bear.add(cl); } }
    return {bear,body,head,snout};
  }

  /* ---------- three.js: centric diatom (adds shell, 12 role 'rib' costae, areolae to a group) ---------- */
  function diatomShell(THREE,glass,group,s,hk){
    s=s||1; hk=hk||1; const R=0.62*s, H=0.44*s*hk;
    const prof=[]; prof.push(new THREE.Vector2(0.001,-H/2)); for(let i=0;i<=8;i++){ const a=i/8*Math.PI/2; prof.push(new THREE.Vector2(R*0.86+R*0.14*Math.sin(a),-H/2+H*0.18*(1-Math.cos(a)))); }
    prof.push(new THREE.Vector2(R,-0.02*H)); prof.push(new THREE.Vector2(R*1.015,0)); prof.push(new THREE.Vector2(R,0.02*H));
    for(let i=8;i>=0;i--){ const a=i/8*Math.PI/2; prof.push(new THREE.Vector2(R*0.86+R*0.14*Math.sin(a),H/2-H*0.18*(1-Math.cos(a)))); } prof.push(new THREE.Vector2(0.001,H/2));
    const shell=new THREE.Mesh(new THREE.LatheGeometry(prof,64),glass); group.add(shell);
    const costaM=glass.clone?glass.clone():glass; if(costaM.opacity!=null){ costaM.opacity=Math.min(1,(glass.opacity||0.9)+0.05); }
    for(let i=0;i<12;i++){ const a=i/12*Math.PI*2; const rib=new THREE.Mesh(new THREE.BoxGeometry(R*0.74,0.014*s,0.02*s),costaM);
      rib.position.set(Math.cos(a)*R*0.5,H/2+0.004*s,Math.sin(a)*R*0.5); rib.rotation.y=-a; rib.userData.role='rib'; group.add(rib); }
    const poreM=new THREE.MeshStandardMaterial({color:'#1f3a40',roughness:0.5,transparent:true,opacity:0.75});
    const poreG=new THREE.CylinderGeometry(0.011*s,0.011*s,0.006*s,6); let n=0; const pts=[];
    for(let k=0;k<4;k++){ const rr=R*(0.28+k*0.16), m=24+k*8; for(let i=0;i<m;i++){ const a=(i+0.5*(k%2))/m*Math.PI*2; pts.push([Math.cos(a)*rr,Math.sin(a)*rr]); } }
    const inst=new THREE.InstancedMesh(poreG,poreM,pts.length*2); const M=new THREE.Matrix4();
    for(const [x,z] of pts){ M.makeTranslation(x,H/2+0.006*s,z); inst.setMatrixAt(n++,M); M.makeTranslation(x,-H/2-0.006*s,z); inst.setMatrixAt(n++,M); }
    group.add(inst);
    const an=new THREE.Mesh(new THREE.TorusGeometry(R*0.16,0.008*s,6,24),costaM); an.rotation.x=Math.PI/2; an.position.y=H/2+0.004*s; group.add(an);
    return shell;
  }


  /* ---------- canvas: soft bodies for the nest (screen space) ---------- */
  function droplet(ctx,x,y,r,col,ink,alpha){ ctx.save(); const g=ctx.createRadialGradient(x-r*0.35,y-r*0.4,r*0.05,x,y,r); g.addColorStop(0,'rgba(255,255,255,0.75)'); g.addColorStop(0.35,col); g.addColorStop(1,shade(col,-0.25));
    ctx.globalAlpha=(alpha==null?0.5:alpha)*0.7; ctx.beginPath(); ctx.arc(x,y,r,0,6.2832); ctx.fillStyle=g; ctx.fill(); ctx.globalAlpha=0.55; ctx.strokeStyle=ink; ctx.lineWidth=Math.max(1,r*0.012); ctx.stroke();
    ctx.globalAlpha=0.7; ctx.strokeStyle='#ffffff'; ctx.lineWidth=Math.max(1.5,r*0.03); ctx.beginPath(); ctx.arc(x,y,r*0.86,3.6,4.5); ctx.stroke(); ctx.restore(); }
  function amoeba(ctx,x,y,r,col,ink,alpha,t){ ctx.save(); const n=48; ctx.beginPath();
    for(let i=0;i<=n;i++){ const a=i/n*6.2832; const k=1+0.09*Math.sin(3*a+t*0.9)+0.06*Math.sin(5*a-t*1.3)+0.12*Math.max(0,Math.sin(a*2+t*0.4))**6; const px=x+Math.cos(a)*r*k, py=y+Math.sin(a)*r*k*0.92; i?ctx.lineTo(px,py):ctx.moveTo(px,py); }
    ctx.closePath(); const g=ctx.createRadialGradient(x,y,r*0.2,x,y,r*1.1); g.addColorStop(0,shade(col,0.15)); g.addColorStop(1,col);
    ctx.globalAlpha=(alpha==null?0.7:alpha)*0.75; ctx.fillStyle=g; ctx.fill(); ctx.globalAlpha=0.8; ctx.strokeStyle=shade(col,-0.4); ctx.lineWidth=Math.max(1.2,r*0.02); ctx.stroke();
    ctx.fillStyle=shade(col,-0.35); for(let i=0;i<26;i++){ const a=i*2.399+t*0.05, rr=r*0.25+r*0.6*((i*0.618)%1); ctx.globalAlpha=0.35; ctx.beginPath(); ctx.arc(x+Math.cos(a)*rr,y+Math.sin(a)*rr*0.92,Math.max(0.8,r*0.018),0,6.2832); ctx.fill(); }
    ctx.restore(); }

  /* ---------- canvas: an arranged slide in 3D (diatoms collection) ---------- */
  function slideFrame(g,k,piece,colony,GW,GH,PW,PH){
    const t=performance.now()/1000, w=k.w, h=k.h, kind=piece.kind||'teal';
    const C=kind==='ochre'?['#9a6a14','#e8a838']:kind==='rose'?['#8e2f48','#d9607a']:['#0e5c5c','#1a9a9a'];
    const gr=g.createRadialGradient(w/2,h*0.45,10,w/2,h/2,w*0.75); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,w,h);
    const yaw=0.22*Math.sin(t*0.21), pit=0.78+0.06*Math.sin(t*0.13), cp=Math.cos(pit), sp=Math.sin(pit), D=9, sc=Math.min(w/7.4,h/4.1);
    const P=q=>{ const x=q.x*Math.cos(yaw)-q.z*Math.sin(yaw), z=q.x*Math.sin(yaw)+q.z*Math.cos(yaw); const up=q.y*cp-z*sp, dep=D-z*cp-q.y*sp; const f=D/dep; return {x:w/2+x*sc*f, y:h*0.47-up*sc*f, depth:dep}; };
    const U=px=>(px/PW-0.5)*6, Vv=py=>(py/PH-0.5)*4;
    const corner=[[-3.1,-2.1],[3.1,-2.1],[3.1,2.1],[-3.1,2.1]].map(([x,z])=>P({x,y:-0.06,z}));
    g.save(); g.globalAlpha=0.18; g.fillStyle='#000'; g.beginPath(); corner.forEach((p,i)=>i?g.lineTo(p.x+8,p.y+14):g.moveTo(p.x+8,p.y+14)); g.closePath(); g.fill();
    g.globalAlpha=0.22; g.fillStyle='#f8f2e0'; g.beginPath(); corner.forEach((p,i)=>i?g.lineTo(p.x,p.y):g.moveTo(p.x,p.y)); g.closePath(); g.fill(); g.globalAlpha=0.8; g.strokeStyle='#3b2a1e'; g.lineWidth=2; g.stroke();
    const cs=[]; for(let i=0;i<=72;i++){ const a=i/72*6.2832; cs.push(P({x:Math.cos(a)*2.05,y:-0.03,z:Math.sin(a)*1.9})); } g.globalAlpha=0.5; g.strokeStyle='#f8f2e0'; g.lineWidth=1.5; g.beginPath(); cs.forEach((p,i)=>i?g.lineTo(p.x,p.y):g.moveTo(p.x,p.y)); g.stroke(); g.restore();
    const T=colony.trail; let mx=0; for(let i=0;i<T.length;i+=7) if(T[i]>mx) mx=T[i];
    g.fillStyle='#3b2a1e'; for(let i=0;i<T.length;i++){ const v=T[i]/(mx||1); if(v>0.14){ const q=P({x:U((i%GW+0.5)*PW/GW),y:-0.02,z:Vv((((i/GW)|0)+0.5)*PH/GH)}); const s=Math.max(1.5,sc*6/GW*0.9*(D/q.depth)); g.globalAlpha=Math.min(0.5,v*0.65); g.fillRect(q.x-s/2,q.y-s/2,s,s*cp); } } g.globalAlpha=1;
    const items=(piece.L||[]).map(e=>{ const q={x:U(e[1]),y:0,z:Vv(e[2])}; return {e,q,d:P(q).depth}; }).sort((a,b)=>b.d-a.d);
    const ink='#3b2a1e';
    for(const it of items){ const e=it.e;
      if(e[0]==='c'){ const R=e[3]/PW*6; FAUNA.diatom2D(g,P,{c:{x:it.q.x,y:R*0.18,z:it.q.z},R,H:R*0.36,costae:e[4]||16,glass:R>0.5?'#a8ece0':'#c6f2e8',ink,alpha:0.72,spin:(e[3]<20?t*0.25:t*0.03),lw:Math.max(0.8,R*2.2)}); }
      else { const L=e[3]/PW*6/2, W=e[4]/PW*6/2; FAUNA.pennate2D(g,P,{c:{x:it.q.x,y:W*0.3,z:it.q.z},h:{x:Math.cos(e[5]),z:Math.sin(e[5])},L,W,H:W*0.5,glass:'#f8f2e0',ink,alpha:0.82,striae:18,lw:1.1}); } }
    g.fillStyle='rgba(200,80,106,.9)'; for(const a of colony.A){ const q=P({x:U(a.x*PW/GW),y:0.01,z:Vv(a.y*PH/GH)}); g.fillRect(q.x-1.3,q.y-1.3,2.6,2.6); }
    g.strokeStyle='rgba(59,42,30,.7)'; g.lineWidth=6; g.strokeRect(6,6,w-12,h-12); g.lineWidth=1.5; g.strokeRect(16,16,w-32,h-32);
    return items.length; }

  window.FAUNA={bear2D,diatom2D,pennate2D,bear3,diatomShell,droplet,amoeba,slideFrame,shade,version:'v0+61'};
})();
