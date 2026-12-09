# Builds the first sphere of the QCD wing: the Jacobi Sphere. Same contract as the stewards' spheres:
# one self-contained page, vivid ground, seal = sha256(name|slug|blurb) recomputed on load, a LIT self-check that throws.
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
LIB = open('/home/claude/mayhem/qcdlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=QCD_LIB;", '')
S = dict(name='The Jacobi Sphere', slug='jacobi-sphere', path='spheres/qcd/jacobi-sphere.html',
         blurb='A random symmetric matrix squeezes a sphere into a tilted ellipsoid; Jacobi rotations turn the view, one plane at a time, until it sits square in its own principal axes.')
SEAL = hashlib.sha256(f"{S['name']}|{S['slug']}|{S['blurb']}".encode()).hexdigest()

PAGE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Jacobi Sphere · Mayhem</title><meta name="description" content="__BLURB_A__">
<style>
:root{--ir:#ff7a1a;--uv:#b44bff;--hot:#fff3e6}
body{margin:0;min-height:100vh;font:16px/1.6 "JetBrains Mono",ui-monospace,Menlo,monospace;color:#1c0730;
  background:radial-gradient(circle at 12% 10%,#ffb36b 0,transparent 42%),radial-gradient(circle at 90% 85%,#c98bff 0,transparent 45%),linear-gradient(120deg,#ff8f3a,#e9559a 48%,#8d3bff)}
main{max-width:980px;margin:4vh auto;padding:24px 28px;background:rgba(255,248,252,.9);border-radius:20px;box-shadow:0 0 0 2px rgba(255,255,255,.5),0 0 60px rgba(180,75,255,.35),0 0 120px rgba(255,122,26,.25)}
h1{margin:.1em 0;font:700 clamp(28px,4.4vw,46px)/1.05 Georgia,serif;background:linear-gradient(90deg,var(--ir),#e9559a,var(--uv));-webkit-background-clip:text;background-clip:text;color:transparent}
.t{display:inline-block;padding:1px 8px;border-radius:8px;font-weight:700;font-size:12px}.LIT{background:#3ee07a}.AMBER{background:#ffb020}.WALL{background:#ff5a5a;color:#fff}.MODEL{background:#c9a0ff}
.stage{display:grid;grid-template-columns:1fr 260px;gap:14px;align-items:start}
@media(max-width:760px){.stage{grid-template-columns:1fr}}
canvas#sim{display:block;width:100%;aspect-ratio:1/1;border-radius:16px;background:radial-gradient(circle at 50% 45%,#3a1360,#1d0838 70%);cursor:grab;box-shadow:0 0 0 3px rgba(255,255,255,.55),0 0 34px rgba(180,75,255,.55),0 0 60px rgba(255,122,26,.3)}
.side{font-size:13px}
.mat{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;margin:6px 0 10px}
.mat span{padding:6px 4px;text-align:right;border-radius:6px;background:#f3e8ff;transition:background .3s,color .3s}
.mat span.d{background:#ffe2cc;font-weight:700}
.bar{height:10px;border-radius:6px;background:linear-gradient(90deg,var(--ir),var(--uv));transition:width .25s}
button{font:12px "JetBrains Mono",ui-monospace,monospace;border-radius:14px;border:1px solid var(--uv);background:#fff;padding:6px 12px;cursor:pointer;margin:2px 4px 2px 0}
button:hover{box-shadow:0 0 12px var(--uv)}
.eli5{margin:18px 0;padding:18px 20px;border-radius:16px;background:linear-gradient(135deg,#fff1d6,#f4e4ff);border:3px solid var(--ir);font:17px/1.6 Georgia,serif}
.eli5 h2{margin:0 0 6px;font:700 22px Georgia,serif;color:#b3470a}
#stat{font-size:12px;color:#3a2a4a;min-height:1.4em}
code{word-break:break-all;font-size:11px}a{color:#7a1fd8}
.legend b{padding:0 6px;border-radius:5px;color:#fff}
body.thumb{background:#1d0838}body.thumb main{margin:0;padding:0;max-width:none;background:none;box-shadow:none}body.thumb main>*:not(.stage){display:none}body.thumb .side{display:none}body.thumb .stage{display:block}body.thumb canvas#sim{border-radius:0;height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none}
</style></head><body><main>
<p><span class="t MODEL">MODEL</span> THE QCD WING · sphere 1 · a sphere of Mayhem, kept by ERIS</p>
<h1>The Jacobi Sphere</h1>
<p>__BLURB_H__</p>
<div class="eli5"><h2>Explain it like I'm five</h2>
Take a round ball of play-dough and squish it between your hands so it goes long one way and flat another, but squished <i>crooked</i>, at a slant. Now it's lopsided and hard to describe.<br><br>
Jacobi had a trick: don't touch the dough, just <b>turn your head</b>. Turn a little to fix one slant, then turn again to fix the next one. After a few turns the squished ball sits perfectly straight in front of you: its long side points one way, its middle side another, its short side the third. Those three straight directions are the ball's own <b>secret axes</b> (grown-ups call them eigenvectors), and how long it is along each one is its <b>secret size</b> (eigenvalues).<br><br>
The picture below is that ball. Watch it turn until it sits square. <b style="color:#c45200">Orange</b> marks the shortest axis, <b style="color:#8a1fe0">purple</b> the longest.</div>
<div class="stage"><canvas id="sim" aria-label="ellipsoid turning into its principal axes"></canvas>
<div class="side"><div>matrix seen from the current turn</div><div class="mat" id="mat"></div>
<div>tilt left over (off-diagonal size)</div><div class="bar" id="bar" style="width:100%"></div><div id="offv">…</div>
<p class="legend">axes: <b style="background:var(--ir)">shortest</b> <b style="background:#e9559a">middle</b> <b style="background:var(--uv)">longest</b></p>
<button id="again">squish a new ball</button><button id="pause">pause</button><br><small>drag the ball to look around it</small></div></div>
<p id="stat"></p>
<p id="proof">checking…</p>
<h3>What the grown-up version says</h3>
<p>The ball is the unit sphere; the squish is a real symmetric 3×3 matrix <i>A</i>, drawn at random each time the page loads, and the ellipsoid is the set of points <i>A·u</i> for every unit vector <i>u</i>. Because <i>A</i> is symmetric it has three perpendicular eigenvectors, and the ellipsoid's semi-axes lie along them with lengths |λ|. Jacobi's method (1846) finds them by repeated plane rotations <i>A ← PᵀAP</i>, each one chosen to make one off-diagonal entry exactly zero. Zeroing one entry can bring back another, but the total off-diagonal mass only shrinks, so sweeping over the three planes converges, quadratically near the end. The view you see is <i>Vᵀ·A·u</i>, where <i>V</i> is the product of the rotations so far; when the off-diagonal entries are gone, you are looking from <b>Jacobi space</b>, the principal-axis frame where the matrix is diagonal.</p>
<p><span class="t LIT">LIT</span> the eigen-solver, proved on load (below). <span class="t AMBER">AMBER</span> the random range of matrices (diagonal shifted to keep most of them positive definite, so the ball is not turned inside out). <span class="t MODEL">MODEL</span> colours, glow, the easing of each turn.</p>
<p><small>seal <code>__SEAL__</code> = sha256(name|slug|blurb) · <a href="../../index.html">back to Mayhem</a></small></p>
</main>
<script>
__LIB__
const NAME=__NAME_J__,SLUG=__SLUG_J__,BLURB=__BLURB_J__,SEAL="__SEAL__";
(async()=>{ 'use strict'; const Q=QCD_LIB, p=document.getElementById('proof'), thumb=/[?&]thumb=1/.test(location.search); if(thumb) document.body.classList.add('thumb');
  try{ const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(NAME+'|'+SLUG+'|'+BLURB)); const h=[...new Uint8Array(b)].map(v=>v.toString(16).padStart(2,'0')).join(''); if(h!==SEAL) throw Error('seal mismatch');
    p.innerHTML='<span class="t LIT">LIT</span> self-check passed: seal recomputed; '+Q.checkJacobi().replace(/[<&]/g,''); }
  catch(e){ p.innerHTML='<span class="t WALL">FAIL</span> '+String(e.message).replace(/[<&]/g,''); throw e; }

  const c=document.getElementById('sim'), g=c.getContext('2d'), st=document.getElementById('stat'), matEl=document.getElementById('mat'), bar=document.getElementById('bar'), offv=document.getElementById('offv');
  let W=0,H=0; function size(){ const d=Math.min(2,devicePixelRatio||1); W=c.clientWidth; H=c.clientHeight; c.width=Math.round(W*d); c.height=Math.round(H*d); g.setTransform(d,0,0,d,0,0); } size(); addEventListener('resize',size);
  const rnd=()=>{ const u=new Uint32Array(1); crypto.getRandomValues(u); return u[0]/4294967296; };
  // unit-sphere mesh: 12 latitude rings and 16 meridians, 48 points each
  const rings=[]; for(let i=1;i<12;i++){ const th=Math.PI*i/12, r=[]; for(let k=0;k<=48;k++){ const ph=2*Math.PI*k/48; r.push([Math.sin(th)*Math.cos(ph),Math.sin(th)*Math.sin(ph),Math.cos(th)]); } rings.push(r); }
  for(let k=0;k<16;k++){ const ph=Math.PI*k/16, r=[]; for(let i=0;i<=48;i++){ const th=2*Math.PI*i/48; r.push([Math.sin(th)*Math.cos(ph),Math.sin(th)*Math.sin(ph),Math.cos(th)]); } rings.push(r); }
  let A,J,step,tau,Vcur,Vprev,hold,paused=false; const mv=(M,v)=>[0,1,2].map(i=>M[i][0]*v[0]+M[i][1]*v[1]+M[i][2]*v[2]);
  const rot=(p,q,phi)=>{ const P=[[1,0,0],[0,1,0],[0,0,1]], cc=Math.cos(phi), s=Math.sin(phi); P[p][p]=cc; P[q][q]=cc; P[p][q]=s; P[q][p]=-s; return P; };
  function fresh(){ A=Q.randSym(rnd); J=Q.jacobi(A); step=0; tau=0; Vcur=[[1,0,0],[0,1,0],[0,0,1]]; Vprev=Vcur; hold=90; }
  fresh(); document.getElementById('again').onclick=fresh; document.getElementById('pause').onclick=e=>{ paused=!paused; e.target.textContent=paused?'play':'pause'; };
  // the viewer's own orbit, on top of the Jacobi frame
  let yaw=-.6,pitch=.42,drag=null,spin=.0025; c.addEventListener('pointerdown',e=>{ drag=[e.clientX,e.clientY,yaw,pitch]; c.setPointerCapture(e.pointerId); spin=0; });
  c.addEventListener('pointermove',e=>{ if(!drag) return; yaw=drag[2]+(e.clientX-drag[0])*.01; pitch=Math.max(-1.4,Math.min(1.4,drag[3]+(e.clientY-drag[1])*.01)); }); c.addEventListener('pointerup',()=>{ drag=null; });
  const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
  function frame(){ // current Jacobi frame V(τ) = V_prev · P(p,q, τ·φ)
    if(!paused){ if(hold>0) hold--; else if(step<J.rots.length){ tau+=.022; if(tau>=1){ Vprev=Q.mul(Vprev,rot(J.rots[step].p,J.rots[step].q,J.rots[step].phi)); step++; tau=0; hold=step===J.rots.length?240:16; } }
      else { fresh(); } yaw+=spin; }
    const r=J.rots[step]; Vcur=r&&tau>0?Q.mul(Vprev,rot(r.p,r.q,ease(tau)*r.phi)):Vprev;
    const VT=Q.T(Vcur), M=Q.mul(VT,A); // points seen: Vᵀ·A·u
    const view=Q.mul(VT,Q.mul(A,Vcur)); // matrix as seen from this frame
    const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch), sc=Math.min(W,H)/7.2, f=7;
    const P3=v=>{ const x=v[0]*cy-v[1]*sy, y0=v[0]*sy+v[1]*cy, y=y0*cp-v[2]*sp, z=y0*sp+v[2]*cp, k=f/(f+y); return [W/2+x*sc*k, H/2-z*sc*k, y]; };
    g.clearRect(0,0,W,H); const glow=g.createRadialGradient(W/2,H/2,0,W/2,H/2,Math.min(W,H)*.55); glow.addColorStop(0,'rgba(255,122,26,.18)'); glow.addColorStop(1,'rgba(180,75,255,0)'); g.fillStyle=glow; g.fillRect(0,0,W,H);
    // the frame's own axes (Jacobi space): faint, behind
    for(let i=0;i<3;i++){ const e=[0,0,0]; e[i]=3.2; const a=P3(e), b=P3(e.map(x=>-x)); g.strokeStyle='rgba(255,255,255,.14)'; g.setLineDash([3,5]); g.beginPath(); g.moveTo(b[0],b[1]); g.lineTo(a[0],a[1]); g.stroke(); g.setLineDash([]); }
    // the ellipsoid wireframe, coloured by depth: near = orange heat, far = ultraviolet
    g.lineWidth=1.1; for(const ring of rings){ let prev=null; for(const u of ring){ const q=P3(mv(M,u)); if(prev){ const d=Math.max(0,Math.min(1,(q[2]+3)/6)); g.strokeStyle=`hsla(${28+d*250},100%,${66-d*8}%,${.95-d*.55})`; g.beginPath(); g.moveTo(prev[0],prev[1]); g.lineTo(q[0],q[1]); g.stroke(); } prev=q; } }
    // the true principal axes (eigenvectors scaled by |λ|), seen from this frame: orange shortest, pink middle, purple longest
    const order=[0,1,2].sort((a,b)=>Math.abs(J.vals[a])-Math.abs(J.vals[b])), cols=['#ff7a1a','#ff4fa8','#b44bff'];
    order.forEach((k,rank)=>{ const v=[J.V[0][k],J.V[1][k],J.V[2][k]], L=Math.abs(J.vals[k]), w=mv(VT,v).map(x=>x*L);
      for(const sgn of [1,-1]){ const a=P3([0,0,0]), b=P3(w.map(x=>x*sgn)); g.strokeStyle=cols[rank]; g.lineWidth=3; g.shadowColor=cols[rank]; g.shadowBlur=14; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.shadowBlur=0; g.fillStyle=cols[rank]; g.beginPath(); g.arc(b[0],b[1],4.5,0,7); g.fill(); } });
    const off=Q.offNorm(view), off0=Q.offNorm(A)||1;
    if(!thumb){ matEl.innerHTML=''; for(let i=0;i<3;i++) for(let j=0;j<3;j++){ const s=document.createElement('span'); s.textContent=view[i][j].toFixed(3); if(i===j) s.className='d'; s.style.opacity=i===j?1:Math.max(.25,Math.min(1,Math.abs(view[i][j])*3)); matEl.append(s); }
      bar.style.width=(100*Math.min(1,off/off0)).toFixed(1)+'%'; offv.textContent='off-diagonal size '+off.toExponential(2)+' of '+off0.toFixed(3);
      st.textContent=step<J.rots.length?'turn '+(step+1)+' of '+J.rots.length+' · plane ('+'xyz'[J.rots[step].p]+','+'xyz'[J.rots[step].q]+') · '+(J.rots[step].phi*180/Math.PI).toFixed(1)+'°':'square in Jacobi space · eigenvalues '+J.vals.map(v=>v.toFixed(4)).join(', ')+' · '+J.sweeps+' sweeps'; } }
  const slow=matchMedia('(prefers-reduced-motion: reduce)').matches; let fc=0;
  (function L(){ requestAnimationFrame(L); if(document.hidden||(slow&&(++fc%4))) return; frame(); })();
})();
</script></body></html>
'''
page = (PAGE.replace('__LIB__', LIB).replace('__SEAL__', SEAL).replace('__BLURB_A__', html.escape(S['blurb'], quote=True)).replace('__BLURB_H__', html.escape(S['blurb']))
        .replace('__NAME_J__', json.dumps(S['name'])).replace('__SLUG_J__', json.dumps(S['slug'])).replace('__BLURB_J__', json.dumps(S['blurb'])))
os.makedirs(f'{ROOT}/spheres/qcd', exist_ok=True)
open(f"{ROOT}/{S['path']}", 'w', encoding='utf-8').write(page)
dlw = f"{ROOT}/seals/{S['slug']}.dlw"
if not os.path.exists(dlw):
    open(dlw, 'w').write(json.dumps({"slug": S['slug'], "seal": SEAL, "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(dict(S, seal=SEAL, claim='LIT'), open('/home/claude/mayhem/qcd_sphere.json', 'w'), ensure_ascii=False, indent=1)
print(S['slug'], SEAL)
