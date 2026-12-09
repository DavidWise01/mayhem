# The drawing office: thirteen blueprint sheets and a fourteenth, the general arrangement.
# Style for this batch (picked at random): BLUEPRINT. Same sphere contract as always.
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
LIB = open('/home/claude/mayhem/printslib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=PRINTS_LIB;", '')
PEN = r"""const W_='#eaf3ff', CY='#9fd3ff', RED='#ff6b5e', FAINT='rgba(234,243,255,.25)';
  const ln=(g,a,b,c=W_,w=1.2,al=1)=>{ g.strokeStyle=c; g.lineWidth=w; g.globalAlpha=al; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalAlpha=1; };
  const poly=(g,P,c=W_,w=1.2,close=false,al=1)=>{ if(!P.length) return; g.strokeStyle=c; g.lineWidth=w; g.globalAlpha=al; g.beginPath(); g.moveTo(P[0][0],P[0][1]); for(const p of P) g.lineTo(p[0],p[1]); if(close) g.closePath(); g.stroke(); g.globalAlpha=1; };
  const dot=(g,p,r=3,c=W_)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const ring=(g,p,r=5,c=W_,w=1.2)=>{ g.strokeStyle=c; g.lineWidth=w; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.stroke(); };
  const note=(g,p,s,c=CY)=>{ g.fillStyle=c; g.font='11px "JetBrains Mono",ui-monospace,monospace'; g.fillText(s,p[0],p[1]); };"""
S = []
def sp(**k): S.append(k)

sp(n='01', slug='four-bar-linkage', name='The Four-Bar Linkage', check='P.checkFourbar()',
   blurb="Four rigid bars and four pins: turn the short crank and the far bar rocks; a point on the middle bar draws a looping curve. Grashof's rule says which bar can turn all the way round.",
   eli5="Take four sticks and pin their ends together in a loop, with one stick nailed to the table. Turn the shortest stick round and round like a handle, and the other sticks wiggle back and forth. A dot on the middle stick draws a funny loop shape, the red line. Machines use this trick everywhere: windscreen wipers, bicycle pedals, the legs of walking toys. There's a simple rule (Grashof's) that tells you whether the short stick can spin all the way round or will get stuck.",
   grown="Pivots O(0,0) and D(d,0); crank a, coupler b, rocker c. For each crank angle θ the coupler joint B is the intersection of circles |B−A| = b and |B−D| = c (open branch). Grashof's criterion s + l ≤ p + q (shortest + longest ≤ the other two) guarantees the shortest link can rotate fully. The red curve is the path of a point fixed on the coupler, extended past it. The page proves full rotation and exact link lengths for the drawn set (1, 3, 2.5, 3), and as a control that a non-Grashof set jams.",
   draw=PEN+r'''const L=P.FB, tr=[]; let th=0, t=0;
  return k=>{ th+=.03; t+=.003; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.35,1.2,10), Q=p=>cam([(p[0]-1.5)*1.1,(p[1]-1)*1.1,0]);
    const r=P.fourbar(th,L); if(!r) return 'jam'; const C=[r.A[0]+(r.B[0]-r.A[0])*1.4+(r.B[1]-r.A[1])*.25, r.A[1]+(r.B[1]-r.A[1])*1.4-(r.B[0]-r.A[0])*.25]; tr.push(C); if(tr.length>210) tr.shift();
    poly(g,tr.map(Q),RED,1.8,false,.9); const O=Q([0,0]), A=Q(r.A), B=Q(r.B), D=Q(r.D), Cc=Q(C);
    ln(g,O,D,FAINT,1); [[O,A],[A,B],[B,D]].forEach(([a,b])=>ln(g,a,b,W_,3)); ln(g,A,Cc,W_,1.4,.7); ln(g,B,Cc,W_,1.4,.7);
    [O,D].forEach(p=>{ ring(g,p,7); ln(g,[p[0]-9,p[1]+9],[p[0]+9,p[1]+9],W_,2); }); [A,B].forEach(p=>ring(g,p,5)); dot(g,Cc,4,RED);
    note(g,[O[0]-14,O[1]+24],'a=1'); note(g,[D[0]-10,D[1]+24],'d=3'); return 'crank '+((th*180/Math.PI)%360).toFixed(0)+'° · Grashof: 1 + 3 ≤ 2.5 + 3'; };''')
sp(n='02', slug='involute-gears', name='The Involute Gears', check='P.checkInvolute()',
   blurb='Every tooth flank is the curve traced by unwinding a taut string from a circle; that is why two such gears pass motion at a perfectly constant speed ratio.',
   eli5="Wrap a string around a can, hold a pencil at the end, and unwind it while keeping it tight. The pencil draws a special curve called an involute. Almost every gear in the world has teeth shaped like that curve, because two gears with those teeth push on each other smoothly: the little gear always turns exactly the same amount faster than the big one, with no jerking. The red line is where the teeth push on each other.",
   grown="The involute of a base circle of radius r_b is P(t) = r_b(cos t + t sin t, sin t − t cos t). Its normal at every point is tangent to the base circle, so the contact normal between two meshing involute teeth is the fixed common tangent of both base circles: the line of action (red). The ratio of angular speeds therefore stays exactly r_b2/r_b1 (the law of gearing). Teeth here: 18 and 30, pressure angle 20°. The page proves the string property and the tangency of the normal to 10⁻¹².",
   draw=PEN+r'''const m=.12, pa=20*Math.PI/180, invf=a=>Math.tan(a)-a;
  function gear(N){ const r=N*m/2, rb=r*Math.cos(pa), ra=r+m, rf=r-1.25*m, tmax=Math.sqrt((ra/rb)**2-1), half=Math.PI/(2*N)+invf(pa), pts=[];
    for(let k=0;k<N;k++){ const c=2*Math.PI*k/N; const fl=[]; for(let i=0;i<=10;i++){ const p=P.inv(tmax*i/10,rb), a=Math.atan2(p[1],p[0]), R=Math.hypot(p[0],p[1]); fl.push([R,a]); }
      pts.push([rf,c-half-.02]); for(const [R,a] of fl) pts.push([R,c-half+a]); for(const [R,a] of fl.slice().reverse()) pts.push([R,c+half-a]); pts.push([rf,c+half+.02]); } return {N,r,rb,pts}; }
  const G1=gear(18), G2=gear(30), Cd=G1.r+G2.r; let th=0, t=0;
  return k=>{ th+=.012; t+=.003; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.3,1.0,10);
    const draw=(G,cx,ang,z)=>poly(g,G.pts.map(([R,a])=>cam([cx+R*Math.cos(a+ang)-Cd*.37,R*Math.sin(a+ang),z])),z?FAINT:W_,1.2,true);
    const a1=th, a2=-th*18/30+Math.PI/30*(1)+Math.PI;
    for(const z of [.25,0]){ draw(G1,0,a1,z); draw(G2,Cd,a2,z); }
    const p0=cam([-Cd*.37+G1.rb*Math.sin(pa),-G1.rb*Math.cos(pa),0]), p1=cam([-Cd*.37+Cd-G2.rb*Math.sin(pa),G2.rb*Math.cos(pa),0]); ln(g,p0,p1,RED,1.6);
    for(const [cx,R] of [[0,G1.rb],[Cd,G2.rb]]){ const c=[]; for(let i=0;i<=60;i++){ const a=i/60*2*Math.PI; c.push(cam([cx-Cd*.37+R*Math.cos(a),R*Math.sin(a),0])); } poly(g,c,CY,.8,true,.5); }
    return '18 teeth drive 30 at exactly 18/30 = 0.6 of the speed · red: line of action (20°) · dotted: base circles'; };''')
sp(n='03', slug='hanging-chain', name='The Hanging Chain', check='P.checkChain()',
   blurb="A chain hung from two posts takes the catenary, y = a·cosh(x/a), not the parabola it resembles: of every curve of its length it hangs lowest.",
   eli5="Hold a necklace by its two ends and let it droop. It makes a U-shape. It looks like the shape a thrown ball makes (a parabola), but it's actually a different curve called a catenary. The chain always finds the shape where it can sit as low as possible, because gravity pulls every link down. The red dashed line is the parabola of the same length, and it sits a tiny bit higher.",
   grown="A uniform chain in equilibrium satisfies a·y″ = √(1 + y′²), solved by the catenary y = a(cosh(x/a) − cosh(1/a)) between supports at x = ±1. Among curves of equal length with the same ends, it minimises potential energy, i.e. its centre of mass is lowest (a calculus-of-variations result: Leibniz, Huygens and Johann Bernoulli, 1691). The page proves the ODE along the curve and that a parabola of exactly the same length (found by bisection) has a higher centre of mass. Three chains of different lengths hang here in 3D.",
   draw=PEN+r'''let t=0; const as=[.45,.6,.9];
  return k=>{ t+=.004; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.5+Math.sin(t)*.25,.25,9);
    as.forEach((a,j)=>{ const C=P.cat(a), z=(j-1)*1.3, sc=2.3; const top=[cam([-sc,z,.9]),cam([sc,z,.9])], bot=[cam([-sc,z,-2.3]),cam([sc,z,-2.3])];
      ln(g,top[0],bot[0],W_,2.5); ln(g,top[1],bot[1],W_,2.5); const pts=[]; for(let i=0;i<=60;i++){ const x=-1+2*i/60; pts.push(cam([x*sc,z,.9+C.y(x)*sc*.55])); }
      for(let i=0;i<pts.length-1;i++){ const m=[(pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2]; g.strokeStyle=W_; g.lineWidth=1.2; g.beginPath(); g.ellipse(m[0],m[1],4,2.2,Math.atan2(pts[i+1][1]-pts[i][1],pts[i+1][0]-pts[i][0]),0,7); g.stroke(); }
      if(j===1){ let lo=0,hi=20; for(let s=0;s<60;s++){ const kk=(lo+hi)/2; if(P.arc(x=>kk*(x*x-1)).L<C.L) lo=kk; else hi=kk; } const pp=[]; for(let i=0;i<=60;i++){ const x=-1+2*i/60; pp.push(cam([x*sc,z,.9+lo*(x*x-1)*sc*.55])); } g.setLineDash([5,4]); poly(g,pp,RED,1.4); g.setLineDash([]); } });
    return 'three chains (a = 0.45, 0.6, 0.9) · red dashed: a parabola of the same length, hanging higher'; };''')
sp(n='04', slug='warren-truss', name='The Warren Truss', check='P.checkTruss()',
   blurb='A bridge of triangles: as a load rolls across, every bar takes a share in pure tension or pure compression, worked out joint by joint.',
   eli5="Bridges are often made of triangles, because a triangle can't be squashed out of shape. When a truck drives over, every metal bar either gets pulled (stretched) or pushed (squished). Here, white bars are being pulled and red bars are being pushed, and the thicker the line, the harder. Watch the colours change as the load rolls across. Every corner is perfectly balanced: all the pushes and pulls there add up to zero.",
   grown="Joints are pins and members carry only axial force. Equilibrium ΣF = 0 at each of 9 joints gives 18 equations for 15 member forces and 3 support reactions (a pin and a roller): 2j = m + r, statically determinate, solved by Gaussian elimination with pivoting. Tension is drawn white, compression red, width ∝ |force|. The rolling load is shared between the two bottom joints either side of it. The page proves joint equilibrium to 10⁻¹⁰, that the reactions carry the full load, and mirror symmetry under a symmetric load.",
   draw=PEN+r'''let t=0, xl=0;
  return k=>{ t+=.004; xl=(xl+.008)%4; const i0=Math.floor(xl), f=xl-i0, loads=[0,0,0,0,0]; loads[i0]+=1-f; loads[i0+1]+=f; loads[0]=0; loads[4]=0; const T=P.truss(1,loads), F=T.x.slice(0,T.m), mx=Math.max(.3,...F.map(Math.abs));
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.55+Math.sin(t)*.15,.3,9);
    for(const y of [-.7,.7]){ const Q=p=>cam([(p[0]-2)*1.25,y,(p[1]-.4)*1.25]); T.M.forEach(([a,b],j)=>{ const v=F[j]; ln(g,Q(T.N[a]),Q(T.N[b]),v>=0?W_:RED,1+4*Math.abs(v)/mx,.95); }); }
    for(let i=0;i<9;i++){ const a=cam([(T.N[i][0]-2)*1.25,-.7,(T.N[i][1]-.4)*1.25]), b=cam([(T.N[i][0]-2)*1.25,.7,(T.N[i][1]-.4)*1.25]); ln(g,a,b,FAINT,1); }
    const tk=cam([(xl-2)*1.25,0,(-.4)*1.25+.25]); g.fillStyle=CY; g.fillRect(tk[0]-14,tk[1]-10,28,12); note(g,[tk[0]-10,tk[1]-14],'load');
    return 'load at '+xl.toFixed(2)+' of 4 bays · white: tension · red: compression · reactions '+T.x[T.m+1].toFixed(2)+' and '+T.x[T.m+2].toFixed(2); };''')
sp(n='05', slug='euler-column', name="Euler's Column", check='P.checkEuler()',
   blurb='Press down on a slender column and nothing happens, until the load reaches π²EI/L²; then it bows sideways all at once. Press harder and it finds the next shape.',
   eli5="Stand a long ruler on its end and push down on the top. At first nothing happens. Push a bit harder and suddenly SPROING! it bends out sideways in a curve. That sudden bend is called buckling. Euler worked out exactly how hard you can push before it happens. If you hold the ruler in the middle so it can't bend that way, it has to buckle into a wiggly S-shape instead, which takes four times the push.",
   grown="A pinned–pinned column of stiffness EI and length L under axial load P satisfies EI·y″ + P·y = 0, with nontrivial solutions only at P_n = n²π²EI/L² (Euler, 1744), mode shapes sin(nπx/L). The page discretises −y″ = λy on 300 nodes and finds the two lowest eigenvalues by shifted inverse iteration: π² and 4π² to 10⁻⁴. The drawing ramps the load, stays straight below P₁, then bows in mode 1, and switches to mode 2 when the middle is braced.",
   draw=PEN+r'''let t=0; return k=>{ t+=.006; const cyc=t%6, braced=cyc>3, c=cyc%3, Pn=Math.min(1.15,c/2)*(braced?4:1), crit=braced?4:1, amp=Math.max(0,(Pn/crit-1))*3.2*(1+.1*Math.sin(t*8));
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t*.4,.15,9), mode=braced?2:1, pts=[]; for(let i=0;i<=60;i++){ const s=i/60; pts.push(cam([Math.sin(mode*Math.PI*s)*amp*.6,0,(s-.5)*4.6])); }
    for(const dz of [-.12,.12]) poly(g,pts.map(p=>[p[0]+dz*20,p[1]]),W_,2); const top=cam([0,0,2.4]), bot=cam([0,0,-2.4]); ln(g,[top[0],top[1]-40],[top[0],top[1]-6],RED,3); dot(g,[top[0],top[1]-4],4,RED);
    ring(g,top,6); ring(g,bot,6); if(braced){ const m=cam([0,0,0]); ln(g,[m[0]-30,m[1]],[m[0]-8,m[1]],CY,2); ln(g,[m[0]+8,m[1]],[m[0]+30,m[1]],CY,2); }
    note(g,[16,24],'P = '+Pn.toFixed(2)+' × π²EI/L²'+(braced?' (braced at mid-height: buckles at 4π²)':'')); return amp>0?'buckled in mode '+mode:'below the critical load: straight'; };''')
sp(n='06', slug='geneva-drive', name='The Geneva Drive', check='P.checkGeneva()',
   blurb="A pin on a turning wheel drops into a slot and nudges a star-shaped wheel exactly one step, then locks it still. Continuous motion in, stepped motion out, as in film projectors and watches.",
   eli5="One wheel turns round and round smoothly. It has a little peg on it. Next to it is a star-shaped wheel with slots. Each time the peg comes round, it slips into a slot, pushes the star wheel one step, and slides out again. Then the star wheel waits, perfectly still, until the peg comes back. Old movie projectors used this to move the film one picture at a time.",
   grown="With n slots and drive radius a, the centre distance is C = a/sin(π/n) so the pin enters each slot tangentially. During engagement the wheel angle is β = atan2(a sin θ, C − a cos θ) over θ ∈ [−(π/2 − π/n), π/2 − π/n], turning exactly 2π/n per revolution, then a locking arc holds it still. The page proves the 360°/n step and zero angular velocity at entry for 3, 4, 5, 6 and 8 slots. The drawing shows n = 6.",
   draw=PEN+r'''const n=6, G=P.geneva(n); let th=-Math.PI, idx=0, t=0;
  return k=>{ th+=.02; t+=.003; if(th>Math.PI){ th-=2*Math.PI; } const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.3,1.15,10), sc=1.05, Q=(x,y)=>cam([(x-G.C/2)*sc,y*sc,0]);
    let wheelA; const eng=Math.abs(th)<=G.e; if(eng) wheelA=-G.beta(th)+(idx)*2*Math.PI/n; else wheelA=idx*2*Math.PI/n+(th>0?-2*Math.PI/n:0)*0; if(th>G.e&&!this.done){ idx--; this.done=1; } if(th<0) this.done=0;
    const base=idx*2*Math.PI/n; const wa=eng?base-(G.beta(th)-G.beta(-G.e))-Math.PI/n*0:base; const Rw=Math.sqrt(G.C*G.C-1);
    const star=[]; for(let i=0;i<n;i++){ const a=wa+i*2*Math.PI/n; const s0=[G.C+Math.cos(a+Math.PI)*Rw,Math.sin(a+Math.PI)*Rw]; ln(g,Q(...s0),Q(G.C+Math.cos(a+Math.PI)*(Rw-1.05),Math.sin(a+Math.PI)*(Rw-1.05)),W_,2); }
    const outer=[]; for(let i=0;i<=120;i++){ const a=i/120*2*Math.PI; outer.push(Q(G.C+Math.cos(a)*Rw,Math.sin(a)*Rw)); } poly(g,outer,W_,1.4,true);
    const d=[]; for(let i=0;i<=80;i++){ const a=i/80*2*Math.PI; d.push(Q(Math.cos(a)*1.25,Math.sin(a)*1.25)); } poly(g,d,CY,1,true,.6); const pin=Q(Math.cos(th),Math.sin(th)); ln(g,Q(0,0),pin,W_,3); dot(g,pin,6,eng?RED:W_); ring(g,Q(0,0),6); ring(g,Q(G.C,0),6);
    return eng?'pin engaged: wheel stepping':'pin free: wheel locked still · each step = 360°/6 = 60°'; };''')
sp(n='07', slug='damped-springs', name='The Damped Springs', check='P.checkDamp()',
   blurb='Three identical springs with different amounts of drag: lightly damped bounces and overshoots, critically damped returns fastest without overshoot, the heavy one creeps home.',
   eli5="Hang a weight on a spring, pull it down and let go. With no brakes it bounces up and down for ages. Add a little brake and it bounces less each time. Add just the right amount of brake and it slides straight back to where it belongs as fast as it can, without bouncing past. Car shock absorbers are tuned like that. Add too much and it oozes back slowly, like through honey.",
   grown="x″ + 2ζωx′ + ω²x = 0 from x = 1 at rest. For ζ < 1 the first overshoot is −e^{−ζπ/√(1−ζ²)}; for ζ ≥ 1 the motion never crosses zero, and ζ = 1 (critical damping) returns fastest. The page integrates with RK4 and proves the overshoot formula at ζ = 0.1, 0.2, 0.4 to 10⁻⁶ and the absence of crossing at ζ = 1 and 1.5. The springs below are ζ = 0.1, 1 and 3, released together.",
   draw=PEN+r'''const Z=[.1,1,3], st=Z.map(()=>({x:1,v:0})), hist=Z.map(()=>[]); let t=0;
  return k=>{ for(let s=0;s<4;s++){ t+=.02; Z.forEach((z,i)=>{ const S=st[i], a=-2*z*S.v-S.x; S.v+=a*.02; S.x+=S.v*.02; hist[i].push(S.x); if(hist[i].length>300) hist[i].shift(); }); } if(t>16){ t=0; st.forEach(S=>{ S.x=1; S.v=0; }); }
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.3,.12,9);
    Z.forEach((z,i)=>{ const y=(i-1)*1.6, top=cam([-1.8,y,2.3]), bz=.2-st[i].x*1.1, coil=[]; for(let j=0;j<=80;j++){ const s=j/80; coil.push(cam([-1.8+Math.cos(s*Math.PI*20)*.18,y+Math.sin(s*Math.PI*20)*.18,2.3+(bz-2.3)*s])); }
      ln(g,[top[0]-20,top[1]],[top[0]+20,top[1]],W_,3); poly(g,coil,W_,1.1); const b=cam([-1.8,y,bz-.2]); g.fillStyle=i===1?RED:CY; g.fillRect(b[0]-10,b[1]-6,20,14); note(g,[b[0]+16,b[1]+4],'ζ='+z);
      const o=[k.w*.55,k.h*(.22+i*.28)]; ln(g,[o[0],o[1]],[o[0]+k.w*.4,o[1]],FAINT,1); poly(g,hist[i].map((x,j)=>[o[0]+j/300*k.w*.4,o[1]-x*k.h*.1]),i===1?RED:W_,1.4); });
    return 'ζ = 0.1 rings · ζ = 1 (red) home fastest, no overshoot · ζ = 3 creeps'; };''')
sp(n='08', slug='joukowski-wing', name='The Joukowski Wing', check='P.checkJoukowski()',
   blurb="Map a circle through z + 1/z and it becomes a wing; add just enough circulation that the air leaves the sharp tail smoothly, and the lift follows: ρUΓ.",
   eli5="Here's a magic trick: take a circle, and squish it with a special math rule, and it turns into the shape of an aeroplane wing! Because we know exactly how air flows around a circle, the same rule tells us how air flows around the wing. The little dashes are bits of air. Notice the air leaves the sharp back edge smoothly. The air going over the top travels faster, which means less pressure on top, and that lifts the wing.",
   grown="The Joukowski map w = ζ + 1/ζ sends a circle through ζ = 1, centred at μ = −0.08 + 0.08i, to a cambered aerofoil with a cusped trailing edge. The complex velocity around the circle is U(e^{−iα} − R²e^{iα}/(ζ−μ)²) + iΓ/(2π(ζ−μ)); choosing Γ = 4πUR sin(α + β) makes ζ = 1 a stagnation point (the Kutta condition), and the lift per span is ρUΓ (Kutta–Joukowski). Particles are advected in the w-plane with velocity (dF/dζ)/(dw/dζ). The page proves the Kutta condition, the circulation by contour integral, and zero net flux.",
   draw=PEN+r'''const J=P.JK, foil=[]; for(let i=0;i<=200;i++){ const a=2*Math.PI*i/200, zr=J.mu[0]+J.R*Math.cos(a), zi=J.mu[1]+J.R*Math.sin(a), m=zr*zr+zi*zi; foil.push([zr+zr/m, zi-zi/m]); }
  const sqrtc=(a,b)=>{ const r=Math.hypot(a,b), x=Math.sqrt((r+a)/2), y=(b<0?-1:1)*Math.sqrt(Math.max(0,(r-a)/2)); return [x,y]; };
  const toZeta=(wr,wi)=>{ const [sr,si]=sqrtc(wr*wr-wi*wi-4,2*wr*wi); for(const s of [1,-1]){ const zr=(wr+s*sr)/2, zi=(wi+s*si)/2; if(Math.hypot(zr-J.mu[0],zi-J.mu[1])>=J.R*.999) return [zr,zi]; } return null; };
  const vel=(wr,wi)=>{ const z=toZeta(wr,wi); if(!z) return null; const [fr,fi]=P.dFdz(z[0],z[1]); const m=(z[0]*z[0]-z[1]*z[1])**2+(2*z[0]*z[1])**2, ir=(z[0]*z[0]-z[1]*z[1])/m, ii=-(2*z[0]*z[1])/m, dr=1-ir, di=-ii, dd=dr*dr+di*di; const qr=(fr*dr+fi*di)/dd, qi=(fi*dr-fr*di)/dd; return [qr,-qi]; };
  const parts=[]; for(let i=0;i<160;i++) parts.push([-3.2-Math.random()*2.5,(Math.random()-.5)*2.6,[]]); let t=0;
  return k=>{ t+=.003; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.2,1.25,10), Q=p=>cam([p[0]*1.05,p[1]*1.05,0]);
    for(const p of parts){ for(let s=0;s<3;s++){ const v=vel(p[0],p[1]); if(!v){ p[0]=-3.5; p[1]=(Math.random()-.5)*2.6; p[2]=[]; break; } p[0]+=v[0]*.025; p[1]+=v[1]*.025; } p[2].push([p[0],p[1]]); if(p[2].length>14) p[2].shift(); if(p[0]>3.4||Math.abs(p[1])>2){ p[0]=-3.4; p[1]=(Math.random()-.5)*2.6; p[2]=[]; }
      poly(g,p[2].map(Q),CY,1.1,false,.85); }
    poly(g,foil.map(Q),W_,2,true); const te=Q([2,0]); dot(g,te,4,RED); note(g,[te[0]+8,te[1]+14],'Kutta: v = 0'); return 'angle of attack 6° · circulation Γ = '+J.G.toFixed(3)+' · lift per span = ρUΓ'; };''')
sp(n='09', slug='tower-of-hanoi', name='The Tower of Hanoi', check='P.checkHanoi()',
   blurb='Move a tower of discs to the last peg, one disc at a time, never a big disc on a small one: n discs need exactly 2ⁿ − 1 moves, and the recursive plan finds them.',
   eli5="There are three poles and a stack of rings, biggest on the bottom. Move the whole stack to the last pole, but you can only move one ring at a time, and you can never put a big ring on top of a smaller one. The secret: to move 7 rings, first move the top 6 out of the way, move the big one, then move the 6 back on top. And to move 6, do the same trick with 5... It always takes exactly 2×2×2... minus 1 moves: 127 for 7 rings.",
   grown="Let H(n) be the number of moves for n discs: H(n) = 2H(n−1) + 1 with H(1) = 1, so H(n) = 2ⁿ − 1, and the recursion (move n−1 to the spare, move the largest, move n−1 back) is optimal (Édouard Lucas, 1883). The page generates the move list for 1 to 12 discs and proves the count, the legality of every move and the final position. The drawing plays 7 discs, 127 moves, in 3D.",
   draw=PEN+r'''const n=7, M=P.hanoi(n); let i=0, f=0, pegs, t=0; function reset(){ pegs=[[...Array(n)].map((_,j)=>n-j),[],[]]; i=0; } reset();
  return k=>{ t+=.003; f+=.12; if(f>=1){ f=0; if(i<M.length){ const [a,c]=M[i]; pegs[c].push(pegs[a].pop()); i++; } else if(++this.h>40){ this.h=0; reset(); } } if(this.h===undefined) this.h=0;
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.4+Math.sin(t)*.2,.35,9);
    const base=[cam([-3.2,0,-1.6]),cam([3.2,0,-1.6])]; ln(g,base[0],base[1],W_,3);
    pegs.forEach((pg,pi)=>{ const x=(pi-1)*2.3, a=cam([x,0,-1.6]), b=cam([x,0,1.4]); ln(g,a,b,W_,2.4); pg.forEach((d,h)=>{ const w=.25+d*.12, z=-1.5+h*.32; const L=cam([x-w,0,z]), R=cam([x+w,0,z]), L2=cam([x-w,0,z+.26]), R2=cam([x+w,0,z+.26]); g.fillStyle=d===n?'rgba(255,107,94,.55)':'rgba(159,211,255,.35)'; g.beginPath(); g.moveTo(L[0],L[1]); g.lineTo(R[0],R[1]); g.lineTo(R2[0],R2[1]); g.lineTo(L2[0],L2[1]); g.closePath(); g.fill(); g.strokeStyle=W_; g.lineWidth=1; g.stroke(); }); });
    return 'move '+i+' of '+M.length+' = 2^7 − 1'; };''')
sp(n='10', slug='planetary-gears', name='The Planetary Set', check='P.checkPlanet()',
   blurb='A sun, three planets and a ring: hold the ring still, turn the arm, and the sun spins exactly three times as fast, a ratio fixed by tooth counts alone.',
   eli5="This is a gear set that looks like a little solar system. In the middle is the sun gear. Around it, three planet gears spin and also travel around, held by an arm. On the outside is a big ring with teeth on the inside. Hold the ring still and turn the arm once, and the sun gear spins around three whole times. Car gearboxes and electric screwdrivers are full of these.",
   grown="Sun 24, planets 12 and ring 48 teeth, module m. The planets fit because Z_r = Z_s + 2Z_p, and three planets space evenly because (Z_s + Z_r)/3 is an integer. With the ring fixed and the carrier at ω_c, rolling without slip at both contacts gives the planet spin ω_p = −ω_c(r_s + r_p)/r_p and the sun ω_s = ω_c(1 + Z_r/Z_s) = 3ω_c (the Willis equation). The page proves both fit conditions, zero slip at the ring, and the ratio.",
   draw=PEN+r'''const r=P.planet(1), sc=1/(r.rr)*2.4; let c=0, t=0;
  const gearPts=(Z,R,inner=false)=>{ const pts=[]; for(let i=0;i<Z*2;i++){ const a=i*Math.PI/Z, rr=R+((i%2)?(inner?-.06:.06):(inner?.06:-.06))*R/ (inner?6:Z/6) ; pts.push([a,R+((i%2)?1:-1)*(inner?-1:1)*Math.min(.07,R*.12)]); } return pts; };
  return k=>{ c+=.01; t+=.003; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.3,1.15,10), Q=(x,y)=>cam([x*sc,y*sc,0]);
    const G=(cx,cy,Z,R,ang,col,inner)=>{ const pts=gearPts(Z,R,inner).map(([a,rr])=>Q(cx+rr*Math.cos(a+ang),cy+rr*Math.sin(a+ang))); poly(g,pts,col,1.3,true); };
    G(0,0,P.PG.Zr,r.rr,0,W_,true); G(0,0,P.PG.Zs,r.rs,c*r.ws+Math.PI/24,RED,false); const R=r.rs+r.rp;
    for(let i=0;i<3;i++){ const a=c+i*2*Math.PI/3, cx=R*Math.cos(a), cy=R*Math.sin(a); G(cx,cy,P.PG.Zp,r.rp,c*r.wp+a*0,CY,false); ln(g,Q(0,0),Q(cx,cy),W_,2.2,.7); ring(g,Q(cx,cy),4); }
    ring(g,Q(0,0),5); return 'arm turned '+(c/(2*Math.PI)).toFixed(2)+' times · sun (red) '+(c*r.ws/(2*Math.PI)).toFixed(2)+' times = 3× · ring fixed'; };''')
sp(n='11', slug='carnot-cycle', name='The Carnot Cycle', check='P.checkCarnot()',
   blurb="Two isotherms and two adiabats enclose the most work any engine can get from heat between two temperatures: efficiency 1 − T_cold/T_hot, here 40%. Drawn in pressure, volume and temperature at once.",
   eli5="An engine takes heat from something hot (like burning fuel) and turns some of it into motion, but it always has to dump some heat into something cold. Sadi Carnot worked out the very best any engine could ever do. Between 500 degrees and 300 degrees (in kelvin), the best is 40%: no engine, however clever, can do better. The loop shows the gas getting pushed and pulled through the four steps of that perfect engine, and the area inside the loop is the work it does.",
   grown="One mole-equivalent of ideal gas (nR = 1, γ = 1.4) runs between T_h = 500 K and T_c = 300 K: isothermal expansion V₁ → V₂, adiabatic expansion (PV^γ constant) to V₃ = V₂(T_h/T_c)^{1/(γ−1)}, isothermal compression to V₄, adiabatic compression back. The page integrates ∮P dV by Simpson's rule on every leg and divides by the heat taken in, T_h ln(V₂/V₁): 0.400000000 = 1 − T_c/T_h. The drawing plots the cycle in (V, P, T) space, with the PV shadow on the floor.",
   draw=PEN+r'''const c=P.carnot(P.CN,400), L=c.legs, path=[]; L.forEach(([a,b,p],j)=>{ for(let i=0;i<=60;i++){ const V=a+(b-a)*i/60, Pp=p(V); path.push([V,Pp,Pp*V,j]); } });
  const Vm=Math.max(...path.map(q=>q[0])), Pm=Math.max(...path.map(q=>q[1])); let t=0, s=0;
  return k=>{ t+=.004; s=(s+1.2)%path.length; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.7+Math.sin(t)*.3,.45,9), Q=(V,Pp,T)=>cam([(V/Vm-.5)*4.6,(Pp/Pm-.5)*3.6,(T-400)/200*2.4]);
    for(const a of [[0,0,300],[Vm,0,300],[0,Pm,300]]) ln(g,Q(0,0,300),Q(...a),FAINT,1); note(g,Q(Vm,0,300),'V'); note(g,Q(0,Pm,300),'P'); note(g,Q(0,0,500),'T');
    poly(g,path.map(q=>Q(q[0],q[1],300)),CY,1,true,.5); g.fillStyle='rgba(159,211,255,.12)'; g.beginPath(); path.forEach((q,i)=>{ const p=Q(q[0],q[1],300); i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]); }); g.fill();
    for(let j=0;j<4;j++) poly(g,path.filter(q=>q[3]===j).map(q=>Q(q[0],q[1],q[2])),j%2?W_:RED,2.2);
    const q=path[s|0]; dot(g,Q(q[0],q[1],q[2]),5,'#fff'); return ['isothermal expansion at 500 K','adiabatic expansion','isothermal compression at 300 K','adiabatic compression'][q[3]]+' · efficiency 1 − 300/500 = 40%'; };''')
sp(n='12', slug='spirograph', name='The Spirograph', check='P.checkSpiro()',
   blurb='A toothed wheel rolling inside a ring traces a rosette that closes only after the wheel has gone round r/gcd(R, r) times, with R/gcd(R, r) lobes.',
   eli5="Put a little toothed wheel inside a big toothed ring, stick a pen through a hole in the little wheel, and roll it around the inside. The pen draws a beautiful flower pattern. How many petals? Count the teeth! If the ring has 96 teeth and the wheel has 36, the pattern has 8 petals and closes up after the wheel goes round 3 times. It's all about which numbers share factors.",
   grown="A wheel of radius r rolling inside a ring of radius R, pen at distance d from its centre, traces the hypotrochoid (R − r)e^{it} + d·e^{−i(R−r)t/r}. It closes after t = 2πr/gcd(R, r), and its distance from the centre peaks R/gcd(R, r) times: the lobes. The page proves closure, no earlier closure, and the lobe count for 96/36, 105/30, 100/64 and 84/48. The drawing cycles through them with the wheel shown rolling.",
   draw=PEN+r'''const sets=[[96,36],[105,30],[100,64],[84,48]]; let si=0, t=0, tt=0, trace=[];
  return k=>{ const [R,r]=sets[si], g0=P.gcd(R,r), T=2*Math.PI*r/g0; for(let s=0;s<6;s++){ tt+=T/1400; trace.push(P.hypo(tt,R,r,r*.7)); } if(tt>T+1){ tt=0; trace=[]; si=(si+1)%sets.length; } t+=.003;
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.3,1.15,10), sc=2.5/R, Q=p=>cam([p[0]*sc,p[1]*sc,0]);
    const ringP=[]; for(let i=0;i<=120;i++){ const a=i/120*2*Math.PI; ringP.push(Q([R*Math.cos(a),R*Math.sin(a)])); } poly(g,ringP,W_,1.4,true,.7);
    const cx=(R-r)*Math.cos(tt), cy=(R-r)*Math.sin(tt), wh=[]; for(let i=0;i<=60;i++){ const a=i/60*2*Math.PI; wh.push(Q([cx+r*Math.cos(a),cy+r*Math.sin(a)])); } poly(g,wh,CY,1,true,.6);
    poly(g,trace.map(Q),RED,1.3); const pen=Q(trace[trace.length-1]||[0,0]); dot(g,pen,4,'#fff'); ln(g,Q([cx,cy]),pen,CY,1,.6);
    return 'ring '+R+' / wheel '+r+' · gcd '+g0+' · '+(R/g0)+' lobes after '+(r/g0)+' turns'; };''')
sp(n='13', slug='slider-crank', name='The Slider-Crank', check='P.checkSlider()',
   blurb="An engine's heart: crank, rod and piston. The piston stops dead at the top and bottom, slams harder at the top than the bottom, and is fastest before the crank reaches 90°.",
   eli5="Inside a car engine, a piston slides up and down in a tube, and a rod connects it to a crank that goes round and round, a bit like your knee and foot on a bicycle pedal. The piston stops for a split second at the very top and the very bottom. Because the rod is a certain length, the piston turns around harder at the top than at the bottom, and it's fastest a little before the crank is halfway.",
   grown="Piston position x(θ) = r cos θ + √(l² − r² sin² θ) for crank radius r and rod length l (here l/r = 3.5, typical of road engines). Stroke = 2r between top dead centre (x = l + r) and bottom dead centre (x = l − r); velocity is zero at both; the acceleration magnitude at TDC is rω²(1 + r/l) and at BDC rω²(1 − r/l), the asymmetry that makes second-order vibration. Peak piston speed occurs at ≈ 75° of crank, before 90°. The page proves all of these numerically. The drawing shows the mechanism and the velocity curve.",
   draw=PEN+r'''let th=0, t=0; const sc=.62;
  return k=>{ th+=.045; t+=.003; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.35+Math.sin(t)*.15,.3,9), Q=(x,y,z=0)=>cam([y*sc*1.4-1.3,z,(x-2.5)*sc*1.4]);
    const C=[Math.cos(th),Math.sin(th)], x=P.piston(th); ln(g,Q(0,0),Q(C[0],C[1]),W_,3.5); ln(g,Q(C[0],C[1]),Q(x,0),W_,2.5); ring(g,Q(0,0),7); ring(g,Q(C[0],C[1]),4);
    const cr=[]; for(let i=0;i<=60;i++){ const a=i/60*2*Math.PI; cr.push(Q(Math.cos(a),Math.sin(a))); } poly(g,cr,CY,1,true,.6);
    for(const s of [-.42,.42]) ln(g,Q(2.4,s),Q(5,s),W_,1.6,.8); const pt=[Q(x-.25,-.4),Q(x+.35,-.4),Q(x+.35,.4),Q(x-.25,.4)]; g.fillStyle='rgba(255,107,94,.45)'; g.beginPath(); pt.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fill(); poly(g,pt,W_,1.4,true);
    const o=[k.w*.58,k.h*.82], w=k.w*.38, hh=k.h*.22, vv=a=>-(P.piston(a+1e-4)-P.piston(a-1e-4))/2e-4; const vs=[]; for(let i=0;i<=180;i++){ const a=i/180*Math.PI; vs.push([o[0]+i/180*w,o[1]-vv(a)/1.1*hh]); } ln(g,o,[o[0]+w,o[1]],FAINT,1); poly(g,vs,W_,1.4);
    const pk=o[0]+75.1/180*w; ln(g,[pk,o[1]],[pk,o[1]-hh],RED,1,.8); note(g,[pk+4,o[1]-hh+10],'peak 75°',RED); note(g,[o[0],o[1]+14],'piston speed, crank 0°→180°');
    const ph=((th%(2*Math.PI))+2*Math.PI)%(2*Math.PI); return 'crank '+(ph*180/Math.PI).toFixed(0)+'° · piston '+(x-2.5).toFixed(2)+' from BDC · l/r = 3.5'; };''')
sp(n='14', slug='general-arrangement', name='The General Arrangement', check='P.checkAll()',
   blurb='Sheet 14 is the assembly drawing of the other thirteen: each part is re-inspected in turn and stamped, and a planted perpetual-motion engine must be rejected before the sheet is signed.',
   eli5="In a factory, after all the parts are made, an inspector checks every single one before the machine gets built. This page is that inspector. It takes all thirteen machines from the other pages and re-checks each one, stamping it INSPECTED in turn. Then, to prove the inspector is awake, we sneak in a fake part: an engine that claims to be better than Carnot says is possible. The inspector has to catch it and stamp it REJECTED in red. Only then does the drawing get signed.",
   grown="Sheet 14 runs the thirteen self-checks of sheets 01–13 inside this page, in order, then a known-bad input: a Carnot engine whose work has been inflated by 5%, which sheet 11's check must reject because it beats the second-law limit. The parts are drawn as numbered balloons around an exploded assembly, each stamped as its check returns; the title block is signed only if all thirteen pass and the impostor is caught. This follows the house rule that a silent instrument needs a known-bad input that makes noise.",
   draw=PEN+r'''const names=['linkage','gears','chain','truss','column','Geneva','springs','wing','Hanoi','planetary','Carnot','spirograph','slider-crank']; let t=0, done=0; const res=P.lastAll||P.CHECKS.map(()=>({ok:true}));
  return k=>{ t+=.006; done=Math.min(14.5,done+.04); const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t*.3,1.0,10);
    const hub=cam([0,0,0]); ring(g,hub,26,W_,1.6); note(g,[hub[0]-22,hub[1]+4],done>=14?'SIGNED':'…',done>=14?'#fff':CY);
    for(let i=0;i<13;i++){ const a=i/13*2*Math.PI, p=cam([Math.cos(a)*2.5,Math.sin(a)*2.5,Math.sin(t*2+i)*.15]); ln(g,hub,p,FAINT,1); ring(g,p,16,W_,1.4); note(g,[p[0]-8,p[1]+4],String(i+1).padStart(2,'0'),'#fff');
      note(g,[p[0]+20,p[1]+4],names[i],CY); if(done>i+1){ g.save(); g.translate(p[0]+18,p[1]-14); g.rotate(-.2); g.strokeStyle=res[i].ok?'#9cf7b4':RED; g.lineWidth=1.4; g.strokeRect(-2,-11,74,15); g.fillStyle=g.strokeStyle; g.font='bold 10px "JetBrains Mono",monospace'; g.fillText(res[i].ok?'INSPECTED':'FAILED',2,0); g.restore(); } }
    if(done>14){ const p=cam([0,0,1.6]); g.save(); g.translate(p[0]-60,p[1]); g.rotate(-.12); g.strokeStyle=RED; g.lineWidth=2.2; g.strokeRect(-6,-22,150,30); g.fillStyle=RED; g.font='bold 15px "JetBrains Mono",monospace'; g.fillText('REJECTED',4,-2); g.font='10px "JetBrains Mono",monospace'; g.fillText('perpetual motion: +5% over Carnot',-2,22); g.restore(); }
    return Math.min(13,Math.floor(done))+' of 13 parts inspected'+(done>14?' · impostor rejected · sheet signed':''); };''')

PAGE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sheet __N__ · __TITLE__ · Mayhem</title><meta name="description" content="__BLURB_A__">
<style>
:root{--bp:#1d4f8f;--bp2:#163f74;--line:#eaf3ff;--cy:#9fd3ff;--red:#ff6b5e}
body{margin:0;min-height:100vh;font:16px/1.6 "JetBrains Mono",ui-monospace,Menlo,monospace;color:var(--line);background:var(--bp2)}
main{max-width:1000px;margin:3vh auto;padding:28px 32px;background:var(--bp);border:2px solid var(--line);outline:1px solid var(--line);outline-offset:-10px;
  background-image:linear-gradient(rgba(234,243,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(234,243,255,.07) 1px,transparent 1px),linear-gradient(rgba(234,243,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(234,243,255,.035) 1px,transparent 1px);background-size:100px 100px,100px 100px,20px 20px,20px 20px}
.hd{display:flex;justify-content:space-between;font-size:11px;letter-spacing:.25em;color:var(--cy);text-transform:uppercase}
h1{margin:.3em 0 .1em;font:700 clamp(26px,4.2vw,42px)/1.1 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.06em;text-transform:uppercase}
.lede{color:#dbe9ff}
.eli5{margin:18px 0;padding:16px 20px;border:2px dashed var(--line);background:rgba(234,243,255,.06);font:17px/1.6 Georgia,serif}
.eli5 h2{margin:0 0 6px;font:700 13px "JetBrains Mono",monospace;letter-spacing:.3em;text-transform:uppercase;color:var(--cy)}
canvas#sim{display:block;width:100%;aspect-ratio:3/2;border:1px solid var(--line);background:radial-gradient(circle at 50% 45%,#2a64ac,#1d4f8f 70%);background-image:linear-gradient(rgba(234,243,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(234,243,255,.08) 1px,transparent 1px),radial-gradient(circle at 50% 45%,#2a64ac,#1d4f8f 70%);background-size:25px 25px,25px 25px,auto}
#stat{font-size:12px;color:var(--cy);min-height:1.4em}
.t{display:inline-block;padding:0 7px;font:700 11px "JetBrains Mono",monospace;border:1px solid}.LIT{color:#9cf7b4;border-color:#9cf7b4}.AMBER{color:#ffd27a;border-color:#ffd27a}.WALL{color:var(--red);border-color:var(--red)}.MODEL{color:var(--cy);border-color:var(--cy)}
h3{font:700 13px "JetBrains Mono",monospace;letter-spacing:.25em;text-transform:uppercase;color:var(--cy);border-top:1px solid rgba(234,243,255,.4);padding-top:12px}
.tb{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;border:1px solid var(--line);margin-top:18px;font-size:11px}
.tb div{border:1px solid rgba(234,243,255,.5);padding:6px 8px}.tb b{display:block;font-size:9px;letter-spacing:.2em;color:var(--cy)}
code{word-break:break-all;font-size:10px;color:#cfe3ff}a{color:#ffd27a}
table.bom{width:100%;border-collapse:collapse;font-size:12px}table.bom td,table.bom th{border:1px solid rgba(234,243,255,.4);padding:4px 6px;text-align:left}
body.thumb{background:#1d4f8f}body.thumb main{margin:0;padding:0;max-width:none;border:0;outline:0;background:none}body.thumb main>*:not(canvas){display:none}body.thumb canvas#sim{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style></head><body><main>
<div class="hd"><span>Sheet __N__ of 14</span><span><span class="t MODEL">MODEL</span> drawing office of Mayhem · keeper ERIS</span></div>
<h1>__TITLE__</h1>
<p class="lede">__BLURB_H__</p>
<div class="eli5"><h2>Note 1 · Explain it like I'm five</h2>__ELI5__</div>
<canvas id="sim" aria-label="__TITLE__, live"></canvas>
<p id="stat"></p>
<p id="proof">checking…</p>
<h3>Specification</h3><p>__GROWN__</p>
__EXTRA__
<p><span class="t LIT">LIT</span> the engineering, proved on load (above). <span class="t MODEL">MODEL</span> the blueprint style, title block and camera are ornament.</p>
<div class="tb"><div><b>TITLE</b>__TITLE__</div><div><b>DWG NO.</b>MHM-__N__</div><div><b>DRAWN</b>ERIS</div><div><b>CHECKED</b><span id="chk">—</span></div></div>
<p><small>seal <code>__SEAL__</code> = sha256(name|slug|blurb) · <a href="../../index.html">back to Mayhem</a></small></p>
</main>
<script>
__LIB__
const NAME=__NAME_J__,SLUG=__SLUG_J__,BLURB=__BLURB_J__,SEAL="__SEAL__";
(async()=>{ 'use strict'; const P=PRINTS_LIB, p=document.getElementById('proof'), thumb=/[?&]thumb=1/.test(location.search); if(thumb) document.body.classList.add('thumb');
  try{ const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(NAME+'|'+SLUG+'|'+BLURB)); const h=[...new Uint8Array(b)].map(v=>v.toString(16).padStart(2,'0')).join(''); if(h!==SEAL) throw Error('seal mismatch');
    p.innerHTML='<span class="t LIT">LIT</span> self-check passed: seal recomputed; '+String(__CHECK__).replace(/[<&]/g,''); document.getElementById('chk').textContent='LIT on load'; }
  catch(e){ p.innerHTML='<span class="t WALL">FAIL</span> '+String(e.message).replace(/[<&]/g,''); document.getElementById('chk').textContent='FAILED'; throw e; }
  const V3=(k,yaw,pitch,dist)=>{ const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch), sc=Math.min(k.w,k.h)/7;
    return v=>{ const x=v[0]*cy-v[1]*sy, y0=v[0]*sy+v[1]*cy, y=y0*cp-v[2]*sp, z=y0*sp+v[2]*cp, f=dist/(dist+y); return [k.w/2+x*sc*f, k.h/2-z*sc*f, y, f]; }; };
  const c=document.getElementById('sim'), st=document.getElementById('stat'), k={c,g:c.getContext('2d'),w:0,h:0};
  function size(){ const d=Math.min(2,devicePixelRatio||1); k.w=c.clientWidth||600; k.h=c.clientHeight||400; c.width=Math.round(k.w*d); c.height=Math.round(k.h*d); k.g.setTransform(d,0,0,d,0,0); } size(); addEventListener('resize',size);
  const frame=(function(){ __DRAW__ }).call({});
  const slow=matchMedia('(prefers-reduced-motion: reduce)').matches; let f=0;
  (function L(){ requestAnimationFrame(L); if(document.hidden||(slow&&(++f%4))) return; const s=frame(k); if(s&&!thumb) st.textContent=s; })();
})();
</script></body></html>
'''
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/prints/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
bom = '<h3>Parts list</h3><table class="bom"><tr><th>Item</th><th>Part</th><th>Dwg</th></tr>' + ''.join(f'<tr><td>{o["n"]}</td><td><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></td><td>MHM-{o["n"]}</td></tr>' for o in out[:13]) + '</table>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': bom if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check']}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__LIB__', LIB).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/prints', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/prints.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']} {o['slug']:22} {o['seal'][:12]}")
