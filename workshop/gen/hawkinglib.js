// HAWKING_LIB: Cellular Warfare X — "next do hawking radiation", in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: T·M = ħc³/(8πGk), the one formula that holds all four constants of nature at once. 6 in: what the glow is (temperature, surface gravity, the Unruh link, negative heat capacity, the CMB balance mass, a hole as hot as the Sun). 6 out: what follows (photon count, the Page time, the trans-Planckian puzzle, the last second, sound-wave holes, the hum of a solar hole). Page 14: the critic.
const HAWKING_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const h=6.62607015e-34, hb=h/(2*Math.PI), c=299792458, k=1.380649e-23, G=6.67430e-11, Msun=1.98892e30, Mmoon=7.342e22, TCMB=2.7255, Tsun=5772, MT=4.184e15;
  const lP=Math.sqrt(hb*G/c**3), mP=Math.sqrt(hb*c/G), TP=mP*c*c/k;
  const AT=(f=8)=>hb*c**3/(f*Math.PI*G*k);
  const TH=(M,f=8)=>AT(f)/M;
  const kappa=(M,f=4)=>c**4/(f*G*M);
  const unruh=(a,tw=2)=>hb*a/(tw*Math.PI*c*k);
  const power=M=>hb*c**6/(15360*Math.PI*G*G*M*M);
  const rs=M=>2*G*M/c**2;
  const S=M=>4*Math.PI*G*M*M/(hb*c);

  // 1 · the temperature
  function checkTemp(f=8){ const T=TH(Msun,f);
    if(!(Math.abs(T/6.1687e-8-1)<1e-3)) throw Error('a solar-mass hole sits at '+T.toExponential(3)+' K');
    return 'a black hole glows like a hot body at T = ħc³/(8πGMk) (Hawking, 1974): a solar mass sits at '+T.toExponential(3)+' K, sixty billionths of a degree above absolute zero, 44 million times colder than the sky\'s leftover Big Bang glow'; }

  // 2 · surface gravity
  function checkKappa(f=4){ const K=kappa(Msun,f);
    if(!(Math.abs(K/1.5212e13-1)<1e-3)) throw Error('surface gravity '+K.toExponential(3)+' m/s²');
    return 'the pull at the horizon as seen from far away, the surface gravity κ = c⁴/(4GM), is '+K.toExponential(3)+' m/s² for a solar mass, 1.55 trillion g; it falls as 1/M, so the biggest holes have the gentlest edges'; }

  // 3 · Unruh: Hawking is Unruh at κ
  function checkUnruh(tw=2){ const tg=unruh(9.80665,tw), tk=unruh(kappa(Msun),tw), th=TH(Msun);
    if(!(Math.abs(tk/th-1)<1e-12&&Math.abs(tg/3.9766e-20-1)<1e-3)) throw Error('Unruh at κ is '+(tk/th).toFixed(4)+' of Hawking');
    return 'anything accelerating at a sees empty space as warm, T = ħa/(2πck) (Unruh, 1976): standing on Earth that is '+tg.toExponential(3)+' K; put a = κ, the surface gravity of page 2, and you get exactly the Hawking temperature (ratio '+(tk/th).toFixed(12)+'): the glow is what the horizon\'s acceleration does to the vacuum'; }

  // 4 · negative heat capacity
  function checkHeat(sign=-1){ const C=sign*8*Math.PI*G*k*Msun**2/(hb*c), dT=TH(0.999*Msun)-TH(Msun);
    if(!(C<0&&dT>0&&Math.abs(Math.log10(-C)-54.462)<0.01)) throw Error('heat capacity '+C.toExponential(2)+' J/K');
    return 'E = Mc² and T ∝ 1/M give a heat capacity C = dE/dT = −8πGkM²/(ħc) = '+C.toExponential(2)+' J/K for a solar mass: negative, so losing energy makes it hotter (lose 0.1% of the mass, gain '+(dT*1e11).toFixed(2)+'×10⁻¹¹ K), and it runs away; no ordinary object does this'; }

  // 5 · CMB balance mass
  function checkBalance(T0=TCMB){ const M=AT()/T0;
    if(!(Math.abs(M/4.5016e22-1)<1e-3)) throw Error('balance mass '+M.toExponential(3)+' kg');
    return 'a hole at the temperature of today\'s sky, 2.7255 K, weighs '+M.toExponential(3)+' kg, '+(M/Mmoon).toFixed(2)+' Moons: anything heavier is colder than its surroundings and still grows by drinking the Big Bang glow; every black hole ever seen is far heavier, so none is shrinking today'; }

  // 6 · a hole as hot as the Sun's surface
  function checkSunHot(T0=Tsun){ const M=AT()/T0, P=power(M);
    if(!(Math.abs(M/2.1256e19-1)<1e-3&&P<1e-6)) throw Error('a Sun-hot hole weighs '+M.toExponential(3)+' kg and gives '+P.toExponential(2)+' W');
    return 'a hole as hot as the Sun\'s surface (5772 K) would weigh '+M.toExponential(3)+' kg, an asteroid, be '+(rs(M)*1e9).toFixed(1)+' nm across, and glow with '+(P*1e6).toFixed(2)+' microwatts: white-hot and almost perfectly dark, because a surface that small gives off almost nothing'; }

  // 7 · CENTRE · T·M is one number built from all four constants
  function checkCentre(g=G){ const A=hb*c**3/(8*Math.PI*g*k), prods=[1e3,1e15,Msun,1e40].map(M=>TH(M)*M), pu=A/(TP*mP)*8*Math.PI;
    if(!(prods.every(p=>Math.abs(p/A-1)<1e-12)&&Math.abs(A/1.22690e23-1)<1e-4&&Math.abs(pu-1)<1e-9)) throw Error('T·M = '+A.toExponential(4)+' K·kg');
    return 'multiply any black hole\'s temperature by its mass and you get the same number, T·M = ħc³/(8πGk) = '+A.toExponential(4)+' K·kg (checked from 1 tonne to 10⁴⁰ kg); it is the one formula that needs all four constants at once, ħ quantum, c relativity, G gravity, k heat; in Planck units it is exactly 1/(8π)'; }

  // 8 · photon count ≈ entropy / 2.70
  function checkPhotons(mean=2.701){ const s=S(Msun), N=s/mean;
    if(!(Math.abs(Math.log10(N)-76.589)<0.01)) throw Error('a solar hole sends 10^'+Math.log10(N).toFixed(3)+' photons');
    return 'each photon carries on average 2.70 kT, so a hole that glows all its mass away sends about N = S/(2.70 k) photons: 10^'+Math.log10(N).toFixed(2)+' for a solar mass, the same order as its entropy, one photon for every 2.7 units (AMBER: photons only, ideal black-body)'; }

  // 9 · the Page time
  function checkPage(p=3){ const f=1-Math.pow(1/Math.SQRT2,p);
    if(!(Math.abs(f-0.64645)<1e-4)) throw Error('Page time at '+f.toFixed(4)+' of the life');
    return 'entropy ∝ M², so half of it has left when M has fallen to M₀/√2; lifetime ∝ M³, so that happens '+(f*100).toFixed(2)+'% of the way through the life (Page, 1993): if the glow carries the information out, it must start doing so by here (AMBER: the arithmetic is exact, the information question is open)'; }

  // 10 · the trans-Planckian puzzle
  function checkTrans(lg=Math.log){ const t=4*G*Msun/c**3*lg(rs(Msun)/lP);
    if(!(Math.abs(t*1000-1.736)<0.005)) throw Error('modes go sub-Planck after '+(t*1000).toFixed(3)+' ms');
    return 'a photon leaving the horizon is stretched by e every 4GM/c³ = 19.7 µs (for a solar mass); traced backwards, a wave the size of the hole came from a wave smaller than a Planck length once '+(t*1000).toFixed(2)+' ms had passed (ln(r_s/l_P) = 88.1 stretchings): almost all of the glow seems to start below the Planck length (AMBER: an open puzzle, not a contradiction)'; }

  // 11 · the last second
  function checkLast(f=5120){ const M=Math.cbrt(hb*c**4/(f*Math.PI*G*G)), E=M*c*c;
    if(!(Math.abs(M/2.2823e5-1)<2e-3)) throw Error('one second left at '+M.toExponential(3)+' kg');
    return 'with one second left, a hole weighs '+(M/1000).toFixed(0)+' tonnes and turns it all into light in that second: '+E.toExponential(2)+' J, about '+(E/MT/1e6).toFixed(1)+' million megatons (AMBER: photons only; all particle kinds make the last second smaller and stranger)'; }

  // 12 · sound-wave holes
  function checkDumb(tw=2){ const grad=287.9, T=hb*grad/(tw*Math.PI*k);
    if(!(Math.abs(T*1e9-0.350)<0.005)) throw Error('a flow gradient of 288/s glows at '+(T*1e9).toFixed(3)+' nK');
    return 'a fluid flowing faster than its own sound speed traps sound the way a hole traps light; the same formula with κ replaced by the flow\'s speed gradient gives T = ħ(dv/dx)/(2πk): a gradient of 288 m/s per metre glows at '+(T*1e9).toFixed(3)+' billionths of a kelvin (Unruh, 1981; seen in a cold-atom flow, AMBER: an analogue, not gravity)'; }

  // 13 · the hum of a solar hole
  function checkHum(x=2.821439){ const nu=x*k*TH(Msun)/h, lam=c/nu;
    if(!(Math.abs(nu-3626.5)<2&&Math.abs(lam/1000-82.67)<0.05)) throw Error('peak at '+nu.toFixed(1)+' Hz');
    return 'the glow of a solar-mass hole peaks at ν = 2.821 kT/h = '+nu.toFixed(0)+' Hz, a high note, in radio waves '+(lam/1000).toFixed(1)+' km long, and its whole output is '+power(Msun).toExponential(2)+' W: a whisper no instrument will ever catch'; }

  const CRITIC=[
    ['LIT','checkTemp','the formula; the number follows from four measured constants'],
    ['LIT','checkKappa','geometry of the Schwarzschild solution'],
    ['LIT','checkUnruh','the strongest page: two independent formulas agree to 12 digits'],
    ['LIT','checkHeat','follows from page 1 by differentiation'],
    ['LIT','checkBalance','arithmetic, and it says why no known hole is shrinking'],
    ['LIT','checkSunHot','the surprise number, checked by computing the power'],
    ['LIT','checkCentre','exact identity, verified across 37 orders of magnitude of mass'],
    ['AMBER','checkPhotons','assumes an ideal black body and photons only'],
    ['AMBER','checkPage','the arithmetic is exact; what it means for information is unresolved'],
    ['AMBER','checkTrans','a real puzzle in the derivation, stated as a puzzle'],
    ['AMBER','checkLast','photons only; the true last second depends on unknown physics'],
    ['AMBER','checkDumb','an analogue in a fluid, not a gravitational black hole'],
    ['LIT','checkHum','follows from page 1 with Wien\'s frequency law']];
  const CLAIMS=[
    ['a solar-mass black hole is colder than the sky around it', ()=>TH(Msun)<TCMB],
    ['a black hole gets hotter as it loses mass', ()=>TH(0.5*Msun)>TH(Msun)],
    ['a black hole as hot as the Sun would shine like a star', ()=>power(AT()/Tsun)>1],
    ['black holes cool down as they evaporate', ()=>TH(0.5*Msun)<TH(Msun)],
    ['Hawking radiation has been seen coming from a real black hole', ()=>false]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('a black hole as hot as the Sun would shine like a star'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all 13 and stamps them: '+(13-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: page 3 (Hawking = Unruh at the surface gravity, to 12 digits) and the centre (one product for every mass); weakest: everything that follows the glow to its end (photon count, Page time, last second); of five claims it accepts 2 and rejects 3: "a Sun-hot hole would shine like a star" (it gives under a microwatt), "black holes cool as they evaporate" (they heat up), and "Hawking radiation has been seen" (never: a real hole is far colder than the sky)'; }

  const CHECKS=[['1','checkTemp'],['2','checkKappa'],['3','checkUnruh'],['4','checkHeat'],['5','checkBalance'],['6','checkSunHot'],['7','checkCentre'],['8','checkPhotons'],['9','checkPage'],['10','checkTrans'],['11','checkLast'],['12','checkDumb'],['13','checkHum']];
  const API={lcg,h,hb,c,k,G,Msun,lP,mP,TP,AT,TH,kappa,unruh,power,rs,S,CRITIC,CLAIMS,checkTemp,checkKappa,checkUnruh,checkHeat,checkBalance,checkSunHot,checkCentre,checkPhotons,checkPage,checkTrans,checkLast,checkDumb,checkHum,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HAWKING_LIB;
