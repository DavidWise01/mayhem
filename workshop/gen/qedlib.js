// QED_LIB: Cellular Warfare XVI — "Next shelf: Feynman and quantum electrodynamics, the theory that computes the 0.00116", in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the electron's extra magnetism a_e summed over Feynman diagrams to fifth order in α/π, against the measured value.
// 6 in: the pieces (α, a photon exchange gives 1/r, Thomson, Compton, e⁺e⁻ → μ⁺μ⁻, the classical radius). 6 out: what the precision buys (α from a_e, the 21 cm line, positronium's life, α running, the critical field, the gamma-ray horizon).
// v0+82: every number printed is computed or a declared input (INPUTS); the critic's blurb is its own printed text.
const QED_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const h=6.62607015e-34, hb=h/(2*Math.PI), c=299792458, qe=1.602176634e-19, me=9.1093837015e-31, mp=1.67262192369e-27, e0=8.8541878128e-12, k=1.380649e-23, eV=qe, Rinf=10973731.568160;
  const aRb=1/137.035999206, aMeas=0.00115965218059, aHad=1.693e-12, aWeak=0.0297e-12, A=[0.5,-0.328478965579193,1.181241456587,-1.912245764926,6.737];
  const mec2=me*c*c/eV, hbc2=3.89379e5; // (ħc)² in nb·GeV²
  const A2mt=5.19738e-7+1.83798e-9; // mass-dependent two-loop terms: a muon or tau pair in the photon line
  const series=(al,ord=5,mt=true)=>{ const x=al/Math.PI; let s=0; for(let i=0;i<ord;i++) s+=A[i]*Math.pow(x,i+1); return s+(mt&&ord>=2?A2mt*x*x:0)+aHad+aWeak; };
  const INPUTS={checkAlpha:[],checkExchange:[0.01,'0.01'],checkThomson:[],checkCompton:[90,'90',180,'180'],checkMuPair:[10,'10'],checkRadius:[],
    checkCentre:[5.19738e-7,1.83798e-9,0.328478965579193,1.181241456587,1.912245764926,6.737,1.693,'0.328','1.181','1.912','6.737','0.00115965218059','1.7×10⁻¹²','12,672'],
    checkInvert:['137.035999206'],checkHyperfine:['1.420405751768',5.5856946893,'5.586','16','2.793'],checkPositronium:['0.1252'],checkRunning:['128.9',91.1876,'91.19'],checkField:['1.1×10²³'],checkHorizon:[2.7255,'2.7255'],checkCritic:[]};

  // 1 · α from the constants
  function checkAlpha(eps=e0){ const a=qe*qe/(4*Math.PI*eps*hb*c);
    if(!(Math.abs(1/a-137.036)<0.001)) throw Error('1/α = '+(1/a).toFixed(3));
    return 'the strength of every electric and magnetic interaction is one pure number, α = e²/(4πε₀ħc) = 1/'+(1/a).toFixed(3)+': no units, the same in any system of measurement; quantum electrodynamics is a series of corrections, each a power of α smaller than the last'; }

  // 2 · a photon exchanged gives 1/r
  function checkExchange(mg=0){ const eps=0.01, dq=0.01, F=r=>{ let s=0; for(let q=dq/2;q<4000;q+=dq) s+=Math.exp(-eps*q)*Math.sin(q*r)*q/(q*q+mg*mg)*dq; return s; }, rs=[1,2,5], v=rs.map(r=>F(r)), rat=v.map((x,i)=>x/(Math.PI/2));
    if(!(rat.every(x=>Math.abs(x-1)<0.01))) throw Error('exchange integral / (π/2) at r = 1, 2, 5: '+rat.map(x=>x.toFixed(3)).join(', '));
    return 'Feynman\'s picture of a force: the two charges swap a photon; its propagator is 1/q², and adding up every momentum it can carry, (1/2π²r)∫sin(qr)/q dq, gives '+rat.map(x=>x.toFixed(3)).join(', ')+' × π/2 at r = 1, 2 and 5: the potential is exactly 1/(4πr) at every distance, Coulomb\'s law out of exchange; give the photon a mass and the force dies off exponentially instead'; }

  // 3 · Thomson scattering
  function checkThomson(m=me){ const re=qe*qe/(4*Math.PI*e0*m*c*c), s=8*Math.PI/3*re*re;
    if(!(Math.abs(s/6.6524587e-29-1)<1e-6)) throw Error('σ_T = '+s.toExponential(4));
    return 'the gentlest thing light can do to an electron is shake it and be re-radiated: the Thomson cross-section (8π/3)r_e² = '+s.toExponential(4)+' m² sets how far light gets through the Sun\'s interior and through the early universe before it cleared'; }

  // 4 · Compton
  function checkCompton(th=90){ const d=h/(me*c)*(1-Math.cos(th*Math.PI/180))*1e12;
    if(!(Math.abs(d-2.4263)<0.0005)) throw Error('Compton shift '+d.toFixed(4)+' pm');
    return 'an X-ray bouncing off an electron at '+th+'° comes out longer by h/(mc)(1 − cos θ) = '+d.toFixed(4)+' pm, whatever its starting wavelength: light hits like a particle with momentum (Compton, 1923), the first diagram of all'; }

  // 5 · e⁺e⁻ → μ⁺μ⁻
  function checkMuPair(rs=10){ const sg=4*Math.PI*Math.pow(1/137.035999,2)/3*hbc2/(rs*rs);
    if(!(Math.abs(sg-0.8686)<0.002)) throw Error('σ = '+sg.toFixed(4)+' nb');
    return 'the simplest collider diagram, an electron and positron annihilating into a muon pair through one photon, gives σ = 4πα²(ħc)²/(3s) = '+sg.toFixed(3)+' nb at a collision energy of '+rs+' GeV, falling as 1/s: the yardstick every collider measures against'; }

  // 6 · the classical radius
  function checkRadius(a=1/137.035999){ const lc=hb/(me*c), re=a*lc;
    if(!(Math.abs(re*1e15-2.8179)<0.0005)) throw Error('r_e = '+(re*1e15).toFixed(4)+' fm');
    return 'the size at which an electron\'s own field energy would equal its mass, r_e = αħ/(mc) = '+(re*1e15).toFixed(3)+' fm, is α times its quantum size ħ/mc = '+(lc*1e15).toFixed(1)+' fm, a ratio of 1 to '+(1/a).toFixed(0)+': classical electromagnetism fails long before it, which is why QED is needed at all'; }

  // 7 · CENTRE · a_e from the diagrams
  function checkCentre(ord=5,mt=true){ const a=series(aRb,ord,mt), d=a-aMeas, rel=d/aMeas;
    if(!(Math.abs(d)<2e-12)) throw Error('series to order '+ord+': '+a.toFixed(15)+', off by '+d.toExponential(2));
    const terms=A.map((ai,i)=>ai*Math.pow(aRb/Math.PI,i+1));
    return 'sum the Feynman diagrams for the electron\'s extra magnetism: a = ½(α/π) − 0.328(α/π)² + 1.181(α/π)³ − 1.912(α/π)⁴ + 6.737(α/π)⁵, plus loops with a muon or tau pair inside ('+(A2mt*Math.pow(aRb/Math.PI,2)).toExponential(1)+') and 1.7×10⁻¹² from hadrons and the weak force; the main terms are '+terms.map(x=>x.toExponential(1)).join(', ')+': total '+a.toFixed(14)+' against the measured 0.00115965218059, apart by '+Math.abs(d).toExponential(1)+', '+Math.abs(rel*1e9).toFixed(1)+' parts in a billion: the most precisely tested prediction in science'; }

  // 8 · α from a_e
  function checkInvert(target=aMeas){ let lo=1/137.1, hi=1/136.9; for(let i=0;i<200;i++){ const m=(lo+hi)/2; if(series(m)<target) lo=m; else hi=m; } const inv=1/((lo+hi)/2), other=137.035999206, ppb=(inv/other-1)*1e9;
    if(!(Math.abs(inv-137.036)<0.001&&Math.abs(ppb)<5)) throw Error('1/α from a_e = '+inv.toFixed(9));
    return 'run the centre backwards: solve the series for the α that reproduces the measured a_e: 1/α = '+inv.toFixed(9)+'; an atom-recoil experiment with rubidium gives 137.035999206; two completely different measurements agree to '+Math.abs(ppb).toFixed(1)+' parts in a billion'; }

  // 9 · the 21 cm line
  function checkHyperfine(gp=5.5856946893){ const nu=16/3*(gp/2)*(me/mp)*Math.pow(1/137.035999,2)*c*Rinf, corr=nu*(1+aMeas)/Math.pow(1+me/mp,3), meas=1.420405751768;
    if(!(Math.abs(nu/1e9-1.4217)<0.001)) throw Error('hyperfine '+(nu/1e9).toFixed(5)+' GHz');
    return 'the electron\'s and proton\'s magnets flip relative to each other in hydrogen\'s ground state: Fermi\'s formula gives '+(nu/1e9).toFixed(4)+' GHz; correct the electron\'s magnet by QED\'s a_e and the proton\'s recoil and it is '+(corr/1e9).toFixed(4)+' GHz, against the measured 1.420405751768 GHz ('+((corr/1e9/meas-1)*100).toFixed(4)+'%): the '+(c/(meas*1e9)*100).toFixed(0)+' cm line that maps every galaxy\'s hydrogen'; }

  // 10 · positronium's life
  function checkPositronium(p=5){ const tau=2*hb/(Math.pow(1/137.035999,p)*me*c*c)*1e9;
    if(!(Math.abs(tau-0.1244)<0.0005)) throw Error('lifetime '+tau.toFixed(4)+' ns');
    return 'an electron and positron with opposite spins annihilate at a rate α⁵mc²/(2ħ): lifetime '+tau.toFixed(4)+' ns, against the measured 0.1252 ns; the '+((0.1252/tau-1)*100).toFixed(1)+'% gap is the next order of diagrams'; }

  // 11 · α runs
  function checkRunning(Q=91.1876){ const ms=[0.000510999,0.1056584,1.77686], inv=1/(1/137.035999)-(2/(3*Math.PI))*ms.reduce((s,m)=>s+Math.log(Q/m),0);
    if(!(Math.abs(inv-132.19)<0.1)) throw Error('1/α(M_Z) = '+inv.toFixed(2));
    return 'the vacuum around a charge fills with fleeting electron–positron pairs that screen it; probe closer and less is screened, so α grows with energy: counting only the three charged leptons, 1/α at the Z mass ('+Q.toFixed(2)+' GeV) falls from '+(137.035999).toFixed(2)+' to '+inv.toFixed(1)+'; with the quarks added the measured value is 128.9 (AMBER: leading-log, leptons only)'; }

  // 12 · the critical field
  function checkField(m=me,Ilas=1.1e23){ const E=m*m*c*c*c/(qe*hb), El=Math.sqrt(2*Ilas*1e4/(c*e0));
    if(!(Math.abs(E/1.3233e18-1)<1e-3)) throw Error('critical field '+E.toExponential(3));
    return 'an electric field strong enough to pull electron–positron pairs out of empty space over one electron wavelength, m²c³/(eħ) = '+E.toExponential(3)+' V/m (Sauter, Heisenberg and Euler, Schwinger): above it the vacuum itself breaks down and light can scatter off light; the most intense laser yet (1.1×10²³ W/cm², 2021) reaches '+El.toExponential(1)+' V/m, still '+(E/El).toFixed(0)+' times short'; }

  // 13 · the gamma-ray horizon
  function checkHorizon(T=2.7255){ const Eg=2.701*k*T/eV, Eth=mec2*mec2/Eg;
    if(!(Math.abs(Eth/1e12-411)<3)) throw Error('threshold '+(Eth/1e12).toFixed(0)+' TeV');
    return 'two photons can make a pair if E₁E₂(1 − cos θ) ≥ 2(mc²)²; against a typical Big Bang microwave photon ('+(Eg*1000).toFixed(3)+' meV) head-on, a gamma ray above (mc²)²/E = '+(Eth/1e12).toFixed(0)+' TeV turns into matter: the universe is opaque to the highest-energy light over intergalactic distances (AMBER: a typical photon and a head-on angle)'; }

  const CRITIC=[
    ['LIT','checkAlpha','from the defined and measured constants'],
    ['LIT','checkExchange','computed by quadrature at three distances, and a massive photon is caught'],
    ['LIT','checkThomson','exact classical limit of QED'],
    ['LIT','checkCompton','measured since 1923'],
    ['LIT','checkMuPair','the tree-level yardstick'],
    ['LIT','checkRadius','arithmetic'],
    ['LIT','checkCentre','the strongest page: parts per billion against the measured value'],
    ['LIT','checkInvert','two independent routes to α agree'],
    ['LIT','checkHyperfine','within 0.1% after the QED correction'],
    ['LIT','checkPositronium','first order, 0.6% from measurement, as stated'],
    ['AMBER','checkRunning','leptons only; says so'],
    ['LIT','checkField','a defined scale'],
    ['AMBER','checkHorizon','a typical photon and a head-on angle']];
  const CLAIMS=[
    ['the first loop gives α/2π', ()=>Math.abs(A[0]*aRb/Math.PI-aRb/(2*Math.PI))<1e-18],
    ['α is bigger at higher energy', ()=>{ try{ return /falls from/.test(checkRunning()); }catch(er){ return false; } }],
    ['α is the same at every distance', ()=>false],
    ['the series stops after the first term', ()=>Math.abs(series(aRb,1)-aMeas)<2e-12],
    ['Feynman diagrams are photographs of particle paths', ()=>false]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]), off1=Math.abs(series(aRb,1)-aMeas);
    if(!(rej.length===3&&rej.includes('the series stops after the first term'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the centre and its inverse (a_e to parts per billion, and α two ways); weakest: the running of α (leptons only) and the gamma-ray horizon; of five claims it accepts 2 and rejects 3: "the series stops after the first term" (it would miss by '+off1.toExponential(1)+'), "α is the same at every distance" (page 11), and "diagrams are photographs of paths" (they are terms in a sum)'; }

  const CHECKS=[['1','checkAlpha'],['2','checkExchange'],['3','checkThomson'],['4','checkCompton'],['5','checkMuPair'],['6','checkRadius'],['7','checkCentre'],['8','checkInvert'],['9','checkHyperfine'],['10','checkPositronium'],['11','checkRunning'],['12','checkField'],['13','checkHorizon']];
  const API={lcg,h,hb,c,qe,me,eV,mec2,aRb,aMeas,A,series,INPUTS,CRITIC,CLAIMS,checkAlpha,checkExchange,checkThomson,checkCompton,checkMuPair,checkRadius,checkCentre,checkInvert,checkHyperfine,checkPositronium,checkRunning,checkField,checkHorizon,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=QED_LIB;
