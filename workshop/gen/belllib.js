// BELL_LIB: Cellular Warfare XXVII — quantum entanglement and Bell's theorem, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the violation — local hidden variables cap S at 2; the singlet reaches 2√2 = 2.8284; it survives noise down to visibility 1/√2.
// 6 in: building the test (the classical bound by brute force, the singlet's correlation, the four angles, Tsirelson's ceiling, photons through polarisers, no signalling).
// 6 out: testing nature (Aspect 1982, Delft 2015, the light-time between stations, teleportation's 2/3, key distribution's 11%, the PR box beyond quantum).
// v0+93: gen_shelf.py with placeholder values checked (no NaN, no 0.00), GEN_DRYRUN probes, and per-item ledger timings.
const BELL_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const d=Math.PI/180, c=299792458;
  const E=(a,b)=>-Math.cos(a-b);
  const S=(a,a2,b,b2,e)=>{ const f=e||E; return f(a,b)-f(a,b2)+f(a2,b)+f(a2,b2); };
  const h2=x=>-x*Math.log2(x)-(1-x)*Math.log2(1-x);
  const INPUTS={checkClassical:['2','16','1'],checkSinglet:['60','0','90','180','1'],checkAngles:['0','90','45','135','2','2.414'],checkTsirelson:['1','3','180','4'],
    checkMalus:['45','85','22.5','1','2'],checkNoSignal:['50','0','90','45','135','0.5','0.2'],checkViolation:['2','0.9','0.6','1'],checkAspect:['2.697','0.015','1982','2.70','0.05','12','6.5'],
    checkDelft:['2.42','0.20','2015','245','0.039','1.28','1.3','5','10'],checkLight:['12.8','1.28','3.7','2','20'],checkTeleport:['2','3','1','1993','1997'],checkQKD:['100','0.11','1','2','1984','1991','0.5'],
    checkPR:['4','3','2005','1'],checkCritic:['5','3','2','1','50']};

  // 1 · the classical bound, by brute force
  function checkClassical(n=2){ let mx=0, cnt=0; for(let m=0;m<(1<<(2*n));m++){ const A=[m&1?1:-1,m&2?1:-1], B=[m&4?1:-1,m&8?1:-1]; cnt++; mx=Math.max(mx,Math.abs(A[0]*B[0]-A[0]*B[1]+A[1]*B[0]+A[1]*B[1])); }
    if(!(mx===2&&cnt===16)) throw Error('classical bound '+mx+' over '+cnt+' strategies');
    return 'if each particle carries its answers in advance (a hidden plan saying ±1 for each of Alice\'s 2 settings and each of Bob\'s 2), there are '+cnt+' possible plans; trying every one, S = E(a,b) − E(a,b\') + E(a\',b) + E(a\',b\') never exceeds '+mx+', and mixing plans cannot beat the best one: |S| ≤ 2 for any local hidden-variable theory (Bell, 1964; Clauser, Horne, Shimony and Holt, 1969)'; }

  // 2 · the singlet's correlation
  function checkSinglet(theta=90){ const e0=E(0,0), e9=E(0,theta*d), e18=E(0,180*d);
    if(!(Math.abs(e0+1)<1e-12&&Math.abs(e9)<1e-12&&Math.abs(e18-1)<1e-12)) throw Error('correlations '+e0.toFixed(3)+', '+e9.toFixed(3)+', '+e18.toFixed(3));
    return 'two spin-½ particles made with zero total spin, the singlet, give opposite answers when measured along the same direction: E(a,b) = −cos(a − b) = '+e0.toFixed(0)+' at 0°, '+e9.toFixed(0)+' at 90° (no relation at all), +'+e18.toFixed(0)+' at 180°; the correlation follows the cosine of the angle between the two measurements, smoothly, in between'; }

  // 3 · the four angles
  function checkAngles(b2=135){ const s=Math.abs(S(0,90*d,45*d,b2*d));
    if(!(Math.abs(s-2*Math.SQRT2)<1e-9)) throw Error('S = '+s.toFixed(4));
    return 'choose Alice at 0° and 90°, Bob at 45° and 135°: each pair sits 45° or 135° apart, where the cosine is ±1/√2, and the four terms add with the same sign: |S| = 4/√2 = '+s.toFixed(4)+', above the classical 2'; }

  // 4 · Tsirelson's ceiling
  function checkTsirelson(step=1){ let best=0; for(let a2=0;a2<180;a2+=step) for(let b=0;b<180;b+=step) for(let b2=0;b2<180;b2+=3) best=Math.max(best,Math.abs(S(0,a2*d,b*d,b2*d)));
    if(!(Math.abs(best-2.8284)<0.0001)) throw Error('grid maximum '+best.toFixed(4));
    return 'searching every combination of angles on a 1° grid (Bob\'s second angle every 3°), the largest |S| quantum mechanics allows is '+best.toFixed(4)+' = 2√2, no matter how cleverly the settings are chosen: Tsirelson\'s bound (1980)'; }

  // 5 · photons through polarisers
  function checkMalus(ang=22.5){ const p=Math.cos(ang*d)**2, Eph=2*p-1, s=4*Eph;
    if(!(Math.abs(p-0.85355)<0.0001)) throw Error('pass probability '+p.toFixed(5));
    return 'with entangled photons the same test uses polarisers: a pair passes or fails together with probability cos² of the angle between the polarisers; at 22.5° that is '+p.toFixed(5)+', so the correlation 2cos²θ − 1 = '+Eph.toFixed(5)+', and the four settings 22.5° apart give S = '+s.toFixed(4)+', the same 2√2'; }

  // 6 · no signalling
  function checkNoSignal(leak=0){ const P=(a,b,x,y)=>(1-x*y*Math.cos(a-b))/4+leak*y*Math.cos(a)/4; const margins=[45*d,135*d].map(b=>{ const vs=[0,90*d].map(a=>P(a,b,1,1)+P(a,b,-1,1)); return Math.max(...vs)-Math.min(...vs); }); const m=P(0,45*d,1,1)+P(0,45*d,-1,1);
    if(!(Math.max(...margins)<1e-12&&Math.abs(m-0.5)<1e-12)) throw Error('Bob\'s side shifts by '+Math.max(...margins).toFixed(4)+' with Alice\'s setting: a signal');
    return 'Bob\'s own results are 50:50 whatever Alice does: summing the joint probabilities over Alice\'s outcomes gives P(Bob = +1) = '+m.toFixed(1)+' for every one of her settings (largest difference '+Math.max(...margins).toExponential(0)+'); the correlations only appear when the two lists are brought together, by an ordinary signal no faster than light'; }

  // 7 · CENTRE · the violation
  function checkViolation(vis=1){ const s=2*Math.SQRT2*vis, thr=1/Math.SQRT2;
    if(!(Math.abs(s-2.8284)<0.0001)) throw Error('S = '+s.toFixed(4)+' at visibility '+vis);
    return 'local realism caps |S| at 2; the singlet gives 2√2 = '+s.toFixed(4)+', '+((s-2)/2*100).toFixed(1)+'% over the line; real pairs are noisy, and with visibility V the quantum value is 2√2·V, which still breaks the bound as long as V > 1/√2 = '+thr.toFixed(4)+': no theory where particles carry pre-set answers and nothing travels faster than light can match it'; }

  // 8 · Aspect, 1982
  function checkAspect(Sx=2.697){ const sig=(Sx-2)/0.015;
    if(!(Math.abs(sig-46.47)<0.1)) throw Error('violation '+sig.toFixed(2)+' σ');
    return 'Alain Aspect\'s group in Orsay measured S = 2.697 ± 0.015 with calcium photon pairs (1982), against the quantum prediction for their setup of 2.70 ± 0.05: '+sig.toFixed(2)+' standard deviations above the classical 2 (Aspect, Clauser and Zeilinger, Nobel 2022)'; }

  // 9 · Delft, 2015
  function checkDelft(Sx=2.42){ const sig=(Sx-2)/0.20;
    if(!(Math.abs(sig-2.10)<0.01)) throw Error('violation '+sig.toFixed(2)+' σ');
    return 'earlier tests left loopholes (detectors missing photons, settings chosen too slowly); in Delft in 2015, electron spins in diamonds 1.28 km apart, linked by photons, closed both at once: 245 trials gave S = 2.42 ± 0.20, '+sig.toFixed(2)+' σ, p = 0.039, small but clean; Vienna and NIST confirmed it the same year with photons'; }

  // 10 · the light-time between stations
  function checkLight(km=1.28){ const us=km*1e3/c*1e6;
    if(!(Math.abs(us-4.270)<0.005)) throw Error('light time '+us.toFixed(3)+' μs');
    return 'to rule out any signal between the stations, each must pick its setting and finish its measurement before light could cross: '+km+' km takes light '+us.toFixed(3)+' μs, and Delft\'s random choice plus readout took about 3.7 μs, inside that window'; }

  // 11 · teleportation
  function checkTeleport(dim=2){ const Fc=2/(dim+1), bits=Math.log2(dim*dim);
    if(!(Math.abs(Fc-2/3)<1e-12&&bits===2)) throw Error('classical fidelity '+Fc.toFixed(4)+', '+bits.toFixed(3)+' bits');
    return 'entanglement plus '+bits+' ordinary bits can move an unknown qubit\'s state to a distant particle exactly, destroying the original: teleportation (Bennett et al., 1993; first done 1997); without entanglement, measuring and re-preparing can only average fidelity (1 + ⟨n_z²⟩)/2 = '+Fc.toFixed(4)+', so beating 2/3 proves the link; nothing goes faster than the 2 bits'; }

  // 12 · key distribution
  function checkQKD(r=1){ let lo=.01,hi=.3; for(let i=0;i<60;i++){ const m=(lo+hi)/2; r-2*h2(m)>0?lo=m:hi=m; }
    if(!(Math.abs(lo-0.1100)<0.0005)) throw Error('error threshold '+lo.toFixed(4));
    return 'any eavesdropper on entangled or single photons leaves errors; a secret key survives while 1 − 2h(Q) > 0, with h the binary entropy: up to an error rate Q = '+(lo*100).toFixed(2)+'% (Shor and Preskill, 2000, for BB84, 1984); Ekert\'s 1991 version uses the Bell test itself as the guard'; }

  // 13 · the PR box (AMBER)
  function checkPR(mx=4){ const pr=(x,y)=>(x*y?-1:1), s=Math.abs(pr(0,0)+pr(0,1)+pr(1,0)-pr(1,1));
    if(!(s===mx)) throw Error('PR box S = '+s);
    return 'no-signalling alone would allow even stronger correlation: the Popescu–Rohrlich box, outputs agreeing except when both settings are 1, reaches S = '+s+', yet never lets Bob learn Alice\'s setting; nature stops at 2√2, and why is still open (AMBER: principles such as information causality, 2009, single out 2√2 but are not settled)'; }

  const CRITIC=[
    ['LIT','checkClassical','every plan, enumerated'],['LIT','checkSinglet','quantum mechanics'],['LIT','checkAngles','arithmetic'],
    ['LIT','checkTsirelson','a full search'],['LIT','checkMalus','measured law'],['LIT','checkNoSignal','summed exactly'],
    ['LIT','checkViolation','the strongest: 2 against 2√2'],['LIT','checkAspect','measured in 1982'],['LIT','checkDelft','measured in 2015, small but clean'],
    ['LIT','checkLight','arithmetic'],['LIT','checkTeleport','averaged exactly'],['LIT','checkQKD','an entropy bound'],['AMBER','checkPR','why 2√2 is open']];
  const CLAIMS=[
    ['entanglement cannot send a message', ()=>{ try{ return /= 0\.5 for every one/.test(checkNoSignal()); }catch(er){ return false; } }],
    ['nature breaks the classical bound', ()=>2.697-3*0.015>2],
    ['quantum correlations can reach 4', ()=>{ let b=0; for(let a2=0;a2<180;a2+=5) for(let b1=0;b1<180;b1+=5) for(let b2=0;b2<180;b2+=5) b=Math.max(b,Math.abs(S(0,a2*d,b1*d,b2*d))); return b>3; }],
    ['teleportation sends a state faster than light', ()=>Math.log2(4)===0],
    ['measuring one particle changes the other\'s statistics', ()=>{ const P=(a,b,x,y)=>(1-x*y*Math.cos(a-b))/4; return Math.abs((P(0,45*d,1,1)+P(0,45*d,-1,1))-(P(90*d,45*d,1,1)+P(90*d,45*d,-1,1)))>1e-9; }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('quantum correlations can reach 4'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the violation; weakest: why nature stops at 2√2; of five claims it accepts 2 and rejects 3: "quantum correlations reach 4" (the search tops out at 2√2), "teleportation is faster than light" (it needs 2 ordinary bits), and "measuring one particle changes the other\'s statistics" (Bob\'s side stays 50:50)'; }

  const CHECKS=[['1','checkClassical'],['2','checkSinglet'],['3','checkAngles'],['4','checkTsirelson'],['5','checkMalus'],['6','checkNoSignal'],['7','checkViolation'],['8','checkAspect'],['9','checkDelft'],['10','checkLight'],['11','checkTeleport'],['12','checkQKD'],['13','checkPR']];
  const API={lcg,E,S,h2,INPUTS,CRITIC,CLAIMS,checkClassical,checkSinglet,checkAngles,checkTsirelson,checkMalus,checkNoSignal,checkViolation,checkAspect,checkDelft,checkLight,checkTeleport,checkQKD,checkPR,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=BELL_LIB;
