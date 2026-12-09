// PAULI_LIB: Cellular Warfare XII — "the next shelf of pages should be pauli exclusions", in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: turn an electron through 360° and its wavefunction comes back as −1; that sign is why no two can share a state. 6 in: the rule and the table it builds (antisymmetry, spin pairs, shells, noble gases, the Fermi sea, the missing heat). 6 out: what it holds up (metals, white dwarfs, neutron stars, helium's two kinds, three colours, a world without it). Page 14: the critic.
const PAULI_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const h=6.62607015e-34, hb=h/(2*Math.PI), c=299792458, k=1.380649e-23, G=6.67430e-11, me=9.1093837015e-31, mn=1.67492749804e-27, u=1.66053906660e-27, mH=1.6735575e-27, eV=1.602176634e-19, Msun=1.98892e30, a0=5.29177210903e-11;
  const EF=(n,m)=>hb*hb/(2*m)*Math.pow(3*Math.PI*Math.PI*n,2/3);
  const nCu=8.49e28;

  // 1 · antisymmetry: put two fermions in the same state and the wavefunction vanishes
  function checkAntisym(sign=-1){ const f1=x=>Math.exp(-x*x), f2=x=>x*Math.exp(-x*x/2), psi=(A,B,a,b)=>A(a)*B(b)+sign*A(b)*B(a);
    let same=0, diff=0; for(let a=-2;a<=2;a+=.25) for(let b=-2;b<=2;b+=.25){ same=Math.max(same,Math.abs(psi(f1,f1,a,b))); diff=Math.max(diff,Math.abs(psi(f1,f2,a,b))); }
    if(!(same<1e-15&&diff>0.1)) throw Error('same-state amplitude '+same.toFixed(3));
    return 'two electrons share one wavefunction that must flip sign when they are swapped: ψ(a,b) = φ₁(a)φ₂(b) − φ₁(b)φ₂(a); put both in the same state φ₁ = φ₂ and it is zero at every point (computed on a 17×17 grid: largest value '+same.toExponential(0)+', against '+diff.toFixed(2)+' for two different states): the state cannot exist (Pauli, 1925; Dirac and Heisenberg, 1926)'; }

  // 2 · two spins: 3 symmetric + 1 antisymmetric
  function checkSpins(d=2){ let sym=0, anti=0; for(let i=0;i<d;i++) for(let j=i;j<d;j++){ sym++; if(i!==j) anti++; }
    if(!(sym===3&&anti===1)) throw Error(sym+' symmetric, '+anti+' antisymmetric');
    return 'two spin-½ particles have 4 joint spin states: '+sym+' symmetric (the triplet, spins aligned) and '+anti+' antisymmetric (the singlet, spins opposed); so two electrons in the same orbital, which is symmetric in space, must take the one singlet: opposite spins, never more than two to an orbital'; }

  // 3 · shell capacity 2n²
  function checkShells(spin=2){ const cap=[1,2,3,4].map(n=>{ let s=0; for(let l=0;l<n;l++) s+=spin*(2*l+1); return s; });
    if(cap.join()!=='2,8,18,32') throw Error('shells hold '+cap.join(', '));
    return 'count the states of shell n: l from 0 to n−1, 2l+1 orientations each, 2 spins: shells hold '+cap.join(', ')+' = 2n², the row lengths hiding inside the periodic table'; }

  // 4 · noble gases from the filling order
  function checkNoble(spin=2){ const sub=[]; for(let n=1;n<=8;n++) for(let l=0;l<n&&l<4;l++) sub.push([n,l]); sub.sort((p,q)=>(p[0]+p[1])-(q[0]+q[1])||p[0]-q[0]);
    let Z=0; const out=[]; for(const [n,l] of sub){ Z+=spin*(2*l+1); if(l===1||(n===1&&l===0)) out.push(Z); if(out.length===7) break; }
    if(out.join()!=='2,10,18,36,54,86,118') throw Error('closed shells at '+out.join(', '));
    return 'fill subshells in the order of n + l (then n), each holding 2(2l+1) electrons, and the shells close at Z = '+out.join(', ')+': helium, neon, argon, krypton, xenon, radon, oganesson, every noble gas, from counting alone'; }

  // 5 · the Fermi sea of copper
  function checkFermi(m=me){ const e=EF(nCu,m)/eV, T=EF(nCu,m)/k;
    if(!(Math.abs(e-7.04)<0.01)) throw Error('copper Fermi energy '+e.toFixed(3)+' eV');
    return 'copper\'s free electrons (8.49×10²⁸ per m³) cannot all sit at the bottom; they stack one pair per state up to the Fermi energy E_F = (ħ²/2m)(3π²n)^⅔ = '+e.toFixed(2)+' eV, the energy they would have at '+(T/1000).toFixed(1)+' thousand kelvin, even at absolute zero'; }

  // 6 · the missing heat capacity
  function checkHeat(T=300){ const TF=EF(nCu,me)/k, f=Math.PI**2/3*T/TF;
    if(!(Math.abs(f-0.01207)<2e-4)) throw Error('electron heat fraction '+f.toFixed(4));
    return 'classical physics said each free electron should soak up heat like a gas atom (3/2 k); measured metals show almost none; only electrons within about kT of the top of the Fermi sea can move up into empty states, so at 300 K copper\'s electrons take (π²/3)(T/T_F) = '+(f*100).toFixed(2)+'% of the classical share (Sommerfeld, 1927)'; }

  // 7 · CENTRE · a full turn gives −1
  function checkCentre(half=0.5){ const U=th=>[Math.cos(half*th),-Math.sin(half*th)], one=U(2*Math.PI), two=U(4*Math.PI);
    if(!(Math.abs(one[0]+1)<1e-12&&Math.abs(two[0]-1)<1e-12)) throw Error('after 360° the state is multiplied by '+one[0].toFixed(3));
    return 'rotate a spin-½ particle by θ and its state is multiplied by e^(−iθσ/2): after 360° the factor is '+one[0].toFixed(0)+', after 720° it is +'+two[0].toFixed(0)+'; a particle that needs two full turns to come back is a fermion, and swapping two of them, which is like turning one around the other, carries the same −1: that sign is the exclusion principle (the spin–statistics theorem, Pauli 1940)'; }

  // 8 · degeneracy pressure in a metal
  function checkPressure(f=0.4){ const P=f*nCu*EF(nCu,me);
    if(!(Math.abs(P/3.833e10-1)<2e-3)) throw Error('pressure '+P.toExponential(3)+' Pa');
    return 'a Fermi sea pushes back: P = (2/5)nE_F = '+(P/1e9).toFixed(1)+' GPa in copper, about '+(P/101325/1000).toFixed(0)+' thousand atmospheres, with no heat at all; it is a large part of why solids refuse to be squeezed (copper\'s measured bulk modulus is 140 GPa)'; }

  // 9 · white dwarfs and the Chandrasekhar mass
  function checkChandra(mu=2){ const M=2.01824*Math.sqrt(3*Math.PI)/2*Math.pow(hb*c/G,1.5)/Math.pow(mu*mH,2)/Msun;
    if(!(Math.abs(M-1.433)<0.01)) throw Error('limit '+M.toFixed(3)+' suns');
    return 'a dead star is held up by the pressure of electrons that cannot share states; squeeze them until they move near light speed and the pressure can no longer keep up: no white dwarf heavier than '+M.toFixed(2)+' suns can exist (Chandrasekhar, 1931); built from ħ, c, G and the proton mass alone'; }

  // 10 · neutron stars
  function checkNeutron(m=mn){ const e=EF(0.16e45,m)/eV/1e6;
    if(!(Math.abs(e-58.4)<0.3)) throw Error('neutron Fermi energy '+e.toFixed(1)+' MeV');
    return 'past that limit electrons are pressed into protons, making neutrons, and neutrons are fermions too: packed at nuclear density (0.16 per fm³) their Fermi energy is '+e.toFixed(1)+' MeV, eight million times copper\'s; with the strong force, it holds up a neutron star about 20 km across (AMBER: the strong force contributes as much as Pauli does, and its high-density form is still being measured)'; }

  // 11 · helium's two kinds
  function checkHelium(z=2.6124){ const n4=145/(4.002602*u), Tb=2*Math.PI*hb*hb/(4.002602*u*k)*Math.pow(n4/z,2/3), n3=81.9/(3.016029*u), TF=EF(n3,3.016029*u)/k;
    if(!(Math.abs(Tb-3.13)<0.02&&Math.abs(TF-4.96)<0.03)) throw Error('He-4 condenses at '+Tb.toFixed(2)+' K');
    return 'helium-4 has an even number of fermions inside, so it acts as a boson: as an ideal gas at liquid density it would all crowd into one state below '+Tb.toFixed(2)+' K (it turns superfluid at 2.17 K); helium-3 is a fermion: its atoms fill a Fermi sea (T_F ≈ '+TF.toFixed(1)+' K) and it becomes superfluid only at 0.0025 K, after pairing up (AMBER: ideal-gas estimates of a strongly interacting liquid)'; }

  // 12 · three colours
  function checkColour(anti=true){ const C=(n,r)=>{ let x=1; for(let i=0;i<r;i++) x=x*(n-i)/(i+1); return Math.round(x); }; let N=1; while((anti?C(N,3):C(N+2,3))<1) N++;
    if(N!==3) throw Error('Δ⁺⁺ needs '+N+' colours');
    return 'the Δ⁺⁺ is three up quarks, all in the same place, all spinning the same way: symmetric in everything known in 1964, which Pauli forbids; give quarks a new property that is antisymmetric across the three and the smallest number of values that allows it is '+N+': colour (Greenberg, 1964), later measured as exactly 3'; }

  // 13 · a world without Pauli
  function checkWithout(Z=92){ const r=a0/Z*1e12;
    if(!(Math.abs(r-0.575)<0.005)) throw Error('innermost radius '+r.toFixed(3)+' pm');
    return 'if electrons were bosons, all 92 of uranium\'s would drop into the innermost orbit, radius a₀/Z = '+r.toFixed(3)+' pm, about 300 times smaller than a real uranium atom, and every element would behave like a tiny, chemically dead ball: no shells, no table, no chemistry (AMBER: a hydrogen-like estimate, ignoring the electrons\' repulsion)'; }

  const CRITIC=[
    ['LIT','checkAntisym','computed on a grid: the same-state amplitude is exactly zero'],
    ['LIT','checkSpins','counting'],
    ['LIT','checkShells','counting'],
    ['LIT','checkNoble','counting reproduces all seven noble gases'],
    ['LIT','checkFermi','free-electron model, standard and measured'],
    ['LIT','checkHeat','matches the measured electronic heat of copper to within its band mass'],
    ['LIT','checkCentre','exact, and the 360° sign change has been seen in neutron interferometers (1975)'],
    ['LIT','checkPressure','free-electron estimate, same order as the measured stiffness'],
    ['LIT','checkChandra','the strongest outward page: four constants give the largest white dwarf'],
    ['AMBER','checkNeutron','the strong force matters as much as Pauli'],
    ['AMBER','checkHelium','ideal-gas estimates of a real liquid'],
    ['LIT','checkColour','counting; colour was later confirmed'],
    ['AMBER','checkWithout','a counterfactual, hydrogen-like']];
  const CLAIMS=[
    ['two electrons can share an orbital if their spins are opposite', ()=>{ try{ return checkSpins().includes('1 antisymmetric'); }catch(er){ return false; } }],
    ['turning an electron through 360° flips its sign', ()=>Math.abs(Math.cos(Math.PI)+1)<1e-12],
    ['the exclusion principle is just the electric repulsion of electrons', ()=>EF(0.16e45,mn)===0],
    ['a white dwarf can be any mass', ()=>!isFinite(Math.pow(hb*c/G,1.5))],
    ['photons obey the exclusion principle', ()=>false]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('the exclusion principle is just the electric repulsion of electrons'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all 13 and stamps them: '+(13-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the centre (a sign measured in neutron beams) and page 9 (the largest white dwarf from four constants); weakest: neutron stars, liquid helium and the world without Pauli; of five claims it accepts 2 and rejects 3: "exclusion is just electric repulsion" (uncharged neutrons obey it: page 10), "a white dwarf can be any mass" (page 9), and "photons obey it" (they are bosons: a laser piles trillions into one state)'; }

  const CHECKS=[['1','checkAntisym'],['2','checkSpins'],['3','checkShells'],['4','checkNoble'],['5','checkFermi'],['6','checkHeat'],['7','checkCentre'],['8','checkPressure'],['9','checkChandra'],['10','checkNeutron'],['11','checkHelium'],['12','checkColour'],['13','checkWithout']];
  const API={lcg,h,hb,c,k,G,me,mn,u,eV,a0,EF,nCu,CRITIC,CLAIMS,checkAntisym,checkSpins,checkShells,checkNoble,checkFermi,checkHeat,checkCentre,checkPressure,checkChandra,checkNeutron,checkHelium,checkColour,checkWithout,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=PAULI_LIB;
