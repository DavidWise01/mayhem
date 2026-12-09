// REACTOR_LIB: Cellular Warfare XXI — "next" after radioactivity: the fission reactor, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the inhour equation — six groups of delayed neutrons turn a 0.1 s runaway into a 55 s climb a person can steer.
// 6 in: what a chain reaction needs (eta, moderation, moderator choice, enrichment, the prompt period, the delayed neutrons).
// 6 out: reactors in the world (fuel per year, decay heat, the xenon pit, past one dollar, the blue glow, the neutrino source).
// Scope: power reactors, control and safety only; no critical masses, no weapons physics.
// v0+87: built under numguard (numbers from code; no placeholder faults) and slugguard.
const REACTOR_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const J=200e6*1.602176634e-19, NA=6.02214076e23, beta=0.0065, AI=[0.033,0.219,0.196,0.395,0.115,0.042], LI=[0.0124,0.0305,0.111,0.301,1.14,3.01];
  const xi=A=>A===1?1:1+(A-1)*(A-1)/(2*A)*Math.log((A-1)/(A+1));
  const eta=(e,sa8)=>2.43*585*e/(681*e+sa8*(1-e));
  const period=(rho,L,lam)=>{ const f=w=>w*L+AI.reduce((s,x,i)=>s+beta*x*w/(w+lam[i]),0); let lo=1e-9,hi=1e4; for(let k=0;k<300;k++){ const m=Math.sqrt(lo*hi); f(m)>rho?hi=m:lo=m; } return 1/lo; };
  const INPUTS={checkEta:['2.43','585','681','2.68','0.72','99.28','26.8','1'],checkModerator:['2','0.025','12','1','24'],checkRatio:['0.927','49.2','0.664','0.510','10.6','0.0013','4.7','0.0035','0.0664'],
    checkEnrich:['585','681','0.35','0.72','0.035','3.5','2.43','0.0035','1'],checkPrompt:['10⁻⁴','0.001','1','10⁻²'],checkDelay:['0.0065','0.0124','3.01','0.124','6'],checkInhour:['0.1','0.65','0.0001','0.001','10⁻⁴','0.0065','0.01','6'],
    checkFuel:['235','300','3','200','24','45','33','1','3×10⁸'],checkDecay:['0.0622','0.2','3000','1','3600','0.00622'],checkXenon:['6.57','9.14','65.7'],
    checkPromptCrit:['1.5','10⁻³','0.0065','3','0.5'],checkCherenkov:['1.33','0.511','1.0'],checkAntinu:['6','3','200','1956','0.6'],checkCritic:['5','3','2','1','0.005']};

  // 1 · neutrons per neutron absorbed in natural uranium
  function checkEta(sa8=2.68){ const e=eta(0.0072,sa8);
    if(!(Math.abs(e-1.353)<0.005)) throw Error('eta '+e.toFixed(3));
    return 'each uranium-235 fission frees 2.43 neutrons, but in natural uranium (0.72% U-235) the 99.28% that is uranium-238 also swallows them; per thermal neutron absorbed in the fuel, η = 2.43 × 585 / (681 + 2.68 × '+(99.28/0.72).toFixed(1)+') = '+e.toFixed(3)+' new neutrons: barely more than 1, so almost nothing may be wasted'; }

  // 2 · slowing the neutrons down
  function checkModerator(A=12){ const L=Math.log(2e6/0.025), n=L/xi(A), nH=L/xi(1);
    if(!(Math.abs(n-115.3)<1)) throw Error(n.toFixed(1)+' collisions');
    return 'fission neutrons are born at about 2 MeV but U-235 catches them best at 0.025 eV; each collision cuts the energy by a fixed average log step ξ = '+xi(A).toFixed(4)+' in carbon, so ln(2 MeV / 0.025 eV) = '+L.toFixed(2)+' needs '+n.toFixed(1)+' bounces off carbon, against '+nH.toFixed(1)+' off hydrogen, which is the neutron\'s own mass'; }

  // 3 · which moderator
  function checkRatio(saH=0.664){ const W=0.927*49.2/saH, D=0.510*10.6/0.0013, C=xi(12)*4.7/0.0035;
    if(!(Math.abs(W-68.7)<1)) throw Error('water ratio '+W.toFixed(1));
    return 'a moderator must slow neutrons without eating them: slowing power over absorption, ξσs/σa, is '+W.toFixed(1)+' for light water, '+C.toFixed(0)+' for graphite ('+xi(12).toFixed(4)+' × 4.7 / 0.0035) and '+D.toFixed(0)+' for heavy water; hydrogen slows best but steals neutrons, so with only '+eta(0.0072,2.68).toFixed(3)+' to spare, natural uranium runs on graphite or heavy water, never on plain water'; }

  // 4 · enrichment
  function checkEnrich(e=0.035){ const h=eta(e,2.68);
    if(!(Math.abs(h-1.883)<0.005)) throw Error('eta at enrichment '+e+': '+h.toFixed(3));
    return 'raising uranium-235 from 0.72% to 3.5% lifts η from '+eta(0.0072,2.68).toFixed(3)+' to '+h.toFixed(3)+': enough spare neutrons to pay for light water\'s appetite, which is why most of the world\'s reactors burn enriched fuel in ordinary water'; }

  // 5 · prompt neutrons alone
  function checkPrompt(L=1e-4){ const T=L/0.001, g=Math.exp(1/T);
    if(!(Math.abs(T-0.1)<0.001)) throw Error('prompt period '+T+' s');
    return 'a neutron in a water reactor lives about 10⁻⁴ s from birth to absorption; if every neutron came at once, an excess of only 0.001 per generation gives a period L/ρ = '+T.toFixed(3)+' s: the power would multiply '+g.toFixed(0)+' times in 1 second, far faster than any rod can move'; }

  // 6 · the delayed neutrons
  function checkDelay(l1=0.0124){ const lam=[l1].concat(LI.slice(1)), m=AI.reduce((s,x,i)=>s+x/lam[i],0);
    if(!(Math.abs(m-13.03)<0.05)) throw Error('mean delay '+m.toFixed(2)+' s');
    return 'but 0.0065 of fission neutrons ('+(beta*100).toFixed(2)+'%) are not prompt: they come out of fission fragments that decay first, in 6 groups with decay constants 0.0124 to 3.01 per second and relative yields '+AI.join(', ')+'; one neutron in '+(1/beta).toFixed(0)+' is late; weighted together they arrive '+m.toFixed(2)+' s late on average (Roberts, Meyer and Wang, 1939)'; }

  // 7 · CENTRE · the inhour equation
  function checkInhour(rho=0.001){ if(rho>=beta) throw Error('ρ = '+rho+' is past β = 0.0065: prompt critical, delayed neutrons no longer matter'); const T=period(rho,1e-4,LI), r=T/0.1;
    if(!(Math.abs(T-55.0)<0.5)) throw Error('inhour period '+T.toFixed(1)+' s');
    return 'the inhour equation ρ = ωL + Σ βᵢω/(ω + λᵢ), solved for the same ρ = 0.001 with all 6 delayed groups, gives a period of '+T.toFixed(1)+' s, not 0.1: '+r.toFixed(0)+' times slower, doubling every '+(T*Math.LN2).toFixed(0)+' s; the 0.65% of late neutrons hold the whole reaction back to their pace, which is what lets people and control rods steer it (Fermi, 1942)'; }

  // 8 · fuel for a year
  function checkFuel(Pth=3e9){ const kg=Pth*3.15576e7/J*235/(NA*1000), coal=Pth*3.15576e7/24e6/1e9, bu=45e3*1e6*86400/J*235/(NA*1000)/1000*100;
    if(!(Math.abs(kg-1153)<10)) throw Error(kg.toFixed(0)+' kg a year');
    return 'a 3 GW thermal reactor (about 1 GW of electricity at 33%) at 200 MeV a fission splits '+kg.toFixed(0)+' kg of uranium a year, against '+coal.toFixed(2)+' million tonnes of coal at 24 MJ/kg; fuel taken out at 45 GWd per tonne has had only '+bu.toFixed(2)+'% of its heavy atoms split'; }

  // 9 · decay heat after shutdown
  function checkDecay(c=0.0622){ const T=3.15576e7, P=t=>c*(Math.pow(t,-0.2)-Math.pow(t+T,-0.2)), p1=c*(1-Math.pow(1+T,-0.2)), ph=P(3600);
    if(!(Math.abs(ph-0.01012)<0.0002)) throw Error('decay heat at 1 h '+(ph*100).toFixed(2)+'%');
    return 'stopping the chain reaction does not stop the fission fragments decaying; after a year at power, the Way–Wigner rule P/P₀ = 0.0622[t^−0.2 − (t+T)^−0.2] gives '+(p1*100).toFixed(2)+'% of full power one second after shutdown and '+(ph*100).toFixed(2)+'% after an hour: '+(ph*3000).toFixed(1)+' MW still pouring out of a 3000 MW core, which must be cooled (Fukushima Daiichi, 2011)'; }

  // 10 · the xenon pit
  function checkXenon(hI=6.57){ const lI=Math.LN2/hI, lX=Math.LN2/9.14, t=Math.log(lI/lX)/(lI-lX);
    if(!(Math.abs(t-11.13)<0.05)) throw Error('xenon peak at '+t.toFixed(2)+' h');
    return 'iodine-135 (half-life 6.57 h) made in fission decays into xenon-135 (9.14 h), the strongest neutron absorber known; after a shutdown nothing burns the xenon away, so it piles up and peaks at t = ln(λ_I/λ_X)/(λ_I − λ_X) = '+t.toFixed(2)+' h, often leaving too little reactivity to restart: the xenon pit'; }

  // 11 · past one dollar (AMBER: reconstructed reactivity)
  function checkPromptCrit(dollars=1.5){ const rho=dollars*beta; if(rho<=beta) throw Error(dollars+' dollars is below prompt critical'); const T=1e-3/(rho-beta), g=Math.exp(3/T);
    if(!(Math.abs(T-0.308)<0.005)) throw Error('prompt period '+T.toFixed(3)+' s');
    return 'reactivity measured in units of β is in dollars; past 1 dollar the prompt neutrons alone keep the chain going and the delay no longer brakes it; at 1.5 dollars in a graphite core with 10⁻³ s neutron lifetime, the period is '+T.toFixed(3)+' s and power multiplies '+g.toFixed(0)+' times in 3 s, the shape of the Chernobyl excursion of 1986 (AMBER: the reactivity inserted there is reconstructed, not measured)'; }

  // 12 · the blue glow
  function checkCherenkov(n=1.33){ const b=1/n, T=0.511*(1/Math.sqrt(1-b*b)-1);
    if(!(Math.abs(T-0.264)<0.002)) throw Error('Cherenkov threshold '+T);
    return 'an electron faster than light travels in water, c/n with n = 1.33, throws off a shock-wave of light, as a jet does with sound; that needs v > '+b.toFixed(3)+'c, a kinetic energy above '+(T*1000).toFixed(0)+' keV, which fission-product beta electrons easily have: the blue glow of a pool reactor (Cherenkov, 1934)'; }

  // 13 · the brightest neutrino source on Earth
  function checkAntinu(per=6){ const r=3e9/J*per;
    if(!(Math.abs(r/5.62e20-1)<0.01)) throw Error(r.toExponential(2)+' per second');
    return 'each fission\'s neutron-rich fragments beta-decay about '+per+' times, each sending out an antineutrino; a 3 GW core does '+(3e9/J).toExponential(2)+' fissions a second, so it shines '+r.toExponential(2)+' antineutrinos a second through its walls and the planet: the source Cowan and Reines used to catch the neutrino in 1956'; }

  const CRITIC=[
    ['LIT','checkEta','measured cross sections'],['LIT','checkModerator','kinematics'],['LIT','checkRatio','measured cross sections'],
    ['LIT','checkEnrich','the same formula'],['LIT','checkPrompt','arithmetic'],['LIT','checkDelay','measured groups'],
    ['LIT','checkInhour','the strongest: control, solved'],['LIT','checkFuel','arithmetic'],['LIT','checkDecay','an empirical fit, good to tens of percent'],
    ['LIT','checkXenon','measured half-lives'],['AMBER','checkPromptCrit','the reactivity inserted is reconstructed'],['LIT','checkCherenkov','kinematics'],['LIT','checkAntinu','measured in 1956']];
  const CLAIMS=[
    ['delayed neutrons are what make a reactor steerable', ()=>{ try{ return period(0.001,1e-4,LI)/(1e-4/0.001)>100; }catch(er){ return false; } }],
    ['most of the uranium in spent fuel was never split', ()=>{ try{ return /only [0-4]\.\d+% of its heavy atoms/.test(checkFuel()); }catch(er){ return false; } }],
    ['shutting a reactor down makes it cold', ()=>0.0622*(1-Math.pow(1+3.15576e7,-0.2)) < 0.001],
    ['fission neutrons are born slow', ()=>2e6/0.025 < 10],
    ['below one dollar a reactor runs away in a blink', ()=>period(0.005,1e-4,LI) < 1]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('shutting a reactor down makes it cold'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length, T5=period(0.005,1e-4,LI);
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the inhour equation; weakest: the excursion past one dollar, resting on a reconstructed reactivity; of five claims it accepts 2 and rejects 3: "shutting down makes it cold" (decay heat is '+(0.0622*(1-Math.pow(1+3.15576e7,-0.2))*100).toFixed(1)+'% a second later), "fission neutrons are born slow" (2 MeV is '+(2e6/0.025).toExponential(0)+' times thermal), and "below one dollar it runs away in a blink" (at 0.005, just under β, the period is still '+T5.toFixed(1)+' s)'; }

  const CHECKS=[['1','checkEta'],['2','checkModerator'],['3','checkRatio'],['4','checkEnrich'],['5','checkPrompt'],['6','checkDelay'],['7','checkInhour'],['8','checkFuel'],['9','checkDecay'],['10','checkXenon'],['11','checkPromptCrit'],['12','checkCherenkov'],['13','checkAntinu']];
  const API={lcg,xi,eta,period,INPUTS,CRITIC,CLAIMS,checkEta,checkModerator,checkRatio,checkEnrich,checkPrompt,checkDelay,checkInhour,checkFuel,checkDecay,checkXenon,checkPromptCrit,checkCherenkov,checkAntinu,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=REACTOR_LIB;
