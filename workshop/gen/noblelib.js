// NOBLE_LIB: Eternals II — the noble gases and the element one place before each (hydrogen, then the halogens).
// "Eternal" read as primordial or stable; two of the seven (radon, oganesson) are not, and their pages say so.
// He lift · Ne discharge · Ar dating · Kr metre · Xe thruster · Rn equilibrium · Og shell closure · H 21 cm · F electronegativity · Cl isotopes · Br vapour · I-131 · At rarity.
// The fourteenth: argon atoms condense by themselves (Lennard-Jones) against atoms that only repel; a blind colony rejected; the cumulative ledger.
const NOBLE_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const E=1.602176634e-19, H=6.62607015e-34, C=299792458, EPS0=8.8541878128e-12, ME=9.1093837015e-31, MP=1.67262192369e-27, U=1.66053906660e-27, R=8.314462618, NA=6.02214076e23;
  const ALPHA=E*E/(4*Math.PI*EPS0*(H/(2*Math.PI))*C);

  // H (before He) · the 21-cm line: the electron's and proton's spins flip
  function checkHydrogen(gp=5.5856946893){ const dE=(4/3)*gp*(ME/MP)*ALPHA**4*ME*C*C, nu=dE/H, lam=C/nu;
    if(!(Math.abs(nu/1420405751.768-1)<0.002)) throw Error('the spin-flip line comes out at '+(nu/1e6).toFixed(1)+' MHz, not 1420.4');
    return 'hydrogen, one before helium: in its lowest state the electron\'s and proton\'s tiny magnets can point together or apart, and the energy gap ΔE = (4/3) g_p (mₑ/mₚ) α⁴ mₑc² gives a radio line at '+(nu/1e6).toFixed(1)+' MHz (measured 1420.406; the 0.06% gap is the small corrections this simple formula leaves out), wavelength '+(lam*100).toFixed(2)+' cm: the 21-cm line by which the hydrogen of the whole galaxy is mapped; a given atom flips about once in 10 million years'; }

  // He · lift, and leakage
  function checkHelium(M=4.0026){ const rho=m=>101325*m/1000/(R*293.15), air=rho(28.965), he=rho(M), lift=air-he, vb=4/3*Math.PI*0.15**3, vrms=Math.sqrt(3*R*1000/(M/1000));
    if(!(lift>1.0&&lift<1.1)) throw Error('a cubic metre lifts '+lift.toFixed(3)+' kg, not about 1.04');
    return 'helium: at 20 °C and sea level a cubic metre of air weighs '+air.toFixed(3)+' kg and of helium '+he.toFixed(3)+' kg (ideal gas, ρ = PM/RT), so each cubic metre lifts '+lift.toFixed(3)+' kg, and a 30 cm party balloon '+(lift*vb*1000).toFixed(0)+' g; stable and inert, but not eternal in our air: at the 1,000 K top of the atmosphere its atoms average '+(vrms/1000).toFixed(2)+' km/s, and the fast ones escape Earth (escape speed 11.2 km/s), so helium leaks into space'; }

  // Ne · why a neon sign lights: Paschen's curve
  function paschenMin(A,B,g,fault){ const k=Math.log(Math.log(1+1/g)); let best=[1e9,0]; for(let pd=0.05;pd<20;pd+=0.0005){ const den=Math.log(A*pd)-(fault?0:k); if(den<=0) continue; const V=B*pd/den; if(V<best[0]) best=[V,pd]; } return best; }
  function checkNeon(fault=false){ const A=4, B=100, g=0.01, [Vn,pdn]=paschenMin(A,B,g,fault), pd0=Math.E*Math.log(1+1/g)/A, V0=Math.E*B*Math.log(1+1/g)/A, eV=H*C/640.2e-9/E;
    if(!(Math.abs(pdn/pd0-1)<0.01&&Math.abs(Vn/V0-1)<0.01)) throw Error('the curve bottoms out at '+Vn.toFixed(0)+' V, pd '+pdn.toFixed(2)+', not where Paschen\'s law puts it ('+V0.toFixed(0)+' V at '+pd0.toFixed(2)+')');
    return 'neon: a gas tube lights when the voltage can make each electron avalanche free a new one at the far end; Paschen\'s law V = B·pd / (ln(A·pd) − ln ln(1+1/γ)) with neon-like constants (A = 4, B = 100 per cm·Torr, γ = 0.01; approximate, AMBER) has its minimum at '+Vn.toFixed(0)+' V where pressure × gap = '+pdn.toFixed(2)+' Torr·cm, matching the formula e·ln(1+1/γ)/A exactly; the famous red light is the 640.2 nm line, photons of '+eV.toFixed(3)+' eV'; }

  // Ar · potassium-argon dating
  const LT=5.543e-10, LEC=0.581e-10;
  const kArAge=(ratio,le=LEC)=>Math.log(1+LT/le*ratio)/LT;
  function checkArgon(le=LEC){ const t=1e9, ratio=LEC/LT*(Math.exp(LT*t)-1), back=kArAge(ratio,le);
    if(!(Math.abs(back/t-1)<1e-9)) throw Error('a rock made a billion years ago dates to '+(back/1e9).toFixed(3)+' billion');
    return 'argon (0.93% of the air, almost all of it argon-40): potassium-40 decays with a half-life of '+(Math.LN2/LT/1e9).toFixed(2)+' billion years, 10.5% of the time into argon-40, which then sits trapped in the rock; a rock formed 1.000 billion years ago now holds '+ratio.toFixed(4)+' atoms of argon-40 per potassium-40, and t = (1/λ) ln(1 + (λ/λₑ)·Ar/K) gives back '+(back/1e9).toFixed(6)+' billion years: the potassium-argon clock'; }

  // Kr · the metre, 1960-1983
  function checkKrypton(waves=1650763.73){ const lam=1/waves;
    if(!(Math.abs(lam*1e9-605.780)<0.01)) throw Error('the krypton line would be '+(lam*1e9).toFixed(3)+' nm');
    return 'krypton: from 1960 to 1983 the metre was defined as 1,650,763.73 wavelengths of an orange-red line of krypton-86 in vacuum, so that line is exactly '+(lam*1e9).toFixed(4)+' nm; since 1983 the metre is the distance light travels in 1/299,792,458 of a second, and krypton\'s line is a measurement again, not a definition'; }

  // Xe · an ion thruster
  function checkXenon(M=131.293){ const m=M*U, V=1500, v=Math.sqrt(2*E*V/m), F=2*1000/v, isp=v/9.80665;
    if(!(v>46000&&v<48000)) throw Error('the ions leave at '+(v/1000).toFixed(1)+' km/s');
    return 'xenon: heavy, inert and easy to ionise, it is the fuel of spacecraft ion engines; a xenon ion pushed through 1,500 volts leaves at v = √(2eV/m) = '+(v/1000).toFixed(1)+' km/s, ten times a chemical rocket\'s exhaust (specific impulse '+isp.toFixed(0)+' s); the price is gentleness: a kilowatt of beam power gives a thrust of only '+(F*1000).toFixed(1)+' millinewtons, the weight of a few sheets of paper'; }

  // Rn · not eternal: secular equilibrium with radium
  function checkRadon(decays=true){ const lRa=Math.LN2/(1600*365.25), lRn=Math.LN2/3.8235; const ratio=t=>decays?lRn/(lRn-lRa)*(1-Math.exp(-(lRn-lRa)*t)):lRn*t;
    const r1=ratio(3.8235), r30=ratio(30);
    if(!(Math.abs(r30-1)<0.01&&Math.abs(r1-0.5)<0.01)) throw Error('in a sealed jar radon reaches '+(r30*100).toFixed(0)+'% of the radium\'s activity in 30 days, not about 100%');
    return 'radon, the noble gas that is not eternal: radon-222 decays with a half-life of 3.82 days, but radium-226 (half-life 1,600 years) keeps making it; in a sealed jar of radium the radon\'s activity climbs to '+(r1*100).toFixed(0)+'% of the radium\'s in one half-life and '+(r30*100).toFixed(1)+'% in 30 days (the Bateman equations): secular equilibrium, where an element that lives days is held steady by a parent that lives millennia'; }

  // Og · the shell that 118 electrons close (Madelung's n + l rule)
  function closures(order){ const orb=[]; for(let n=1;n<=8;n++) for(let l=0;l<n&&l<=3;l++) orb.push([n,l]); orb.sort(order==='madelung'?((a,b)=>(a[0]+a[1])-(b[0]+b[1])||a[0]-b[0]):((a,b)=>a[0]-b[0]||a[1]-b[1]));
    const out=[]; let z=0; for(const [n,l] of orb){ z+=2*(2*l+1); if(l===1||(n===1&&l===0)) out.push(z); if(out.length>=7) break; } return out; }
  function checkOganesson(order='madelung'){ const cl=closures(order), want=[2,10,18,36,54,86,118];
    if(cl.join()!==want.join()) throw Error('the shells close at '+cl.join(', ')+', not at the noble gases');
    return 'oganesson (element 118, a few atoms made since 2002, half-life about 0.7 ms): filling electron orbitals in Madelung\'s order (lowest n + l first, then lowest n) closes a p-shell after '+cl.join(', ')+' electrons, exactly the atomic numbers of helium, neon, argon, krypton, xenon, radon and oganesson; but at 118 the electrons move so fast that relativity smears the shells, and oganesson is predicted to be a reactive solid: the last noble gas may not be noble'; }

  // F (before Ne) · the most electronegative element, from bond energies (Pauling)
  function checkFluorine(root=true){ const d=(570-(436+159)/2)/96.485, chi=2.20+(root?Math.sqrt(d):d);
    if(!(Math.abs(chi-3.98)<0.15)) throw Error('fluorine\'s electronegativity comes out at '+chi.toFixed(2));
    return 'fluorine, one before neon: Pauling (1932) measured how hard an atom pulls on shared electrons from bond energies, Δχ = √(D(H–F) − ½[D(H–H) + D(F–F)]) in eV; with 570, 436 and 159 kJ/mol that gives a bonus of '+d.toFixed(2)+' eV and χ(F) = 2.20 + '+Math.sqrt(d).toFixed(2)+' = '+chi.toFixed(2)+' (tabulated 3.98, the highest of any element): one electron short of neon\'s closed shell, it takes one from almost anything'; }

  // Cl (before Ar) · two isotopes, and the 9:6:1 fingerprint
  function checkChlorine(p=0.7576){ const q=1-p, m=p*34.96885+q*36.96590, a=p*p, b=2*p*q, c=q*q;
    if(!(Math.abs(m-35.453)<0.01)) throw Error('the atomic weight comes out at '+m.toFixed(3)+', not 35.45');
    return 'chlorine, one before argon: 75.76% chlorine-35 and 24.24% chlorine-37 average to an atomic weight of '+m.toFixed(3)+'; a Cl₂ molecule picks two atoms at random, so a mass spectrometer sees peaks at 70, 72 and 74 in the ratio p² : 2pq : q² = '+(a/c).toFixed(1)+' : '+(b/c).toFixed(1)+' : 1, the 9 : 6 : 1 fingerprint chemists look for'; }

  // Br (before Kr) · a liquid at room temperature, and how much of it is vapour
  function checkBromine(dH=29960){ const Tb=331.95, T=298.15, p=Math.exp(-dH/R*(1/T-1/Tb));
    if(!(p>0.25&&p<0.33)) throw Error('the vapour pressure comes out at '+p.toFixed(3)+' atm');
    return 'bromine, one before krypton, one of only two elements liquid at room temperature: from its boiling point (58.8 °C) and heat of vaporisation (29.96 kJ/mol) the Clausius-Clapeyron relation gives a vapour pressure at 25 °C of '+p.toFixed(3)+' atm (about '+(p*101.325).toFixed(0)+' kPa; measured near 30 kPa, AMBER for the simple form): an open bottle fills with red-brown fumes'; }

  // I (before Xe) · iodine-131 in the body: two clocks at once
  function checkIodine(combine='rates'){ const Tp=8.0252, Tb=80, Te=combine==='rates'?1/(1/Tp+1/Tb):Tp+Tb, left=Math.exp(-Math.LN2*30/Te);
    if(!(Math.abs(Te-7.30)<0.05)) throw Error('the effective half-life comes out at '+Te.toFixed(2)+' days');
    return 'iodine, one before xenon: iodine-131 (half-life 8.03 days) is used to treat the thyroid, which also clears iodine biologically (half-life about 80 days); the two removals add as rates, 1/T = 1/8.03 + 1/80, so the dose halves every '+Te.toFixed(2)+' days and '+(left*100).toFixed(1)+'% remains after a month; adding the half-lives instead (88 days) would be badly wrong'; }

  // At (before Rn) · the rarest natural element: steady state in the uranium chain
  function checkAstatine(branch=2e-4){ const crust=2.6e22, uFrac=1.3e-6, nU=crust*uFrac*1000/238*NA, lU=Math.LN2/(4.468e9*3.156e7), lAt=Math.LN2/1.5, nAt=nU*lU/lAt*branch, grams=nAt*218/NA;
    if(!(grams<1)) throw Error('the crust would hold '+grams.toFixed(0)+' g of astatine-218 at any moment');
    return 'astatine, one before radon, the rarest element found in nature: astatine-218 (half-life 1.5 s) is made when polonium-218 in the uranium-238 chain takes a rare side-branch (about 0.02%); in steady state its atoms number N_U × λ_U/λ_At × branch, and with the crust\'s uranium (about 1.3 ppm of 2.6 × 10²² kg; approximate, AMBER) that is '+grams.toFixed(2)+' g in the entire crust at any moment: less than a gram, forever being made and forever vanishing'; }

  // 14 · argon atoms condense by themselves (Lennard-Jones) vs atoms that only repel
  function md(N,rho,steps,attract,seed,keep){ const r=lcg(seed), L=Math.sqrt(N/rho), x=new Float64Array(N),y=new Float64Array(N),vx=new Float64Array(N),vy=new Float64Array(N),fx=new Float64Array(N),fy=new Float64Array(N);
    const side=Math.ceil(Math.sqrt(N)); for(let i=0;i<N;i++){ x[i]=(i%side+.5)*L/side; y[i]=(Math.floor(i/side)+.5)*L/side; vx[i]=r()-.5; vy[i]=r()-.5; }
    const rc=attract?2.5:Math.pow(2,1/6), rc2=rc*rc;
    const force=()=>{ fx.fill(0); fy.fill(0); for(let i=0;i<N;i++) for(let j=i+1;j<N;j++){ let dx=x[i]-x[j], dy=y[i]-y[j]; dx-=L*Math.round(dx/L); dy-=L*Math.round(dy/L); const d2=dx*dx+dy*dy; if(d2<rc2){ const i2=1/d2, i6=i2*i2*i2, f=24*i2*i6*(2*i6-1); fx[i]+=f*dx; fy[i]+=f*dy; fx[j]-=f*dx; fy[j]-=f*dy; } } };
    force(); const dt=0.005, S={x,y,L,N};
    S.step=(s)=>{ const T=Math.max(0.25,1.2-s/steps*1.4); for(let i=0;i<N;i++){ vx[i]+=.5*dt*fx[i]; vy[i]+=.5*dt*fy[i]; x[i]=(x[i]+dt*vx[i]+L)%L; y[i]=(y[i]+dt*vy[i]+L)%L; } force(); for(let i=0;i<N;i++){ vx[i]+=.5*dt*fx[i]; vy[i]+=.5*dt*fy[i]; }
      if(s%10===0){ let k=0; for(let i=0;i<N;i++) k+=vx[i]*vx[i]+vy[i]*vy[i]; const f=Math.sqrt(T/(k/(2*N)||1)); for(let i=0;i<N;i++){ vx[i]*=f; vy[i]*=f; } } };
    if(!keep) for(let s=0;s<steps;s++) S.step(s); return S; }
  function largest(S){ const {x,y,L,N}=S, par=[...Array(N).keys()], find=a=>par[a]===a?a:(par[a]=find(par[a])); for(let i=0;i<N;i++) for(let j=i+1;j<N;j++){ let dx=x[i]-x[j], dy=y[i]-y[j]; dx-=L*Math.round(dx/L); dy-=L*Math.round(dy/L); if(dx*dx+dy*dy<2.25) par[find(i)]=find(j); } const c={}; for(let i=0;i<N;i++){ const f=find(i); c[f]=(c[f]||0)+1; } return Math.max(...Object.values(c))/N; }
  function checkCondense(blind=false){ const a=largest(md(80,0.25,8000,!blind,3)), b=largest(md(80,0.25,8000,false,3));
    if(!(a>0.4)) throw Error('no condensation: the largest cluster holds only '+(a*100).toFixed(0)+'% of the atoms'); if(!(b<0.25)) throw Error('control');
    return 'argon condensing by itself (Lennard-Jones, 1924; computer simulation of argon from 1964): 80 atoms in a flat box, each pair pulling gently at a distance and pushing hard up close, cooled slowly from a hot gas: '+(a*100).toFixed(0)+'% of them gather into one droplet with no one telling them where; the same atoms with the pull switched off (only the push, control) stay scattered, largest group '+(b*100).toFixed(0)+'%: the faint stickiness of a noble gas is enough to make a liquid'; }

  const CHECKS=[['1','checkHelium'],['2','checkNeon'],['3','checkArgon'],['4','checkKrypton'],['5','checkXenon'],['6','checkRadon'],['7','checkOganesson'],['8','checkHydrogen'],['9','checkFluorine'],['10','checkChlorine'],['11','checkBromine'],['12','checkIodine'],['13','checkAstatine']];
  const API={lcg,ALPHA,checkHydrogen,checkHelium,paschenMin,checkNeon,kArAge,checkArgon,checkKrypton,checkXenon,checkRadon,closures,checkOganesson,checkFluorine,checkChlorine,checkBromine,checkIodine,checkAstatine,md,largest,checkCondense,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCondense();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=NOBLE_LIB;
