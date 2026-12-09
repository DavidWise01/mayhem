// ANCIENTC_LIB: the ancients, third thirteen: slots every 90 years from 360 BCE to 720 CE (no year 0: the slot after 90 BCE is 1 BCE / 1 CE).
// −360 Eudoxus (c. 370) · −270 Aristarchus (c. 280) · −180 Hipparchus (c. 150) · −90 the Antikythera maker (c. 100 BCE, unnamed) · 0 Liu Xin (9 CE) · 90 Menelaus (98) · 180 Ptolemy (c. 150) · 270 Liu Hui (263) · 360 Theon (364) · 450 Hypatia (d. 415) · 540 Aryabhata (499) · 630 Brahmagupta (628) · 720 Bede (725).
// The fourteenth: the Ising model, order from neighbours agreeing, against a lattice too hot to agree; a blind colony rejected; the cumulative ledger.
const ANCIENTC_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const D2R=Math.PI/180;
  const Rz=t=>[[Math.cos(t),-Math.sin(t),0],[Math.sin(t),Math.cos(t),0],[0,0,1]], Rx=t=>[[1,0,0],[0,Math.cos(t),-Math.sin(t)],[0,Math.sin(t),Math.cos(t)]];
  const mv=(M,v)=>M.map(r=>r[0]*v[0]+r[1]*v[1]+r[2]*v[2]);

  // −360 · Eudoxus: two nested spheres turning opposite ways about axes tilted by i carry a point round a figure-eight, the hippopede; add the mean motion and a planet can go backwards
  function hippo(t,i,opp=true){ return mv(Rz(t),mv(Rx(i),mv(Rz(opp?-t:t),[1,0,0]))); }
  function eudoxus(i,opp=true,syn=378.09,sid=10759.22,N=4000){ let maxLon=0, maxLat=0; const lam=[]; for(let k=0;k<=N;k++){ const t=k/N*2*Math.PI, p=hippo(t,i,opp), lon=Math.asin(Math.max(-1,Math.min(1,p[2]))), lat=Math.atan2(p[1],p[0]); /* the third sphere's axis lies in the ecliptic, so its pole direction (z here) runs along the ecliptic */ maxLon=Math.max(maxLon,Math.abs(lon)); maxLat=Math.max(maxLat,Math.abs(lat)); lam.push(lon+2*Math.PI*(k/N)*syn/sid); }
    let back=0, run=0; for(let k=1;k<lam.length;k++){ let d=lam[k]-lam[k-1]; if(d<0){ run+=-d; back=Math.max(back,run); } else run=0; } return {maxLon,maxLat,back}; }
  function checkEudoxus(opp=true){ const i=6*D2R, e=eudoxus(i,opp);
    if(!(e.maxLat<i&&e.back>0)) throw Error('the point swings '+(e.maxLat/D2R).toFixed(1)+'° off the ecliptic'+(e.back>0?'':' and never runs backward')+': no figure-eight');
    return 'Eudoxus of Cnidus (c. 370 BCE): two spheres, the inner axis tilted 6° to the outer, turning at the same rate in opposite directions, carry a point round a figure-eight (the hippopede) '+(2*e.maxLon/D2R).toFixed(2)+'° long along the ecliptic (2i) and '+(2*e.maxLat/D2R).toFixed(3)+'° wide (about i²/2); riding that on Saturn’s slow mean motion (one figure-eight per 378-day synodic period, one circuit per 29.46 years), the longitude runs backward by '+(e.back/D2R).toFixed(2)+'° each time (the swing outruns the mean motion when i > 378/10,759 rad, about 2°): retrograde motion from circles alone, the first mathematical model of the planets'; }

  // −270 · Aristarchus: at half moon, the Sun–Moon–Earth angle is a right angle; he judged the Moon–Earth–Sun angle 87°, so the Sun is 19 times farther than the Moon
  function checkAristarchus(fn='cos'){ const f=fn==='cos'?Math.cos:Math.sin, r87=1/f(87*D2R), true_=1/f(89.853*D2R), actual=149.6e6/384400;
    if(!(r87>18&&r87<20)) throw Error('an angle of 87° puts the Sun '+r87.toFixed(2)+' times the Moon’s distance, outside Aristarchus’s 18 to 20');
    return 'Aristarchus of Samos (c. 280 BCE): at the moment the Moon is exactly half lit, Sun, Moon and Earth make a right angle at the Moon, so the Sun’s distance over the Moon’s is 1/cos of the angle between them seen from Earth; he judged 87°, giving '+r87.toFixed(2)+' (he proved it lies between 18 and 20); the true angle, 89.853°, gives '+true_.toFixed(0)+' (actual mean distances '+actual.toFixed(0)+'): a sound method whose answer hangs on a fraction of a degree no one could then measure'; }

  // −180 · Hipparchus: the first chord table: a circle of 21,600 minutes round has radius 3,438 minutes; chords by halving
  function chordTable(R){ const T={60:R,90:R*Math.SQRT2}; const half=c=>Math.sqrt(2*R*R-R*Math.sqrt(4*R*R-c*c)); let a=60,c=R; while(a>7.5){ c=half(c); a/=2; T[a]=c; } a=90; c=T[90]; while(a>11.25){ c=half(c); a/=2; T[a]=c; } return T; }
  function checkHipparchus(pi=Math.PI){ const R=Math.round(21600/(2*pi)), T=chordTable(R); let worst=0; for(const [a,c] of Object.entries(T)) worst=Math.max(worst,Math.abs(c-2*R*Math.sin(+a/2*D2R))); const prec=1.3969, cyc=36000/prec;
    if(!(R===3438&&worst<1e-9)) throw Error('a circle of 21,600′ comes out with radius '+R+'′, not 3,438′');
    return 'Hipparchus of Nicaea (c. 150 BCE): measuring the radius in the same minutes of arc as the circle (21,600 round) gives R = 21600/2π = '+(21600/(2*Math.PI)).toFixed(2)+' → '+R+'′; chords of 60° (= R) and 90° (= R√2), halved again and again by crd(θ/2) = √(2R² − R√(4R² − crd²θ)), fill a table from 7.5° that matches 2R sin(θ/2) to '+worst.toExponential(0)+'; he also found the equinoxes creep along the stars, by at least 1° a century (true '+prec+'°, a full turn in '+Math.round(cyc).toLocaleString('en')+' years)'; }

  // −90 · the Antikythera maker: bronze gears whose tooth counts multiply to the Moon's 254 turns in 19 years
  const gcdB=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; };
  function checkAntikythera(teeth=127){ const num=64*48*teeth, den=38*24*32, g=gcdB(num,den), metonic=235*29.530589-19*365.2422;
    if(!(num/g===254&&den/g===19)) throw Error('the lunar train turns '+(num/g)+'/'+(den/g)+', not 254 times in 19 years');
    return 'the Antikythera maker (bronze gearwork from a shipwreck, c. 100 BCE; the maker is not known): in the reconstructed lunar train the year wheel drives the Moon pointer through 64/38 × 48/24 × '+teeth+'/32 = '+num+'/'+den+' = 254/19 exactly: 254 star-turns of the Moon in 19 years, with 127 (half of 254, a prime) cut as its own gear; 19 years hold 235 lunar months to within '+metonic.toFixed(2)+' days (the Metonic cycle on its back dial, with the 223-month saros beside it)'; }

  // 0 · Liu Xin: Wang Mang's standard measure (9 CE): a circle round a 10-cun square, widened by 9 li 5 hao, of area 162 square cun: π ≈ 3.1547
  function checkLiuXin(widen=0.095){ const d=10*Math.SQRT2+2*widen, pi=162/Math.pow(d/2,2);
    if(!(Math.abs(pi-3.1547)<0.0005)) throw Error('the measure implies π = '+pi.toFixed(4)+', not Liu Xin’s 3.1547');
    return 'Liu Xin (c. 50 BCE – 23 CE; the standard bronze measure of Wang Mang, 9 CE): the circular mouth is drawn round a square of side 10 cun, widened by 9 li 5 hao (0.095 cun) each side, and its area is stated as 162 square cun; diameter '+d.toFixed(4)+' cun, so π = 162/r² = '+pi.toFixed(4)+', '+((pi/Math.PI-1)*100).toFixed(2)+'% high, the first value in China better than 3 (slot 1 BCE / 1 CE: there is no year 0)'; }

  // 90 · Menelaus: a line across a triangle cuts its sides in ratios whose product is 1, flat or on the sphere
  function checkMenelaus(order='right'){ const r=lcg(7); let wf=0, ws=0;
    for(let k=0;k<2000;k++){ const P=()=>[r()*4-2,r()*4-2]; const A=P(),B=P(),C=P(), L0=P(), L1=P(); const X=(p,q)=>{ const dx=q[0]-p[0], dy=q[1]-p[1], ex=L1[0]-L0[0], ey=L1[1]-L0[1], den=dx*ey-dy*ex; const t=((L0[0]-p[0])*ey-(L0[1]-p[1])*ex)/den; return [p[0]+t*dx,p[1]+t*dy]; }; const d=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1]);
      const F=X(A,B), D=X(B,C), E=X(C,A); const prod=order==='right'?d(A,F)/d(F,B)*d(B,D)/d(D,C)*d(C,E)/d(E,A):d(A,F)/d(F,B)*d(B,D)/d(D,C)*d(E,A)/d(C,E); if(isFinite(prod)&&prod<1e6&&prod>1e-6) wf=Math.max(wf,Math.abs(Math.log(prod))); }
    for(let k=0;k<2000;k++){ const U=()=>{ const v=[r()-.5,r()-.5,r()-.5], n=Math.hypot(...v); return v.map(x=>x/n); }; const cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], dt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2], nz=v=>{ const n=Math.hypot(...v); return v.map(x=>x/n); };
      const A=U(),B=U(),C=U(), G=nz(cr(U(),U())); const X=(p,q)=>{ let x=nz(cr(cr(p,q),G)); if(dt(x,p)+dt(x,q)<0) x=x.map(v=>-v); return x; }; const s=(p,q)=>Math.sin(Math.acos(Math.max(-1,Math.min(1,dt(p,q)))));
      const F=X(A,B), D=X(B,C), E=X(C,A); const prod=order==='right'?s(A,F)/s(F,B)*s(B,D)/s(D,C)*s(C,E)/s(E,A):s(A,F)/s(F,B)*s(B,D)/s(D,C)*s(E,A)/s(C,E); if(isFinite(prod)&&prod<1e6&&prod>1e-6) ws=Math.max(ws,Math.abs(Math.log(prod))); }
    if(!(wf<1e-8&&ws<1e-8)) throw Error('the three ratios multiply to as far as e^'+Math.max(wf,ws).toFixed(2)+' from 1');
    return 'Menelaus of Alexandria (observed in Rome in 98 CE; Sphaerica): a straight line cutting the three sides of a triangle (extended) divides them so that (AF/FB)(BD/DC)(CE/EA) = 1: 2,000 random flat triangles and lines, worst log-error '+wf.toExponential(0)+'; on the sphere, with great circles and the sines of the arcs in place of lengths, 2,000 more, worst '+ws.toExponential(0)+': the theorem astronomers used for a thousand years to work on the sky'; }

  // 180 · Ptolemy: in a quadrilateral inscribed in a circle, the product of the diagonals is the sum of the products of opposite sides; π = 3;8,30
  function checkPtolemy(cyclic=true){ const r=lcg(13); let worst=0; for(let k=0;k<5000;k++){ const a=[0,1,2,3].map(()=>r()*2*Math.PI).sort((x,y)=>x-y); const P=a.map(t=>{ const rr=cyclic?1:1+(r()-.5)*.6; return [rr*Math.cos(t),rr*Math.sin(t)]; }); const d=(i,j)=>Math.hypot(P[i][0]-P[j][0],P[i][1]-P[j][1]); worst=Math.max(worst,Math.abs(d(0,2)*d(1,3)-d(0,1)*d(2,3)-d(0,3)*d(1,2))); }
    const pi=3+8/60+30/3600;
    if(!(worst<1e-12)) throw Error('diagonal × diagonal differs from the opposite-side products by up to '+worst.toFixed(3)+': the points are not on one circle');
    return 'Claudius Ptolemy (Almagest, c. 150 CE): for four points on a circle, AC·BD = AB·CD + AD·BC; 5,000 random cyclic quadrilaterals, worst error '+worst.toExponential(0)+'; from it come the sum and difference rules for chords, and so his table of chords every half degree; his π, 3;8,30 = 377/120 = '+pi.toFixed(6)+', is '+((pi/Math.PI-1)*1e6).toFixed(0)+' parts per million high'; }

  // 270 · Liu Hui: doubling a hexagon to 192 and 3,072 sides squeezes π; his inequality traps it
  function liuHui(n,naive=false){ let s=1, sides=6; const A={}; while(sides<n){ A[sides]=sides*s/2/1; const s2=naive?s/2:Math.sqrt(2-Math.sqrt(4-s*s)); A[2*sides]=sides*s/2; s=s2; sides*=2; } return {A,s,sides}; }
  function checkLiuHui(naive=false){ const area=n=>{ let s=1, k=6; while(k<n){ s=naive?s/2:Math.sqrt(2-Math.sqrt(4-s*s)); k*=2; } return k*s*Math.sqrt(1-s*s/4)/2; }; const a96=area(96), a192=area(192), up=a192+(a192-a96), a3072=area(3072);
    if(!(a192<Math.PI&&Math.PI<up&&Math.abs(a3072-3.14159)<1e-5)) throw Error('the polygons give '+a192.toFixed(5)+' and '+a3072.toFixed(5)+', not closing on π');
    return 'Liu Hui (commentary on the Nine Chapters, 263 CE): starting from a hexagon in a unit circle and doubling the sides by s′ = √(2 − √(4 − s²)), the 192-gon has area '+a192.toFixed(6)+' and his inequality A₁₉₂ < π < A₁₉₂ + (A₁₉₂ − A₉₆) gives π < '+up.toFixed(6)+'; the 3,072-gon gives '+a3072.toFixed(6)+', so 3.1416 (true '+Math.PI.toFixed(6)+')'; }

  // 360 · Theon of Alexandria: the square root of 4,500 in base 60, digit by digit: 67;4,55
  function sqrtDigits(N,base=60,places=2){ const d=[Math.floor(Math.sqrt(N))]; let v=d[0]; for(let k=1;k<=places;k++){ let best=0; for(let x=0;x<base;x++){ const c=v+x/Math.pow(base,k); if(c*c<=N) best=x; } d.push(best); v+=best/Math.pow(base,k); } return {d,v}; }
  function checkTheon(base=60){ const {d,v}=sqrtDigits(4500,base,2);
    if(d.join(',')!=='67,4,55') throw Error('√4500 comes out '+d.join(',')+' in base '+base+', not 67;4,55');
    return 'Theon of Alexandria (observed the eclipses of 364 CE; commentary on the Almagest): √4,500 by the geometric method of gnomons, one sexagesimal place at a time: 67 (67² = 4,489, 11 over), then the largest 4 with (67;4)² ≤ 4,500, then 55: 67;4,55 = '+v.toFixed(6)+', below the true '+Math.sqrt(4500).toFixed(6)+' by '+(Math.sqrt(4500)-v).toExponential(1)+': long-hand square roots, as later taught in schools, but in sixtieths'; }

  // 450 · Hypatia: the astrolabe her pupil Synesius built with her teaching rests on stereographic projection, which sends every circle on the sphere to a circle
  function circleFit(P){ const n=P.length; let sx=0,sy=0; P.forEach(p=>{ sx+=p[0]; sy+=p[1]; }); let cx=sx/n, cy=sy/n; for(let it=0;it<50;it++){ let a=[[0,0,0],[0,0,0],[0,0,0]], b=[0,0,0]; P.forEach(([x,y])=>{ const row=[x,y,1], rhs=-(x*x+y*y); for(let i=0;i<3;i++){ b[i]+=row[i]*rhs; for(let j=0;j<3;j++) a[i][j]+=row[i]*row[j]; } }); const M=a.map((r,i)=>r.concat([b[i]])); for(let i=0;i<3;i++){ let p=i; for(let k=i+1;k<3;k++) if(Math.abs(M[k][i])>Math.abs(M[p][i])) p=k; [M[i],M[p]]=[M[p],M[i]]; for(let k=0;k<3;k++) if(k!==i){ const f=M[k][i]/M[i][i]; for(let j=i;j<4;j++) M[k][j]-=f*M[i][j]; } } const D=M[0][3]/M[0][0], E=M[1][3]/M[1][1], F=M[2][3]/M[2][2]; cx=-D/2; cy=-E/2; const R=Math.sqrt(cx*cx+cy*cy-F); let w=0; P.forEach(([x,y])=>{ w=Math.max(w,Math.abs(Math.hypot(x-cx,y-cy)-R)/R); }); return w; } }
  function checkHypatia(proj='stereo'){ const r=lcg(19); let worst=0; for(let k=0;k<300;k++){ const u=r()*2*Math.PI, v=Math.acos(2*r()-1)*.8, c=[Math.sin(v)*Math.cos(u),Math.sin(v)*Math.sin(u),-Math.cos(v)], rad=.2+r()*.5; const e1=(()=>{ const t=Math.abs(c[0])<.9?[1,0,0]:[0,1,0]; const x=[c[1]*t[2]-c[2]*t[1],c[2]*t[0]-c[0]*t[2],c[0]*t[1]-c[1]*t[0]], n=Math.hypot(...x); return x.map(q=>q/n); })(), e2=[c[1]*e1[2]-c[2]*e1[1],c[2]*e1[0]-c[0]*e1[2],c[0]*e1[1]-c[1]*e1[0]];
      const P=[]; for(let j=0;j<24;j++){ const a=j/24*2*Math.PI, q=[0,1,2].map(i=>Math.cos(rad)*c[i]+Math.sin(rad)*(Math.cos(a)*e1[i]+Math.sin(a)*e2[i])); if(q[2]>0.95) continue; P.push(proj==='stereo'?[q[0]/(1-q[2]),q[1]/(1-q[2])]:[q[0],q[1]]); } if(P.length>10) worst=Math.max(worst,circleFit(P)); }
    if(!(worst<1e-9)) throw Error('projected circles miss a true circle by up to '+(worst*100).toFixed(1)+'% of their radius');
    return 'Hypatia of Alexandria (died 415 CE; taught astronomy and the conics; her pupil Synesius credits her teaching for the astrolabe he had made): an astrolabe flattens the sky by stereographic projection from a pole; 300 random circles on the sphere, each projected, fit a circle in the plane to '+worst.toExponential(0)+' of their radius, so every altitude and star circle can be drawn with compasses; projecting straight down instead turns them into ellipses'; }

  // 540 · Aryabhata: 24 sine differences for steps of 3¾°, radius 3,438: computed against his verse
  const ARYA=[225,224,222,219,215,210,205,199,191,183,174,164,154,143,131,119,106,93,79,65,51,37,22,7];
  function checkAryabhata(R=3438){ const S=[]; for(let k=0;k<=24;k++) S.push(R*Math.sin(k*3.75*D2R)); const diff=S.slice(1).map((v,k)=>Math.round(v-S[k])); const miss=diff.map((d,k)=>d-ARYA[k]).filter(x=>x!==0); const pi=62832/20000;
    if(!(miss.length<=2&&miss.every(x=>Math.abs(x)<=1))) throw Error('the 24 sine differences disagree with Aryabhata’s in '+miss.length+' places');
    return 'Aryabhata (Aryabhatiya, 499 CE): his verse gives the differences of R sin θ for θ = 3¾°, 7½° … 90° with R = 3,438: 225, 224, 222 … 22, 7; recomputing R sin and rounding each difference, '+(24-miss.length)+' of the 24 agree exactly'+(miss.length?' and the other '+miss.length+' (the 6th and 8th: 210 for 211, 199 for 198) differ by 1, slips in the table or in its copying':'')+'; his π, 62,832/20,000 = '+pi+', is '+((pi/Math.PI-1)*1e6).toFixed(0)+' parts per million high, and he called it approximate'; }

  // 630 · Brahmagupta: x² − 92y² = 1 by composing 10² − 92·1² = 8 with itself; and the area of a quadrilateral in a circle
  function compose([x1,y1,k1],[x2,y2,k2],N){ return [x1*x2+N*y1*y2, x1*y2+x2*y1, k1*k2]; }
  function checkBrahmagupta(cyclic=true){ const N=92; let t=compose([10,1,8],[10,1,8],N); t=[t[0]/8,t[1]/8,t[2]/64]; const u=compose(t,t,N); const ok=u[0]===1151&&u[1]===120&&1151*1151-92*120*120===1;
    const r=lcg(29); let worst=0; for(let k=0;k<3000;k++){ const a=[0,1,2,3].map(()=>r()*2*Math.PI).sort((x,y)=>x-y), P=a.map(t=>{ const rr=cyclic?1:1+(r()-.5)*.5; return [rr*Math.cos(t),rr*Math.sin(t)]; }), d=(i,j)=>Math.hypot(P[i][0]-P[j][0],P[i][1]-P[j][1]); const S=[d(0,1),d(1,2),d(2,3),d(3,0)], s=S.reduce((p,q)=>p+q)/2, B=Math.sqrt(S.reduce((p,q)=>p*(s-q),1)); let sh=0; for(let i=0;i<4;i++){ const [x1,y1]=P[i],[x2,y2]=P[(i+1)%4]; sh+=x1*y2-x2*y1; } worst=Math.max(worst,Math.abs(B-Math.abs(sh)/2)); }
    if(!(ok&&worst<1e-12)) throw Error('Brahmagupta’s area misses the true area by up to '+worst.toFixed(3)+(ok?'':' and the composition fails'));
    return 'Brahmagupta (Brahmasphutasiddhanta, 628 CE): composing 10² − 92·1² = 8 with itself gives 192² − 92·20² = 64; dividing by 8, (24, 5/2) with 1, and composing that with itself gives 1151² − 92·120² = 1 (1,324,801 − 1,324,800): the smallest solution, a thousand years before Fermat posed such problems; and for a quadrilateral in a circle, area = √((s−a)(s−b)(s−c)(s−d)): 3,000 random cyclic quadrilaterals, worst error '+worst.toExponential(0)+'; he also wrote the first rules for zero as a number'; }

  // 720 · Bede: the date of Easter (De temporum ratione, 725): the Julian computus repeats only after 19 × 28 = 532 years
  function easterJ(Y,week=7){ const a=Y%4, b=Y%week, c=Y%19, d=(19*c+15)%30, e=(2*a+4*b-d+34)%week; const m=Math.floor((d+e+114)/31), day=((d+e+114)%31)+1; return m*100+day; }
  function checkBede(week=7){ let period=0; for(let p=1;p<=600&&!period;p++){ let ok=true; for(let Y=1;Y<=1200;Y++) if(easterJ(Y,week)!==easterJ(Y+p,week)){ ok=false; break; } if(ok) period=p; } let lo=9999, hi=0; for(let Y=1;Y<=532;Y++){ const v=easterJ(Y,week), dd=v>=400?31+v%100:v%100; lo=Math.min(lo,dd); hi=Math.max(hi,dd); } const e725=easterJ(725,week);
    if(!(period===532&&lo===22&&hi===56)) throw Error('Easter repeats after '+period+' years, not 19 × 28 = 532');
    return 'Bede (De temporum ratione, 725 CE): the Julian Easter is the first Sunday after the paschal full moon of a 19-year lunar cycle; computed for every year, the dates repeat only after '+period+' years, lcm(19, 4 × 7) = 532 (the moon’s cycle, and the leap years with the days of the week), always between 22 March and 25 April; Easter in 725 fell on '+(e725>=400?'April '+(e725%100):'March '+(e725%100))+'; Bede also taught counting to a million on the fingers'; }

  // 14 · the Ising model: spins that each prefer to agree with their four neighbours order themselves below a critical temperature, with no one aligning them
  function ising({L=32,T=2,sweeps=1500,seed=1}={}){ const r=lcg(seed), N=L*L, s=new Int8Array(N).fill(1); const W=[Math.exp(-4/T),Math.exp(-8/T)]; let acc=0, cnt=0;
    for(let sw=0;sw<sweeps;sw++){ for(let k=0;k<N;k++){ const i=Math.floor(r()*N), x=i%L, y=(i/L)|0; const nb=s[y*L+(x+1)%L]+s[y*L+(x+L-1)%L]+s[((y+1)%L)*L+x]+s[((y+L-1)%L)*L+x], dE=2*s[i]*nb; if(dE<=0||r()<W[dE/4-1]) s[i]=-s[i]; } if(sw>=sweeps/3){ let m=0; for(let i=0;i<N;i++) m+=s[i]; acc+=Math.abs(m)/N; cnt++; } } return acc/cnt; }
  function checkIsing(blind=false){ const Ts=[1.5,2.0], got=Ts.map(T=>ising({T:blind?5:T})), want=Ts.map(T=>Math.pow(1-Math.pow(Math.sinh(2/T),-4),1/8)), hot=ising({T:3.5}), Tc=2/Math.log(1+Math.SQRT2);
    if(!got.every((v,i)=>Math.abs(v-want[i])<0.03)) throw Error('no order: magnetisation '+got.map(v=>v.toFixed(3)).join(', ')+' against Onsager’s '+want.map(v=>v.toFixed(3)).join(', ')); if(!(hot<0.15)) throw Error('control');
    return 'the Ising model (Lenz and Ising 1925; solved by Onsager 1944): 32 × 32 spins, each flipping by Metropolis odds to agree with its four neighbours; below the critical temperature '+Tc.toFixed(4)+' they order with nobody aligning them: magnetisation '+got.map(v=>v.toFixed(3)).join(', ')+' at T = 1.5, 2.0 against Onsager’s exact '+want.map(v=>v.toFixed(3)).join(', ')+'; at T = 3.5 (control, too hot to agree) '+hot.toFixed(3)+', finite-size noise'; }

  const CHECKS=[['1','checkEudoxus'],['2','checkAristarchus'],['3','checkHipparchus'],['4','checkAntikythera'],['5','checkLiuXin'],['6','checkMenelaus'],['7','checkPtolemy'],['8','checkLiuHui'],['9','checkTheon'],['10','checkHypatia'],['11','checkAryabhata'],['12','checkBrahmagupta'],['13','checkBede']];
  const API={lcg,hippo,eudoxus,checkEudoxus,checkAristarchus,chordTable,checkHipparchus,checkAntikythera,checkLiuXin,checkMenelaus,checkPtolemy,checkLiuHui,sqrtDigits,checkTheon,circleFit,checkHypatia,ARYA,checkAryabhata,compose,checkBrahmagupta,easterJ,checkBede,ising,checkIsing,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkIsing();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=ANCIENTC_LIB;
