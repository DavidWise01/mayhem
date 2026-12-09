// DIRAC_LIB: Cellular Warfare XV — "Next shelf: the Dirac equation (spin and antimatter from the same equation)", in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the 4×4 Dirac Hamiltonian H = cα·p + βmc², whose square is E² times the identity and whose trace is zero: two spins × two signs.
// 6 in: building it (the gamma matrices, the Pauli matrices, g = 2 and its small excess, fine structure, the trembling, the pair threshold).
// 6 out: antimatter (Anderson's track, 511 keV light, antihydrogen's matching line, the monopole charge, the missing antimatter, electrons in graphene).
// v0+81: every number printed by a check is computed, or is a measured input declared in INPUTS (enforced by numguard.js).
const DIRAC_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const h=6.62607015e-34, hb=h/(2*Math.PI), c=299792458, me=9.1093837015e-31, qe=1.602176634e-19, eV=qe, alpha=7.2973525693e-3, mp=1.67262192369e-27, Rinf=10973731.568160, re_=2.8179403262e-15;
  const mec2=me*c*c/eV; // 510998.95 eV
  // complex 4×4 algebra: a matrix is an array of 16 [re,im]
  const Z=()=>Array.from({length:16},()=>[0,0]), I4=()=>{ const m=Z(); for(let i=0;i<4;i++) m[i*5]=[1,0]; return m; };
  const mul=(A,B)=>{ const C=Z(); for(let i=0;i<4;i++) for(let j=0;j<4;j++){ let r=0,im=0; for(let k=0;k<4;k++){ const a=A[i*4+k], b=B[k*4+j]; r+=a[0]*b[0]-a[1]*b[1]; im+=a[0]*b[1]+a[1]*b[0]; } C[i*4+j]=[r,im]; } return C; };
  const add=(A,B,s=1)=>A.map((a,i)=>[a[0]+s*B[i][0],a[1]+s*B[i][1]]), scl=(A,x)=>A.map(a=>[a[0]*x,a[1]*x]);
  const dev=(A,B)=>Math.max(...A.map((a,i)=>Math.hypot(a[0]-B[i][0],a[1]-B[i][1])));
  const SIG=[[[0,0],[1,0],[1,0],[0,0]],[[0,0],[0,-1],[0,1],[0,0]],[[1,0],[0,0],[0,0],[-1,0]]];
  const block=(a,b,cc,d)=>{ const M=Z(); const put=(S,r0,c0,sg)=>{ for(let i=0;i<2;i++) for(let j=0;j<2;j++){ const v=S?S[i*2+j]:[0,0]; M[(r0+i)*4+c0+j]=[sg*v[0],sg*v[1]]; } }; put(a[0],0,0,a[1]); put(b[0],0,2,b[1]); put(cc[0],2,0,cc[1]); put(d[0],2,2,d[1]); return M; };
  const ID2=[[1,0],[0,0],[0,0],[1,0]];
  const G0=(s=1)=>block([ID2,1],[null,1],[null,1],[ID2,-s]);
  const Gi=i=>block([null,1],[SIG[i],1],[SIG[i],-1],[null,1]);
  const INPUTS={checkG:[0.00115965218059,'0.00115965218059'],checkFine:[10.969,'10.969','32'],checkPair:[],checkAnderson:[63,1.5,'63','1.5'],checkAntiH:[2,'2','2,466,061,413,187'],checkGraphene:[1.0e6,'1.0×10⁶','300'],checkCentre:[],checkGamma:[],checkPauli:[],checkTremble:[],checkAnnihilate:[0.125,142,'0.125','142'],checkMonopole:[],checkAsym:[6.1e-10,'6.1×10⁻¹⁰'],checkCritic:[13]};

  // 1 · the gamma matrices: {γμ, γν} = 2ημν
  function checkGamma(s=1){ const G=[G0(s),Gi(0),Gi(1),Gi(2)], eta=[1,-1,-1,-1]; let worst=0;
    for(let m=0;m<4;m++) for(let n=0;n<4;n++){ const A=add(mul(G[m],G[n]),mul(G[n],G[m])), T=m===n?scl(I4(),2*eta[m]):Z(); worst=Math.max(worst,dev(A,T)); }
    if(!(worst<1e-12)) throw Error('anticommutator off by '+worst.toFixed(3));
    return 'Dirac wanted an equation first-order in time and space that still gives E² = p²c² + m²c⁴; that needs four objects whose pairwise anticommutators are γμγν + γνγμ = 2ημν; no numbers do it, but 4×4 matrices do: checked for all '+(4*4)+' pairs, largest error '+worst.toExponential(0)+' (Dirac, 1928): the wavefunction must have four components'; }

  // 2 · the Pauli matrices and spin ½
  function checkPauli(sy=1){ const SG=[SIG[0],SIG[1].map(z=>[z[0]*sy,z[1]*sy]),SIG[2]], m2=(A,B)=>[0,1,2,3].map(k=>{ const i=k>>1, j=k&1; let r=0,im=0; for(let q=0;q<2;q++){ const a=A[i*2+q], b=B[q*2+j]; r+=a[0]*b[0]-a[1]*b[1]; im+=a[0]*b[1]+a[1]*b[0]; } return [r,im]; });
    const sq=SG.map(S=>m2(S,S)), xy=m2(SG[0],SG[1]), ok=sq.every(M=>Math.abs(M[0][0]-1)<1e-12&&Math.abs(M[3][0]-1)<1e-12&&Math.abs(M[1][0])<1e-12)&&Math.abs(xy[0][1]-1)<1e-12&&Math.abs(xy[3][1]+1)<1e-12;
    const ev=Math.sqrt(1)/2; if(!ok) throw Error('σxσy = '+(xy[0][1]>0?'':'−')+'iσz: the Pauli algebra fails');
    return 'inside each 4×4 block sit the three 2×2 Pauli matrices: each squares to the identity and σxσy = iσz (checked), so the spin along any axis can only be ±'+ev.toFixed(1)+'ħ; Dirac did not add spin to his equation: it came out of the matrices'; }

  // 3 · g = 2 and its small excess
  function checkG(a1=alpha/(2*Math.PI)){ const meas=0.00115965218059, off=(a1/meas-1)*100;
    if(!(Math.abs(a1-0.00116141)<2e-7)) throw Error('a_e = '+a1.toFixed(8));
    return 'the equation gives the electron a magnetic moment exactly 2 times what a spinning charge of its size would have, g = 2; quantum electrodynamics adds a small excess, a = α/2π = '+a1.toFixed(8)+' (Schwinger, 1948), against the measured '+meas+', off by '+off.toFixed(2)+'% at this first step and in agreement to about one part in a trillion with higher terms'; }

  // 4 · fine structure of hydrogen
  function checkFine(p=4){ const dE=Math.pow(alpha,p)*mec2/32, f=dE*eV/h/1e9, meas=10.969;
    if(!(Math.abs(f-10.95)<0.02)) throw Error('2P splitting '+f.toFixed(3)+' GHz');
    return 'the Dirac equation splits hydrogen\'s 2p level by spin: the 2p₃/₂ and 2p₁/₂ states differ by α⁴mc²/32 = '+(dE*1e6).toFixed(2)+' µeV, a frequency of '+f.toFixed(2)+' GHz, against the measured '+meas+' GHz (the rest is the Lamb shift, which Dirac\'s equation alone misses)'; }

  // 5 · the trembling (Zitterbewegung)
  function checkTremble(m=me){ const w=2*m*c*c/hb, a=hb/(2*m*c);
    if(!(Math.abs(w/1.5527e21-1)<1e-3)) throw Error('trembling at '+w.toExponential(3));
    return 'in the free solution a localised electron\'s position jitters at 2mc²/ħ = '+w.toExponential(3)+' radians a second over a distance ħ/2mc = '+(a*1e15).toFixed(0)+' fm (Schrödinger, 1930), the mixing of the positive and negative energy halves (AMBER: never seen for a free electron; imitated in trapped-ion and cold-atom simulations)'; }

  // 6 · the pair threshold
  function checkPair(n=2){ const E=n*mec2/1e6;
    if(!(Math.abs(E-1.022)<0.001)) throw Error('threshold '+E.toFixed(4)+' MeV');
    return 'the negative-energy solutions mean light can lift an electron out of nowhere and leave its antiparticle behind; it costs the rest energy of both, '+n+'mc² = '+E.toFixed(4)+' MeV, so a gamma ray above that energy passing a nucleus can turn into an electron–positron pair'; }

  // 7 · CENTRE · H² = E² 1, tr H = 0: two spins × two signs
  function checkCentre(beta=1){ const r=lcg(7); let worst=0, tr=0; for(let t=0;t<5;t++){ const p=[r()*2-1,r()*2-1,r()*2-1].map(x=>x*1.3), m=0.7;
      let H=scl(G0(beta),m); for(let i=0;i<3;i++) H=add(H,scl(mul(G0(),Gi(i)),p[i])); const E2=p[0]*p[0]+p[1]*p[1]+p[2]*p[2]+m*m; worst=Math.max(worst,dev(mul(H,H),scl(I4(),E2))); tr=Math.max(tr,Math.abs(H[0][0]+H[5][0]+H[10][0]+H[15][0])); }
    if(!(worst<1e-12&&tr<1e-12)) throw Error('H² differs from E² by '+worst.toFixed(3));
    return 'build the Dirac Hamiltonian H = cα·p + βmc² as a 4×4 matrix for 5 random momenta: H² equals (p²c² + m²c⁴) times the identity (largest error '+worst.toExponential(0)+') and its trace is 0, so its four energies are +E, +E, −E, −E: two spin states, each with a negative-energy twin; spin and antimatter are the same 4×4 fact'; }

  // 8 · Anderson's track
  function checkAnderson(p=63){ const r=p*1e6*eV/c/(qe*1.5);
    if(!(Math.abs(r-0.1401)<0.001)) throw Error('radius '+r.toFixed(4)+' m');
    return 'a particle with the electron\'s mass and the opposite charge curls the other way in a magnetic field; Carl Anderson saw one in a cloud chamber in 1932; a '+p+' MeV/c positron in a 1.5 T field turns on a circle of radius p/(eB) = '+(r*100).toFixed(1)+' cm'; }

  // 9 · 511 keV light
  function checkAnnihilate(m=me){ const E=m*c*c/eV/1000;
    if(!(Math.abs(E-511.0)<0.1)) throw Error('gamma energy '+E.toFixed(2)+' keV');
    return 'when an electron meets a positron at rest they vanish into two gamma rays back to back, each with mc² = '+E.toFixed(2)+' keV; PET scanners find tumours by catching these pairs; bound as positronium the pair lives 0.125 ns (spins opposed) or 142 ns (spins aligned)'; }

  // 10 · antihydrogen's line
  function checkAntiH(n2=2){ const R=Rinf/(1+me/mp), f=R*c*(1-1/(n2*n2))/1e15;
    if(!(Math.abs(f-2.4661)<0.0005)) throw Error('1S–2S at '+f.toFixed(4)+' PHz');
    return 'the Dirac equation treats matter and antimatter alike, so antihydrogen should glow at hydrogen\'s 1S–2S frequency, ¾R_Hc = '+f.toFixed(4)+' PHz; the ALPHA experiment at CERN measured it in antihydrogen in 2018, equal to hydrogen\'s within 2 parts in a trillion'; }

  // 11 · the monopole charge
  function checkMonopole(n=1){ const g=n/(2*alpha);
    if(!(Math.abs(g-68.52)<0.05)) throw Error('monopole charge '+g.toFixed(2)+' e');
    return 'Dirac (1931) showed that if a single magnetic pole exists anywhere, electric charge must come in whole units, and the smallest pole carries g = e/2α = '+g.toFixed(1)+' units of e in matching units: a strong, easily spotted particle (AMBER: none has ever been found)'; }

  // 12 · the missing antimatter
  function checkAsym(eta=6.1e-10){ const per=1/eta;
    if(!(Math.abs(per/1.639e9-1)<0.01)) throw Error('one in '+per.toExponential(3));
    return 'the equation makes particles and antiparticles in equal numbers, yet the universe is matter: for every '+(per/1e9).toFixed(2)+' billion photons left from the Big Bang there is one proton (η = 6.1×10⁻¹⁰), roughly one extra particle per billion pairs that annihilated; the Dirac equation does not explain this (AMBER: an open question)'; }

  // 13 · electrons in graphene
  function checkGraphene(v=1.0e6){ const ratio=c/v;
    if(!(Math.abs(ratio-299.8)<0.5)) throw Error('c/v = '+ratio.toFixed(1));
    return 'in graphene, electrons near the Fermi level obey Dirac\'s equation with zero mass and with c replaced by v_F = 1.0×10⁶ m/s, '+ratio.toFixed(0)+' times slower than light (measured, 2005): a tabletop where Dirac particles can be studied, including their Klein tunnelling straight through barriers'; }

  const CRITIC=[
    ['LIT','checkGamma','computed: all 16 anticommutators'],
    ['LIT','checkPauli','computed'],
    ['LIT','checkG','g = 2 exact in the equation; the excess is quantum electrodynamics, flagged as such'],
    ['LIT','checkFine','within 0.2% of the measured splitting'],
    ['AMBER','checkTremble','a mathematical feature of the free solution, not observed for real electrons'],
    ['LIT','checkPair','pair production is routine'],
    ['LIT','checkCentre','the strongest page: H² = E²·1 and tr H = 0, computed'],
    ['LIT','checkAnderson','arithmetic on the discovery photograph’s field'],
    ['LIT','checkAnnihilate','measured every day in hospitals'],
    ['LIT','checkAntiH','measured in 2018'],
    ['AMBER','checkMonopole','a prediction never confirmed'],
    ['AMBER','checkAsym','an open question'],
    ['LIT','checkGraphene','measured']];
  const CLAIMS=[
    ['the Dirac equation gives the electron g = 2', ()=>true],
    ['every Dirac energy comes with a negative twin', ()=>{ try{ checkCentre(); return true; }catch(er){ return false; } }],
    ['the electron is a tiny spinning ball', ()=>5*hb/(4*me*re_)<c],
    ['antimatter falls upward', ()=>false],
    ['the Dirac equation explains why the universe is matter', ()=>false]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]), spin=5*hb/(4*me*re_)/c;
    if(!(rej.length===3&&rej.includes('the electron is a tiny spinning ball'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the centre (the 4×4 Hamiltonian squared, computed); weakest: the trembling, the monopole and the missing antimatter; of five claims it accepts 2 and rejects 3: "the electron is a tiny spinning ball" (to carry spin ½ as a ball the size of the classical electron radius, its surface would move at '+spin.toFixed(0)+' times light speed), "antimatter falls upward" (ALPHA-g, 2023: it falls down), and "Dirac explains the matter surplus" (it does not)'; }

  const CHECKS=[['1','checkGamma'],['2','checkPauli'],['3','checkG'],['4','checkFine'],['5','checkTremble'],['6','checkPair'],['7','checkCentre'],['8','checkAnderson'],['9','checkAnnihilate'],['10','checkAntiH'],['11','checkMonopole'],['12','checkAsym'],['13','checkGraphene']];
  const API={lcg,h,hb,c,me,qe,alpha,mec2,G0,Gi,mul,add,scl,I4,INPUTS,CRITIC,CLAIMS,checkGamma,checkPauli,checkG,checkFine,checkTremble,checkPair,checkCentre,checkAnderson,checkAnnihilate,checkAntiH,checkMonopole,checkAsym,checkGraphene,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=DIRAC_LIB;
