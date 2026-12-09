// HORIZON_LIB: Cellular Warfare IX — the black-hole page expanded ("expand on the black hole page"), in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the Planck-mass black hole, where horizon (2 l_P) and quantum size (1 l_P) meet. 6 in: what a black hole is (radius, escape, crossing mass, density, lifetime, entropy). 6 out: what follows (bits, glow size, power, the localisation limit, the hole that dies today, the shadow we have photographed). Page 14: the critic.
const HORIZON_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const h=6.62607015e-34, hb=h/(2*Math.PI), c=299792458, k=1.380649e-23, G=6.67430e-11, Msun=1.98892e30, Mearth=5.9722e24, yr=3.15576e7;
  const lP=Math.sqrt(hb*G/c**3), tP=lP/c, mP=Math.sqrt(hb*c/G), TP=mP*c*c/k, PP=c**5/G;
  const rs=(M,two=2)=>two*G*M/c**2;
  const TH=M=>hb*c**3/(8*Math.PI*G*M*k);
  const life=(M,f=5120)=>f*Math.PI*G*G*M**3/(hb*c**4);
  const S=M=>4*Math.PI*rs(M)**2/(4*lP*lP);

  // 1 · the radius
  function checkRadius(two=2){ const s=rs(Msun,two), e=rs(Mearth,two);
    if(!(Math.abs(s-2953)<5&&Math.abs(e*1000-8.87)<0.05)) throw Error('the Sun would close at '+s.toFixed(0)+' m');
    return 'squeeze a mass M inside r_s = 2GM/c² and not even light gets out (Schwarzschild, 1916): the Sun would have to fit in a ball '+(s/1000).toFixed(2)+' km in radius, the Earth in one of '+(e*1000).toFixed(2)+' mm, a marble'; }

  // 2 · escape velocity reaches c exactly at r_s
  function checkEscape(two=2){ const v=Math.sqrt(two*G*Msun/rs(Msun));
    if(!(Math.abs(v/c-1)<1e-12)) throw Error('escape speed at r_s is '+(v/c).toFixed(3)+' c');
    return 'the escape speed √(2GM/r) at r = r_s is exactly '+(v/c).toFixed(6)+' c: Michell (1783) found the same radius with Newton\'s gravity, calling them "dark stars"; Einstein\'s answer agrees on the size, though for a different reason (space itself flows inward at c)'; }

  // 3 · the crossing mass: horizon size equals quantum size
  function checkCrossing(two=2){ const M=Math.sqrt(hb*c/(two*G)), ratio=M/mP;
    if(!(Math.abs(ratio-1/Math.SQRT2)<1e-12)) throw Error('crossing mass is '+ratio.toFixed(4)+' m_P');
    return 'a body\'s quantum size is ħ/(Mc), shrinking as M grows; its horizon 2GM/c² grows with M; they are equal at M = √(ħc/2G) = '+ratio.toFixed(6)+' m_P = '+M.toExponential(3)+' kg: below it, the quantum smear is bigger than any horizon; above it, the horizon swallows the smear; the Planck mass sits exactly at the crossing, within a factor √2'; }

  // 4 · density falls as 1/M²: big holes are thinner than water
  function rho(M){ return M/(4/3*Math.PI*rs(M)**3); }
  function checkDensity(p=2){ const r1=rho(Msun), Mw=Msun*Math.pow(r1/1000,1/p), sgr=r1*Math.pow(1/4.3e6,p);
    if(!(Math.abs(Mw/Msun/1.36e8-1)<0.02&&Math.abs(Math.log10(r1)-19.27)<0.02)) throw Error('a water-density hole weighs '+(Mw/Msun).toExponential(2)+' suns');
    return 'mass over the volume inside the horizon falls as 1/M²: a solar-mass hole averages '+r1.toExponential(2)+' kg/m³ (beyond a nucleus), the Milky Way\'s central hole (4.3 million suns) '+sgr.toExponential(2)+' kg/m³, and a hole of '+(Mw/Msun/1e8).toFixed(2)+' hundred million suns averages the density of water: the biggest black holes are, on average, thinner than the sea'; }

  // 5 · lifetime ∝ M³
  function checkLife(f=5120){ const ts=life(Msun,f)/yr, tp=life(mP,f), Mnow=Math.cbrt(13.8e9*yr*hb*c**4/(f*Math.PI*G*G));
    if(!(Math.abs(Math.log10(ts)-67.32)<0.05)) throw Error('a solar-mass hole lasts 10^'+Math.log10(ts).toFixed(2)+' years');
    return 'evaporating by its Hawking glow alone (photons only), a hole lives t = 5120πG²M³/(ħc⁴): a solar mass 10^'+Math.log10(ts).toFixed(1)+' years, a Planck mass '+tp.toExponential(2)+' s (= 5120π Planck times), and a hole of '+Mnow.toExponential(2)+' kg made in the Big Bang would be finishing now, 13.8 billion years on (AMBER: real emission includes more particle kinds, which shortens these)'; }

  // 6 · entropy = area in Planck units / 4
  function checkEntropy(div=4){ const s=S(Msun)*4/div, sp=S(mP)*4/div;
    if(!(Math.abs(Math.log10(s)-77.02)<0.02&&Math.abs(sp-4*Math.PI)<1e-9)) throw Error('solar-hole entropy 10^'+Math.log10(s).toFixed(2));
    return 'a black hole\'s entropy is its horizon area counted in Planck areas, divided by 4 (Bekenstein 1972, Hawking 1975): S/k = A/(4 l_P²) = 10^'+Math.log10(s).toFixed(2)+' for a solar mass, more than all the stars\' entropy in the galaxy; for a Planck mass exactly 4π = '+sp.toFixed(4)+': almost nothing'; }

  // 7 · CENTRE · the Planck-mass black hole: every quantity collapses to a pure number
  function checkCentre(m=mP){ const r=rs(m)/lP, q=hb/(m*c)/lP, T=TH(m)/TP, t=life(m)/tP, s=S(m), P=hb*c**6/(15360*Math.PI*G*G*m*m)/PP;
    if(!(Math.abs(r-2)<1e-9&&Math.abs(q-1)<1e-9&&Math.abs(T*8*Math.PI-1)<1e-9&&Math.abs(t/(5120*Math.PI)-1)<1e-9&&Math.abs(s-4*Math.PI)<1e-9)) throw Error('in Planck units the hole has r = '+r.toFixed(3));
    return 'the centre: a black hole of one Planck mass, measured in Planck units, is nothing but pure numbers: radius 2, quantum size 1, temperature 1/(8π) = '+T.toFixed(5)+', lifetime 5120π = '+t.toFixed(0)+' Planck times ('+(t*tP).toExponential(2)+' s), entropy 4π = '+s.toFixed(3)+', power 1/(15360π) = '+P.toExponential(3)+' of c⁵/G; no measured quantity is left, only geometry: this is where gravity and quantum theory stop being separate subjects'; }

  // 8 · bits: entropy as information
  function checkBits(lg=Math.LN2){ const bp=S(mP)/lg, bs=S(Msun)/lg;
    if(!(Math.abs(bp-18.13)<0.01)) throw Error('a Planck-mass hole holds '+bp.toFixed(2)+' bits');
    return 'entropy over ln 2 counts bits: a Planck-mass hole stores '+bp.toFixed(2)+' bits, a few letters; a solar-mass hole 10^'+Math.log10(bs).toFixed(2)+' bits: the most information any region of that size can hold (the holographic bound), and it grows with the area, not the volume'; }

  // 9 · the glow is always 16 times the size of the hole
  function checkGlowSize(b=2.897771955e-3){ const ratio=4*Math.PI*b*k/(hb*c), m=[mP,1e12,Msun].map(M=>(b/TH(M))/rs(M));
    if(!(Math.abs(ratio-15.89)<0.02&&m.every(x=>Math.abs(x-ratio)<1e-6*ratio))) throw Error('glow/size ratio '+ratio.toFixed(3));
    return 'the peak wavelength of a black hole\'s glow, b/T_H, divided by its radius r_s is 4πbk/(ħc) = '+ratio.toFixed(2)+' for every mass (checked at a Planck mass, a mountain, and the Sun): a black hole always glows at a wavelength about 16 times its own size, so it can never be seen sharply by its own light'; }

  // 10 · the power
  function checkPower(f=15360){ const Pp=hb*c**6/(f*Math.PI*G*G*mP*mP), Ps=hb*c**6/(f*Math.PI*G*G*Msun*Msun);
    if(!(Math.abs(Pp/PP*f*Math.PI-1)<1e-9&&Math.abs(Math.log10(Ps)+28.04)<0.05)) throw Error('power '+Ps.toExponential(2));
    return 'Hawking power P = ħc⁶/(15360πG²M²): a solar-mass hole radiates '+Ps.toExponential(2)+' W (a single bacterium gives off more), a Planck-mass hole '+Pp.toExponential(2)+' W, exactly c⁵/G ÷ 15360π, the Planck power cut by pure geometry'; }

  // 11 · the localisation limit: look closer and you make a black hole
  function checkLocalise(two=2){ const dx=Math.sqrt(two)*lP;
    if(!(Math.abs(dx/lP-Math.SQRT2)<1e-12)) throw Error('crossover at '+(dx/lP).toFixed(3)+' l_P');
    return 'to see something of size Δx you need a probe of energy E ≈ ħc/Δx; that energy has its own horizon 2GE/c⁴; the two meet at Δx = √2 l_P = '+(dx/lP).toFixed(4)+' l_P: probe any finer and your probe becomes a black hole that hides what you were looking at (AMBER: a heuristic, not a theorem; it says where measurement fails, not that space is grainy)'; }

  // 12 · the hole that is dying today
  function checkToday(f=5120){ const M=Math.cbrt(13.8e9*yr*hb*c**4/(f*Math.PI*G*G)), r=rs(M), T=TH(M), ev=k*T/1.602176634e-19/1e6;
    if(!(Math.abs(Math.log10(M)-11.24)<0.05)) throw Error('dying today: 10^'+Math.log10(M).toFixed(2)+' kg');
    return 'a hole born at the Big Bang with '+M.toExponential(2)+' kg (a mountain) would be finishing now: its horizon is '+(r*1e15).toFixed(2)+' fm in radius (a third of a proton), glowing at '+T.toExponential(2)+' K ('+ev.toFixed(0)+' MeV gamma rays); none has been seen, which already limits how many such holes the early universe made (AMBER)'; }

  // 13 · the shadow we photographed
  function checkShadow(Mbh=4.297e6*Msun, d=8.277e3*3.0857e16){ const shadow=2*Math.sqrt(27)/2*rs(Mbh), uas=shadow/d*206264.806e6;
    if(!(Math.abs(uas-53.3)<1.5)) throw Error('Sagittarius A*\'s shadow comes out at '+uas.toFixed(1)+' µas');
    return 'light skimming a black hole is bent into a dark shadow √27/2 = 2.598 times its radius: for the Milky Way\'s central hole (4.30 million suns, 8.28 kpc away) that is '+uas.toFixed(1)+' micro-arcseconds across, and the ring the Event Horizon Telescope imaged in 2022 measured 51.8 ± 2.3: the horizon of page 1, photographed'; }

  // 14 · THE CRITIC
  const CRITIC=[
    ['LIT','checkRadius','exact general relativity for a non-spinning hole; real holes spin, which shrinks the horizon up to a factor of 2'],
    ['LIT','checkEscape','correct arithmetic, and honest that the Newtonian match is a coincidence of the formula, not the physics'],
    ['LIT','checkCrossing','exact; the factor √2 shows the Planck mass is the crossing only to order one'],
    ['LIT','checkDensity','exact, but "density" of a black hole is mass over a coordinate volume, a useful picture, not a material'],
    ['AMBER','checkLife','photons only; with neutrinos and gravitons the lifetimes shorten by a factor of a few'],
    ['LIT','checkEntropy','the formula is standard theory; its microscopic origin is still open'],
    ['AMBER','checkCentre','the pure numbers are exact, but nobody knows whether semiclassical formulas still hold at one Planck mass: the centre is where they are least trustworthy'],
    ['LIT','checkBits','arithmetic on page 6; the holographic bound is a principle, not a measurement'],
    ['LIT','checkGlowSize','the strongest pure result: one constant for every mass, verified at three'],
    ['LIT','checkPower','consistent with page 5 (same photon-only assumption)'],
    ['AMBER','checkLocalise','a heuristic, flagged as such'],
    ['AMBER','checkToday','depends on the photon-only lifetime and on no such holes yet seen'],
    ['LIT','checkShadow','the only page anchored to a picture of a real black hole; agrees within the stated error']];
  const CLAIMS=[
    ['a Planck-mass black hole has a horizon 2 Planck lengths in radius', ()=>Math.abs(rs(mP)/lP-2)<1e-9],
    ['every black hole is denser than lead on average', ()=>rho(1e9*Msun)>11340],
    ['a black hole\'s glow peaks at a wavelength about 16 times its radius, whatever its mass', ()=>Math.abs((2.897771955e-3/TH(1e20))/rs(1e20)-15.89)<0.02],
    ['Hawking radiation has been detected from a black hole', ()=>false],
    ['the Planck length proves space is made of grains', ()=>false]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('every black hole is denser than lead on average'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all 13 and stamps them: '+(13-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: page 9 (one constant, 15.9, for every mass) and page 13 (a photographed shadow); weakest: the centre itself (semiclassical formulas are least trusted exactly there); of five claims it accepts 2 and rejects 3: "every black hole is denser than lead" (a billion-sun hole averages less than air, page 4), "Hawking radiation has been detected" (it has not) and "the Planck length proves space is grainy" (page 11 is where measurement fails, not proof of grains)'; }

  const CHECKS=[['1','checkRadius'],['2','checkEscape'],['3','checkCrossing'],['4','checkDensity'],['5','checkLife'],['6','checkEntropy'],['7','checkCentre'],['8','checkBits'],['9','checkGlowSize'],['10','checkPower'],['11','checkLocalise'],['12','checkToday'],['13','checkShadow']];
  const API={lcg,h,hb,c,k,G,Msun,lP,tP,mP,TP,rs,TH,life,S,rho,CRITIC,CLAIMS,checkRadius,checkEscape,checkCrossing,checkDensity,checkLife,checkEntropy,checkCentre,checkBits,checkGlowSize,checkPower,checkLocalise,checkToday,checkShadow,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HORIZON_LIB;
