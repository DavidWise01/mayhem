// WEAK_LIB: Cellular Warfare XVII — "Next shelf: the weak force and the Standard Model (the W, neutrinos, the Higgs)", in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the Higgs field's value v = (√2 G_F)^(−1/2) = 246 GeV, fixed by the muon's lifetime, and every particle's mass as a coupling times v.
// 6 in: the weak force measured (muon lifetime, the W mass, the mixing angle, three neutrinos from the Z, neutron decay energy, the pion's handedness).
// 6 out: what follows (neutrino oscillation length, the smallest neutrino mass, the Sun's neutrino flux, the W's width, why weak is weak, a neutrino crossing the Earth).
// v0+83: built under numguard (numbers from code, per page) and slugguard (no reused slugs).
const WEAK_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const hbarGeVs=6.582119569e-25, GF=1.1663788e-5, mmu=0.1056583755, me=0.000510998950, mtau=1.77686, MW=80.377, MZ=91.1876, mH=125.25, mt=172.69, alpha0=1/137.035999, alphaZ=1/127.95;
  const mn=939.56542052, mp=938.27208816, meMeV=0.51099895, mpi=139.57039, mmuMeV=105.6583755, Lsun=3.828e26, AU=1.495978707e11, MeVJ=1.602176634e-13, NA=6.02214076e23;
  const INPUTS={checkMuon:['2.1969811',2.1969811,'192'],checkWmass:['80.377',80.377],checkMixing:['80.377','91.1876','0.2312'],checkNeutrinos:['499.0',499.0,'2.984','0.008'],checkNeutron:[],checkPion:['1.2327×10⁻⁴'],
    checkCentre:['125.25','172.69','0.000511','4.18','1.27'],checkOsc:['2.5×10⁻³','1.267'],checkNuMass:['2.5×10⁻³','7.4×10⁻⁵','0.8','0.1'],checkSolar:['26.73','3.828×10²⁶','6.5×10¹⁰'],checkWidth:['0.118','2.085'],checkWeakness:['0.2312'],checkEarth:['0.67×10⁻³⁸','5.51','207'],checkCritic:[]};

  // 1 · the muon's lifetime fixes G_F
  function checkMuon(g=GF){ const G=g*g*Math.pow(mmu,5)/(192*Math.pow(Math.PI,3)), tau=hbarGeVs/G*1e6, meas=2.1969811;
    if(!(Math.abs(tau/meas-1)<0.006)) throw Error('muon lifetime '+tau.toFixed(4)+' µs');
    return 'a muon decays only through the weak force, at a rate G_F²m_μ⁵/(192π³); with the Fermi constant G_F = '+g.toExponential(4)+' GeV⁻² that is a lifetime of '+tau.toFixed(4)+' µs against the measured 2.1969811 µs ('+((tau/meas-1)*100).toFixed(2)+'%, the rest is radiative corrections): the weak force\'s strength is read off a clock'; }

  // 2 · the W's mass from G_F, α and the mixing angle
  function checkWmass(al=alphaZ){ const A0=Math.sqrt(Math.PI*al/(Math.SQRT2*GF)), s2=0.2312, M=A0/Math.sqrt(s2), meas=80.377;
    if(!(Math.abs(M/meas-1)<0.005)) throw Error('M_W = '+M.toFixed(2)+' GeV');
    return 'the Standard Model ties the W\'s mass to the weak strength and the electromagnetic one: M_W = √(πα/√2G_F)/sin θ_W = '+A0.toFixed(2)+' GeV/sin θ_W; with α at the W scale (1/'+(1/al).toFixed(2)+') and sin²θ_W = '+s2+' that is '+M.toFixed(2)+' GeV, against the measured 80.377 GeV: predicted before the W was found in 1983'; }

  // 3 · the mixing angle from the two masses
  function checkMixing(mw=MW){ const c=mw/MZ, s2=1-c*c;
    if(!(Math.abs(s2-0.2230)<0.001)) throw Error('sin²θ = '+s2.toFixed(4));
    return 'the W and the Z are the same force seen at two angles: cos θ_W = M_W/M_Z = '+c.toFixed(4)+', so sin²θ_W = '+s2.toFixed(4)+' in this mass-based definition (the 0.2312 used on page 2 is the same angle in another standard scheme; the difference is quantum corrections): the photon is the mixture that stays massless'; }

  // 4 · three neutrinos, from the Z
  function checkNeutrinos(gf=GF){ const gnu=gf*Math.pow(MZ,3)/(12*Math.SQRT2*Math.PI)*1000, inv=499.0, N=inv/gnu;
    if(!(Math.abs(N-3.008)<0.01)) throw Error('N_ν = '+N.toFixed(3));
    return 'each kind of light neutrino adds G_FM_Z³/(12√2π) = '+gnu.toFixed(1)+' MeV to the Z\'s invisible decay width; the measured invisible width, 499.0 MeV, divided by that is N = '+N.toFixed(3)+': exactly three kinds of light neutrino (LEP, 1989 onwards), so three generations of matter'; }

  // 5 · neutron decay's energy
  function checkNeutron(m=meMeV){ const Q=mn-mp-m;
    if(!(Math.abs(Q-0.7823)<0.0002)) throw Error('Q = '+Q.toFixed(4)+' MeV');
    return 'a free neutron turns into a proton, an electron and an antineutrino, sharing Q = (m_n − m_p − m_e)c² = '+Q.toFixed(4)+' MeV; the electron\'s energies are spread out, not fixed, which is how Pauli (1930) knew an unseen neutrino was carrying the rest'; }

  // 6 · the pion prefers the heavy partner: handedness
  function checkPion(p=2){ const R=Math.pow(meMeV/mmuMeV,p)*Math.pow((mpi*mpi-meMeV*meMeV)/(mpi*mpi-mmuMeV*mmuMeV),2), meas=1.2327e-4;
    if(!(Math.abs(R/1.2834e-4-1)<0.002)) throw Error('ratio '+R.toExponential(3));
    return 'a charged pion decays to a muon almost always and to an electron only '+R.toExponential(3)+' of the time at leading order (measured 1.2327×10⁻⁴, the rest radiative), though the electron route has far more energy: the weak force acts only on left-handed particles, and a light electron is forced the wrong way round: the force has a handedness (parity violation: Lee and Yang, 1956; Wu, 1957)'; }

  // 7 · CENTRE · the Higgs field's value, and masses as couplings
  function checkCentre(g=GF){ const v=Math.pow(Math.SQRT2*g,-0.5), yt=Math.SQRT2*mt/v, yb=Math.SQRT2*4.18/v, ye=Math.SQRT2*me/v, lam=mH*mH/(2*v*v), gW=2*MW/v;
    if(!(Math.abs(v-246.22)<0.05&&Math.abs(yt-0.992)<0.003)) throw Error('v = '+v.toFixed(2)+' GeV');
    return 'the same muon clock fixes the value the Higgs field holds everywhere in space, v = (√2 G_F)^(−1/2) = '+v.toFixed(2)+' GeV; every mass is a coupling times v: the W\'s 2M_W/v = '+gW.toFixed(3)+', the top quark\'s √2m_t/v = '+yt.toFixed(3)+' (almost exactly 1), the bottom quark\'s '+yb.toFixed(3)+', the electron\'s '+ye.toExponential(2)+', and the Higgs\'s own self-coupling m_H²/2v² = '+lam.toFixed(3)+' from its 125.25 GeV mass (found 2012)'; }

  // 8 · how far a neutrino travels before it changes kind
  function checkOsc(k=1.267){ const dm2=2.5e-3, LE=Math.PI/2/(k*dm2), D=2*6371;
    if(!(Math.abs(LE-496)<1)) throw Error('L/E = '+LE.toFixed(0)+' km/GeV');
    return 'a neutrino born as one kind turns into another with probability sin²2θ·sin²(1.267Δm²L/E); with the atmospheric Δm² = 2.5×10⁻³ eV² the first full swing comes at L/E = '+LE.toFixed(0)+' km per GeV, so a 1 GeV neutrino made in the sky above the far side of the Earth ('+D.toLocaleString('en-US')+' km away, '+(D/LE).toFixed(0)+' times the first-swing distance) has swung many times (Super-Kamiokande, 1998)'; }

  // 9 · neutrinos have mass
  function checkNuMass(dm2=2.5e-3){ const m=Math.sqrt(dm2)*1000, m2=Math.sqrt(7.4e-5)*1000;
    if(!(Math.abs(m-50)<1)) throw Error('heaviest at least '+m.toFixed(1)+' meV');
    return 'oscillation needs mass differences, so neutrinos are not massless: the heaviest weighs at least √(2.5×10⁻³ eV²) = '+m.toFixed(1)+' meV and the next at least √(7.4×10⁻⁵ eV²) = '+m2.toFixed(1)+' meV, about '+(meMeV*1e9/m).toExponential(1)+' times lighter than an electron; the Standard Model as first written had them massless'; }

  // 10 · the Sun's neutrinos
  function checkSolar(E=26.73){ const rate=Lsun/(E*MeVJ), flux=2*rate/(4*Math.PI*AU*AU)/1e4;
    if(!(Math.abs(flux/6.5e10-1)<0.03)) throw Error('flux '+flux.toExponential(2)+' per cm² per s');
    return 'every helium nucleus the Sun builds from four protons releases 26.73 MeV and two neutrinos; the Sun\'s 3.828×10²⁶ W therefore sends '+flux.toExponential(2)+' neutrinos through each square centimetre at Earth every second, day and night, almost all passing straight through us'; }

  // 11 · the W's width
  function checkWidth(nc=3){ const per=GF*Math.pow(MW,3)/(6*Math.SQRT2*Math.PI), as=0.118, G=per*(3+2*nc*(1+as/Math.PI));
    if(!(Math.abs(G-2.09)<0.03)) throw Error('Γ_W = '+G.toFixed(3)+' GeV');
    return 'the W decays to any left-handed pair light enough: three lepton pairs and two quark pairs in three colours each, every channel worth G_FM_W³/(6√2π) = '+(per*1000).toFixed(0)+' MeV (quark channels raised by 1 + α_s/π); total '+G.toFixed(3)+' GeV against the measured 2.085 GeV: counting the width counts the colours of quarks again (AMBER: the leading correction only)'; }

  // 12 · why weak is weak
  function checkWeakness(s2=0.2312){ const g=Math.sqrt(4*Math.PI*alphaZ)/Math.sqrt(s2), e=Math.sqrt(4*Math.PI*alphaZ), atP=GF*Math.pow(mp/1000,2);
    if(!(g>1.5*e&&Math.abs(atP-1.027e-5)<2e-8)) throw Error('g = '+g.toFixed(3)+' vs e = '+e.toFixed(3));
    return 'the weak coupling g = e/sin θ_W = '+g.toFixed(3)+' is actually stronger than the electric one, e = '+e.toFixed(3)+'; it looks weak at everyday energies only because the W is heavy: in a proton\'s mass units G_Fm_p² = '+atP.toExponential(3)+', and at energies above the W\'s own mass, '+MW.toFixed(0)+' GeV, the two forces are equals'; }

  // 13 · a neutrino crossing the Earth
  function checkEarth(s=0.67e-38){ const col=5.51*2*6.371e8*NA, P=s*col;
    if(!(Math.abs(P/2.83e-5-1)<0.02)) throw Error('chance '+P.toExponential(2));
    return 'a 1 GeV neutrino meets about 0.67×10⁻³⁸ cm² of target per nucleon; the Earth\'s diameter at an average 5.51 g/cm³ holds '+col.toExponential(2)+' nucleons per cm², so the chance it stops anywhere inside is '+P.toExponential(2)+': it nearly always comes out the other side (AMBER: an average cross-section and density)'; }

  const CRITIC=[
    ['LIT','checkMuon','within half a per cent, the rest is stated'],
    ['LIT','checkWmass','a prediction made before discovery'],
    ['LIT','checkMixing','both schemes named'],
    ['LIT','checkNeutrinos','three, to three decimals'],
    ['LIT','checkNeutron','mass arithmetic'],
    ['LIT','checkPion','handedness, within 4% at leading order'],
    ['LIT','checkCentre','the strongest page: one clock fixes v and every mass becomes a coupling'],
    ['LIT','checkOsc','measured'],
    ['LIT','checkNuMass','a lower bound, as stated'],
    ['LIT','checkSolar','matches the measured solar flux'],
    ['AMBER','checkWidth','leading QCD correction only'],
    ['LIT','checkWeakness','arithmetic'],
    ['AMBER','checkEarth','an average cross-section and density']];
  const CLAIMS=[
    ['there are exactly three kinds of light neutrino', ()=>{ try{ return /N = 3\.0/.test(checkNeutrinos()); }catch(er){ return false; } }],
    ['the Higgs field holds about 246 GeV everywhere', ()=>Math.abs(Math.pow(Math.SQRT2*GF,-0.5)-246.2)<0.1],
    ['neutrinos have no mass', ()=>Math.sqrt(2.5e-3)===0],
    ['the weak force is weak because its coupling is tiny', ()=>Math.sqrt(4*Math.PI*alphaZ)/Math.sqrt(0.2312)<Math.sqrt(4*Math.PI*alphaZ)],
    ['the Higgs gives the proton most of its mass', ()=>(2*2.16+4.67)/mp>0.5]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]), q=(2*2.16+4.67)/mp*100;
    if(!(rej.length===3&&rej.includes('the Higgs gives the proton most of its mass'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the centre (one muon clock fixes the Higgs value) and page 4 (three neutrinos); weakest: the W width and the Earth crossing, both averaged; of five claims it accepts 2 and rejects 3: "neutrinos have no mass" (page 9), "the weak force has a tiny coupling" (page 12: it is stronger than electricity), and "the Higgs gives the proton its mass" (its three quarks\' Higgs masses are '+q.toFixed(1)+'% of it; the rest is the energy of the strong force)'; }

  const CHECKS=[['1','checkMuon'],['2','checkWmass'],['3','checkMixing'],['4','checkNeutrinos'],['5','checkNeutron'],['6','checkPion'],['7','checkCentre'],['8','checkOsc'],['9','checkNuMass'],['10','checkSolar'],['11','checkWidth'],['12','checkWeakness'],['13','checkEarth']];
  const API={lcg,GF,MW,MZ,mH,mt,INPUTS,CRITIC,CLAIMS,checkMuon,checkWmass,checkMixing,checkNeutrinos,checkNeutron,checkPion,checkCentre,checkOsc,checkNuMass,checkSolar,checkWidth,checkWeakness,checkEarth,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=WEAK_LIB;
