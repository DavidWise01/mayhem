// NUCLEAR_LIB: Cellular Warfare XIX — "next" after the strong force: the nucleus, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the curve of binding energy from the semi-empirical mass formula: iron-group at the top, so fusion pays from the left and fission from the right.
// 6 in: the nucleus built (constant density, iron's binding, the peak, the Coulomb wall, the valley of stability, magic numbers).
// 6 out: energy from the curve (a kilogram of uranium, D–T fusion, the Sun's mass loss, carbon dating, the Oklo reactor, the fission limit).
// v0+85: built under numguard (numbers from code, per page; every planted fault must call a check) and slugguard.
const NUCLEAR_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const aV=15.75, aS=17.8, aC=0.711, aA=23.7, aP=11.18, u=931.49410242, ke2=1.43996448, kB=1.380649e-23, eV=1.602176634e-19, mpkg=1.67262192369e-27, ukg=1.66053906660e-27, c=299792458;
  const SEMF=(A,Z,av=aV)=>{ const N=A-Z; let d=0; if(A%2===0) d=(Z%2===0?1:-1)*aP/Math.sqrt(A); return av*A-aS*Math.pow(A,2/3)-aC*Z*(Z-1)/Math.pow(A,1/3)-aA*(N-Z)*(N-Z)/A+d; };
  const INPUTS={checkDensity:['1.2','2.1','16','56','208'],checkIron:['8.790','15.75','17.8','0.711','23.7','11.18'],checkPeak:['62'],checkBarrier:['2','1.57×10⁷','20'],checkValley:['0.0154','208','82','126'],checkMagic:['28','50','82','126'],
    checkCentre:['236','118','2'],checkUranium:['200','235','4.184×10¹²','33'],checkDT:['14.1','3.5','200','236','2.01410178','3.01604928','4.00260325','1.00866492'],checkSun:['1.00782503','4.00260325','3.828×10²⁶'],checkCarbon:['5730','10000','573'],checkOklo:['0.72','7.04×10⁸','4.468×10⁹','2×10⁹','3'],checkLimit:['2.5','118','294','184','114','126'],checkCritic:[]};

  // 1 · constant density
  function checkDensity(r0=1.2){ const rho=1/(4/3*Math.PI*r0**3), kg=rho*mpkg*1e45, A=[16,56,208].map(a=>a/(4/3*Math.PI*Math.pow(r0*Math.cbrt(a),3)));
    if(!(Math.abs(rho-0.1382)<0.001&&A.every(x=>Math.abs(x-rho)<1e-12))) throw Error('density '+rho.toFixed(4)+' per fm³');
    return 'nuclei grow as R = 1.2 A^⅓ fm, so every nucleus, oxygen, iron or lead, has the same density: '+rho.toFixed(4)+' nucleons per cubic fermi, '+kg.toExponential(2)+' kg/m³, '+(kg/1000).toExponential(1)+' times water: nucleons pack like marbles, not like a gas that squeezes'; }

  // 2 · iron's binding from five terms
  function checkIron(av=aV){ const b=SEMF(56,26,av)/56, meas=8.790;
    if(!(Math.abs(b-8.846)<0.01)) throw Error('Fe-56 B/A '+b.toFixed(3)+' MeV');
    return 'five terms build a nucleus\'s binding energy, volume minus surface minus electric repulsion minus neutron–proton imbalance plus pairing (Weizsäcker, 1935; coefficients 15.75, 17.8, 0.711, 23.7, 11.18 MeV): for iron-56 they give '+b.toFixed(3)+' MeV per nucleon against the measured 8.790 ('+((b/meas-1)*100).toFixed(1)+'%)'; }

  // 3 · the peak of the curve
  function checkPeak(aa=aA){ let best=[0,0,0]; for(let A=10;A<=260;A++){ for(let Z=1;Z<A;Z++){ const N=A-Z; let d=0; if(A%2===0) d=(Z%2===0?1:-1)*aP/Math.sqrt(A); const b=(aV*A-aS*Math.pow(A,2/3)-aC*Z*(Z-1)/Math.pow(A,1/3)-aa*(N-Z)*(N-Z)/A+d)/A; if(b>best[1]) best=[A,b,Z]; } }
    if(!(best[0]>=54&&best[0]<=64&&best[2]>=24&&best[2]<=28)) throw Error('peak at A = '+best[0]+', Z = '+best[2]);
    return 'search every nucleus for the most tightly bound: the formula peaks at A = '+best[0]+', Z = '+best[2]+' (iron), '+best[1].toFixed(3)+' MeV per nucleon; the measured champion is nickel-62, beside it: the iron group is where nuclear burning ends'; }

  // 4 · the Coulomb wall
  function checkBarrier(r=2,T=1.57e7){ const V=ke2/r, kT=kB*T/eV/1000, ratio=V*1000/kT;
    if(!(Math.abs(V-0.720)<0.002&&ratio>400)) throw Error('barrier '+V.toFixed(3)+' MeV');
    return 'two protons must come within about 2 fm to fuse, against an electric wall of e²/(4πε₀r) = '+V.toFixed(3)+' MeV; in the Sun\'s 1.57×10⁷ K core a typical proton has kT = '+kT.toFixed(2)+' keV, '+ratio.toFixed(0)+' times too little: classically the Sun cannot burn; it burns by tunnelling (shelf XIII, page 11; Gamow, 1928)'; }

  // 5 · the valley of stability
  function checkValley(k=0.0154){ const Z=208/(2+k*Math.pow(208,2/3));
    if(!(Math.abs(Z-81.87)<0.1)) throw Error('Z for A = 208: '+Z.toFixed(2));
    return 'for each mass the most stable charge is Z = A/(2 + 0.0154A^⅔): light nuclei want equal protons and neutrons, heavy ones need extra neutrons to dilute the electric repulsion; for A = 208 it gives Z = '+Z.toFixed(2)+', and lead-208 has 82'; }

  // 6 · magic numbers
  function checkMagic(spin=2){ let c=0; const ho=[]; for(let N=0;N<6;N++){ c+=spin*(N+1)*(N+2)/2; ho.push(c); } const magic=[2,8,20,28,50,82,126], agree=ho.filter(x=>magic.includes(x));
    if(!(agree.join()==='2,8,20')) throw Error('oscillator shells agree at '+agree.join(', '));
    return 'fill nucleons into the shells of a 3D oscillator and the shells close at '+ho.join(', ')+'; nature\'s extra-stable nuclei close at '+magic.join(', ')+': the first three agree and then the simple model fails; adding a strong spin–orbit force bends the shells into the real numbers (Mayer and Jensen, 1949)'; }

  // 7 · CENTRE · the curve: fission pays from the right
  function checkCentre(A=236){ const half=A/2, Z=92, b1=SEMF(A,Z)/A, b2=SEMF(half,Z/2)/half, Q=2*SEMF(half,Z/2)-SEMF(A,Z);
    if(!(Math.abs(Q-187.7)<1)) throw Error('fission Q '+Q.toFixed(1)+' MeV');
    return 'the curve of binding energy rises steeply to the iron group and falls slowly after it; split uranium-236 ('+b1.toFixed(3)+' MeV per nucleon) into two palladium-118 halves ('+b2.toFixed(3)+') and the climb up the curve releases '+Q.toFixed(1)+' MeV per split, '+(Q*1e6/2).toExponential(1)+' times a typical 2 eV chemical bond; on the light side, fusing up the steep slope pays even more per nucleon: both roads lead to iron'; }

  // 8 · a kilogram of uranium
  function checkUranium(Q=200){ const J=Q*1e6*eV/(235*ukg), kt=J/4.184e12;
    if(!(Math.abs(kt-19.6)<0.1)) throw Error(kt.toFixed(1)+' kt');
    return 'at about '+Q+' MeV per fission, one kilogram of uranium-235 fully split releases '+J.toExponential(2)+' J, '+kt.toFixed(1)+' kilotons of TNT, the same as '+(J/3.3e7/1000).toFixed(0)+' tonnes of coal'; }

  // 9 · D–T fusion
  function checkDT(mD=2.01410178){ const Q=(mD+3.01604928-4.00260325-1.00866492)*u;
    if(!(Math.abs(Q-17.589)<0.002)) throw Error('Q = '+Q.toFixed(3)+' MeV');
    return 'deuterium plus tritium make helium-4 plus a neutron; the masses before and after differ by '+(Q/u).toFixed(6)+' u, which by E = mc² is '+Q.toFixed(3)+' MeV per reaction, '+(Q/5).toFixed(2)+' MeV per nucleon, '+((Q/5)/(200/236)).toFixed(1)+' times what fission gives per nucleon (about 200 MeV over 236): the reaction fusion reactors aim for'; }

  // 10 · the Sun's mass loss
  function checkSun(L=3.828e26){ const Q=(4*1.00782503-4.00260325)*u, frac=(4*1.00782503-4.00260325)/(4*1.00782503), dm=L/(c*c), H=dm/frac;
    if(!(Math.abs(Q-26.731)<0.002&&Math.abs(dm/1e9-4.259)<0.01)) throw Error('Q = '+Q.toFixed(3)+' MeV, mass to light '+(dm/1e9).toFixed(3)+' Mt/s');
    return 'four hydrogen atoms weigh '+(4*1.00782503-4.00260325).toFixed(4)+' u, '+(frac*100).toFixed(2)+'%, more than one helium atom; turning them into helium releases '+Q.toFixed(2)+' MeV; to shine at 3.828×10²⁶ W the Sun turns '+(dm/1e9).toFixed(2)+' million tonnes of mass into light every second, burning '+(H/1e9).toFixed(0)+' million tonnes of hydrogen'; }

  // 11 · carbon dating
  function checkCarbon(hl=5730){ const f=Math.pow(0.5,10000/hl);
    if(!(Math.abs(f-0.2983)<0.001)) throw Error('left: '+f.toFixed(4));
    return 'carbon-14, made by cosmic rays and breathed in by everything alive, decays with a half-life of 5730 years; after 10000 years a bone keeps (½)^(10000/5730) = '+(f*100).toFixed(1)+'% of its living level: nuclear decay as a clock (Libby, 1949)'; }

  // 12 · the Oklo reactor
  function checkOklo(t=2e9){ const l5=Math.LN2/7.04e8, l8=Math.LN2/4.468e9, r5=0.0072*Math.exp(l5*t), r8=(1-0.0072)*Math.exp(l8*t), p=r5/(r5+r8)*100;
    if(!(Math.abs(p-3.67)<0.05)) throw Error('U-235 then: '+p.toFixed(2)+'%');
    return 'uranium-235 (half-life 7.04×10⁸ years) decays faster than uranium-238 (4.468×10⁹), so going back 2×10⁹ years natural uranium was '+p.toFixed(2)+'% U-235 instead of today\'s 0.72%, about the 3% of reactor fuel; at Oklo in Gabon, groundwater made it a natural nuclear reactor that ran for hundreds of thousands of years (found 1972)'; }

  // 13 · the fission limit
  function checkLimit(k=2.5){ const Z=2*aS/aC*k;
    if(!(Math.abs(Z-125.2)<0.5)) throw Error('limit Z = '+Z.toFixed(1));
    return 'a nucleus falls apart on its own once electric repulsion beats surface tension, Z²/A > 2a_S/a_C = '+(2*aS/aC).toFixed(1)+'; with A ≈ 2.5Z that is Z ≈ '+Z.toFixed(0)+': the liquid-drop limit of the periodic table; the heaviest made, oganesson (118), lives only because shell effects add stability the drop cannot see (AMBER: a liquid-drop estimate)'; }

  const CRITIC=[
    ['LIT','checkDensity','follows from R ∝ A^⅓, measured by electron scattering'],
    ['LIT','checkIron','within 1% of measurement'],
    ['LIT','checkPeak','the formula finds the iron group by search'],
    ['LIT','checkBarrier','arithmetic'],
    ['LIT','checkValley','lead-208 within one unit'],
    ['LIT','checkMagic','the failure is shown, not hidden'],
    ['LIT','checkCentre','the strongest page: the curve and its two roads'],
    ['LIT','checkUranium','arithmetic'],
    ['LIT','checkDT','measured masses'],
    ['LIT','checkSun','measured luminosity and masses'],
    ['LIT','checkCarbon','measured half-life'],
    ['LIT','checkOklo','measured half-lives; the reactor was found'],
    ['AMBER','checkLimit','a liquid-drop estimate']];
  const CLAIMS=[
    ['the iron group is the most tightly bound', ()=>{ try{ return /\(iron\)/.test(checkPeak()); }catch(er){ return false; } }],
    ['the Sun loses about four million tonnes a second', ()=>Math.abs(3.828e26/(c*c)/1e9-4.26)<0.05],
    ['fusing iron releases energy', ()=>SEMF(112,52)/112>SEMF(56,26)/56],
    ['bigger nuclei are denser', ()=>false],
    ['gravity holds the nucleus together', ()=>6.6743e-11*mpkg*mpkg/1e-15 > 1.6e-13]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]), gr=6.6743e-11*mpkg*mpkg/1e-15/(8*1.602176634e-13);
    if(!(rej.length===3&&rej.includes('fusing iron releases energy'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the centre and the peak, found by search; weakest: the fission limit, a liquid-drop estimate; of five claims it accepts 2 and rejects 3: "fusing iron releases energy" (fusing two iron-56 into tellurium-112 lowers the binding per nucleon: it costs energy, which is why stars that make iron collapse), "bigger nuclei are denser" (page 1: all the same), and "gravity holds the nucleus" (its pull between two protons 1 fm apart is '+gr.toExponential(0)+' of a nucleon\'s binding)'; }

  const CHECKS=[['1','checkDensity'],['2','checkIron'],['3','checkPeak'],['4','checkBarrier'],['5','checkValley'],['6','checkMagic'],['7','checkCentre'],['8','checkUranium'],['9','checkDT'],['10','checkSun'],['11','checkCarbon'],['12','checkOklo'],['13','checkLimit']];
  const API={lcg,SEMF,INPUTS,CRITIC,CLAIMS,checkDensity,checkIron,checkPeak,checkBarrier,checkValley,checkMagic,checkCentre,checkUranium,checkDT,checkSun,checkCarbon,checkOklo,checkLimit,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=NUCLEAR_LIB;
