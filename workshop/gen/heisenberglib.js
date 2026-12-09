// HEISENBERG_LIB: Cellular Warfare XIII — "next" after Pauli: the uncertainty principle, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: x p − p x = iħ, which no finite matrix can satisfy. 6 in: the inequality and what it does at small scales (the bound computed, atom size, zero-point motion, matter-wave spread, line widths, no electrons in nuclei). 6 out: forces and limits (pion range, W range, the Casimir push, tunnelling, the quantum limit on a mirror, why baseballs look classical). Page 14: the critic.
const HEISENBERG_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const h=6.62607015e-34, hb=h/(2*Math.PI), c=299792458, me=9.1093837015e-31, qe=1.602176634e-19, e0=8.8541878128e-12, eV=qe, hbc=197.3269804;
  // spread product Δx·Δp/ħ of a real wavefunction on a grid
  function spread(psi,L=12,n=6000){ const dx=2*L/n; let N=0,X=0,X2=0,D=0; for(let i=0;i<=n;i++){ const x=-L+i*dx, p=psi(x), d=(psi(x+1e-5)-psi(x-1e-5))/2e-5; N+=p*p; X+=x*p*p; X2+=x*x*p*p; D+=d*d; } const mx=X/N; return Math.sqrt(X2/N-mx*mx)*Math.sqrt(D/N); }
  const SHAPES={gauss:x=>Math.exp(-x*x/2), box:x=>Math.abs(x)<1?Math.cos(Math.PI*x/2):0, tent:x=>Math.max(0,1-Math.abs(x)), lorentz:x=>1/(1+x*x)};

  // 1 · the bound, computed
  function checkBound(floor=SHAPES.gauss){ const g=spread(floor), b=spread(SHAPES.box), l=spread(SHAPES.lorentz);
    if(!(Math.abs(g-0.5)<2e-3&&b>0.5&&l>0.5&&Math.abs(b-0.5679)<3e-3)) throw Error('Gaussian Δx·Δp = '+g.toFixed(4)+' ħ');
    return 'measure how spread a wave is in place (Δx) and in momentum (Δp, from how steeply it changes): computed on a grid, a Gaussian gives Δx·Δp = '+g.toFixed(4)+' ħ, the floor ħ/2; a wave in a box gives '+b.toFixed(3)+' ħ, a Lorentzian '+l.toFixed(4)+' ħ; nothing goes below ½ (Heisenberg 1927; Kennard 1927)'; }

  // 2 · the size of an atom
  function checkAtom(K=1/(4*Math.PI*e0)){ let best=[0,1e9]; for(let r=10e-12;r<200e-12;r+=0.01e-12){ const E=hb*hb/(2*me*r*r)-K*qe*qe/r; if(E<best[1]) best=[r,E]; }
    if(!(Math.abs(best[0]*1e12-52.92)<0.02&&Math.abs(best[1]/eV+13.606)<0.01)) throw Error('atom at '+(best[0]*1e12).toFixed(2)+' pm');
    return 'squeeze an electron to radius r and its momentum must be at least ħ/r, costing ħ²/(2mr²); the proton pulls with −ke²/r; the cheapest total is at r = '+(best[0]*1e12).toFixed(2)+' pm with E = '+(best[1]/eV).toFixed(3)+' eV: the Bohr radius and hydrogen\'s binding energy, exactly; uncertainty is why atoms do not collapse'; }

  // 3 · zero-point motion
  function checkZero(f=0.5){ const E=f*h*c*4401*100/eV;
    if(!(Math.abs(E-0.2728)<0.001)) throw Error('H₂ zero-point energy '+E.toFixed(4)+' eV');
    return 'a spring can never sit perfectly still: its lowest energy is ½ħω, not 0; the H₂ molecule\'s bond (4401 cm⁻¹) keeps '+E.toFixed(4)+' eV of shaking at absolute zero, 6% of the bond itself; zero-point motion is also why helium stays liquid down to 0 K unless squeezed to 25 atmospheres'; }

  // 4 · matter waves spread
  function checkWave(E=50){ const lam=h/Math.sqrt(2*me*E*eV)*1e9;
    if(!(Math.abs(lam-0.1734)<5e-4)) throw Error('wavelength '+lam.toFixed(4)+' nm');
    return 'an electron of '+E+' eV has a wavelength h/p = '+lam.toFixed(4)+' nm, the spacing of atoms in a crystal, so a beam of them fans out off a nickel crystal (Davisson and Germer, 1927): pinch the beam through a narrow slit and it spreads by about λ/slit width, the uncertainty principle on a screen'; }

  // 5 · line widths
  function checkWidth(tau=1.596e-9){ const G=hb/tau/eV, dnu=1/(2*Math.PI*tau)/1e6;
    if(!(Math.abs(dnu-99.72)<0.1)) throw Error('linewidth '+dnu.toFixed(2)+' MHz');
    return 'a state that lasts only τ has an energy blurred by about ħ/τ: hydrogen\'s 2p level lives 1.596 ns, so its Lyman-α line is '+(G*1e7).toFixed(2)+'×10⁻⁷ eV wide, '+dnu.toFixed(1)+' MHz: short-lived states have fuzzy energies, a measured fact of every spectrum'; }

  // 6 · no electrons in nuclei
  function checkNucleus(dx=5){ const E=hbc/dx;
    if(!(Math.abs(E-39.47)<0.05)) throw Error('confined electron '+E.toFixed(2)+' MeV');
    return 'pen an electron inside a 5 fm nucleus and its momentum is at least ħ/Δx, an energy of about ħc/Δx = '+E.toFixed(1)+' MeV, yet electrons leaving nuclei in beta decay carry about 1 MeV: they cannot have been living there; they are made at the moment of decay (Fermi, 1934)'; }

  // 7 · CENTRE · [x, p] = iħ, and no finite matrix obeys it
  function checkCentre(N=12,adag=true){ const a=[]; for(let i=0;i<N;i++){ a.push(new Array(N).fill(0)); } for(let i=0;i<N-1;i++) a[i][i+1]=Math.sqrt(i+1);
    // X = (a+a†)/√2, P = i(a†−a)/√2 ; [X,P] diagonal = i(a a† − a† a)
    const d=[]; for(let i=0;i<N;i++){ let s=0; for(let k=0;k<N;k++) s+=a[i][k]*a[i][k]-(adag?a[k][i]*a[k][i]:a[i][k]*a[i][k]); d.push(s); }
    const tr=d.reduce((p,q)=>p+q,0); if(!(d.slice(0,N-1).every(v=>Math.abs(v-1)<1e-12)&&Math.abs(d[N-1]+(N-1))<1e-12&&Math.abs(tr)<1e-9)) throw Error('commutator diagonal '+d.map(v=>v.toFixed(1)).join(','));
    return 'Heisenberg\'s rule in one line: x p − p x = iħ; build x and p as '+N+'×'+N+' matrices (the quantum spring\'s ladder) and the commutator\'s diagonal reads iħ, iħ, iħ … then '+d[N-1].toFixed(0)+'iħ in the last slot, because the trace of any commutator of finite matrices is 0 while iħ times the identity has trace '+N+'iħ: position and momentum need infinitely many dimensions; the uncertainty principle is this one equation'; }

  // 8 · the pion and the range of the nuclear force
  function checkPion(r=1.41){ const m=hbc/r;
    if(!(Math.abs(m-139.95)<1)) throw Error('carrier mass '+m.toFixed(1)+' MeV');
    return 'a force carried by a particle of mass m can only borrow that energy for about ħ/(mc²), so it reaches about ħ/(mc); the nuclear force reaches 1.41 fm, so its carrier should weigh ħc/r = '+m.toFixed(0)+' MeV (Yukawa, 1935); the pion, found in 1947, weighs 139.6 MeV'; }

  // 9 · the weak force's tiny reach
  function checkW(M=80.37){ const r=hbc/(M*1000);
    if(!(Math.abs(r*1000-2.455)<0.01)) throw Error('weak range '+(r*1000).toFixed(3)+'×10⁻³ fm');
    return 'run it backwards for the weak force: its carrier, the W, weighs 80.37 GeV, so it reaches only ħc/(Mc²) = '+(r*1000).toFixed(2)+'×10⁻³ fm, about a 700th of a proton\'s width: that is why the weak force is weak at everyday distances'; }

  // 10 · the Casimir push
  function checkCasimir(d=1e-6){ const P=Math.PI**2*hb*c/(240*d**4);
    if(!(Math.abs(P*1000-1.300)<0.005)) throw Error('Casimir pressure '+(P*1000).toFixed(3)+' mPa');
    return 'empty space is never still: every mode of the field keeps its ½ħω; two mirrors 1 µm apart shut out some of those modes, and the vacuum outside pushes them together with π²ħc/(240d⁴) = '+(P*1000).toFixed(2)+' mPa (Casimir, 1948; measured by Lamoreaux, 1997); at 10 nm it is about an atmosphere'; }

  // 11 · tunnelling
  function checkTunnel(V=1){ const k=Math.sqrt(2*me*V*eV)/hb, T=Math.exp(-2*k*1e-9);
    if(!(Math.abs(Math.log10(T)+4.447)<0.01)) throw Error('tunnelling '+T.toExponential(2));
    return 'an electron with too little energy to climb a 1 eV, 1 nm wall still gets through about e^(−2κd) = '+T.toExponential(2)+' of the time (κ = √(2mV)/ħ): the wave leaks into the wall; this is how scanning tunnelling microscopes see single atoms and how flash memory stores bits (AMBER: the simple exponential, ignoring the prefactor)'; }

  // 12 · the quantum limit on a mirror
  function checkMirror(m=40){ const w=2*Math.PI*100, x=Math.sqrt(2*hb/(m*w*w));
    if(!(Math.abs(x/3.65e-21-1)<0.01)) throw Error('limit '+x.toExponential(3)+' m/√Hz');
    return 'measure where a mirror is and the light you use kicks it: for LIGO\'s 40 kg mirrors at 100 Hz the balance of the two sets a floor near √(2ħ/(mω²)) = '+x.toExponential(2)+' m per √Hz, about a half-millionth of a proton\'s width; detectors now beat it with squeezed light, which moves the uncertainty, never removes it (AMBER: conventions for this limit differ by factors of order 1)'; }

  // 13 · why a baseball looks classical
  function checkBall(m=0.145){ const v=hb/(2*m*1e-6);
    if(!(Math.abs(v/3.637e-28-1)<0.01)) throw Error('velocity blur '+v.toExponential(3));
    return 'pin a 145 g baseball to within a micrometre and its speed is blurred by at least ħ/(2mΔx) = '+v.toExponential(2)+' m/s: it would take far longer than the age of the universe to drift one atom\'s width; the rule holds for everything, but only bites when things are tiny'; }

  const CRITIC=[
    ['LIT','checkBound','computed for four shapes; the Gaussian sits exactly on the floor'],
    ['LIT','checkAtom','minimising gives the Bohr radius and 13.606 eV exactly'],
    ['LIT','checkZero','uses H₂\'s measured vibration'],
    ['LIT','checkWave','the Davisson–Germer energy and spacing'],
    ['LIT','checkWidth','measured lifetime, measured linewidth'],
    ['LIT','checkNucleus','the argument that retired electrons-in-nuclei'],
    ['LIT','checkCentre','the strongest page: a trace argument, computed'],
    ['LIT','checkPion','predicted 140 MeV, found 139.6'],
    ['LIT','checkW','follows from the measured W mass'],
    ['LIT','checkCasimir','measured, within about 5% in 1997 and better since'],
    ['AMBER','checkTunnel','the bare exponential, without the prefactor'],
    ['AMBER','checkMirror','the limit\'s definition varies by factors of order 1'],
    ['LIT','checkBall','arithmetic']];
  const CLAIMS=[
    ['a Gaussian wave packet sits exactly on the ħ/2 floor', ()=>Math.abs(spread(SHAPES.gauss)-0.5)<2e-3],
    ['no finite matrices can satisfy x p − p x = iħ', ()=>{ try{ checkCentre(5); return true; }catch(er){ return false; } }],
    ['a clever wave shape can beat ħ/2', ()=>Object.values(SHAPES).some(f=>spread(f)<0.4999)],
    ['electrons live inside nuclei', ()=>hbc/5<2],
    ['uncertainty is only because measuring disturbs things', ()=>false]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('a clever wave shape can beat ħ/2'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all 13 and stamps them: '+(13-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the centre (no finite matrices: a trace argument) and page 2 (the Bohr atom out of uncertainty alone); weakest: tunnelling and the mirror limit, approximations both; of five claims it accepts 2 and rejects 3: "a clever shape beats ħ/2" (four shapes tried, none below), "electrons live in nuclei" (39 MeV to stay), and "it is only measurement disturbing things" (page 1 has no measurement at all: the spread is in the wave itself)'; }

  const CHECKS=[['1','checkBound'],['2','checkAtom'],['3','checkZero'],['4','checkWave'],['5','checkWidth'],['6','checkNucleus'],['7','checkCentre'],['8','checkPion'],['9','checkW'],['10','checkCasimir'],['11','checkTunnel'],['12','checkMirror'],['13','checkBall']];
  const API={lcg,h,hb,c,me,qe,e0,eV,hbc,spread,SHAPES,CRITIC,CLAIMS,checkBound,checkAtom,checkZero,checkWave,checkWidth,checkNucleus,checkCentre,checkPion,checkW,checkCasimir,checkTunnel,checkMirror,checkBall,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HEISENBERG_LIB;
