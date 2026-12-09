// ANCIENTB_LIB: the ancients, second thirteen: slots every 90 years from 1530 BCE to 450 BCE. In each, the nearest person the record names (flagged when the name is legend, the date is uncertain, or the person was not a mathematician).
// 1530 Amenemhet (water clock, c. 1520) · 1440 Senenmut (star ceiling, c. 1470) · 1350 Maya (cubit rod, c. 1330) · 1260 Hori (the ramp, c. 1250) · 1170 Wu Ding's diviners (sixty days, c. 1200) · 1080 the Duke of Zhou (gnomon and gougu, c. 1040, by legend) · 990 Hiram (the bronze sea, c. 960) · 900 Lagadha (the five-year yuga, date uncertain) · 810 Baudhayana (the diagonal, c. 800) · 720 Nabonassar (the eclipse record, 747) · 630 Thales (c. 600) · 540 Pythagoras (c. 530) · 450 Hippocrates of Chios (c. 440).
// The fourteenth: Kuramoto's oscillators, clocks that fall into step with nobody conducting, against uncoupled ones; a blind colony rejected; the cumulative ledger.
const ANCIENTB_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const fit=(X,Y)=>{ const n=X.length; let sx=0,sy=0,sxx=0,sxy=0,syy=0; for(let i=0;i<n;i++){ sx+=X[i]; sy+=Y[i]; sxx+=X[i]*X[i]; sxy+=X[i]*Y[i]; syy+=Y[i]*Y[i]; } const b=(n*sxy-sx*sy)/(n*sxx-sx*sx); return {b,a:(sy-b*sx)/n,r2:Math.pow(n*sxy-sx*sy,2)/((n*sxx-sx*sx)*(n*syy-sy*sy))}; };
  const gcd=(a,b)=>{ a=Math.abs(a); b=Math.abs(b); while(b){ [a,b]=[b,a%b]; } return a; }, lcm=(a,b)=>a/gcd(a,b)*b;
  const D2R=Math.PI/180;

  // 1530 · Amenemhet: an outflow water clock; water leaves through a hole at speed √(2gh), so a straight-sided pot slows as it empties; walls flaring as h^¼ make the level fall evenly
  function clepsydra(shape='quartic',N=4000){ const g=9.81, a=1e-5, H=0.4, R0=0.15; const rad=h=>shape==='cylinder'?R0:shape==='cone'?R0*(0.55+0.45*h/H):R0*Math.pow(Math.max(h,1e-9)/H,0.25);
    let h=H, t=0; const T=[], L=[]; const dt=1; while(h>H*0.05&&t<1e6){ T.push(t); L.push(h); const A=Math.PI*rad(h)**2; h-=a*Math.sqrt(2*g*h)/A*dt; t+=dt; }
    const f=fit(T,L); let dev=0; for(let i=0;i<T.length;i++) dev=Math.max(dev,Math.abs(L[i]-(f.a+f.b*T[i]))/H); return {dev,T:t,f}; }
  function checkAmenemhet(shape='quartic'){ const q=clepsydra(shape), c=clepsydra('cylinder'), k=clepsydra('cone');
    if(!(q.dev<0.005)) throw Error('the water level strays '+(q.dev*100).toFixed(1)+'% from a straight line in time: the hours marked on the wall would be uneven');
    return 'Amenemhet (an official under Amenhotep I, c. 1520 BCE, whose tomb says he made a water clock): water leaves a hole at √(2gh) (Torricelli), so the level falls fastest when the pot is full; integrating the outflow, a straight-sided pot strays '+(c.dev*100).toFixed(1)+'% from even hours, a pot sloping outward like the later Karnak clock '+(k.dev*100).toFixed(1)+'%, and a pot whose radius grows as the fourth root of the depth '+(q.dev*100).toFixed(2)+'%: with r⁴ ∝ h the level drops evenly and the hour marks on the wall can be equally spaced'; }

  // 1440 · Senenmut: the star ceiling of his tomb, the 365-day civil year of 36 decades plus 5 days, and how it wanders against Sirius
  function checkSenenmut(year=365){ const sothic=365.25, drift=sothic-year, cycle=year/drift, tropical=365.2422, cycT=year/(tropical-year);
    if(!(year===36*10+5&&cycle>1400&&cycle<1520)) throw Error('a civil year of '+year+' days does not make 36 decades plus 5, or wanders through the seasons in '+cycle.toFixed(0)+' years');
    return 'Senenmut (steward of Hatshepsut, c. 1470 BCE), whose tomb holds the oldest known Egyptian star ceiling: 36 decan stars, each rising for 10 days, make 360 days, plus 5 added days: a civil year of 365; against Sirius’s yearly return (365.25 days) it slips one day in four years, so its months travel all the way round the seasons in '+cycle.toFixed(0)+' civil years (the Sothic cycle; against the tropical year '+cycT.toFixed(0)+'); and twelve decans rising through a midsummer night give the twelve hours of night'; }

  // 1350 · Maya: Tutankhamun's treasurer and his cubit rod: 7 palms of 4 digits, the first digits cut into 2, 3 … 16 parts
  function checkMaya(mode='lcm'){ const cubit=0.5236, digit=cubit/28, parts=[]; for(let k=2;k<=16;k++) parts.push(k); const L=mode==='lcm'?parts.reduce(lcm,1):Math.max(...parts); const ok=parts.every(p=>L%p===0);
    if(!ok) throw Error('one tick spacing of 1/'+L+' digit does not divide every scale from halves to sixteenths');
    return 'Maya (treasurer to Tutankhamun, c. 1330 BCE), whose cubit rod survives: a royal cubit ('+cubit+' m) of 7 palms of 4 digits ('+(digit*1000).toFixed(2)+' mm), with digits cut into 2, 3, 4 … 16 parts (as rods of this kind are usually described); the finest mark, 1/16 digit, is '+(digit/16*1000).toFixed(2)+' mm; one common tick that serves every scale would have to be 1/lcm(2 … 16) = 1/'+L.toLocaleString('en')+' of a digit, '+(digit/L*1e9).toFixed(1)+' nm, so each scale had to be cut separately: base 60 solved this by choosing its parts, Egypt by carving them all'; }

  // 1260 · Hori: the scribe's letter that tests a rival with a ramp: how much does a sloping ramp hold?
  function rampVol(L,W,H,prism=false,n=2000){ let s=0; for(let i=0;i<n;i++){ const x=(i+.5)/n*L; s+=(prism?H:H*x/L)*W*L/n; } return s; }
  function checkHori(prism=false){ const L=730, W=55, H=60, V=rampVol(L,W,H,prism), exact=L*W*H/2;
    if(!(Math.abs(V/exact-1)<1e-9)) throw Error('the ramp comes out '+Math.round(V).toLocaleString('en')+' cubic cubits, not half of length × width × height');
    return 'Hori (a scribe of Ramesses II’s reign, c. 1250 BCE; Papyrus Anastasi I), who mocks a rival scribe with problems: a ramp 730 cubits long and 55 wide, rising to 60: summed in 2,000 slices it holds '+Math.round(V).toLocaleString('en')+' cubic cubits, exactly ½ × 730 × 55 × 60, about '+(V*0.5236**3/1e3).toFixed(0)+' thousand m³; Hori asks how many bricks it needs, which is that volume over a brick’s'; }

  // 1170 · Wu Ding's diviners: the sixty-day cycle on the oracle bones, ten stems turning with twelve branches
  function checkWuDing(branches=12){ const seen=new Set(); let n=0; do{ seen.add((n%10)+','+(n%branches)); n++; }while(!(n%10===0&&n%branches===0)); const cyc=n, pairs=seen.size, all=10*branches;
    if(!(cyc===60&&pairs===60)) throw Error('stems and branches return together after '+cyc+' days, naming '+pairs+' of '+all+' pairs, not sixty');
    return 'Wu Ding’s diviners (oracle bones of his reign, c. 1250–1200 BCE, dated by day names): ten stems and twelve branches step together each day; they come back in step after lcm(10, 12) = '+cyc+' days, using only '+pairs+' of the '+all+' possible pairs, because a stem and a branch must agree in being odd or even (gcd = 2): the Chinese remainder theorem, kept as a calendar for more than three thousand years'; }

  // 1080 · the Duke of Zhou (by legend): an 8-chi gnomon's shadow at the solstices, and the 3-4-5 triangle by rearranging pieces
  function checkZhou(eps=23.83){ const phi=34.43, g=8, summer=g*Math.tan((phi-eps)*D2R), winter=g*Math.tan((phi+eps)*D2R); const a=3,b=4, big=(a+b)**2, c2=big-4*(a*b/2);
    if(!(Math.abs(summer-1.6)<0.25&&Math.abs(winter-13.5)<1&&c2===25)) throw Error('the summer shadow comes out '+summer.toFixed(2)+' chi and winter '+winter.toFixed(2)+', not the recorded 1.6 and 13.5');
    return 'the Duke of Zhou (c. 1040 BCE; his part comes from a dialogue written down a thousand years later, so this slot is legend): at Yangcheng (latitude 34.43°), with the Earth’s tilt then about '+eps+'°, an 8-chi gnomon casts '+summer.toFixed(2)+' chi at midsummer noon and '+winter.toFixed(2)+' at midwinter (the old records give 1.6 and 13.5; the fuzzy edge of a shadow lengthens it); and a 7 × 7 square minus four 3-by-4 right triangles leaves '+c2+' = 5²: the gougu rule, a² + b² = c², by moving pieces'; }

  // 990 · Hiram: the cast bronze 'sea', ten cubits rim to rim and thirty round; π = 3, or a line run round the inside
  function checkHiram(pi=Math.PI){ const D=10, line=30, inner=line/pi, wall=(D-inner)/2, hand=wall*6;
    if(!(wall>0.1&&wall<0.4)) throw Error('a 30-cubit line round a 10-cubit rim leaves a wall '+wall.toFixed(3)+' cubits thick: no wall at all');
    return 'Hiram (the bronze-worker of Tyre who, in the scriptural account, cast the great basin for Solomon’s temple, c. 960 BCE; a craftsman, not a mathematician): ten cubits rim to rim and a line of thirty round it reads as π = 3, '+((1-3/Math.PI)*100).toFixed(1)+'% low; but if the line ran round the inside, the inner diameter was 30/π = '+inner.toFixed(3)+' cubits and the wall '+wall.toFixed(3)+' cubits, '+hand.toFixed(2)+' handbreadths, near the one handbreadth the same account gives for its thickness: both readings are arithmetic, and the text cannot say which'; }

  // 900 · Lagadha: the five-year cycle of the Vedanga Jyotisha: 1,830 days, 62 lunar months, 67 star months, 1,860 lunar days
  function checkLagadha(yearDays=366){ const days=5*yearDays, syn=days/62, sid=days/67, tithi=1860/62, err=[syn/29.530589-1,sid/27.321662-1];
    if(!(Math.abs(err[0])<0.001&&Math.abs(err[1])<0.001&&tithi===30)) throw Error('a five-year cycle of '+days+' days makes the lunar month '+syn.toFixed(3)+' days, '+(err[0]*100).toFixed(2)+'% off');
    return 'Lagadha (author of the Vedanga Jyotisha; dated anywhere from about 1200 to 400 BCE, so this slot is uncertain): a yuga of 5 years of 366 days = '+days+' days holds 62 lunar months ('+syn.toFixed(4)+' days each, '+(err[0]*100).toFixed(3)+'% from the true 29.5306), 67 star months ('+sid.toFixed(4)+', '+(err[1]*100).toFixed(3)+'%) and 1,860 lunar days, '+tithi+' to a month; whole numbers that keep sun, moon and stars in step for five years'; }

  // 810 · Baudhayana: the diagonal of a square, as one and a third and a twelfth, less a little: 577/408 again
  const gB=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; };
  function addQ([a,b],[c,d]){ const n=a*d+c*b, m=b*d, g=gB(n<0n?-n:n,m); return [n/g,m/g]; }
  function checkBaudhayana(full=true){ let q=[1n,1n]; for(const t of full?[[1n,3n],[1n,12n],[-1n,408n]]:[[1n,3n],[1n,12n]]) q=addQ(q,t); const v=Number(q[0])/Number(q[1]), err=Math.abs(v-Math.SQRT2); const r=(2+Math.SQRT2)/6, circ=Math.PI*r*r;
    if(!(err<1e-5)) throw Error('the diagonal comes out '+q[0]+'/'+q[1]+', off by '+err.toExponential(1));
    return 'Baudhayana (Śulba-sūtra, c. 800 BCE, rules for building fire altars): the diagonal of a square is its side increased by a third, by a fourth of that third, less a thirty-fourth of that fourth: 1 + 1/3 + 1/12 − 1/408 = '+q[0]+'/'+q[1]+' exactly (rational arithmetic), √2 to '+err.toExponential(1)+', the same 577/408 behind the Babylonian tablet; his rule for turning a square of side 1 into a circle (radius half the side plus a third of what the half-diagonal exceeds it) gives a circle of area '+circ.toFixed(4)+', '+((circ-1)*100).toFixed(1)+'% too large'; }

  // 720 · Nabonassar: the Babylonian eclipse record begins in his reign; why eclipses repeat after 223 months (the saros)
  function cf(x,n=8){ const out=[]; let a=x; for(let i=0;i<n;i++){ const k=Math.floor(a); out.push(k); a=1/(a-k); } return out; }
  function convergents(c){ let [p0,q0,p1,q1]=[1,0,c[0],1]; const out=[[p1,q1]]; for(let i=1;i<c.length;i++){ const p=c[i]*p1+p0, q=c[i]*q1+q0; out.push([p,q]); [p0,q0,p1,q1]=[p1,q1,p,q]; } return out; }
  function checkNabonassar(drac=27.212221){ const syn=29.530589, anom=27.554550, eyr=346.620075, S=223*syn, Dr=242*drac, An=239*anom, Ey=19*eyr, spread=Math.max(S,Dr,An)-Math.min(S,Dr,An); const conv=convergents(cf(syn/drac)).map(([p,q])=>p+'/'+q);
    if(!(spread<0.25)) throw Error('223 lunar months, 242 nodal months and 239 anomalistic months differ by '+spread.toFixed(1)+' days, so eclipses would not repeat');
    return 'Nabonassar (king of Babylon from 747 BCE; not a mathematician; the continuous eclipse record, and the era later astronomers counted from, start with him): 223 lunar months = '+S.toFixed(2)+' days, 242 node-to-node months = '+Dr.toFixed(2)+', 239 perigee-to-perigee months = '+An.toFixed(2)+', all within '+spread.toFixed(2)+' days, so an eclipse comes back looking alike after 18 years 11 days (the saros); 242/223 is a best fraction of the ratio of the two months (continued-fraction convergents '+conv.slice(2,6).join(', ')+')'; }

  // 630 · Thales: the angle in a semicircle is a right angle; a pyramid's height from its shadow, counting from the centre
  function checkThales(fromCentre=true){ const r=lcg(41); let worst=0; for(let i=0;i<5000;i++){ const t=r()*Math.PI*2; const P=[Math.cos(t),Math.sin(t)], u=[-1-P[0],-P[1]], v=[1-P[0],-P[1]]; worst=Math.max(worst,Math.abs(u[0]*v[0]+u[1]*v[1])); }
    const H=146.6, half=230.33/2, elev=45; const visible=H/Math.tan(elev*D2R)-half, est=(visible+(fromCentre?half:0))*Math.tan(elev*D2R);
    if(!(worst<1e-12&&Math.abs(est-H)<0.01)) throw Error('the pyramid’s height from its shadow comes out '+est.toFixed(1)+' m, not '+H+' m');
    return 'Thales of Miletus (c. 600 BCE): any point on a circle sees a diameter at a right angle (5,000 random points, dot product at most '+worst.toExponential(0)+'); and, by the story, he timed the moment when a stick’s shadow equals its height (sun at 45°), then measured the pyramid’s shadow from the middle of its base: '+visible.toFixed(1)+' m of shadow beyond the base plus half the base '+half.toFixed(1)+' m gives '+est.toFixed(1)+' m, its height; counting only the visible shadow would give '+visible.toFixed(1)+' m'; }

  // 540 · Pythagoras: whole-number triangles and whole-number tunings; twelve fifths overshoot seven octaves by the comma
  function triples(Cmax=1000){ const s=new Set(); for(let m=2;m*m<Cmax;m++) for(let n=1;n<m;n++){ if((m-n)%2===0||gcd(m,n)!==1) continue; const a=m*m-n*n, b=2*m*n, c=m*m+n*n; if(c<Cmax) s.add([Math.min(a,b),Math.max(a,b),c].join()); } return s; }
  function brute(Cmax=1000){ const s=new Set(); for(let c=1;c<Cmax;c++) for(let a=1;a<c;a++){ const b2=c*c-a*a, b=Math.round(Math.sqrt(b2)); if(b>=a&&b*b===b2&&gcd(gcd(a,b),c)===1) s.add([a,b,c].join()); } return s; }
  function checkPythagoras(fifth=1.5){ const E=triples(), B=brute(); const same=E.size===B.size&&[...B].every(x=>E.has(x)); const comma=Math.pow(fifth,12)/Math.pow(2,7), cents=1200*Math.log2(comma);
    if(!(same&&comma>1.01)) throw Error('twelve fifths of '+fifth.toFixed(4)+' overshoot seven octaves by '+cents.toFixed(2)+' cents, not the comma of 23.46');
    return 'Pythagoras (c. 530 BCE) and his school: every whole-number right triangle with no common factor comes from m² − n², 2mn, m² + n² (the formula gives '+E.size+' with hypotenuse under 1,000, exactly the '+B.size+' found by searching every pair); on a string, halves, two-thirds and three-quarters sound the octave, fifth and fourth, but twelve fifths (3/2)¹² overshoot seven octaves by 531441/524288 = '+comma.toFixed(6)+', '+cents.toFixed(2)+' cents: the Pythagorean comma, why no tuning of whole-number fifths ever closes'; }

  // 450 · Hippocrates of Chios: a curved moon-shape with exactly the area of a triangle, the first curved area found exactly
  function lune(legR, n=1600){ const R=1, c=[0.5,0.5]; let inS=0; const x0=.5-legR-.02,x1=.5+legR+.02,y0=x0,y1=x1, dx=(x1-x0)/n, dy=(y1-y0)/n; for(let j=0;j<n;j++) for(let i=0;i<n;i++){ const x=x0+(i+.5)*dx, y=y0+(j+.5)*dy; const inSemi=((x-c[0])**2+(y-c[1])**2<=legR*legR)&&(x+y>=1); const inBig=x*x+y*y<=R*R; if(inSemi&&!inBig) inS++; } return inS*dx*dy; }
  function checkHippocrates(legR=Math.SQRT2/2){ const A=lune(legR), exact=0.5; /* the lune on the chord from (1,0) to (0,1): semicircle π/4 minus segment (π/4 − ½) = ½, the triangle */ if(!(Math.abs(A-exact)<3e-3)) throw Error('the lune’s area comes out '+A.toFixed(4)+', not the '+exact+' of the triangle');
    return 'Hippocrates of Chios (c. 440 BCE): on the chord joining (1, 0) and (0, 1) of a quarter circle of radius 1, draw a semicircle outward; the moon-shape between the semicircle and the quarter circle has area '+A.toFixed(4)+' by counting 2.56 million grid squares (the grid reads a little off at curved edges), and exactly ½ by Hippocrates’ argument (semicircle area π/4 equals the quarter circle’s, so the lune equals the triangle cut off, ½): the first curved figure whose area was found exactly, which made squaring the circle look possible'; }

  // 14 · Kuramoto's oscillators: clocks of different speeds, each nudged toward the crowd's average, fall into step above a critical coupling
  function kuramoto({N=2000,K=3,gamma=0.5,T=60,dt=0.05,seed=1}={}){ const r=lcg(seed), w=new Float64Array(N), th=new Float64Array(N); for(let i=0;i<N;i++){ w[i]=gamma*Math.tan(Math.PI*((i+.5)/N-.5)); th[i]=r()*2*Math.PI; } let R=0, acc=0, cnt=0;
    for(let s=0;s*dt<T;s++){ let cx=0,cy=0; for(let i=0;i<N;i++){ cx+=Math.cos(th[i]); cy+=Math.sin(th[i]); } cx/=N; cy/=N; R=Math.hypot(cx,cy); const psi=Math.atan2(cy,cx); for(let i=0;i<N;i++) th[i]+=dt*(w[i]+K*R*Math.sin(psi-th[i])); if(s*dt>T/2){ acc+=R; cnt++; } } return acc/cnt; }
  function checkKuramoto(blind=false){ const Ks=[2,3,4], got=Ks.map(K=>kuramoto({K:blind?0:K})), want=Ks.map(K=>Math.sqrt(1-1/K)); const ctrl=kuramoto({K:0}), below=kuramoto({K:0.6});
    const ok=got.every((v,i)=>Math.abs(v-want[i])<0.05); if(!ok) throw Error('no synchrony: the order parameter is '+got.map(v=>v.toFixed(3)).join(', ')+' against the predicted '+want.map(v=>v.toFixed(3)).join(', ')); if(!(ctrl<0.1&&below<0.15)) throw Error('control');
    return 'Kuramoto’s oscillators (1975): 2,000 clocks with natural speeds spread as a Lorentzian of width ½, each nudged toward the crowd’s average phase with strength K r; nobody conducts, yet above the critical coupling K_c = 2γ = 1 they fall into step: order parameter '+got.map(v=>v.toFixed(3)).join(', ')+' at K = 2, 3, 4 against the exact '+want.map(v=>v.toFixed(3)).join(', ')+' (r = √(1 − K_c/K)); below it (K = 0.6) '+below.toFixed(3)+', and uncoupled (control) '+ctrl.toFixed(3)+', noise: calendars, water clocks and the moon, all falling into step'; }

  const CHECKS=[['1','checkAmenemhet'],['2','checkSenenmut'],['3','checkMaya'],['4','checkHori'],['5','checkWuDing'],['6','checkZhou'],['7','checkHiram'],['8','checkLagadha'],['9','checkBaudhayana'],['10','checkNabonassar'],['11','checkThales'],['12','checkPythagoras'],['13','checkHippocrates']];
  const API={lcg,fit,gcd,lcm,clepsydra,checkAmenemhet,checkSenenmut,checkMaya,rampVol,checkHori,checkWuDing,checkZhou,checkHiram,checkLagadha,checkBaudhayana,cf,convergents,checkNabonassar,checkThales,triples,brute,checkPythagoras,lune,checkHippocrates,kuramoto,checkKuramoto,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkKuramoto();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=ANCIENTB_LIB;
