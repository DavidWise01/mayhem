# Builds the eight new steward spheres for Mayhem: one self-contained page each, vivid (never black),
# seal = sha256(name|slug|blurb) recomputed on load, a LIT self-check that throws, and a live simulation.
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
LIB = open('/home/claude/mayhem/newsims.js', encoding='utf-8').read()
SPHERES = [
 dict(n='I', steward="Wolfram's Row", slug='rule-110-row', name='Rule 110 · the Universal Row', check='checkRule110',
      blurb='Rule 110: a one-line cellular automaton that can compute anything a computer can; gliders crawl through its noise.',
      c1='#7ff6ff', c2='#ff9ef3', bg='#071a24', explain='Each row is drawn from the row above by one rule of eight cases (01101110). Start from noise and order appears: triangles, then particles that travel and collide. Matthew Cook proved in 2004 that these collisions can carry out any computation.',
      draw='''const W=200,H=125; let a,img; function reset(){ a=N.ca(110,W,W-1); const r=a.row(); for(let i=0;i<W;i++) r[i]=Math.random()<.5?1:0; img=new Uint8Array(W*H); rows=0; } let rows=0; reset();
  return k=>{ for(let s=0;s<2;s++){ const r=a.step(); img.copyWithin(0,W); img.set(r,W*(H-1)); rows++; } const g=k.g,cw=k.w/W,ch=k.h/H; g.fillStyle='#071a24'; g.fillRect(0,0,k.w,k.h);
    for(let y=0;y<H;y++) for(let x=0;x<W;x++) if(img[y*W+x]){ g.fillStyle=`hsl(${185+y*.9},95%,${55+y*.12}%)`; g.fillRect(x*cw,y*ch,cw+.3,ch+.3); } if(rows>1600) reset(); return 'row '+rows; };'''),
 dict(n='II', steward="May's Map", slug='feigenbaum-ladder', name="Feigenbaum's Ladder", check='checkFeigenbaum',
      blurb="The logistic map doubles its period faster and faster on the way to chaos; the rungs shrink by 4.669 every time.",
      c1='#c8ff6a', c2='#ffd36a', bg='#0d1a06', explain='Turn the dial r and the population x = r·x·(1−x) settles on 1 value, then 2, 4, 8 ... The gaps between those doublings shrink by the same factor each time: δ ≈ 4.6692, found by Mitchell Feigenbaum in 1975. It is the same number for every smooth one-humped map, which is why the check also tests that this is the true logistic map.',
      draw='''const R=N.ladder(7); let c=0; return k=>{ const g=k.g; if(c===0){ g.fillStyle='#0d1a06'; g.fillRect(0,0,k.w,k.h); }
    for(let s=0;s<3&&c<k.w;s++,c++){ const r=2.8+1.2*c/k.w; let x=.5; for(let i=0;i<400;i++) x=N.f(r,x); g.fillStyle='rgba(200,255,106,.6)'; for(let i=0;i<120;i++){ x=N.f(r,x); g.fillRect(c,k.h-12-x*(k.h-30),1,1); } }
    R.forEach((r,i)=>{ if(r<2.8) return; const X=(r-2.8)/1.2*k.w; if(X>c) return; g.strokeStyle='rgba(255,211,106,.7)'; g.beginPath(); g.moveTo(X,0); g.lineTo(X,k.h); g.stroke(); g.fillStyle='#ffd36a'; g.font='11px ui-monospace,monospace'; g.fillText('R'+i,X+2,12+i*12); });
    if(c>=k.w){ if(++c>k.w+240) c=0; } return 'r up to '+(2.8+1.2*Math.min(c,k.w)/k.w).toFixed(3)+' · rungs '+R.slice(1,6).map(v=>v.toFixed(4)).join(' '); };'''),
 dict(n='III', steward="Bak's Heap", slug='abelian-heap', name='The Abelian Heap', check='checkAbelian',
      blurb='Two sandpiles, the same grains, dropped in a different order: they always end up identical, grain for grain.',
      c1='#ffcf5a', c2='#ff7a59', bg='#1a0e00', explain='Left: all of the first spot’s grains fall before the second’s. Right: they take turns. While they fall the two tables disagree; when the last grain settles the difference is exactly zero. Toppling commutes: that is the abelian property Deepak Dhar found in 1990.',
      draw='''const W=61,H=41,col=['#2a1500','#9a4a00','#ffa31a','#fff1b8']; let A,B,t,P1,P2,N0=700; function reset(){ A=N.pile(W,H); B=N.pile(W,H); t=0; P1=[18+(Math.random()*6|0),20]; P2=[42-(Math.random()*6|0),20]; } reset();
  return k=>{ for(let s=0;s<6&&t<2*N0;s++,t++){ if(t<N0) A.drop(...P1); else A.drop(...P2); if(t%2) B.drop(...P1); else B.drop(...P2); }
    const g=k.g, half=k.w/2-4, cw=half/W, ch=k.h/H; let diff=0; for(let i=0;i<W*H;i++) if(A.g[i]!==B.g[i]) diff++;
    for(const [P,ox] of [[A,0],[B,k.w/2+4]]) for(let y=0;y<H;y++) for(let x=0;x<W;x++){ g.fillStyle=col[P.g[y*W+x]]; g.fillRect(ox+x*cw,y*ch,cw+.3,ch+.3); }
    if(t>=2*N0&&++t>2*N0+200) reset(); return t<2*N0?'grains '+t+' of '+2*N0+' · cells that differ: '+diff:'done · cells that differ: '+diff+' (the order did not matter)'; };'''),
 dict(n='IV', steward="Bouton's Table", slug='grundy-garden', name="Grundy's Garden", check='checkGrundy',
      blurb='Take 1, 3 or 4 stones: every position has a Grundy number, and the numbers repeat every seven stones.',
      c1='#ffb08a', c2='#9ff0b4', bg='#180a05', explain='A position is lost for the player to move exactly when its Grundy number is 0. For this game the numbers run 0,1,0,1,2,3,2 and then repeat forever, so a perfect player only needs the pile size modulo 7. Watch the perfect gardener against a guesser.',
      draw='''const G=N.grundy(80); let n,turn,w={perfect:0,guess:0},wait=0,msg=''; function reset(){ n=15+(Math.random()*30|0); turn=Math.random()<.5?'perfect':'guess'; } reset();
  return k=>{ if(++wait>=34){ wait=0; if(n===0){ reset(); } else { let m; const ok=[1,3,4].filter(s=>s<=n); if(turn==='perfect'){ m=ok.find(s=>G[n-s]===0)||ok[0]; } else m=ok[Math.random()*ok.length|0]; n-=m; msg=turn+' takes '+m; if(n===0) w[turn]++; turn=turn==='perfect'?'guess':'perfect'; } }
    const g=k.g; g.fillStyle='#180a05'; g.fillRect(0,0,k.w,k.h); const per=Math.ceil(Math.sqrt(48)), sz=Math.min(k.w,k.h)/ (per+2);
    for(let i=0;i<n;i++){ const x=(i%per+1)*sz*1.2, y=((i/per)|0)*sz*1.2+sz; g.fillStyle=`hsl(${20+G[i+1]*40},90%,62%)`; g.beginPath(); g.arc(x,y,sz*.42,0,7); g.fill(); }
    g.fillStyle='#ffe0d0'; g.font='bold 22px ui-monospace,monospace'; g.fillText('G('+n+') = '+G[n],k.w*.62,k.h*.35); g.font='13px ui-monospace,monospace'; g.fillText(G[n]===0?'whoever moves now loses':'the mover can win',k.w*.62,k.h*.35+22);
    return msg+' · perfect '+w.perfect+' : guesser '+w.guess; };'''),
 dict(n='V', steward="Lorenz's Weather", slug='rossler-spiral', name="Rössler's Spiral", check='checkRossler',
      blurb="Otto Rössler's 1976 attractor: one fold, one stretch, a spiral that never closes.",
      c1='#ff8fe2', c2='#8fb3ff', bg='#18061a', explain='Three equations, one bit of nonlinearity (z·x). The orbit spirals outward in the x-y plane, gets lifted by z, folds back to the centre and starts again, never on the same path twice. It is the simplest relative of Lorenz’s butterfly.',
      draw='''let p=[1,1,0], tr=[], ang=0; return k=>{ for(let i=0;i<10;i++){ p=N.ross(p,.012); tr.push(p); } if(tr.length>2600) tr.splice(0,tr.length-2600); ang+=.003;
    const g=k.g; g.fillStyle='rgba(24,6,26,.3)'; g.fillRect(0,0,k.w,k.h); const ca=Math.cos(ang),sa=Math.sin(ang),sc=Math.min(k.w,k.h)/32;
    g.lineWidth=1.2; let prev=null; tr.forEach((q,i)=>{ const X=q[0]*ca-q[1]*sa, Y=q[0]*sa+q[1]*ca, f=1/(1+Y*.015), x=k.w/2+X*sc*f, y=k.h*.62-q[2]*sc*.42*f+Y*sc*.25; if(prev){ g.strokeStyle=`hsl(${290+q[2]*6},95%,${60+Math.min(25,q[2])}%)`; g.beginPath(); g.moveTo(prev[0],prev[1]); g.lineTo(x,y); g.stroke(); } prev=[x,y]; });
    return 'x '+p[0].toFixed(2)+' · y '+p[1].toFixed(2)+' · z '+p[2].toFixed(2); };'''),
 dict(n='VI', steward="Axelrod's Round", slug='hawk-and-dove', name='Hawk and Dove', check='checkHawkDove',
      blurb='Fight or share: when a fight costs more than the prize, the population settles with V/C of its members as hawks.',
      c1='#c9a0ff', c2='#ffe28a', bg='#120826', explain='A prize is worth V = 2; a fight costs C = 4. Doves share, hawks fight. If hawks were rare, fighting would pay; if they were common, it would not. The replicator equation drives any starting mix to exactly half hawks (V/C), John Maynard Smith’s evolutionarily stable state.',
      draw='''const starts=[.03,.2,.5,.8,.97]; let ps,t,hist; function reset(){ ps=starts.slice(); t=0; hist=starts.map(p=>[p]); } reset();
  return k=>{ for(let i=0;i<3;i++){ ps=ps.map(p=>N.replicate(p,2,4,.02)); t++; ps.forEach((p,j)=>hist[j].push(p)); } const g=k.g; g.fillStyle='#120826'; g.fillRect(0,0,k.w,k.h);
    const L=k.w*.6; g.strokeStyle='rgba(255,226,138,.35)'; g.setLineDash([4,4]); g.beginPath(); g.moveTo(0,k.h-.5*(k.h-20)-10); g.lineTo(L,k.h-.5*(k.h-20)-10); g.stroke(); g.setLineDash([]);
    hist.forEach((h,j)=>{ g.strokeStyle=`hsl(${260+j*25},90%,70%)`; g.beginPath(); h.forEach((p,i)=>{ const x=i/900*L, y=k.h-p*(k.h-20)-10; i?g.lineTo(x,y):g.moveTo(x,y); }); g.stroke(); });
    const p=ps[0], cols=14, rows=12, cw=(k.w-L-20)/cols, ch=(k.h-20)/rows; for(let i=0;i<cols*rows;i++){ const hawk=((i*7919)%1000)/1000<p; g.fillStyle=hawk?'#ff8a5c':'#f4f0ff'; g.beginPath(); g.arc(L+14+(i%cols+.5)*cw,10+((i/cols)|0)*ch+ch/2,Math.min(cw,ch)*.36,0,7); g.fill(); }
    if(t>900) reset(); return 'hawks: '+ps.map(v=>(v*100).toFixed(1)+'%').join(' · ')+' → 50% = V/C'; };'''),
 dict(n='VII', steward="Lagrange's Arms", slug='the-long-swing', name='The Long Swing', check='checkPendulum',
      blurb='Nine pendulums, released together from 10° to 170°: the higher the swing, the longer the period, exactly as the elliptic integral says.',
      c1='#8fe6ff', c2='#b7ffcf', bg='#04161f', explain='A small swing takes 2π√(L/g), about 2.006 s for a 1 m rod. A big swing takes longer: at 170° more than twice as long. The exact period is 2π√(L/g) divided by the arithmetic-geometric mean of 1 and cos(θ/2), which is what the check compares the simulation against.',
      draw='''const amps=[10,30,50,70,90,110,130,150,170].map(d=>d*Math.PI/180); let S, t; function reset(){ S=amps.map(a=>[a,0]); t=0; } reset();
  return k=>{ for(let i=0;i<20;i++){ S=S.map(s=>N.swing(s[0],s[1],.0008)); t+=.0008; } const g=k.g; g.fillStyle='rgba(4,22,31,.45)'; g.fillRect(0,0,k.w,k.h);
    const L=k.h*.42; S.forEach((s,i)=>{ const ox=k.w*(i+1)/10, oy=k.h*.12, x=ox+L*Math.sin(s[0]), y=oy+L*Math.cos(s[0]); g.strokeStyle='rgba(220,250,255,.75)'; g.beginPath(); g.moveTo(ox,oy); g.lineTo(x,y); g.stroke(); g.fillStyle=`hsl(${190-i*14},95%,65%)`; g.beginPath(); g.arc(x,y,6,0,7); g.fill(); });
    if(t>40) reset(); return 't = '+t.toFixed(2)+' s · periods '+amps.filter((a,i)=>i%2===0).map(a=>N.exactPeriod(a).toFixed(2)).join(', ')+' s'; };'''),
 dict(n='VIII', steward="Langton's Highway", slug='four-turn-ant', name='The Four-Turn Ant', check='checkTurmite',
      blurb="Langton's ant with four colours and the rule LLRR: it grows a symmetric, ever-larger shape, and every step can be undone.",
      c1='#ffe66b', c2='#ff9de0', bg='#1a1400', explain='On colour c the ant turns by the c-th letter of LLRR, repaints the cell to the next colour, and steps. Unlike the two-colour ant it never builds a highway: it keeps growing a shape that is symmetric again and again. Run it backwards and it un-paints everything.',
      draw='''const W=160,H=100,cols=['#1a1400','#ffe66b','#ff9de0','#7fd6ff']; let a; function reset(){ a=N.turmite('LLRR',W,H); } reset();
  return k=>{ for(let i=0;i<300;i++) a.step(); const g=k.g,cw=k.w/W,ch=k.h/H; g.fillStyle=cols[0]; g.fillRect(0,0,k.w,k.h); for(let y=0;y<H;y++) for(let x=0;x<W;x++){ const c=a.g[y*W+x]; if(c){ g.fillStyle=cols[c]; g.fillRect(x*cw,y*ch,cw+.3,ch+.3); } }
    g.fillStyle='#fff'; g.fillRect(a.x*cw-1,a.y*ch-1,cw+2,ch+2); if(a.steps>120000) reset(); return 'step '+a.steps+' · cells painted '+a.used(); };''')]

