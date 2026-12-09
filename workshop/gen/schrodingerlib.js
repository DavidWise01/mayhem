// SCHRODINGER_LIB: Cellular Warfare XIV — "Next shelf: Schrödinger's equation, with the hydrogen orbitals drawn in 3D", in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the hydrogen 1s cloud solved, not quoted: most likely at exactly a₀, on average at 1.5 a₀. 6 in: solving the equation (a box, a packet whose total stays 1, the spring's ladder, hydrogen's levels, the radial solve, the nodes). 6 out: what the orbitals do (inside a₀, quantum dots, muonic hydrogen, positronium, giant Rydberg atoms, helium's variational bound). Page 14: the critic.
// Units: atomic units (ħ = mₑ = e = 4πε₀ = 1) inside the solvers; Hartree = 27.211386 eV, a₀ = 52.917721 pm.
const SCHRODINGER_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const h=6.62607015e-34, hb=h/(2*Math.PI), me=9.1093837015e-31, eV=1.602176634e-19, Ha=27.211386245988, a0=52.917721090, Rinf=10973731.568160, mmu=206.7682830, mp=1836.15267343;
  // Numerov integration of u'' = f(x) u on a grid; returns end value and node count
  function numerov(f,x0,x1,n,u0,u1){ const d=(x1-x0)/n, d2=d*d/12; let um=u0, uc=u1, nodes=0, fm=f(x0), fc=f(x0+d);
    for(let i=1;i<n;i++){ const x=x0+(i+1)*d, fp=f(x), up=(2*uc*(1+5*d2*fc)-um*(1-d2*fm))/(1-d2*fp); if(up*uc<0) nodes++; um=uc; uc=up; fm=fc; fc=fp; } return [uc,nodes]; }
  function roots(F,a,b,step){ const out=[]; let ya=F(a); for(let x=a+step;x<=b+1e-12;x+=step){ const yb=F(x); if(ya*yb<0){ let lo=x-step, hi=x, flo=ya; for(let k=0;k<60;k++){ const m=(lo+hi)/2, fm=F(m); if(fm*flo<0) hi=m; else { lo=m; flo=fm; } } out.push((lo+hi)/2); } ya=yb; } return out; }

  // 1 · particle in a box, solved by shooting
  function checkBox(L=1){ const E=roots(E=>numerov(()=>-2*E,0,L,800,0,1e-6)[0],0.5,50,0.25);
    const e1=h*h/(8*me*1e-18)/eV; if(!(Math.abs(E[0]/(Math.PI**2/2)-1)<1e-6&&Math.abs(E[1]/E[0]-4)<1e-5&&Math.abs(e1-0.376)<0.001)) throw Error('box levels '+E.slice(0,3).map(x=>x.toFixed(4)).join(', '));
    return 'shoot a wave from one wall and tune the energy until it lands at zero on the other: the allowed energies come out as '+E.slice(0,3).map(x=>(x/E[0]).toFixed(4)).join(' : ')+' of the lowest, 1 : 4 : 9, n²; for an electron in a 1 nm box the lowest is h²/(8mL²) = '+e1.toFixed(3)+' eV: confinement alone makes energy come in steps'; }

  // 2 · the total probability stays 1 (Crank–Nicolson)
  function checkNorm(implicit=true){ const N=400, L=40, dx=L/N, dt=0.02; const re=new Float64Array(N), im=new Float64Array(N);
    for(let i=0;i<N;i++){ const x=-L/2+i*dx, e=Math.exp(-(x+5)*(x+5)/4); re[i]=e*Math.cos(2*x); im[i]=e*Math.sin(2*x); }
    const norm=()=>{ let s=0; for(let i=0;i<N;i++) s+=re[i]*re[i]+im[i]*im[i]; return s*dx; }, n0=norm(), r=dt/(4*dx*dx);
    for(let step=0;step<200;step++){ // H = -½ d²/dx²; (1 + iHdt/2)ψ' = (1 − iHdt/2)ψ
      const br=new Float64Array(N), bi=new Float64Array(N);
      for(let i=0;i<N;i++){ const lr=(i>0?re[i-1]:0)-2*re[i]+(i<N-1?re[i+1]:0), li=(i>0?im[i-1]:0)-2*im[i]+(i<N-1?im[i+1]:0); br[i]=re[i]-r*li; bi[i]=im[i]+r*lr; } // (1 − iHdt/2)ψ with Hψ = −½ψ''/… scaled
      if(!implicit){ for(let i=0;i<N;i++){ const lr=(i>0?re[i-1]:0)-2*re[i]+(i<N-1?re[i+1]:0), li=(i>0?im[i-1]:0)-2*im[i]+(i<N-1?im[i+1]:0); re[i]-=2*r*li; im[i]+=2*r*lr; } continue; }
      // solve (1 + iHdt/2): diag 1 + 2ir... off −ir... (complex Thomas)
      const ar=0, ai=-r, dr=1, di=2*r; const cpr=new Float64Array(N), cpi=new Float64Array(N), xr=new Float64Array(N), xi=new Float64Array(N);
      let mr=dr, mi=di; let inv=1/(mr*mr+mi*mi); cpr[0]=(ar*mr+ai*mi)*inv; cpi[0]=(ai*mr-ar*mi)*inv; xr[0]=(br[0]*mr+bi[0]*mi)*inv; xi[0]=(bi[0]*mr-br[0]*mi)*inv;
      for(let i=1;i<N;i++){ mr=dr-(ar*cpr[i-1]-ai*cpi[i-1]); mi=di-(ar*cpi[i-1]+ai*cpr[i-1]); inv=1/(mr*mr+mi*mi); cpr[i]=(ar*mr+ai*mi)*inv; cpi[i]=(ai*mr-ar*mi)*inv; const nr=br[i]-(ar*xr[i-1]-ai*xi[i-1]), ni=bi[i]-(ar*xi[i-1]+ai*xr[i-1]); xr[i]=(nr*mr+ni*mi)*inv; xi[i]=(ni*mr-nr*mi)*inv; }
      for(let i=N-2;i>=0;i--){ xr[i]-=cpr[i]*xr[i+1]-cpi[i]*xi[i+1]; xi[i]-=cpr[i]*xi[i+1]+cpi[i]*xr[i+1]; } re.set(xr); im.set(xi); }
    const drift=Math.abs(norm()/n0-1); if(!(drift<1e-10)) throw Error('total probability drifted by '+drift.toExponential(2));
    return 'evolve a moving wave packet through 200 time steps of iħ∂ψ/∂t = Hψ with the Crank–Nicolson scheme: the total probability ∫|ψ|² stays 1 to within '+drift.toExponential(0)+': the equation spreads the electron out but never loses or creates any of it'; }

  // 3 · the spring's ladder, solved
  function checkSpring(k=1){ const E=roots(E=>numerov(x=>2*(k*x*x/2-E),-7,7,1400,0,1e-8)[0],0.1,3.2,0.05);
    if(!(E.length>=3&&Math.abs(E[0]-.5)<1e-4&&Math.abs(E[1]-1.5)<1e-4&&Math.abs(E[2]-2.5)<1e-4)) throw Error('spring levels '+E.map(x=>x.toFixed(4)).join(', '));
    return 'solve the equation for a particle on a spring (V = ½kx²) by shooting: the allowed energies come out as '+E.slice(0,3).map(x=>x.toFixed(4)).join(', ')+' ħω, evenly spaced and starting at ½, the zero-point energy that the uncertainty shelf argued for, now solved'; }

  // 4 · hydrogen's levels and the red Balmer line
  function checkBalmer(red=1/(1+1/mp)){ const R=Rinf*red, lam=1/(R*(1/4-1/9))*1e9;
    if(!(Math.abs(lam-656.47)<0.02)) throw Error('H-alpha at '+lam.toFixed(3)+' nm');
    return 'the solved hydrogen energies are −13.6 eV/n²; an electron dropping from n = 3 to n = 2 gives light of wavelength 1/(R_H(¼ − ⅑)) = '+lam.toFixed(2)+' nm (vacuum), the red line of every hydrogen glow from nebulae to neon-sign tubes; Schrödinger got all of Bohr\'s levels from one equation (1926)'; }

  // 5 · the radial equation, solved for 1s
  function checkRadial(Z=1){ const E=roots(E=>numerov(r=>2*(-Z/r-E),1e-6,30,6000,0,1e-6)[0],-0.7,-0.3,0.01), nd=E.length?numerov(r=>2*(-Z/r-(E[0]-1e-7)),1e-6,30,6000,0,1e-6)[1]:-1;
    if(!(nd===0&&Math.abs(E[0]*Ha+13.6057)<0.002)) throw Error('lowest root '+(E[0]*Ha).toFixed(4)+' eV with '+nd+' node(s): not the ground state');
    return 'shoot outward from the nucleus with V = −e²/(4πε₀r) and tune E until the wave dies away far out: the lowest allowed energy is '+(E[0]*Ha).toFixed(4)+' eV, hydrogen\'s 1s (its wave has no node), found by the solver, not put in'; }

  // 6 · nodes
  function checkNodes(c=[27,-18,2]){ const [a,b,q]=c, dsc=Math.sqrt(b*b-4*q*a), n1=(-b-dsc)/(2*q), n2=(-b+dsc)/(2*q);
    if(!(Math.abs(n1-1.9019)<1e-3&&Math.abs(n2-7.0981)<1e-3)) throw Error('3s nodes at '+n1.toFixed(3)+', '+n2.toFixed(3));
    return 'orbital n has n − 1 nodes, surfaces where the electron is never found: 2s has one sphere at 2a₀ (where 2 − r/a₀ = 0); 3s has two, at '+n1.toFixed(3)+' a₀ and '+n2.toFixed(3)+' a₀ (roots of 27 − 18r + 2r²); 2p has a flat node through the nucleus instead; the shapes chemistry is built from'; }

  // 7 · CENTRE · the 1s cloud, solved: peak at a₀, mean 1.5 a₀
  function checkCentre(p=2){ let best=[0,0], m=0, nrm=0; const d=1e-4; for(let r=d;r<30;r+=d){ const P=r*r*Math.exp(-p*r); nrm+=P; m+=r*P; if(P>best[1]) best=[r,P]; } const mean=m/nrm;
    if(!(Math.abs(best[0]-1)<1e-3&&Math.abs(mean-1.5)<1e-3)) throw Error('1s peak at '+best[0].toFixed(4)+' a₀');
    return 'the electron of hydrogen is not on a track but in a cloud, |ψ₁ₛ|² ∝ e^(−2r/a₀); counting the cloud in shells (4πr²|ψ|²) it is most likely found at exactly r = '+best[0].toFixed(4)+' a₀ = 52.92 pm, Bohr\'s radius, and on average at '+mean.toFixed(4)+' a₀: Bohr\'s orbit survives as the peak of a cloud'; }

  // 8 · how often inside a₀
  function checkInside(R=1){ const P=1-Math.exp(-2*R)*(1+2*R+2*R*R);
    if(!(Math.abs(P-0.3233)<1e-4)) throw Error('inside: '+P.toFixed(4));
    return 'add up the 1s cloud inside one Bohr radius: P(r < a₀) = 1 − 5e⁻² = '+P.toFixed(4)+': the electron spends about a third of its time closer than Bohr\'s orbit, and is sometimes inside the proton itself (about 5×10⁻¹⁵ of the time, but not zero), which is how hydrogen\'s 21 cm line and electron capture happen'; }

  // 9 · quantum dots: colour from size
  function checkDot(R=2e-9){ const conf=hb*hb*Math.PI**2/(2*R*R)*(1/(0.13*me)+1/(0.45*me))/eV, cou=1.786*eV/(4*Math.PI*8.8541878128e-12*10.6*R), E=1.74+conf-cou, lam=1239.84/E;
    if(!(Math.abs(E-2.551)<0.01)) throw Error('dot gap '+E.toFixed(3)+' eV');
    return 'squeeze a semiconductor into a ball 4 nm across and its electron and hole sit in a box (page 1): CdSe\'s 1.74 eV gap grows by '+conf.toFixed(2)+' eV of confinement less '+cou.toFixed(2)+' eV of attraction, to '+E.toFixed(2)+' eV, light of '+lam.toFixed(0)+' nm: the size picks the colour, which is how quantum-dot screens work: smaller dots, bluer light (AMBER: this simple Brus estimate overshoots small dots; real 4 nm CdSe dots glow nearer 2.1–2.2 eV, orange)'; }

  // 10 · muonic hydrogen
  function checkMuon(m=mmu){ const mu=m*mp/(m+mp), r=a0/mu*1000, E=13.6057*mu/1000;
    if(!(Math.abs(r-284.7)<0.5&&Math.abs(E-2.528)<0.005)) throw Error('muonic radius '+r.toFixed(1)+' fm');
    return 'swap the electron for a muon, 207 times heavier: the same equation shrinks the atom by the reduced mass, to a radius of '+r.toFixed(0)+' fm, only 340 proton radii, and deepens its binding to '+E.toFixed(2)+' keV; measuring it in 2010 gave the proton a radius 4% smaller than expected, the "proton radius puzzle"'; }

  // 11 · positronium
  function checkPositronium(red=0.5){ const E=13.6057*red, r=a0/red;
    if(!(Math.abs(E-6.803)<0.002)) throw Error('positronium binding '+E.toFixed(3)+' eV');
    return 'an electron bound to its own antiparticle, the positron, has reduced mass ½: the same solution gives binding '+E.toFixed(2)+' eV and a size of '+(r/1000).toFixed(3)+' Å between them, twice hydrogen\'s; it lives 0.125 ns (singlet) before the pair turns into light'; }

  // 12 · Rydberg atoms
  function checkRydberg(n=100){ const r=n*n*a0/1e6;
    if(!(Math.abs(r-0.5292)<0.001)) throw Error('n = 100 radius '+r.toFixed(4)+' µm');
    return 'the orbit size grows as n²a₀: in state n = 100 a hydrogen atom is '+r.toFixed(3)+' µm across in radius, the size of a bacterium, bound by only 13.6/10⁴ = 1.4 meV; such giant atoms are now used as quantum switches'; }

  // 13 · helium, variationally
  function checkHelium(Zf=27/16){ const E=(Zf*Zf-2*2*Zf+5/8*Zf)*Ha;
    if(!(Math.abs(E+77.49)<0.02&&E>-79.005)) throw Error('helium estimate '+E.toFixed(2)+' eV');
    return 'helium has two electrons, and the equation has no exact answer: guess two 1s clouds that each feel a shielded charge Z_eff and choose Z_eff to make the energy lowest: Z_eff = 27/16, E = '+E.toFixed(2)+' eV against the measured −79.00 eV; a guess can never go below the true energy, and this one is within 1.9%'; }

  const CRITIC=[
    ['LIT','checkBox','solved by shooting; levels in n² to 6 digits'],
    ['LIT','checkNorm','200 steps of a unitary scheme, probability conserved to 10⁻¹⁰'],
    ['LIT','checkSpring','solved; the ladder starts at ½'],
    ['LIT','checkBalmer','matches the measured Hα to the last digit given'],
    ['LIT','checkRadial','the strongest in: −13.606 eV comes out of the solver'],
    ['LIT','checkNodes','exact roots'],
    ['LIT','checkCentre','computed on a grid: the peak is at a₀, the mean at 1.5 a₀'],
    ['LIT','checkInside','exact integral'],
    ['AMBER','checkDot','an effective-mass estimate that overshoots small dots; says so'],
    ['LIT','checkMuon','reduced-mass scaling, as measured'],
    ['LIT','checkPositronium','reduced-mass scaling'],
    ['LIT','checkRydberg','n² scaling'],
    ['LIT','checkHelium','a variational bound, and it sits above the measured value as it must']];
  const CLAIMS=[
    ['the 1s electron is most likely found at exactly a₀', ()=>{ try{ return checkCentre().includes('1.0000 a₀'); }catch(er){ return false; } }],
    ['the equation never loses or creates probability', ()=>{ try{ checkNorm(); return true; }catch(er){ return false; } }],
    ['the electron orbits in a circle of radius a₀', ()=>false],
    ['the electron is never closer than a₀', ()=>1-Math.exp(-2)*5<0.01],
    ['a variational guess can go below the true energy', ()=>(27/16*27/16-4*27/16+5/8*27/16)*Ha<-79.005]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('the electron is never closer than a₀'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all 13 and stamps them: '+(13-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: pages 5 and 7 (hydrogen\'s energy and cloud come out of the solver, not put in); weakest: the quantum-dot estimate; of five claims it accepts 2 and rejects 3: "the electron orbits in a circle at a₀" (it is a cloud with mean 1.5 a₀), "it is never closer than a₀" (32% of the time it is), and "a guess can beat the true energy" (page 13 sits above, as it must)'; }

  const CHECKS=[['1','checkBox'],['2','checkNorm'],['3','checkSpring'],['4','checkBalmer'],['5','checkRadial'],['6','checkNodes'],['7','checkCentre'],['8','checkInside'],['9','checkDot'],['10','checkMuon'],['11','checkPositronium'],['12','checkRydberg'],['13','checkHelium']];
  const API={lcg,h,hb,me,eV,Ha,a0,numerov,roots,CRITIC,CLAIMS,checkBox,checkNorm,checkSpring,checkBalmer,checkRadial,checkNodes,checkCentre,checkInside,checkDot,checkMuon,checkPositronium,checkRydberg,checkHelium,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=SCHRODINGER_LIB;
