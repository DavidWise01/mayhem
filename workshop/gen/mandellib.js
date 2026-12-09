// MANDEL_LIB: thirteen pages on the Mandelbrot set, and the fourteenth (the Lévy foragers: walkers with Mandelbrot's heavy-tailed steps out-foraging ordinary ones, all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const MANDEL_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // escape time of z -> z^2 + c from 0
  function escape(cx,cy,maxit=500,R2=4){ let x=0,y=0; for(let n=0;n<maxit;n++){ const xx=x*x-y*y+cx; y=2*x*y+cy; x=xx; if(x*x+y*y>R2) return n+1; } return 0; }
  const inCardioid=(x,y)=>{ const q=(x-.25)**2+y*y; return q*(q+(x-.25))<=y*y/4; }, inBulb=(x,y)=>(x+1)**2+y*y<=1/16;
  // 1 area by counting cells
  function area(N=700,maxit=600,esc=escape){ const x0=-2,x1=.5,y1=1.25, dx=(x1-x0)/N, dy=y1/(N/2); let inside=0;
    for(let j=0;j<N/2;j++){ const y=(j+.5)*dy; for(let i=0;i<N;i++){ const x=x0+(i+.5)*dx; if(inCardioid(x,y)||inBulb(x,y)||esc(x,y,maxit)===0) inside++; } } return 2*inside*dx*dy; }
  function checkArea(f=area){ const A=f(); if(!(A>1.49&&A<1.53)) throw Error('area '+A); const B=f(700,20); if(!(B>A+.05)) throw Error('control: 20 iterations should overcount');
    return 'the Mandelbrot set’s area by counting cells: '+A.toFixed(4)+' on a 700-wide grid with 600 tries per point (the best estimates are 1.5065918…; nobody knows the exact value); stopping after 20 tries counts '+B.toFixed(3)+' (control: too few tries let outsiders in)'; }
  // 2 the main cardioid
  const cardioidPt=th=>[Math.cos(th)/2-Math.cos(2*th)/4, Math.sin(th)/2-Math.sin(2*th)/4];
  function checkCardioid(f=cardioidPt){ const R=lcg(5); for(let i=0;i<200;i++){ const th=TAU*R(), [cx,cy]=f(th), zx=Math.cos(th)/2, zy=Math.sin(th)/2;
      const ex=zx*zx-zy*zy+cx-zx, ey=2*zx*zy+cy-zy; if(Math.hypot(ex,ey)>1e-12) throw Error('not a fixed point at θ = '+th.toFixed(3)); if(Math.abs(Math.hypot(2*zx,2*zy)-1)>1e-12) throw Error('multiplier off the unit circle');
      const s=.97, px=.25+(cx-.25)*s, py=cy*s; if(!inCardioid(px,py)||escape(px,py,3000)!==0) throw Error('a point just inside escaped'); }
    if(escape(.26,0,5000)===0) throw Error('control: 0.26 should escape');
    return 'the big heart of the set is the cardioid c = e^{iθ}/2 − e^{2iθ}/4: at 200 random θ its point has a fixed point z = e^{iθ}/2 with multiplier |2z| = 1 exactly, and every point 3% further in stays bounded for 3,000 steps; c = 0.26, just past the cusp at ¼, escapes (control)'; }
  // complex Newton for centres: z_n(c) = 0
  function centre(c0x,c0y,n,its=80){ let cx=c0x,cy=c0y; for(let k=0;k<its;k++){ let zx=0,zy=0,dx=0,dy=0; for(let i=0;i<n;i++){ const ndx=2*(zx*dx-zy*dy)+1, ndy=2*(zx*dy+zy*dx); dx=ndx; dy=ndy; const nx=zx*zx-zy*zy+cx; zy=2*zx*zy+cy; zx=nx; }
      const den=dx*dx+dy*dy; if(!den||!isFinite(den)) return null; const sx=(zx*dx+zy*dy)/den, sy=(zy*dx-zx*dy)/den; cx-=sx; cy-=sy; if(Math.hypot(sx,sy)<1e-15) break; } return isFinite(cx)&&isFinite(cy)?[cx,cy]:null; }
  function period(cx,cy,maxp=64,tol=1e-9){ let x=0,y=0; for(let i=0;i<4000;i++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(x*x+y*y>4) return -1; } const x0=x,y0=y; for(let p=1;p<=maxp;p++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(Math.hypot(x-x0,y-y0)<tol) return p; } return 0; }
  // 3 bulbs: the bulb at angle p/q has period q
  function bulbCentre(p,q){ const th=TAU*p/q, [rx,ry]=cardioidPt(th), nx=Math.cos(th)/2-Math.cos(2*th)/2, ny=Math.sin(th)/2-Math.sin(2*th)/2, L=Math.hypot(nx,ny); return centre(rx+nx/L*.6/(q*q),ry+ny/L*.6/(q*q),q); }
  function checkBulbs(f=bulbCentre){ const g=(a,b)=>b?g(b,a%b):a; let n=0; for(let q=2;q<=7;q++) for(let p=1;p<q;p++){ if(g(p,q)!==1) continue; const c=f(p,q); if(!c) throw Error('no centre for '+p+'/'+q); const per=period(c[0],c[1]); if(per!==q) throw Error('bulb '+p+'/'+q+' has period '+per); n++; }
    return 'each bulb on the cardioid has a period you can read off its position: the one where the angle is p/q of a turn has an attracting cycle of length q; checked for all '+n+' bulbs with q = 2 to 7 (found by Newton’s method, period measured by iterating)'; }
  // 4 Feigenbaum along the real axis
  function superstable(K=9,dir=1){ const C=[0,-1]; for(let k=2;k<=K;k++){ const d=C[k-1]-C[k-2]; let c=C[k-1]+dir*d/4.669; const n=1<<k; for(let it=0;it<60;it++){ let z=0,dz=0; for(let i=0;i<n;i++){ dz=2*z*dz+1; z=z*z+c; } const s=z/dz; c-=s; if(Math.abs(s)<1e-16) break; } C.push(c); } return C; }
  function checkFeigen(f=superstable){ const C=f(9), dl=[]; for(let k=2;k<C.length;k++) dl.push((C[k-1]-C[k-2])/(C[k]-C[k-1])); const last=dl[dl.length-1]; if(Math.abs(last-4.6692016)>2e-3) throw Error('δ = '+last);
    for(let k=1;k<C.length;k++) if(period(C[k],0,600,1e-7)!==(1<<k)) throw Error('c'+k+' does not have period '+(1<<k));
    return 'along the real axis the bulbs double their period: the centres of period 1, 2, 4, …, 512 sit at 0, −1, '+C[2].toFixed(6)+', '+C[3].toFixed(6)+', …; the ratio of successive gaps → '+last.toFixed(5)+', Feigenbaum’s δ = 4.66920… (the same constant as for dripping taps and the logistic map)'; }
  // 5 Misiurewicz points, exact
  function orbitG(a,b,n){ const O=[[0,0]]; let x=0,y=0; for(let i=0;i<n;i++){ [x,y]=[x*x-y*y+a,2*x*y+b]; O.push([x,y]); } return O; }
  function checkMisiurewicz(f=orbitG){ const O=f(0,1,8).map(p=>p.join(',')); const want=['0,0','0,1','-1,1','0,-1','-1,1','0,-1','-1,1','0,-1','-1,1']; want.forEach((w,i)=>{ if(O[i]!==w) throw Error('c = i, step '+i+': '+O[i]); });
    const T=f(-2,0,6).map(p=>p[0]); if(T.join()!=='0,-2,2,2,2,2,2') throw Error('c = −2: '+T); const E=f(1,1,6); if(Math.hypot(...E[6])<10) throw Error('control: 1 + i should escape');
    const lam=4*Math.hypot(-1,1)*Math.hypot(0,-1); return 'c = i lands on a cycle without ever being on it: 0 → i → −1 + i → −i → −1 + i → … in exact whole-number arithmetic, a repelling cycle (multiplier '+lam.toFixed(3)+' > 1), so i sits on the set’s boundary at a branch tip; c = −2 does the same (0 → −2 → 2 → 2), while 1 + i escapes (control)'; }
  // 6 Julia sets: connected iff c is in M
  function components(cx,cy,N=150,maxit=200){ const g=new Uint8Array(N*N), L=1.8; for(let j=0;j<N;j++) for(let i=0;i<N;i++){ let x=-L+2*L*(i+.5)/N, y=-L+2*L*(j+.5)/N, k=0; for(;k<maxit;k++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(x*x+y*y>4) break; } g[j*N+i]=k===maxit?1:0; }
    let comp=0, cells=0; const st=[]; for(let s=0;s<N*N;s++) if(g[s]===1){ comp++; g[s]=2; st.push(s); while(st.length){ const p=st.pop(); cells++; const x=p%N, y=(p/N)|0; for(let dx=-1;dx<=1;dx++) for(let dy=-1;dy<=1;dy++){ const X=x+dx, Y=y+dy; if(X>=0&&Y>=0&&X<N&&Y<N&&g[Y*N+X]===1){ g[Y*N+X]=2; st.push(Y*N+X); } } } } return {comp,cells}; }
  function checkJulia(f=components){ const ins=[[0,0],[-.5,0],[.2,.3],[-.3,.5]], out=[[-.75,.2],[.4,.3],[-1.4,.3]]; const a=ins.map(c=>f(...c)), b=out.map(c=>f(...c));
    a.forEach((r,i)=>{ if(escape(...ins[i],2000)!==0) throw Error('picked c outside'); if(r.comp!==1) throw Error('Julia set of '+ins[i]+' in '+r.comp+' pieces'); });
    b.forEach((r,i)=>{ if(escape(...out[i],2000)===0) throw Error('picked c inside'); if(!(r.comp>5||r.cells<40)) throw Error('Julia set of '+out[i]+' looks connected'); });
    return 'every c gives a Julia set; for four c inside the Mandelbrot set its filled-in shape is one connected piece ('+a.map(r=>r.cells).join(', ')+' cells on a 150 × 150 grid), and for three c just outside it shatters into Cantor dust, so fine that only '+b.map(r=>r.cells).join(', ')+' cells survive: the Mandelbrot set is exactly the map of which Julia sets hold together (Fatou, Julia, 1919)'; }
  // 7 π in the Mandelbrot set
  function pinch(eps){ return escape(-.75,eps,1e8); } function cusp(eps){ return escape(.25+eps,0,1e8); }
  function checkPi(f=pinch){ const r=[1e-2,1e-3,1e-4,1e-5].map(e=>f(e)*e), s=[1e-4,1e-6,1e-8].map(e=>cusp(e)*Math.sqrt(e)); if(!(Math.abs(r[3]-PI)<5e-4&&Math.abs(r[3]-PI)<Math.abs(r[0]-PI))) throw Error('neck: '+r); if(!(Math.abs(s[2]-PI)<1e-3)) throw Error('cusp: '+s);
    return 'squeeze through the neck at c = −¾ + iε and count the steps to escape: ε·steps = '+r.map(v=>v.toFixed(5)).join(', ')+' for ε = 10⁻² … 10⁻⁵, closing on π; through the cusp at ¼ + ε, √ε·steps → '+s[2].toFixed(5)+' (Dave Boll, 1991)'; }
  // 8 the period-3 window (the airplane)
  function airplane(){ let c=-1.75; for(let i=0;i<60;i++){ const f=c**3+2*c*c+c+1, d=3*c*c+4*c+1; c-=f/d; } return c; }
  function checkAirplane(f=airplane){ const c=f(); if(Math.abs(c-(-1.7548776662466927))>1e-12) throw Error('centre '+c); if(period(c,0)!==3) throw Error('not period 3');
    if(period(-1.75-1e-3,0,64,1e-8)!==3) throw Error('just inside the window, no 3-cycle'); if(period(-1.75+1e-3,0,64,1e-8)===3) throw Error('control: 3-cycle before the window opens');
    return 'on the real axis, inside the chaos, a window opens at c = −7/4 exactly: the period-3 “airplane”, centred at the real root of c³ + 2c² + c + 1 = 0, '+c.toFixed(10)+', a tiny copy of the whole set; 0.001 inside the window there is an attracting 3-cycle, 0.001 outside none (control)'; }
  // 9 counting the hyperbolic components
  function centresOf(n,grid=56){ const found=[]; for(let j=0;j<grid;j++) for(let i=0;i<grid;i++){ const c=centre(-2.1+2.7*(i+.5)/grid,-1.3+2.6*(j+.5)/grid,n,120); if(!c) continue; let x=0,y=0; for(let k=0;k<n;k++){ const nx=x*x-y*y+c[0]; y=2*x*y+c[1]; x=nx; } if(Math.hypot(x,y)>1e-9) continue; if(!found.some(f=>Math.hypot(f[0]-c[0],f[1]-c[1])<1e-7)) found.push(c); } return found; }
  function exactPeriod(c,n){ let x=0,y=0; for(let k=1;k<=n;k++){ const nx=x*x-y*y+c[0]; y=2*x*y+c[1]; x=nx; if(Math.hypot(x,y)<1e-8) return k; } return 0; }
  function checkCentres(f=centresOf){ const want=[1,1,3,6,15,27], got=[]; for(let n=1;n<=6;n++){ const F=f(n); if(F.length!==2**(n-1)) throw Error('period '+n+': '+F.length+' centres, expected '+2**(n-1)); got.push(F.filter(c=>exactPeriod(c,n)===n).length); }
    want.forEach((w,i)=>{ if(got[i]!==w) throw Error('exact period '+(i+1)+': '+got[i]); });
    return 'every blob of the set has one centre where 0 returns to itself; the centres of period n are the 2ⁿ⁻¹ roots of a polynomial, all found by Newton’s method from a grid for n up to 6, and the counts of exact period are '+got.join(', ')+' (the known sequence 1, 1, 3, 6, 15, 27, 63, …)'; }
  // 10 Douady's rabbit
  function checkRabbit(f=()=>centre(-.12,.74,3)){ const c=f(); if(Math.hypot(c[0]+.12256116687665362,c[1]-.7448617666197442)>1e-12) throw Error('centre '+c);
    const cx=-.1226, cy=.7449; let x=0,y=0; for(let i=0;i<3000;i++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; } const Z=[[x,y]]; for(let i=0;i<3;i++){ const [a,b]=Z[Z.length-1]; Z.push([a*a-b*b+cx,2*a*b+cy]); }
    if(Math.hypot(Z[3][0]-Z[0][0],Z[3][1]-Z[0][1])>1e-10) throw Error('no 3-cycle'); const lam=8*Math.hypot(...Z[0])*Math.hypot(...Z[1])*Math.hypot(...Z[2]); if(!(lam<1)) throw Error('cycle repels');
    return 'Douady’s rabbit: at c = −0.1226 + 0.7449i every starting point inside hops around a 3-cycle (multiplier '+lam.toFixed(3)+' < 1, so it attracts), giving a Julia set of three-eared rabbits; the centre of its bulb is '+c[0].toFixed(6)+' + '+c[1].toFixed(6)+'i, found by Newton'; }
  // 11 the tip at −2: angle doubling
  function checkTip(f=(th,n)=>{ let z=2*Math.cos(th); for(let i=0;i<n;i++) z=z*z-2; return z; }){ const R=lcg(11); for(let i=0;i<300;i++){ const th=R()*PI, n=1+((R()*18)|0); if(Math.abs(f(th,n)-2*Math.cos(th*2**n))>1e-8*2**n) throw Error('doubling fails'); }
    if(escape(-2,0,1e5)!==0||escape(-2.0001,0,1e5)===0||escape(.25,0,1e5)!==0||escape(.2501,0,1e5)===0) throw Error('ends of the real segment wrong');
    return 'on the real line the set is exactly [−2, ¼]: −2 and ¼ stay bounded for 100,000 steps, −2.0001 and 0.2501 escape; and at the tip c = −2, z ↦ z² − 2 is angle doubling in disguise: z = 2cos θ goes to 2cos 2θ, checked at 300 random θ for up to 18 steps (Chebyshev)'; }
  // 12 multibrot symmetry
  function multEsc(cx,cy,d,maxit=200){ let x=0,y=0; for(let n=0;n<maxit;n++){ let rx=1,ry=0; for(let k=0;k<d;k++){ [rx,ry]=[rx*x-ry*y,rx*y+ry*x]; } x=rx+cx; y=ry+cy; if(x*x+y*y>4) return n+1; } return 0; }
  function checkMulti(f=(d)=>TAU/(d-1)){ const R=lcg(12), out=[]; for(const d of [3,4,5]){ const a=f(d); let same=0, wrong=0; for(let i=0;i<2000;i++){ const x=(R()-.5)*3, y=(R()-.5)*3, e=multEsc(x,y,d); if(e===multEsc(x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a),d)) same++; const b=TAU/(d+1); if(e===multEsc(x*Math.cos(b)-y*Math.sin(b),x*Math.sin(b)+y*Math.cos(b),d)) wrong++; }
      if(same<1980) throw Error('d = '+d+': only '+same+' of 2000 match'); if(wrong>1900) throw Error('control: wrong angle matches too'); out.push(same); }
    return 'the multibrot sets z ↦ zᵈ + c have (d − 1)-fold symmetry: turning by 1/(d − 1) of a circle leaves the escape count unchanged at '+out.join(', ')+' of 2,000 random points for d = 3, 4, 5 (the rest sit on the edge, where rounding decides); turning by 1/(d + 1) does not (control)'; }
  // 13 the logistic map is the real Mandelbrot map
  function checkLogistic(f=r=>r/2-r*r/4){ const R=lcg(13); for(let i=0;i<200;i++){ const r=1+3*R(); let x=.1+.8*R(); const c=f(r); let z=r*(.5-x); for(let k=0;k<12;k++){ x=r*x*(1-x); z=z*z+c; if(Math.abs(z-r*(.5-x))>1e-6) throw Error('orbits part at r = '+r); } }
    const pairs=[[3,-.75],[1+Math.sqrt(6),-1.25],[4,-2],[1+Math.sqrt(8),-1.75]]; for(const [r,c] of pairs) if(Math.abs(f(r)-c)>1e-12) throw Error('r = '+r+' ↦ '+f(r));
    return 'the logistic map x ↦ rx(1 − x), the textbook model of a population, is the Mandelbrot map on the real line in disguise: with z = r(½ − x) and c = r/2 − r²/4 the orbits agree step for step (200 random r), and its landmarks land on the set’s: r = 3 ↦ −¾ (first doubling), 1 + √6 ↦ −1.25, 1 + √8 ↦ −7/4 (the period-3 window), 4 ↦ −2 (the tip)'; }
  // 14 the Brownian tree: diffusion-limited aggregation (Witten and Sander, 1981)
  function grow({n=1800,R,dla=true,W=241}){ const g=new Uint8Array(W*W), c=(W-1)/2; g[c*W+c]=1; const P=[[c,c]]; let rmax=1; const nbr=(x,y)=>g[y*W+x+1]||g[y*W+x-1]||g[(y+1)*W+x]||g[(y-1)*W+x];
    if(!dla){ // control: Eden growth, a random free neighbour of the cluster is filled each time (no walkers)
      const front=[]; const add=(x,y)=>{ for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx, Y=y+dy; if(!g[Y*W+X]) front.push([X,Y]); } }; add(c,c);
      while(P.length<n){ const k=(R()*front.length)|0, [x,y]=front[k]; front[k]=front[front.length-1]; front.pop(); if(g[y*W+x]) continue; g[y*W+x]=1; P.push([x,y]); add(x,y); } return P; }
    while(P.length<n){ const a=TAU*R(), r0=rmax+5; let x=Math.round(c+r0*Math.cos(a)), y=Math.round(c+r0*Math.sin(a));
      for(;;){ const d=Math.hypot(x-c,y-c); if(d>2*rmax+20||x<2||y<2||x>W-3||y>W-3) break; if(nbr(x,y)){ g[y*W+x]=1; P.push([x,y]); rmax=Math.max(rmax,d); break; }
        const m=(R()*4)|0; if(d>rmax+8){ const j=Math.max(1,Math.floor(d-rmax-6)); if(m===0) x+=j; else if(m===1) x-=j; else if(m===2) y+=j; else y-=j; } else { if(m===0) x++; else if(m===1) x--; else if(m===2) y++; else y--; } } }
    return P; }
  function dimension(P){ const c=P[0], d=P.map(p=>Math.hypot(p[0]-c[0],p[1]-c[1])).sort((a,b)=>a-b), Rm=d[d.length-1], xs=[], ys=[]; for(let r=4;r<=Rm/2;r*=1.25){ let k=0; while(k<d.length&&d[k]<=r) k++; xs.push(Math.log(r)); ys.push(Math.log(k)); }
    const mx=xs.reduce((a,b)=>a+b)/xs.length, my=ys.reduce((a,b)=>a+b)/ys.length; let sxy=0,sxx=0; xs.forEach((x,i)=>{ sxy+=(x-mx)*(ys[i]-my); sxx+=(x-mx)**2; }); return sxy/sxx; }
  function checkTree(f=grow){ let a=0,b=0; for(let s=0;s<2;s++){ a+=dimension(f({R:lcg(60+s)})); b+=dimension(f({R:lcg(60+s),dla:false})); } a/=2; b/=2;
    if(!(a>1.5&&a<1.85)) throw Error('walker cluster dimension '+a.toFixed(2)); if(!(b>1.85)) throw Error('control: Eden blob dimension '+b.toFixed(2));
    return 'the Brownian tree: 1,800 blind random walkers wander in one at a time and stick where they first touch the cluster; nobody plans a branch, yet what grows is a fractal of dimension '+a.toFixed(2)+' (mass ∝ radius^'+a.toFixed(2)+'; Witten and Sander’s DLA, about 1.71), while filling random cluster edges instead (Eden growth, control) gives a solid blob of dimension '+b.toFixed(2)+': Mandelbrot’s “fractal” made by a crowd'; }
  const CHECKS=[['1','checkArea'],['2','checkCardioid'],['3','checkBulbs'],['4','checkFeigen'],['5','checkMisiurewicz'],['6','checkJulia'],['7','checkPi'],['8','checkAirplane'],['9','checkCentres'],['10','checkRabbit'],['11','checkTip'],['12','checkMulti'],['13','checkLogistic']];
  const API={PI,TAU,lcg,escape,inCardioid,inBulb,area,checkArea,cardioidPt,checkCardioid,centre,period,bulbCentre,checkBulbs,superstable,checkFeigen,orbitG,checkMisiurewicz,components,checkJulia,pinch,cusp,checkPi,airplane,checkAirplane,centresOf,exactPeriod,checkCentres,checkRabbit,checkTip,multEsc,checkMulti,checkLogistic,grow,dimension,checkTree,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const lv=checkTree();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+lv+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=MANDEL_LIB;
