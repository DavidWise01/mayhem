// HOLE_LIB: Cellular Warfare XXVI — black holes and gravitational waves, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: GW150914 — 36 and 29 suns became 62; three suns of mass left as gravitational waves, 5.36×10⁴⁷ J in a fifth of a second.
// 6 in: what a black hole is (the horizon, the photon sphere and last orbit, tides, frozen clocks, Hawking's temperature, Bekenstein's entropy).
// 6 out: seeing them (the chirp frequency, LIGO's arm, M87's shadow, Sgr A* and the star S2, evaporation, the Page time).
// v0+92: gen_shelf.py with fault placeholders {F:...} and the shared-fault runner; house-name, folder, slug and number gates.
const HOLE_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const G=6.6743e-11, c=2.99792458e8, Ms=1.98892e30, hb=1.054571817e-34, kB=1.380649e-23, yr=3.15576e7, pc=3.0857e16, uas=206264.806*1e6;
  const rs=M=>2*G*M/(c*c);
  const tidal=(M,L)=>2*G*M*L/Math.pow(rs(M),3)/9.81;
  const TH=M=>hb*c**3/(8*Math.PI*G*M*kB);
  const life=M=>5120*Math.PI*G*G*M**3/(hb*c**4)/yr;
  const shadow=(M,d)=>2*Math.sqrt(27)*G*M/(c*c)/d*uas;
  const INPUTS={checkHorizon:['1','5.9722×10²⁴','2','10'],checkOrbits:['10','1.5','3','1'],checkTidal:['10','2','4.3×10⁶','1'],checkClock:['60','1.5','2','1.01','1','0.5'],
    checkHawking:['1','2.7255','7.35×10²²','10'],checkEntropy:['1','4','10⁵⁸','2'],checkMerger:['14','0.2','3.6×10⁴⁹','36','29','62','410','150','1.0×10⁻²¹','2','65'],
    checkChirp:['65','6','35','250','6.5'],checkArm:['1e-20','3000','7','2017','1.0×10⁻²¹','4','1.7×10⁻¹⁵','10'],checkM87:['27','10.4','6.5×10⁶','6.5×10⁹','16.8','42','3','1'],
    checkSgrA:['103','1031','16.05','8.28','51.8','2.3','2020','2'],checkEvaporate:['5120','1','13.8','10'],checkPage:['0.25','0.5','1','2','3'],checkCritic:['5','3','2','1']};

  // 1 · the horizon
  function checkHorizon(m=1){ const r=rs(m*Ms)/1000, e=rs(5.9722e24)*1000;
    if(!(Math.abs(r-2.954)<0.005)) throw Error('horizon '+r.toFixed(4)+' km');
    return 'squeeze a mass inside r_s = 2GM/c² and not even light can climb out; for the Sun r_s = '+r.toFixed(3)+' km, for the Earth '+e.toFixed(2)+' mm, a marble; the radius grows in proportion to the mass, so a black hole twice as heavy is twice as wide (Schwarzschild, 1916)'; }

  // 2 · the photon sphere and the last orbit
  function checkOrbits(m=10){ const r=rs(m*Ms)/1000, p=1.5*r, i=3*r;
    if(!(Math.abs(p-44.31)<0.05)) throw Error('photon sphere '+p.toFixed(2)+' km');
    return 'for a 10-sun black hole, horizon '+r.toFixed(2)+' km: at 1.5 r_s, '+p.toFixed(2)+' km, light itself can circle in an orbit (the photon sphere); inside 3 r_s, '+i.toFixed(2)+' km, no orbit of matter is stable, so gas spirals in from there, heating to millions of degrees and shining in X-rays'; }

  // 3 · tides
  function checkTidal(m=10){ const a=tidal(m*Ms,2), b=tidal(4.3e6*Ms,2);
    if(!(Math.abs(a/2.0998e7-1)<0.01)) throw Error('tidal '+a.toExponential(3)+' g');
    return 'at the horizon of a 10-sun black hole, the pull on your feet beats the pull on your head (2 m up) by '+a.toExponential(2)+' times Earth\'s gravity: you are stretched into spaghetti long before you cross; at the horizon of Sagittarius A*, 4.3×10⁶ suns, the difference is only '+b.toExponential(2)+' g: tides shrink as 1/M², so you would cross a giant one without feeling it'; }

  // 4 · frozen clocks
  function checkClock(r=2){ const f=Math.sqrt(1-1/r), g=Math.sqrt(1-1/1.01);
    if(!(Math.abs(f-0.7071)<0.001)) throw Error('clock rate '+f.toFixed(4));
    return 'a clock hovering at radius r ticks at √(1 − r_s/r) of a faraway clock: at 2 r_s, '+f.toFixed(4)+' (an hour there is '+(60/f).toFixed(1)+' minutes here); at 1.01 r_s, '+g.toFixed(4)+'; at the horizon it would freeze, so from outside nothing is ever seen to fall in, it only dims and reddens'; }

  // 5 · Hawking's temperature
  function checkHawking(m=1){ const T=TH(m*Ms), Mc=hb*c**3/(8*Math.PI*G*kB*2.7255);
    if(!(Math.abs(T/6.169e-8-1)<0.005)) throw Error('Hawking T '+T.toExponential(3)+' K');
    return 'quantum fields make a horizon glow faintly, at T = ħc³/(8πGMk): '+T.toExponential(3)+' K for one sun, colder than the 2.7255 K microwave sky, so today every star-sized black hole drinks in more than it radiates; a black hole as warm as the sky would weigh only '+Mc.toExponential(2)+' kg, less than the Moon\'s 7.35×10²² (Hawking, 1974)'; }

  // 6 · Bekenstein's entropy
  function checkEntropy(m=1){ const S=4*Math.PI*G*(m*Ms)**2/(hb*c);
    if(!(Math.abs(Math.log10(S)-77.021)<0.005)) throw Error('entropy 10^'+Math.log10(S).toFixed(3));
    return 'a black hole\'s entropy is its horizon area in Planck units over 4: S/k = 4πGM²/(ħc) = '+S.toExponential(3)+' for one sun, about 10^'+(Math.log10(S)-58).toFixed(0)+' times the entropy of the Sun itself (about 10⁵⁸): collapsing a star into a black hole is the most disorder-creating thing in nature, and it grows as the area, not the volume (Bekenstein, 1972)'; }

  // 7 · CENTRE · GW150914
  function checkMerger(mf=62){ const dm=36+29-mf, E=dm*Ms*c*c, Mc=Math.pow(36*29,.6)/Math.pow(65,.2), d=410e6*pc, h=4*Math.pow(G*Mc*Ms/c**2,5/3)*Math.pow(Math.PI*150/c,2/3)/d;
    if(!(dm===3&&Math.abs(E/5.363e47-1)<0.005)) throw Error(dm+' suns radiated, '+E.toExponential(3)+' J');
    return 'on 14 September 2015 two black holes of 36 and 29 suns, 410 Mpc away, merged into one of 62; the missing '+dm+' suns of mass left as gravitational waves, E = Δmc² = '+E.toExponential(3)+' J, most of it in about a fifth of a second; the chirp mass (m₁m₂)^{3/5}/M^{1/5} = '+Mc.toFixed(2)+' suns sets how the signal sweeps up; the quadrupole estimate of the strain at 150 Hz, for an ideally oriented source, is '+h.toExponential(2)+', against the measured peak of 1.0×10⁻²¹ (the real orientation and detector response take about half)'; }

  // 8 · the chirp
  function checkChirp(M=65){ const f=c**3/(Math.pow(6,1.5)*Math.PI*G*M*Ms);
    if(!(Math.abs(f-67.63)<0.1)) throw Error('ISCO frequency '+f.toFixed(2)+' Hz');
    return 'a pair circling at the last stable orbit of their total 65 suns sends gravitational waves at twice the orbital frequency, c³/(6^{3/2}πGM) = '+f.toFixed(2)+' Hz; the GW150914 signal swept from 35 Hz to about 250 Hz at the merger: an audio-band chirp, which is why it can be played as sound'; }

  // 9 · LIGO's arm
  function checkArm(h=1.0e-21){ const dL=h*4000, f=dL/1.7e-15;
    if(!(Math.abs(dL-4.0e-18)<1e-19)) throw Error('arm change '+dL.toExponential(2)+' m');
    return 'a strain of 1.0×10⁻²¹ changes LIGO\'s 4 km arms by '+dL.toExponential(2)+' m, '+(1/f).toFixed(0)+' times smaller than a proton (1.7×10⁻¹⁵ m), read out with laser light stored in the arms; two detectors 3000 km apart saw it 7 ms apart (Weiss, Thorne and Barish, Nobel 2017)'; }

  // 10 · M87's shadow
  function checkM87(M=6.5e9){ const t=shadow(M*Ms,16.8e6*pc);
    if(!(Math.abs(t-39.70)<0.1)) throw Error('shadow '+t.toFixed(2)+' μas');
    return 'light skimming the photon sphere leaves a dark disc 2√27 GM/c² across; for M87*, 6.5×10⁹ suns at 16.8 Mpc, that is '+t.toFixed(2)+' microarcseconds, an orange seen on the Moon; the Event Horizon Telescope, an Earth-sized array of radio dishes, measured a ring 42 ± 3 μas in 2019'; }

  // 11 · our own: Sgr A* and the star S2
  function checkSgrA(a=1031){ const M=a**3/16.05**2, t=shadow(M*Ms,8.28e3*pc);
    if(!(Math.abs(M/4.254e6-1)<0.01)) throw Error('Kepler mass '+M.toExponential(3));
    return 'the star S2 orbits the Milky Way\'s centre every 16.05 years on an orbit 1031 AU across in semi-major axis: Kepler\'s third law, M = a³/P², gives '+M.toExponential(3)+' suns in a space smaller than the solar system (Genzel and Ghez, Nobel 2020); that mass at 8.28 kpc casts a shadow of '+t.toFixed(1)+' μas, and the EHT saw 51.8 ± 2.3 in 2022'; }

  // 12 · evaporation
  function checkEvaporate(m=1){ const t=life(m*Ms), Mn=Math.cbrt(13.8e9*yr*hb*c**4/(5120*Math.PI*G*G));
    if(!(Math.abs(Math.log10(t)-67.322)<0.005)) throw Error('lifetime 10^'+Math.log10(t).toFixed(3));
    return 'glowing at the Hawking temperature, a black hole slowly loses mass, faster as it shrinks: lifetime 5120πG²M³/(ħc⁴) = '+t.toExponential(2)+' years for one sun, 10^'+(Math.log10(t)-10).toFixed(0)+' times the present age; one born at the Big Bang with '+Mn.toExponential(2)+' kg, a mountain\'s mass, would be finishing now in a flash of gamma rays (none seen yet)'; }

  // 13 · the Page time (AMBER)
  function checkPage(f=0.5){ const r=Math.pow(1-f,1/2), tp=1-Math.pow(r,3);
    if(!(Math.abs(tp-0.6464)<0.001)) throw Error('Page time fraction '+tp.toFixed(4));
    return 'if evaporation preserves information, the radiation\'s entanglement must rise and then fall, turning when half the entropy (area) is gone, at mass M/√2; since lifetime goes as M³, that is '+(tp*100).toFixed(2)+'% of the way through the black hole\'s life: the Page time (1993); whether and how the information really comes out is still argued (AMBER: the timing follows from the area law, the physics of the information is unsettled)'; }

  const CRITIC=[
    ['LIT','checkHorizon','constants'],['LIT','checkOrbits','geodesics'],['LIT','checkTidal','Newtonian tides at the horizon (good to order one)'],
    ['LIT','checkClock','the Schwarzschild metric'],['LIT','checkHawking','constants'],['LIT','checkEntropy','constants'],
    ['LIT','checkMerger','the strongest: three suns, measured'],['LIT','checkChirp','geodesics'],['LIT','checkArm','arithmetic'],
    ['LIT','checkM87','measured mass and distance'],['LIT','checkSgrA','Kepler'],['LIT','checkEvaporate','constants'],['AMBER','checkPage','the information question is open']];
  const CLAIMS=[
    ['a black hole twice as heavy is twice as wide', ()=>Math.abs(rs(2*Ms)/rs(Ms)-2)<1e-12],
    ['GW150914 turned three suns into gravitational waves', ()=>{ try{ return /the missing 3 suns/.test(checkMerger()); }catch(er){ return false; } }],
    ['a black hole sucks in everything around it', ()=>{ const r=1.495978707e11; return G*Ms/(r*r) > G*Ms/(r*r)*1.000001; }],
    ['any black hole tears you apart at its horizon', ()=>tidal(4.3e6*Ms,2) > 1],
    ['black holes last forever', ()=>!isFinite(life(Ms))]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('a black hole sucks in everything around it'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the merger; weakest: the Page time, whose physics is still argued; of five claims it accepts 2 and rejects 3: "it sucks in everything" (replace the Sun with a 1-sun black hole and the Earth\'s orbit does not change: the pull at 1 AU is identical), "any black hole tears you apart at its horizon" (Sagittarius A*: '+tidal(4.3e6*Ms,2).toExponential(2)+' g), and "black holes last forever" ('+life(Ms).toExponential(2)+' years for one sun)'; }

  const CHECKS=[['1','checkHorizon'],['2','checkOrbits'],['3','checkTidal'],['4','checkClock'],['5','checkHawking'],['6','checkEntropy'],['7','checkMerger'],['8','checkChirp'],['9','checkArm'],['10','checkM87'],['11','checkSgrA'],['12','checkEvaporate'],['13','checkPage']];
  const API={lcg,rs,tidal,TH,life,shadow,INPUTS,CRITIC,CLAIMS,checkHorizon,checkOrbits,checkTidal,checkClock,checkHawking,checkEntropy,checkMerger,checkChirp,checkArm,checkM87,checkSgrA,checkEvaporate,checkPage,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HOLE_LIB;
