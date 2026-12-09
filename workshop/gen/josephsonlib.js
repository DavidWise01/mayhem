// JOSEPHSON_LIB: thirteen pages on the Josephson effect and its machinery, and the fourteenth (the vortex lattice: superconducting vortices that only push each other apart settling into a triangular crystal; all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside. Units: SI constants exact since 2019; junction dynamics in the usual dimensionless form.
const JOSEPHSON_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, e=1.602176634e-19, h=6.62607015e-34, hbar=h/TAU, kB=1.380649e-23;
  const KJ=2*e/h, PHI0=h/(2*e);
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // overdamped RSJ: dφ/dt = i(t) − sin φ  (time in units of ħ/2eIcR, voltage in IcR); RK4
  function rsj(iFn,T,dt=.01,phi=0){ let t=0, s=phi; const f=(t,p)=>iFn(t)-Math.sin(p); while(t<T){ const k1=f(t,s), k2=f(t+dt/2,s+dt/2*k1), k3=f(t+dt/2,s+dt/2*k2), k4=f(t+dt,s+dt*k3); s+=dt/6*(k1+2*k2+2*k3+k4); t+=dt; } return s; }
  function meanV(iFn,T0=200,T=600,dt=.02){ const p0=rsj(iFn,T0,dt), p1=rsj(t=>iFn(t+T0),T,dt,p0); return (p1-p0)/T; }
  // 1 the dc effect: I = Ic sin φ, energy −EJ cos φ
  function checkDC(cpr=Math.sin){ let best=-1, at=0; for(let k=0;k<=3600;k++){ const p=k/3600*TAU, I=cpr(p); if(I>best){ best=I; at=p; } } if(Math.abs(at-PI/2)>1e-3||Math.abs(best-1)>1e-9) throw Error('maximum '+best+' at '+at);
    for(let k=1;k<100;k++){ const p=k/100*TAU, d=(-(Math.cos(p+1e-6))+Math.cos(p-1e-6))/2e-6; if(Math.abs(d-cpr(p))>1e-6) throw Error('current is not the slope of the energy'); }
    const EJ=hbar*1e-6/(2*e); return 'the dc Josephson effect (1962): a supercurrent I = I_c sin φ flows with no voltage at all, set only by the phase difference φ across the barrier; it peaks at φ = π/2 and is exactly the slope of the junction energy −E_J cos φ (checked at 100 points); for I_c = 1 µA, E_J = ħI_c/2e = '+(EJ/kB).toFixed(1)+' K × k_B'; }
  // 2 the ac effect: f = 2eV/h
  function checkAC(K=KJ){ if(Math.abs(K/1e9-483597.8484169836)>1e-6) throw Error('K_J = '+K); const v=1.7, p=rsj(()=>0,0); // voltage-biased: dφ/dt = 2eV/ħ, so φ winds at v
    let ph=0, n=0, last=0; const dt=.001; for(let t=0;t<200;t+=dt){ ph+=v*dt; if(Math.floor(ph/TAU)>last){ last=Math.floor(ph/TAU); n++; } } const f=n/200, want=v/TAU; if(Math.abs(f-want)>.01) throw Error('winding rate '+f);
    const N=10/(1*70e9/K); return 'the ac Josephson effect: hold a voltage V across the junction and the supercurrent oscillates at exactly f = 2eV/h = '+(K/1e9).toFixed(4)+' GHz per volt (483.6 MHz per microvolt), using the exact 2019 values of e and h; the phase winds at the matching rate ('+f.toFixed(4)+' vs '+want.toFixed(4)+' turns per unit time); so 10 V from a 70 GHz drive needs about '+Math.round(N).toLocaleString('en')+' junctions in series, which is how the world’s volt is defined'; }
  // 3 the resistively shunted junction: V = R√(I² − Ic²)
  function checkIV(f=meanV){ let worst=0; for(const i of [1.05,1.2,1.5,2,3]){ const v=f(()=>i), want=Math.sqrt(i*i-1); worst=Math.max(worst,Math.abs(v-want)); } const v0=f(()=>.9); if(Math.abs(v0)>1e-6) throw Error('voltage below I_c: '+v0); if(worst>.01) throw Error('I–V off by '+worst);
    return 'the shunted junction: below I_c there is no voltage at all ('+Math.abs(v0).toExponential(0)+' at 0.9 I_c); above it the phase slips round and round and the average voltage follows V = R√(I² − I_c²) exactly (largest gap '+worst.toExponential(1)+' in units of I_cR, five currents from 1.05 to 3 I_c, by simulation)'; }
  // 4 Shapiro steps
  function shapiro(idc,iac=.9,W=.6){ return meanV(t=>idc+iac*Math.sin(W*t),200,700,.03); }
  function checkShapiro(f=shapiro){ const W=.6, out=[], ctr=[]; for(const n of [1,2]){ const c0=Math.sqrt((n*W)**2+1); let lo=null, hi=null; for(let i=0;i<=60;i++){ const idc=c0-.3+i*.01, v=f(idc); if(Math.abs(v-n*W)<1e-3){ if(lo===null) lo=idc; hi=idc; } } if(lo===null||hi-lo<.02) throw Error('no step at n = '+n); out.push(n+': '+(hi-lo).toFixed(3)); ctr.push((lo+hi)/2); }
    const mid=f((ctr[0]+ctr[1])/2), off=Math.abs(mid-Math.round(mid/W)*W); if(off<1e-3) throw Error('control: flat between the steps');
    return 'shine microwaves of frequency f on the junction and its voltage locks onto exact steps V = n·hf/2e (Shapiro, 1963): in simulation the average voltage sits flat at 1× and 2× the drive over current ranges '+out.join(', ')+' wide (in I_c), while halfway between the steps it slides freely (control); that flatness is why a Josephson array is the primary voltage standard'; }
  // 5 plasma oscillations in the washboard
  function plasma(i){ let p=Math.asin(i)+.02, w=0, t=0; const dt=.002, cross=[]; let prev=p-Math.asin(i); while(t<200){ const a=i-Math.sin(p); w+=a*dt; p+=w*dt; t+=dt; const d=p-Math.asin(i); if(prev<0&&d>=0) cross.push(t); prev=d; } return TAU/((cross[cross.length-1]-cross[0])/(cross.length-1)); }
  function checkPlasma(f=plasma){ const out=[]; for(const i of [0,.5,.9]){ const w=f(i), want=Math.pow(1-i*i,.25); if(Math.abs(w-want)>.01*want) throw Error('i = '+i+': ω = '+w+' vs '+want); out.push(w.toFixed(4)); }
    const C=1e-12, Ic=1e-6, wp=Math.sqrt(2*e*Ic/(hbar*C)); return 'the phase rocks in its washboard well at the plasma frequency ω_p = √(2eI_c/ħC), slowing as the bias tilts the board: ω/ω_p = (1 − (I/I_c)²)^¼, measured in simulation as '+out.join(', ')+' at I = 0, 0.5, 0.9 I_c; for I_c = 1 µA and C = 1 pF, ω_p/2π = '+(wp/TAU/1e9).toFixed(2)+' GHz'; }
  // 6 hysteresis: the underdamped junction
  function retrap(bc){ let p=0, w=0; const dt=.01, step=(i,T)=>{ for(let t=0;t<T;t+=dt){ const a=(i-Math.sin(p)-w)/bc; w+=a*dt; p+=w*dt; } };
    for(let i=0;i<=1.4;i+=.02) step(i,60); let ir=0; for(let i=1.4;i>=0;i-=.01){ let s=0; const T=bc>1?80:40; for(let t=0;t<T;t+=dt){ const a=(i-Math.sin(p)-w)/bc; w+=a*dt; p+=w*dt; s+=Math.abs(w)*dt; } if(s/T<.02){ ir=i; break; } } return ir; }
  function checkHysteresis(f=retrap){ const a=f(10), b=f(.1), want=4/(PI*Math.sqrt(10)); if(!(Math.abs(a-want)<.08)) throw Error('β_c = 10 retraps at '+a+' (theory '+want+')'); if(!(b>.9)) throw Error('control: β_c = 0.1 retraps at '+b);
    return 'give the junction capacitance (Stewart–McCumber parameter β_c) and it remembers: sweep the current up and it switches to a voltage at I_c, sweep it down and it stays running until '+a.toFixed(2)+' I_c for β_c = 10 (theory 4/(π√β_c) = '+want.toFixed(2)+'); with β_c = 0.1 it drops back at '+b.toFixed(2)+' I_c, no memory (control)'; }
  // 7 the SQUID
  function squidIc(phi,a=1){ let best=0; for(let k=0;k<720;k++){ const p=k/720*TAU, I=Math.sin(p)+a*Math.sin(p+TAU*phi); if(I>best) best=I; } return best; }
  function checkSQUID(f=squidIc){ let worst=0; for(let k=0;k<=40;k++){ const ph=k/20, want=2*Math.abs(Math.cos(PI*ph)); worst=Math.max(worst,Math.abs(f(ph)-want)); } if(worst>2e-4) throw Error('pattern off by '+worst); const asym=f(.5,.7); if(!(asym>.25)) throw Error('control: asymmetric SQUID should not null');
    return 'two junctions in a ring, a SQUID: its critical current swings as 2I_c|cos(πΦ/Φ₀)| with the magnetic flux Φ through the ring (to '+worst.toExponential(0)+' over two periods, by maximising over the phase), one period per flux quantum Φ₀ = h/2e = '+(PHI0*1e15).toFixed(6)+' × 10⁻¹⁵ Wb, the most sensitive magnetometer there is; with unequal junctions (0.7) the dips no longer reach zero ('+asym.toFixed(2)+', control)'; }
  // 8 the Fraunhofer pattern
  function wideIc(phi){ let best=0; for(let k=0;k<360;k++){ const p0=k/360*TAU; let s=0; const M=400; for(let j=0;j<M;j++){ const x=(j+.5)/M; s+=Math.sin(p0+TAU*phi*x); } best=Math.max(best,Math.abs(s/M)); } return best; }
  function checkFraunhofer(f=wideIc){ let worst=0; for(const ph of [.25,.5,1,1.5,2,2.5,3.3]){ const want=Math.abs(Math.sin(PI*ph)/(PI*ph)); worst=Math.max(worst,Math.abs(f(ph)-want)); } if(worst>1e-3) throw Error('off by '+worst); if(Math.abs(f(1))>1e-3||Math.abs(f(2))>1e-3) throw Error('no zero at whole flux quanta');
    return 'in a wide junction the field twists the phase along its width, and the total supercurrent follows I_c|sin(πΦ/Φ₀)/(πΦ/Φ₀)|, the same pattern as light through a single slit, vanishing at every whole flux quantum (computed by integrating sin across the junction and maximising, largest gap '+worst.toExponential(1)+')'; }
  // 9 the fluxon: sine-Gordon kink
  function kinkEnergy(u=0,L=30,N=6000){ const g=1/Math.sqrt(1-u*u); let E=0, res=0; const dx=2*L/N, phi=x=>4*Math.atan(Math.exp(g*x)); for(let j=1;j<N;j++){ const x=-L+j*dx, p=phi(x), px=(phi(x+dx)-phi(x-dx))/(2*dx), pxx=(phi(x+dx)-2*p+phi(x-dx))/(dx*dx), pt=-u*px; E+=(.5*px*px+.5*pt*pt+1-Math.cos(p))*dx; if(u===0) res=Math.max(res,Math.abs(pxx-Math.sin(p))); } return {E,res}; }
  function checkFluxon(f=kinkEnergy){ const a=f(0), b=f(.6); if(a.res>1e-4) throw Error('not a solution: '+a.res); if(Math.abs(a.E-8)>1e-4) throw Error('rest energy '+a.E); if(Math.abs(b.E-8/Math.sqrt(1-.36))>1e-3) throw Error('moving energy '+b.E);
    return 'in a long junction one flux quantum becomes a particle, the fluxon: φ = 4 arctan eˣ solves the sine-Gordon equation φ″ = sin φ (residual '+a.res.toExponential(0)+'), carries exactly 2π of phase, has rest energy '+a.E.toFixed(5)+' (exactly 8 in junction units), and moving at 0.6 of the line’s speed of light it shrinks and its energy grows to '+b.E.toFixed(4)+' = 8/√(1 − 0.36): a relativistic particle in a circuit'; }
  // 10 the transmon
  function levels(EJ,EC,ng,K=3,N=25){ const n=2*N+1, d=[...Array(n)].map((_,k)=>4*EC*(k-N-ng)**2), o=-EJ/2; const count=x=>{ let c=0, q=d[0]-x; if(q<0) c++; for(let k=1;k<n;k++){ q=d[k]-x-o*o/(q||1e-300); if(q<0) c++; } return c; };
    const L=[]; for(let k=0;k<K;k++){ let lo=-EJ-1, hi=4*EC*N*N+EJ; for(let it=0;it<200;it++){ const m=(lo+hi)/2; if(count(m)>k) hi=m; else lo=m; } L.push((lo+hi)/2); } return L; }
  function checkTransmon(f=levels){ const r=50, A=f(r,1,0), B=f(r,1,.5), E01=A[1]-A[0], al=(A[2]-A[1])-E01, disp=Math.abs((B[1]-B[0])-E01), C=f(1,1,0), D=f(1,1,.5), disp1=Math.abs((D[1]-D[0])-(C[1]-C[0]));
    if(Math.abs(E01-(Math.sqrt(8*r)-1))>.15) throw Error('E01 '+E01); if(!(al<-.85&&al>-1.25)) throw Error('anharmonicity '+al); if(!(disp<1e-4*disp1)) throw Error('charge noise not suppressed '+disp+' vs '+disp1);
    return 'the transmon qubit: a junction with a big capacitor, H = 4E_C(n − n_g)² − E_J cos φ, solved exactly in the charge basis; at E_J/E_C = 50 the qubit gap is '+E01.toFixed(3)+' E_C (≈ √(8E_JE_C) − E_C), the next gap is smaller by '+(-al).toFixed(3)+' E_C (that difference is what makes it a qubit, not just an oscillator), and stray charge shifts it by only '+disp.toExponential(1)+' E_C, against '+disp1.toFixed(2)+' E_C for the old Cooper-pair box (E_J = E_C)'; }
  // 11 the BCS gap
  function gapT0(lam,wD=1){ return wD/Math.sinh(1/lam); }
  function gapAt(T,lam,wD=1){ const F=D=>{ let s=0; const M=4000; for(let j=0;j<M;j++){ const x=(j+.5)/M*wD, E=Math.sqrt(x*x+D*D); s+=Math.tanh(E/(2*T))/E*wD/M; } return s-1/lam; }; let lo=0, hi=gapT0(lam,wD)*1.01; if(F(1e-12)<0) return 0; for(let it=0;it<70;it++){ const m=(lo+hi)/2; if(F(m)>0) lo=m; else hi=m; } return (lo+hi)/2; }
  function tc(lam,wD=1){ let lo=1e-6, hi=wD; for(let it=0;it<70;it++){ const m=(lo+hi)/2; if(gapAt(m,lam,wD)>0) lo=m; else hi=m; } return (lo+hi)/2; }
  function checkGap(f=gapT0){ const lam=.25, T=tc(lam), r=f(lam)/T, near=gapAt(.98*T,lam)/(T*Math.sqrt(.02)); if(Math.abs(r-1.764)>.01) throw Error('Δ₀/kTc = '+r); if(Math.abs(near-3.06)>.1) throw Error('near Tc: '+near);
    const Tnb=9.25, Dnb=1.764*kB*Tnb, IcRn=PI*Dnb/(2*e); return 'what sets I_c: the superconducting gap Δ, solved from the BCS gap equation: Δ(0)/k_BT_c = '+r.toFixed(4)+' (BCS: 1.764) and near T_c, Δ ≈ '+near.toFixed(2)+'·k_BT_c√(1 − T/T_c) (BCS: 3.06); then Ambegaokar–Baratoff gives I_cR_n = πΔ/2e, about '+(IcRn*1e3).toFixed(2)+' mV for niobium (T_c = 9.25 K)'; }
  // 12 the Josephson inductance
  function LJ(Ic,phi){ const dI=1e-5*Ic, p1=Math.asin(Math.sin(phi)+dI/Ic/2), p0=Math.asin(Math.sin(phi)-dI/Ic/2); return PHI0/TAU*(p1-p0)/dI; }
  function checkInductance(f=LJ){ const Ic=1e-6; let worst=0; for(const p of [0,.3,.7,1.2]){ const want=PHI0/(TAU*Ic*Math.cos(p)); worst=Math.max(worst,Math.abs(f(Ic,p)-want)/want); } if(worst>1e-4) throw Error('L_J off by '+worst);
    return 'a junction behaves as an inductor that no coil can match: L_J = Φ₀/(2πI_c cos φ), from differentiating the flux over the current (checked at four bias points to '+worst.toExponential(0)+'); for I_c = 1 µA it is '+(PHI0/(TAU*Ic)*1e12).toFixed(1)+' pH at zero bias and grows without limit as the bias approaches I_c, which is what makes it tunable and nonlinear, the heart of a qubit'; }
  // 13 single flux quantum pulses
  function slips(amp){ const i0=.7; let p=Math.asin(i0); const p0=p, dt=.005; for(let t=0;t<120;t+=dt){ const i=i0+(t>5&&t<9?amp:0), k1=i-Math.sin(p), k2=i-Math.sin(p+dt/2*k1), k3=i-Math.sin(p+dt/2*k2), k4=i-Math.sin(p+dt*k3); p+=dt/6*(k1+2*k2+2*k3+k4); } return (p-p0)/TAU; }
  function checkSFQ(f=slips){ const out=[]; for(const a of [.1,.6,1.5,3]){ const n=f(a); if(Math.abs(n-Math.round(n))>1e-6) throw Error('pulse of '+a+' left '+n+' turns'); out.push(Math.round(n)); } if(!(out[0]===0&&out[3]>=2)) throw Error('counts '+out);
    return 'kick a biased junction with a current pulse and its phase jumps by whole turns only: pulses of 0.1, 0.6, 1.5 and 3 I_c (for 4 time units) give '+out.join(', ')+' slips, each exactly 2π (to 10⁻⁶), so each voltage blip carries exactly one flux quantum, ∫V dt = Φ₀ = 2.07 mV·ps: the bits of superconducting single-flux-quantum logic'; }
  // 14 the vortex lattice
  function vortices({R,rows=12,cols=14,steps=300,interact=true}){ const a=1, Lx=cols*a, Ly=rows*a*Math.sqrt(3)/2, N=rows*cols, P=[...Array(N)].map(()=>[R()*Lx,R()*Ly]);
    const wrap=(d,L)=>d-L*Math.round(d/L), lam=.8;
    for(let s=0;s<steps;s++){ const F=P.map(()=>[0,0]); if(interact) for(let i=0;i<N;i++) for(let j=i+1;j<N;j++){ const dx=wrap(P[i][0]-P[j][0],Lx), dy=wrap(P[i][1]-P[j][1],Ly), r=Math.hypot(dx,dy); if(r>3.5||r<1e-9) continue; const m=Math.exp(-r/lam)/r*(1/r+1/lam); F[i][0]+=m*dx/r; F[i][1]+=m*dy/r; F[j][0]-=m*dx/r; F[j][1]-=m*dy/r; }
      const noise=.08*Math.max(0,1-s/(steps*.6)); for(let i=0;i<N;i++){ const fx=Math.max(-.3,Math.min(.3,F[i][0]*.08)), fy=Math.max(-.3,Math.min(.3,F[i][1]*.08)); P[i][0]=((P[i][0]+fx+noise*(R()-.5))%Lx+Lx)%Lx; P[i][1]=((P[i][1]+fy+noise*(R()-.5))%Ly+Ly)%Ly; } }
    let six=0; for(let i=0;i<N;i++){ let c=0; for(let j=0;j<N;j++){ if(i===j) continue; const r=Math.hypot(wrap(P[i][0]-P[j][0],Lx),wrap(P[i][1]-P[j][1],Ly)); if(r<1.2*a&&r>.8*a) c++; } if(c===6) six++; } return {six:six/N,P,Lx,Ly}; }
  function checkLattice(f=vortices){ let on=0, off=0; for(let s=0;s<2;s++){ on+=f({R:lcg(30+s)}).six; off+=f({R:lcg(30+s),interact:false}).six; } on/=2; off/=2;
    if(!(on>.75)) throw Error('vortices did not crystallise: '+(on*100).toFixed(0)+'% sixfold'); if(!(off<.2)) throw Error('control: non-interacting points look ordered ('+(off*100).toFixed(0)+'%)');
    return 'the vortex lattice: 168 superconducting vortices, each a whirl of current carrying one flux quantum, scattered at random; each only pushes its neighbours away (a screened repulsion), and they settle into Abrikosov’s triangular crystal: '+(on*100).toFixed(0)+'% end up with exactly six neighbours at one spacing, while the same points with the pushing switched off (control) stay at '+(off*100).toFixed(0)+'%'; }
  const CHECKS=[['1','checkDC'],['2','checkAC'],['3','checkIV'],['4','checkShapiro'],['5','checkPlasma'],['6','checkHysteresis'],['7','checkSQUID'],['8','checkFraunhofer'],['9','checkFluxon'],['10','checkTransmon'],['11','checkGap'],['12','checkInductance'],['13','checkSFQ']];
  const API={PI,TAU,e,h,hbar,kB,KJ,PHI0,lcg,rsj,meanV,checkDC,checkAC,checkIV,shapiro,checkShapiro,plasma,checkPlasma,retrap,checkHysteresis,squidIc,checkSQUID,wideIc,checkFraunhofer,kinkEnergy,checkFluxon,levels,checkTransmon,gapT0,gapAt,tc,checkGap,LJ,checkInductance,slips,checkSFQ,vortices,checkLattice,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const lt=checkLattice();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+lt+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=JOSEPHSON_LIB;
