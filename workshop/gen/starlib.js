// STAR_LIB: Cellular Warfare XXIII — "next" after fusion: the stars, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the onion — each burning stage pays less per nucleon (6.68, 0.606, 0.581, 0.517, 0.195 MeV), so hydrogen is 81% of a star's whole nuclear fortune.
// 6 in: how stars burn (the Sun's Gamow peak, temperature sensitivity, the mass–lifetime law, the Eddington limit, beryllium's gap, the Hoyle state).
// 6 out: how stars die (Chandrasekhar's limit, the collapse, neutron-star density, pulsar spin, SN 1987A's neutrinos, the r-process).
// v0+89: built under numguard, slugguard (gen reports the real failure, own shelf passed) and a pinned camera on plot pages (fix 22.1).
const STAR_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const a=1/137.035999, u=931.494, G=6.6743e-11, c=2.99792458e8, mp=1.67262192e-27, mH=1.6735575e-27, sT=6.6524587e-29, hb=1.054571817e-34, Ms=1.98892e30, Ls=3.828e26, eV=1.602176634e-19;
  const kTs=8.617333e-8*1.57e7;
  const EG=(z1,z2,mu)=>Math.pow(Math.PI*a*z1*z2,2)*2*mu*1000;
  const nu=(eg,kT)=>(3*Math.cbrt(eg/(4*kT))-2)/3;
  const M={He4:4.00260325,Be8:8.00530510,C12:12,Mg24:23.98504170,O16:15.99491462,S32:31.97207117,Si28:27.97692653,Ni56:55.94212855,H1:1.00782503};
  const STAGES=()=>({H:26.731/4, He:(3*M.He4-M.C12)*u/12, C:(2*M.C12-M.Mg24)*u/24, O:(2*M.O16-M.S32)*u/32, Si:(2*M.Si28-M.Ni56)*u/56});
  const INPUTS={checkSunPeak:['1.57×10⁶','1.57×10⁷','938.272','1'],checkSensitivity:['7','13040.2','1.57×10⁷','4','20','1','2'],checkLifetime:['3.5','2.5','10','1','3'],
    checkEddington:['1','3.5','2.5','64'],checkBeryllium:['4.00260325','8.00530510','8'],checkHoyle:['7.654','7.68','1953','8.00530510','4.00260325'],
    checkOnion:['26.731','4','12','24','32','56'],checkChandra:['19','2','2.01824','1.4','1'],checkCollapse:['99','120','1.4','12','3','5'],checkDensity:['24','1.4','12','0.13817'],
    checkSpin:['1.4','1200','25','6.957×10⁸','12','33','2.5'],checkSN1987A:['2.587×10⁴⁶','23','1.2','8','5','12','51.4','6','1987','11'],checkRprocess:['17','2017','10²⁴','10⁻¹⁷','0.1','10²⁰'],checkCritic:['5','3','2','1','99']};

  // 1 · the Sun's Gamow peak
  function checkSunPeak(T=1.57e7){ const kT=8.617333e-8*T, eg=EG(1,1,938.272/2), E0=Math.cbrt(eg*kT*kT/4);
    if(!(Math.abs(E0-6.088)<0.01)) throw Error('solar Gamow peak '+E0.toFixed(3)+' keV');
    return 'at the Sun\'s centre, 1.57×10⁷ K ('+(T/1e6).toFixed(1)+' million K), kT is only '+kT.toFixed(3)+' keV, while two protons face a Gamow energy of '+eg.toFixed(1)+' keV; the protons that fuse come from the peak at '+E0.toFixed(3)+' keV, '+(E0/kT).toFixed(1)+' times kT: deep in the tail, which is why the Sun burns slowly enough to last billions of years'; }

  // 2 · temperature sensitivity, pp against CNO
  function checkSensitivity(Z=7){ const pp=nu(EG(1,1,938.272/2),kTs), cno=nu(EG(1,Z,938.272*13040.2/(938.272+13040.2)),kTs);
    if(!(Math.abs(pp-3.83)<0.02&&Math.abs(cno-19.61)<0.05)) throw Error('exponents '+pp.toFixed(2)+', '+cno.toFixed(2));
    return 'near the Gamow peak a reaction rate goes as T^ν with ν = (3(E_G/4kT)^⅓ − 2)/3; at the Sun\'s kT = '+kTs.toFixed(3)+' keV, for proton + proton ν = '+pp.toFixed(2)+', for proton + nitrogen-14 (reduced mass '+(938.272*13040.2/(938.272+13040.2)).toFixed(1)+' MeV), the slow step of the CNO cycle, ν = '+cno.toFixed(2)+'; so the Sun runs mostly on the pp chain, and stars a little hotter switch to carbon–nitrogen–oxygen catalysis (Bethe, 1939)'; }

  // 3 · big stars die young
  function checkLifetime(x=3.5){ const t=10*Math.pow(10,1-x)*1000;
    if(!(Math.abs(t-31.62)<0.1)) throw Error('10 solar-mass life '+t.toFixed(2)+' Myr');
    return 'a star\'s fuel grows as its mass M but its brightness as about M^3.5, so its life goes as M^−2.5; the Sun gets 10 billion years, a star of 10 suns only '+t.toFixed(2)+' million: the massive stars that make the heavy elements live and die while the small ones barely start'; }

  // 4 · the Eddington limit
  function checkEddington(mass=1){ const L=4*Math.PI*G*mass*Ms*c*mp/sT/Ls, mx=Math.pow(L,1/2.5);
    if(!(Math.abs(L-32847)<50)) throw Error('Eddington '+L.toFixed(0)+' L☉');
    return 'light pushes on the electrons of a star\'s gas; when that push matches gravity, L = 4πGMcm_p/σ_T = '+L.toFixed(0)+' times the Sun\'s luminosity per solar mass; with brightness rising as M^3.5 the two meet near '+mx.toFixed(0)+' solar masses: heavier stars blow off their own outer layers, which is roughly where the most massive stars are found'; }

  // 5 · beryllium-8 falls apart
  function checkBeryllium(mBe=M.Be8){ const Q=(2*M.He4-mBe)*u*1000;
    if(!(Math.abs(Q+91.85)<0.1)) throw Error('Be-8 binding '+Q.toFixed(2)+' keV');
    return 'after hydrogen, a star must fuse helium, but two helium-4 nuclei make beryllium-8, which weighs '+(-Q).toFixed(2)+' keV more than the two apart: it falls back in about 10⁻¹⁶ s; there is no stable nucleus of mass 5 or 8, the gap that stopped Big Bang fusion at lithium'; }

  // 6 · the Hoyle state
  function checkHoyle(Ex=7.654){ const thr=(M.Be8+M.He4-M.C12)*u, r=(Ex-thr)*1000;
    if(!(Math.abs(r-287.4)<1)) throw Error('Hoyle resonance '+r.toFixed(1)+' keV above threshold');
    return 'the brief beryllium-8 can still catch a third helium if carbon-12 has an energy level right at their combined mass, '+thr.toFixed(3)+' MeV up; it does, at 7.654 MeV, just '+r.toFixed(1)+' keV above, where hot helium can reach it: Hoyle predicted the level in 1953 from the fact that carbon exists, and it was found that year (his 7.68)'; }

  // 7 · CENTRE · the onion
  function checkOnion(qH=26.731){ const S=STAGES(); S.H=qH/4; const tot=(56*M.H1-M.Ni56)*u/56, sh=S.H/tot;
    if(!(Math.abs(sh-0.8099)<0.002)) throw Error('hydrogen share '+(sh*100).toFixed(1)+'%');
    return 'a massive star burns in shells, each stage paying less per nucleon: hydrogen to helium '+S.H.toFixed(3)+' MeV, helium to carbon '+S.He.toFixed(3)+', carbon to magnesium '+S.C.toFixed(3)+', oxygen to sulphur '+S.O.toFixed(3)+', silicon to nickel-56 '+S.Si.toFixed(3)+'; all the way from hydrogen to nickel-56 is '+tot.toFixed(3)+' MeV per nucleon, so hydrogen alone is '+(sh*100).toFixed(1)+'% of everything a star can ever get from fusion, and each later stage, burning as bright or brighter on a smaller purse, is far shorter'; }

  // 8 · Chandrasekhar's limit
  function checkChandra(mue=2){ const Mc=2.01824*Math.sqrt(3*Math.PI)/2*Math.pow(hb*c/G,1.5)/Math.pow(mue*mH,2)/Ms;
    if(!(Math.abs(Mc-1.433)<0.005)) throw Error('Chandrasekhar '+Mc.toFixed(3));
    return 'when the fuel is gone, electrons squeezed together resist by quantum pressure, but once they move near light speed that pressure can only hold up M_Ch = ω₃(√3π/2)(ħc/G)^{3/2}/(μ_e m_H)² = '+Mc.toFixed(3)+' suns with 2 nucleons per electron (Chandrasekhar, 1930); an iron core heavier than that must collapse'; }

  // 9 · the collapse
  function checkCollapse(R=12){ const m=1.4*Ms, E=0.6*G*m*m/(R*1000), x=E/(Ls*3.15576e17);
    if(!(Math.abs(E/2.587e46-1)<0.01)) throw Error('collapse energy '+E.toExponential(3));
    return 'a 1.4 solar-mass core falling to a ball 12 km across releases (3/5)GM²/R = '+E.toExponential(3)+' J in about a second, '+x.toFixed(0)+' times all the light the Sun will give off in 10 billion years; about 99% leaves as neutrinos, and the 1% that blows the star apart still outshines a galaxy'; }

  // 10 · neutron-star density
  function checkDensity(R=12){ const rho=1.4*Ms/(4/3*Math.PI*Math.pow(R*1000,3)), nuc=0.13817*1e45*1.67262192e-27;
    if(!(Math.abs(rho/nuc-1.666)<0.01)) throw Error('density ratio '+(rho/nuc).toFixed(3));
    return 'the leftover is a neutron star: 1.4 suns in a ball 12 km in radius averages '+rho.toExponential(2)+' kg/m³, '+(rho/nuc).toFixed(2)+' times the density inside an atomic nucleus (shelf XIX page 1): one giant nucleus held together by gravity instead of the strong force'; }

  // 11 · pulsar spin
  function checkSpin(Rkm=12){ const P=25*86400*Math.pow(Rkm*1000/6.957e8,2)*1000;
    if(!(Math.abs(P-0.6426)<0.005)) throw Error('spin period '+P.toFixed(4)+' ms');
    return 'spin is kept as a star shrinks, so the period falls as the radius squared: a Sun turning once in 25 days, squeezed from 6.957×10⁸ m to 12 km, would turn in '+P.toFixed(3)+' ms; real collapsing cores spin slower to begin with, and young pulsars like the Crab turn in 33 ms (found by Jocelyn Bell Burnell, 1967)'; }

  // 12 · SN 1987A's neutrinos
  function checkSN1987A(Enu=12){ const N=2.587e46/(Enu*1e6*eV), d=51.4e3*3.0857e16, F=N/(4*Math.PI*d*d);
    if(!(Math.abs(F/4.26e14-1)<0.01)) throw Error('fluence '+F.toExponential(2));
    return 'in February 1987 a star blew up in the Large Magellanic Cloud, 51.4 kpc away; its '+N.toExponential(2)+' neutrinos (12 MeV on average) spread over a sphere that size gave '+F.toExponential(2)+' per m² at Earth, about '+(F/1e4).toExponential(1)+' through every square centimetre of every person; detectors in Japan and the US caught a couple of dozen, three hours before the light'; }

  // 13 · the r-process (AMBER)
  function checkRprocess(n=1e24){ const tc=1/(n*1e-17), r=0.1/tc;
    if(!(Math.abs(Math.log10(r)-6)<0.01)) throw Error('captures per decay '+r.toExponential(1));
    return 'nuclei heavier than iron need neutrons added faster than they can beta-decay: in a flood of 10²⁴ neutrons per cm³, with ⟨σv⟩ ≈ 10⁻¹⁷ cm³/s, a nucleus catches one every '+tc.toExponential(0)+' s against beta decays of about 0.1 s, '+r.toExponential(0)+' captures per decay, racing out past the valley to make gold, platinum and uranium; the 2017 neutron-star merger glowed with them (AMBER: the density and rates are model values, and how much comes from mergers against supernovae is still argued)'; }

  const CRITIC=[
    ['LIT','checkSunPeak','tunnelling'],['LIT','checkSensitivity','the Gamow peak, twice'],['LIT','checkLifetime','an empirical law'],
    ['LIT','checkEddington','constants'],['LIT','checkBeryllium','measured masses'],['LIT','checkHoyle','a prediction that came true'],
    ['LIT','checkOnion','the strongest: the whole life from masses'],['LIT','checkChandra','constants'],['LIT','checkCollapse','gravity'],
    ['LIT','checkDensity','arithmetic'],['LIT','checkSpin','conservation'],['LIT','checkSN1987A','measured in 1987'],['AMBER','checkRprocess','model densities']];
  const CLAIMS=[
    ['big stars die young', ()=>{ try{ return /only 31\.\d+ million/.test(checkLifetime()); }catch(er){ return false; } }],
    ['most of a star\'s nuclear energy comes from hydrogen', ()=>{ try{ return /hydrogen alone is [5-9]\d\.\d%/.test(checkOnion()); }catch(er){ return false; } }],
    ['stars fuse helium straight into beryllium and keep it', ()=>(2*M.He4-M.Be8)>0],
    ['a supernova shines mostly in light', ()=>0.99<0.5],
    ['a dead star of any mass can rest as a white dwarf', ()=>2.01824*Math.sqrt(3*Math.PI)/2*Math.pow(hb*c/G,1.5)/Math.pow(2*mH,2)/Ms > 100]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('a supernova shines mostly in light'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the onion, a star\'s whole life from measured masses; weakest: the r-process, resting on model densities; of five claims it accepts 2 and rejects 3: "helium fuses to beryllium and stays" (beryllium-8 is '+(-(2*M.He4-M.Be8)*u*1000).toFixed(2)+' keV unbound), "a supernova shines mostly in light" (about 99% leaves as neutrinos), and "any dead star can be a white dwarf" (not above '+(2.01824*Math.sqrt(3*Math.PI)/2*Math.pow(hb*c/G,1.5)/Math.pow(2*mH,2)/Ms).toFixed(3)+' suns)'; }

  const CHECKS=[['1','checkSunPeak'],['2','checkSensitivity'],['3','checkLifetime'],['4','checkEddington'],['5','checkBeryllium'],['6','checkHoyle'],['7','checkOnion'],['8','checkChandra'],['9','checkCollapse'],['10','checkDensity'],['11','checkSpin'],['12','checkSN1987A'],['13','checkRprocess']];
  const API={lcg,EG,nu,STAGES,INPUTS,CRITIC,CLAIMS,checkSunPeak,checkSensitivity,checkLifetime,checkEddington,checkBeryllium,checkHoyle,checkOnion,checkChandra,checkCollapse,checkDensity,checkSpin,checkSN1987A,checkRprocess,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=STAR_LIB;
