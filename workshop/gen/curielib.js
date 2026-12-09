// CURIE_LIB: thirteen pages on Marie Curie and radioactivity (decay, memorylessness, counting, the curie, secular equilibrium, radiocarbon, shielding, Curie's law, the Curie point, fitting a half-life, uranium-lead ages, radium's heat, Geiger–Nuttall), and the fourteenth (a law no atom obeys; all thirteen; the cumulative ledger).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const CURIE_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const YEAR=365.25*86400, NA=6.02214076e23, MEV=1.602176634e-13;
  // 1 the decay law
  function decay({N=100000,p=.01,steps=500,R=lcg(1)}={}){ let n=N; const out=[n]; for(let s=0;s<steps;s++){ let d=0; for(let i=0;i<n;i++) if(R()<p) d++; n-=d; out.push(n); } return out; }
  function checkDecay(lam=-Math.log(1-.01)){ const c=decay(), half=c.findIndex(v=>v<=50000), th=Math.log(2)/lam; let worst=0; for(let t=0;t<=300;t+=10){ const e=100000*Math.exp(-lam*t); worst=Math.max(worst,Math.abs(c[t]-e)/Math.sqrt(e+1)); } if(!(worst<4.5)) throw Error('counts stray '+worst.toFixed(1)+' standard deviations from the exponential');
    return 'radioactive decay (Rutherford and Soddy, 1902): 100,000 atoms, each with a 1% chance of decaying per tick and no memory; the survivors follow N₀e^(−λt) to within '+worst.toFixed(1)+' standard deviations at every checkpoint, and half are gone at tick '+half+' (law: '+th.toFixed(1)+')'; }
  // 2 no memory
  function checkMemory(shape=1){ const R=lcg(2), L=[]; for(let i=0;i<200000;i++){ const u=R()||1e-12; L.push(Math.pow(-Math.log(u),1/shape)*100); } const mean=a=>a.reduce((x,y)=>x+y,0)/a.length, m0=mean(L), olds=L.filter(x=>x>100).map(x=>x-100), m1=mean(olds); if(!(Math.abs(m1/m0-1)<.02)) throw Error('atoms that survived 100 ticks have '+m1.toFixed(1)+' ticks left on average, new ones '+m0.toFixed(1));
    return 'atoms do not age: of 200,000 radioactive atoms the average lifetime is '+m0.toFixed(1)+' ticks, and those that have already survived 100 ticks still have '+m1.toFixed(1)+' left on average, the same; an old radium atom is exactly as likely to decay in the next second as a new one'; }
  // 3 counting clicks
  function checkCounts(source='random'){ const R=lcg(3), rate=4, T=5000, counts=[]; if(source==='random'){ let t=0, k=0, bin=0; while(bin<T){ t+=-Math.log(R()||1e-12)/rate; while(t>=bin+1&&bin<T){ counts.push(k); k=0; bin++; } k++; } } else { for(let b=0;b<T;b++) counts.push(rate); }
    const m=counts.reduce((a,b)=>a+b,0)/T, v=counts.reduce((a,b)=>a+(b-m)**2,0)/T; if(!(Math.abs(v/m-1)<.06)) throw Error('variance/mean = '+(v/m).toFixed(3)+' (a Poisson counter gives 1)'); const p0=counts.filter(c=>c===0).length/T;
    return 'counting clicks: random decays at 4 per second, counted in 5,000 one-second windows, give mean '+m.toFixed(3)+' and variance '+v.toFixed(3)+', equal as the Poisson law demands; '+(p0*100).toFixed(1)+'% of windows hear no click at all (e⁻⁴ = 1.8%), which is how a Geiger counter’s randomness tells genuine decay from a clock'; }
  // 4 the curie
  function checkCurie(half=1600){ const lam=Math.log(2)/(half*YEAR), N=NA/226.025, A=lam*N; if(!(Math.abs(A/3.7e10-1)<.02)) throw Error('1 g of radium gives '+A.toExponential(3)+' decays per second');
    return 'the curie: one gram of radium-226 (half-life 1,600 years) holds '+N.toExponential(3)+' atoms, so it makes '+A.toExponential(3)+' decays every second; the unit named for the Curies (1910) was set to about this, 3.7 × 10¹⁰ per second, matched here to '+(Math.abs(A/3.7e10-1)*100).toFixed(1)+'%'; }
  // 5 secular equilibrium
  function bateman(t,l1,l2){ return l1/(l2-l1)*(Math.exp(-l1*t)-Math.exp(-l2*t)); }
  function checkEquilibrium(f=bateman){ const lRa=Math.log(2)/(1600*365.25), lRn=Math.log(2)/3.8235; let N1=1e6, N2=0; const dt=.001; for(let s=0;s<30000;s++){ const d1=lRa*N1*dt, d2=lRn*N2*dt; N1-=d1; N2+=d1-d2; } const ratio=lRn*N2/(lRa*N1), pred=f(30,lRa,lRn)*lRn/(lRa*Math.exp(-lRa*30)); if(!(Math.abs(ratio-pred)<1e-3&&ratio>.99)) throw Error('radon activity after 30 days '+ratio.toFixed(4)+' of radium’s, formula '+pred.toFixed(4));
    return 'secular equilibrium: sealed radium breeds radon (half-life 3.82 days) until radon decays as fast as it is made; after 30 days radon’s activity is '+(ratio*100).toFixed(2)+'% of radium’s, as Bateman’s formula (1910) predicts, which is why a sealed radium source reaches full strength in about a month'; }
  // 6 radiocarbon
  function checkCarbon(half=5730){ const R=lcg(6); let worst=0; for(let k=0;k<1000;k++){ const age=R()*40000, frac=Math.exp(-Math.log(2)/5730*age), back=-Math.log(frac)*half/Math.log(2); worst=Math.max(worst,Math.abs(back-age)); } if(!(worst<1e-6)) throw Error('ages come back off by '+worst.toFixed(0)+' years');
    const N=1/Math.pow(50/8267,2);
    return 'radiocarbon dating (Libby, 1949): carbon-14 decays with a half-life of 5,730 years, so a bone with 25% of its carbon-14 left is 11,460 years old; 1,000 random ages come back exactly, and to pin an age to ±50 years by counting decays you must count about '+Math.round(N).toLocaleString('en')+' of them (each decay counted adds only √N certainty)'; }
  // 7 shielding
  function checkShield(mu=.5){ const R=lcg(7), N=200000, x=[1,2,4,6]; const pass=x.map(()=>0); for(let i=0;i<N;i++){ const d=-Math.log(R()||1e-12)/.5; x.forEach((t,k)=>{ if(d>t) pass[k]++; }); } let worst=0; x.forEach((t,k)=>{ worst=Math.max(worst,Math.abs(pass[k]/N/Math.exp(-mu*t)-1)); }); if(!(worst<.03)) throw Error('transmission off by '+(worst*100).toFixed(1)+'%');
    return 'shielding: each ray travels a random distance before it is stopped, with no memory, so the share getting through a wall falls exponentially with thickness: '+pass.map(p=>(p/N*100).toFixed(1)+'%').join(', ')+' through 1, 2, 4, 6 units (law e^(−0.5x)); every half-value layer ('+(Math.log(2)/.5).toFixed(2)+' units) halves it again'; }
  // 8 Curie's law (Pierre Curie, 1895)
  function checkCurieLaw(power=1){ const Ts=[5,10,20,40,80], B=.05; const m=Ts.map(T=>Math.tanh(B/T)); const prod=m.map((v,i)=>v*Ts[i]**power); const spread=Math.max(...prod)/Math.min(...prod)-1; if(!(spread<.001)) throw Error('magnetisation × T^'+power+' varies by '+(spread*100).toFixed(1)+'%');
    const cold=Math.tanh(B/.01);
    return 'Curie’s law (Pierre Curie, 1895): tiny atomic magnets in a field line up a little, jostled by heat, so magnetisation falls as 1/temperature; m × T stays constant to '+(spread*100).toFixed(3)+'% from T = 5 to 80 (m = tanh(μB/kT)); only when very cold do they saturate ('+cold.toFixed(4)+')'; }
  // 9 the Curie point
  function meanField(T,Tc=1){ let m=1; for(let i=0;i<5000;i++) m=Math.tanh(Tc*m/T); return m; }
  function checkCuriePoint(Tc=1){ const below=meanField(.9,Tc), above=meanField(1.1,1), near=meanField(.99,Tc), pred=Math.sqrt(3*(1-.99)); if(!(below>.5&&above<1e-3&&Math.abs(near/pred-1)<.05)) throw Error('magnetisation '+below.toFixed(3)+' below, '+above.toExponential(1)+' above the Curie point');
    return 'the Curie point (Pierre Curie, 1895): a magnet’s atoms align each other, but heat fights back; in the mean-field model the magnetisation solves m = tanh(m·T_c/T): '+below.toFixed(3)+' at 90% of T_c, '+near.toFixed(3)+' just below it (√(3·0.01) = '+pred.toFixed(3)+'), and exactly 0 above, where iron (1,043 K) stops being a magnet'; }
  // 10 measuring a half-life from noisy counts
  function checkFit(bg=40){ const R=lcg(10), half=30, lam=Math.log(2)/half, t=[], c=[]; const pois=mu=>{ let L=Math.exp(-mu), k=0, p=1; if(mu>50){ const z=Math.sqrt(-2*Math.log(R()||1e-12))*Math.cos(2*Math.PI*R()); return Math.max(0,Math.round(mu+Math.sqrt(mu)*z)); } do{ k++; p*=R(); }while(p>L); return k-1; };
    for(let i=0;i<150;i++){ t.push(i); c.push(pois(500*Math.exp(-lam*i)+40)); }
    let bestL=0, bestA=0, bestLL=-Infinity; for(let l=.005;l<.06;l+=.00005){ const a=c.reduce((s,ci,i)=>s+Math.max(.0001,ci-bg)*Math.exp(-l*t[i]),0)/t.reduce((s,ti)=>s+Math.exp(-2*l*ti),0); let LL=0; for(let i=0;i<t.length;i++){ const mu=a*Math.exp(-l*t[i])+bg; LL+=c[i]*Math.log(mu)-mu; } if(LL>bestLL){ bestLL=LL; bestL=l; bestA=a; } }
    const est=Math.log(2)/bestL; if(!(Math.abs(est-half)<1)) throw Error('half-life estimated '+est.toFixed(2)+', true 30');
    return 'measuring a half-life from real-looking data: 150 noisy counts falling from 500 toward a steady background of 40 clicks; maximum likelihood finds a half-life of '+est.toFixed(2)+' (true 30), close because Poisson noise is honest about its size; leave the background out of the model and the same data give a half-life far too long'; }
  // 11 uranium–lead ages
  function checkAge(half=4.468e9){ const lam=Math.log(2)/half, R=lcg(11); let worst=0; for(let k=0;k<1000;k++){ const age=R()*4.6e9, ratio=Math.exp(Math.log(2)/4.468e9*age)-1, back=Math.log(1+ratio)/lam; worst=Math.max(worst,Math.abs(back-age)); } if(!(worst<1)) throw Error('ages come back off by '+(worst/1e6).toFixed(0)+' million years');
    const r=Math.exp(lam*4.54e9)-1;
    return 'uranium–lead ages: uranium-238 turns, through radium and radon, into lead-206 with a half-life of 4.468 billion years; a mineral holding '+r.toFixed(3)+' lead-206 atoms per uranium-238 is 4.54 billion years old, the age of the Earth (Patterson, 1956); 1,000 random ages come back to the year'; }
  // 12 radium is warm
  const QA={'Ra-226':4.871,'Rn-222':5.590,'Po-218':6.115,'Po-214':7.833};
  function checkHeat(q=QA){ const A=Math.log(2)/(1600*YEAR)*NA/226.025, alone=A*q['Ra-226']*MEV, all=A*Object.values(q).reduce((a,b)=>a+b,0)*MEV+A*1.4*MEV, cal=w=>w*3600/4.184; if(!(cal(alone)>20&&cal(alone)<30&&cal(all)>100&&cal(all)<160)) throw Error('heat '+cal(alone).toFixed(0)+' / '+cal(all).toFixed(0)+' cal per hour');
    return 'radium is warm (Pierre Curie and Albert Laborde, 1903): one gram of radium’s own alpha decays release '+alone.toFixed(3)+' W ('+cal(alone).toFixed(0)+' calories an hour); once its short-lived daughters (radon, polonium-218, polonium-214 and their beta decays) build up, about '+all.toFixed(2)+' W ('+cal(all).toFixed(0)+' cal/h), enough to melt its own weight in ice every hour or so, for centuries'; }
  // 13 Geiger–Nuttall: faster alphas, shorter lives
  const GN=[['Po-212',84,8.954,2.99e-7],['Po-214',84,7.833,1.643e-4],['Po-218',84,6.115,185.9],['Po-210',84,5.407,1.196e7],['Rn-222',86,5.590,3.3035e5],['Ra-226',88,4.871,5.05e10],['Th-232',90,4.083,4.43e17],['U-238',92,4.270,1.41e17],['U-234',92,4.858,7.75e12]];
  function checkGeiger(data=GN){ const x=data.map(d=>(d[1]-2)/Math.sqrt(d[2])), y=data.map(d=>Math.log10(d[3])), n=x.length, mx=x.reduce((a,b)=>a+b)/n, my=y.reduce((a,b)=>a+b)/n; let sxy=0,sxx=0,syy=0; for(let i=0;i<n;i++){ sxy+=(x[i]-mx)*(y[i]-my); sxx+=(x[i]-mx)**2; syy+=(y[i]-my)**2; } const r=sxy/Math.sqrt(sxx*syy); if(!(r>.98)) throw Error('correlation '+r.toFixed(3));
    return 'the Geiger–Nuttall law (1911), explained by Gamow’s tunnelling (1928): for 9 alpha emitters from polonium-212 (0.3 microseconds) to thorium-232 (14 billion years), the logarithm of the half-life lines up with charge ÷ √(alpha energy) with correlation '+r.toFixed(4)+'; a 2× faster alpha means a lifetime shorter by a factor of up to 10²⁴'; }
  // 14 a law no atom obeys
  function ensemble({N=20000,mode='random',R=lcg(14)}={}){ const L=[]; for(let i=0;i<N;i++) L.push(mode==='random'?-Math.log(R()||1e-12)*100:100+(R()-.5)*20); const T=[0,50,100,150,200]; const S=T.map(t=>L.filter(x=>x>t).length/N); return S; }
  function checkLaw(f=ensemble){ const a=f({}), b=f({mode:'clock'}); const r1=a[1]/a[0], r2=a[3]/a[2], q1=b[1]/b[0], q2=b[3]/b[2]; if(!(Math.abs(r1-r2)<.02&&Math.abs(r1-Math.exp(-.5))<.02)) throw Error('random atoms: survival over 50 ticks is '+r1.toFixed(3)+' early and '+r2.toFixed(3)+' late');
    if(!(Math.abs(q1-q2)>.5)) throw Error('control (clockwork atoms) also self-similar');
    return 'a law no atom obeys: no single atom has a half-life (each is all or nothing), yet 20,000 memoryless atoms together lose the same fraction in every equal span, '+(1-r1).toFixed(3)+' in the first 50 ticks and '+(1-r2).toFixed(3)+' in ticks 100–150; clockwork atoms that each last about 100 ticks (control) keep '+(q1*100).toFixed(0)+'% early and '+(q2*100).toFixed(0)+'% late, no half-life at all'; }
  const CHECKS=[['1','checkDecay'],['2','checkMemory'],['3','checkCounts'],['4','checkCurie'],['5','checkEquilibrium'],['6','checkCarbon'],['7','checkShield'],['8','checkCurieLaw'],['9','checkCuriePoint'],['10','checkFit'],['11','checkAge'],['12','checkHeat'],['13','checkGeiger']];
  const API={lcg,decay,checkDecay,checkMemory,checkCounts,checkCurie,bateman,checkEquilibrium,checkCarbon,checkShield,checkCurieLaw,meanField,checkCuriePoint,checkFit,checkAge,QA,checkHeat,GN,checkGeiger,ensemble,checkLaw,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkLaw();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=CURIE_LIB;