def seal(s): return hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
PAGE = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · Mayhem</title>
<meta name="description" content="{blurb_a}">
<style>
body{{margin:0;min-height:100vh;font:16px/1.55 system-ui,sans-serif;color:#1d0b2e;background:linear-gradient(135deg,{c1},{c2})}}
main{{max-width:940px;margin:4vh auto;padding:22px 26px;background:rgba(255,255,255,.88);border-radius:18px;box-shadow:0 18px 60px rgba(40,0,60,.25)}}
h1{{margin:.2em 0;font-size:clamp(26px,4vw,40px);line-height:1.1}}
canvas#sim{{display:block;width:100%;aspect-ratio:16/10;border-radius:12px;background:{bg};box-shadow:0 0 0 3px rgba(255,255,255,.6),0 10px 40px rgba(0,0,0,.25)}}
#stat{{font:13px ui-monospace,Menlo,monospace;color:#3a2a4a;min-height:1.5em}}
.t{{display:inline-block;padding:1px 8px;border-radius:8px;font-weight:700;font-size:13px}}.LIT{{background:#3ee07a}}.AMBER{{background:#ffb020}}.WALL{{background:#ff5a5a;color:#fff}}.MODEL{{background:#b48cff}}
code{{word-break:break-all;font-size:12px}} a{{color:#6a00d8}}
body.thumb{{background:{bg}}} body.thumb main{{margin:0;padding:0;max-width:none;background:none;box-shadow:none}} body.thumb main>*:not(#sim){{display:none}} body.thumb canvas#sim{{border-radius:0;height:100vh;aspect-ratio:auto;box-shadow:none}}
</style></head><body><main>
<p><span class="t MODEL">MODEL</span> STEWARD {n} · {steward_u} · a sphere of Mayhem, kept by ERIS</p>
<h1>{title}</h1><p>{blurb_h}</p>
<canvas id="sim"></canvas><p id="stat"></p>
<p id="proof">checking…</p>
<h3>What you are looking at</h3><p>{explain}</p>
<p><small>seal <code>{seal}</code> = sha256(name|slug|blurb) · <span class="t MODEL">MODEL</span> colours and layout · <a href="../../index.html">back to Mayhem</a></small></p>
</main>
<script>
{lib}
const NAME={name_j},SLUG={slug_j},BLURB={blurb_j},SEAL="{seal}";
(async()=>{{ 'use strict'; const N=NEW_SIMS, p=document.getElementById('proof'), thumb=/[?&]thumb=1/.test(location.search); if(thumb) document.body.classList.add('thumb');
  let detail;
  try{{ const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(NAME+'|'+SLUG+'|'+BLURB)); const h=[...new Uint8Array(b)].map(v=>v.toString(16).padStart(2,'0')).join(''); if(h!==SEAL) throw Error('seal mismatch');
    detail=N.{check}(); p.innerHTML='<span class="t LIT">LIT</span> self-check passed: seal recomputed; '+detail.replace(/[<&]/g,''); }}
  catch(e){{ p.innerHTML='<span class="t WALL">FAIL</span> '+String(e.message).replace(/[<&]/g,''); throw e; }}
  const c=document.getElementById('sim'), st=document.getElementById('stat'), k={{c,g:c.getContext('2d'),w:0,h:0}};
  function size(){{ const d=Math.min(2,devicePixelRatio||1); k.w=c.clientWidth; k.h=c.clientHeight; c.width=Math.round(k.w*d); c.height=Math.round(k.h*d); k.g.setTransform(d,0,0,d,0,0); }} size(); addEventListener('resize',size);
  const frame=(function(){{ {draw} }})();
  const slow=matchMedia('(prefers-reduced-motion: reduce)').matches; let f=0;
  (function L(){{ requestAnimationFrame(L); if(document.hidden||(slow&&(++f%4))) return; const s=frame(k); if(s&&!thumb) st.textContent=s; }})();
}})();
</script></body></html>
'''
os.makedirs(f'{ROOT}/spheres/stewards', exist_ok=True)
out = []
for s in SPHERES:
    sl = seal(s)
    page = PAGE.format(title=html.escape(s['name']), blurb_a=html.escape(s['blurb'], quote=True), blurb_h=html.escape(s['blurb']), c1=s['c1'], c2=s['c2'], bg=s['bg'],
        n=s['n'], steward_u=html.escape(s['steward'].upper()), explain=s['explain'].replace("’", "'"), seal=sl, lib=LIB, name_j=json.dumps(s['name']),
        slug_j=json.dumps(s['slug']), blurb_j=json.dumps(s['blurb']), check=s['check'], draw=s['draw'])
    open(f"{ROOT}/spheres/stewards/{s['slug']}.html", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw):                     # write-if-missing, never rewrite a seal
        open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": sl, "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
    out.append(dict(n=s['n'], steward=s['steward'], name=s['name'], slug=s['slug'], path=f"spheres/stewards/{s['slug']}.html", blurb=s['blurb'], seal=sl, claim='LIT'))
json.dump(out, open('/home/claude/mayhem/new_spheres.json', 'w'), ensure_ascii=False, indent=1)
print('\n'.join(f"{o['slug']:22} {o['seal'][:12]}" for o in out))
