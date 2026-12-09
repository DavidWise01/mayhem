// PLANCK_LIB: thirteen checks on Max Planck's quanta and his natural lengths and times: units from three constants, the black body's total glow, Wien's peak, the quantised oscillator, the cosmic background, the Sun as a black body, where a particle's wavelength meets its own black hole, Planck's own 1899 numbers, your body in Planck units, your body's glow, the smallest measurable length, a black hole evaporating, and quanta in a box.
// The fourteenth: oscillators passing single quanta at random settle into the exponential (Boltzmann–Planck) share nobody imposed, against a control that never trades; a blind colony rejected; the cumulative ledger.
const PLANCK_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const fit=(X,Y)=>{ const n=X.length; let sx=0,sy=0,sxx=0,sxy=0; for(let i=0;i<n;i++){ sx+=X[i]; sy+=Y[i]; sxx+=X[i]*X[i]; sxy+=X[i]*Y[i]; } const b=(n*sxy-sx*sy)/(n*sxx-sx*sx); return {b,a:(sy-b*sx)/n}; };
  const c=299792458, h=6.62607015e-34, hb=h/(2*Math.PI), G=6.67430e-11, kB=1.380649e-23, e=1.602176634e-19, me=9.1093837015e-31, SIG=5.670374419e-8, WB=2.897771955e-3;
  const CODATA={lP:1.616255e-35,tP:5.391247e-44,mP:2.176434e-8,TP:1.416784e32};
  const simpson=(f,a,b,n=20000)=>{ const hh=(b-a)/n; let s=f(a)+f(b); for(let i=1;i<n;i++) s+=f(a+i*hh)*(i%2?4:2); return s*hh/3; };

  // 1 units from three constants: solve for the powers of G, ħ, c that give a length, a time and a mass
  function solve3(A,b){ const M=A.map((r,i)=>r.concat([b[i]])); for(let i=0;i<3;i++){ let p=i; for(let k=i+1;k<3;k++) if(Math.abs(M[k][i])>Math.abs(M[p][i])) p=k; [M[i],M[p]]=[M[p],M[i]]; if(Math.abs(M[i][i])<1e-12) return null; for(let k=0;k<3;k++) if(k!==i){ const f=M[k][i]/M[i][i]; for(let j=i;j<4;j++) M[k][j]-=f*M[i][j]; } } return M.map((r,i)=>r[3]/r[i]); }
  function units(action=hb,useC=true){ const dims=[[-1,3,-2],[1,2,-1],useC?[0,1,-1]:[0,0,0]]; const A=[0,1,2].map(r=>dims.map(d=>d[r])); const V=[G,action,c]; const out={}; for(const [k,t] of [['lP',[0,1,0]],['tP',[0,0,1]],['mP',[1,0,0]]]){ const x=solve3(A,t); if(!x) return null; out[k]=Math.pow(V[0],x[0])*Math.pow(V[1],x[1])*Math.pow(V[2],x[2]); out[k+'_pow']=x; } out.TP=out.mP*c*c/kB; return out; }
  function checkUnits(action=hb,useC=true){ const U=units(action,useC); if(!U) throw Error('the three constants cannot make a length, a time and a mass'); let n=0, worst=0; for(const k of ['lP','tP','mP','TP']){ worst=Math.max(worst,Math.abs(U[k]/CODATA[k]-1)); n++; } if(n!==4) throw Error('tested '+n); if(!(worst<2e-5)) throw Error('the units miss the reference values by up to '+(worst*100).toFixed(1)+'%');
    const fr=x=>{ const y=Math.round(x*2)/2; return y===0.5?'½':y===-0.5?'−½':y===1.5?'3⁄2':y===-1.5?'−3⁄2':y===2.5?'5⁄2':y===-2.5?'−5⁄2':String(y); }; const p=U.lP_pow.map(fr), pt=U.tP_pow.map(fr), pm=U.mP_pow.map(fr);
    return 'units from three constants: solving for the powers of G, ħ and c that make a length gives G^'+p[0]+' ħ^'+p[1]+' c^'+p[2]+' (a time: G^'+pt[0]+' ħ^'+pt[1]+' c^'+pt[2]+'; a mass: G^'+pm[0]+' ħ^'+pm[1]+' c^'+pm[2]+'); the Planck length is '+U.lP.toExponential(6)+' m, time '+U.tP.toExponential(6)+' s, mass '+U.mP.toExponential(6)+' kg, temperature '+U.TP.toExponential(6)+' K, matching the standard values to '+worst.toExponential(0); }

  // 2 the black body's total glow: Planck's law integrated gives σT⁴; the classical law (Rayleigh–Jeans) runs away at high frequency
  const X3=x=>x<1e-8?x*x:x*x*x/Math.expm1(x);
  function checkStefan(law='planck'){ const f=law==='planck'?X3:(x=>x*x); const I=[10,40,160].map(X=>simpson(f,0,X,40000)); if(!(Math.abs(I[2]-I[1])/I[2]<1e-9)) throw Error('the total glow keeps growing with the frequency cut-off: '+I.map(v=>v.toExponential(2)).join(', ')+' (the ultraviolet catastrophe)');
    const pi4=Math.pow(Math.PI,4)/15, sig=2*Math.PI*Math.pow(kB,4)/(Math.pow(h,3)*c*c)*I[2]; if(!(Math.abs(I[2]/pi4-1)<1e-9&&Math.abs(sig/SIG-1)<1e-8)) throw Error('σ '+sig);
    return 'the black body’s total glow: integrating Planck’s law over all frequencies gives ∫x³/(eˣ − 1) dx = '+I[2].toFixed(9)+' = π⁴/15, so the glow is σT⁴ with σ = '+sig.toExponential(7)+' W m⁻² K⁻⁴ (the standard value '+SIG.toExponential(7)+'); the classical law, without quanta, grows without end as higher frequencies are counted'; }

  // 3 Wien's peak: λ_max · T is a constant
  function wienX(n=5){ let x=n; for(let i=0;i<60;i++){ const f=x-n*(1-Math.exp(-x)), d=1-n*Math.exp(-x); x-=f/d; } return x; }
  function peakLambda(T,law='planck'){ const B=l=>law==='planck'?1/(Math.pow(l,5)*Math.expm1(h*c/(l*kB*T))):1/Math.pow(l,4); let best=0,bl=0; for(let l=1e-8;l<1e-3;l*=1.0005){ const v=B(l); if(v>best){ best=v; bl=l; } } return bl; }
  function checkWien(law='planck'){ const x=wienX(5), b=h*c/(kB*x); const T=[300,1000,5772,10000], P=T.map(t=>peakLambda(t,law)); if(!P.every((l,i)=>l>1.01e-8&&l<0.99e-3)) throw Error('no peak: the brightest wavelength runs to the edge of the range'); const worst=Math.max(...P.map((l,i)=>Math.abs(l*T[i]/b-1)));
    if(!(Math.abs(b/WB-1)<1e-9&&worst<6e-4)) throw Error('λT not constant');
    return 'Wien’s peak: the brightest wavelength sits where x = 5(1 − e⁻ˣ), x = '+x.toFixed(9)+', so λ_max·T = hc/(kx) = '+b.toExponential(9)+' m·K; searching the spectrum directly: 300 K peaks at '+(P[0]*1e6).toFixed(2)+' µm, the Sun’s 5,772 K at '+(P[2]*1e9).toFixed(0)+' nm, 10,000 K at '+(P[3]*1e9).toFixed(0)+' nm; the classical law has no peak at all'; }

  // 4 the quantised oscillator: energy only in whole quanta hν; its average at temperature T is hν/(e^{hν/kT} − 1), not kT
  function oscMC(x,steps=400000,seed=4,discrete=true){ const r=lcg(seed); let n=0, E=0, sum=0; if(discrete){ for(let s=0;s<steps;s++){ const t=r()<.5?n+1:n-1; if(t>=0&&r()<Math.exp(-(t-n)*x)) n=t; sum+=n*x; } } else { for(let s=0;s<steps;s++){ const t=E+(r()-.5)*2; if(t>=0&&r()<Math.exp(-(t-E))) E=t; sum+=E; } } return sum/steps; }
  function checkOscillator(discrete=true){ const X=[0.1,1,3], out=X.map((x,i)=>[oscMC(x,400000,4+i,discrete),x/Math.expm1(x)]); const worst=Math.max(...out.map(([m,p])=>Math.abs(m/p-1))); if(!(worst<0.04)) throw Error('the oscillator’s average energy misses Planck’s formula by up to '+(worst*100).toFixed(0)+'%');
    return 'the quantised oscillator: an oscillator allowed only whole quanta, jostled at random at temperature T (Metropolis, 400,000 steps), averages '+out.map(([m,p],i)=>m.toFixed(3)+' kT (Planck '+p.toFixed(3)+') for hν = '+X[i]+' kT').join('; ')+'; with energy allowed to vary smoothly it would average 1 kT at every frequency, and the high modes would never freeze out'; }

  // 5 the cosmic background: a black body at 2.7255 K, its peak and its photons
  const ZETA3=1.2020569031595942;
  function checkCMB(T=2.7255,law='planck'){ const x=wienX(3), nu=x*kB*T/h; const I=simpson(law==='planck'?(t=>t<1e-8?t:t*t/Math.expm1(t)):(t=>t),0,60,40000); const n=8*Math.PI*Math.pow(kB*T/(h*c),3)*I; if(!(Math.abs(I/(2*ZETA3)-1)<1e-8)) throw Error('the photon count does not converge ('+I.toExponential(2)+')');
    const ne=n/1e6; if(!(Math.abs(ne-410.7)<1)) throw Error(ne);
    return 'the cosmic background: a black body at 2.7255 K is brightest (per unit frequency) at x = '+x.toFixed(6)+', '+(nu/1e9).toFixed(1)+' GHz, and holds '+ne.toFixed(1)+' photons in every cubic centimetre (∫x²/(eˣ − 1) dx = 2ζ(3) = '+I.toFixed(6)+'): the oldest light, everywhere, cooled to microwaves'; }

  // 6 the Sun as a black body
  function checkSun(T=5772){ const R=6.957e8, AU=1.495978707e11, L=4*Math.PI*R*R*SIG*Math.pow(T,4), S=L/(4*Math.PI*AU*AU); if(!(Math.abs(L/3.828e26-1)<0.005)) throw Error('a black body of the Sun’s size at '+T+' K shines '+L.toExponential(3)+' W, not 3.828e26');
    return 'the Sun as a black body: a sphere of radius 695,700 km at 5,772 K radiates 4πR²σT⁴ = '+L.toExponential(4)+' W (the nominal solar luminosity is 3.828e26 W) and delivers '+S.toFixed(0)+' W on each square metre facing it at Earth’s distance (measured: about 1,361)'; }

  // 7 where the quantum meets gravity: a mass whose Compton wavelength equals its Schwarzschild radius
  function meet(quantum=true){ const lc=m=>quantum?hb/(m*c):0, rs=m=>2*G*m/(c*c); let a=1e-20, b=1e10; if(Math.sign(lc(a)-rs(a))===Math.sign(lc(b)-rs(b))) return null; for(let i=0;i<300;i++){ const m=Math.sqrt(a*b); if(Math.sign(lc(m)-rs(m))===Math.sign(lc(a)-rs(a))) a=m; else b=m; } const m=Math.sqrt(a*b); return {m,len:rs(m)}; }
  function checkMeet(quantum=true){ const M=meet(quantum), U=units(); if(!M) throw Error('the two lengths never meet: without ħ a particle has no wavelength to compare'); if(!(Math.abs(M.m/(U.mP/Math.SQRT2)-1)<1e-9&&Math.abs(M.len/(Math.SQRT2*U.lP)-1)<1e-9)) throw Error('meet '+M.m);
    return 'where the quantum meets gravity: a particle’s quantum size ħ/(mc) shrinks as its mass grows, its black-hole size 2Gm/c² grows; bisection finds them equal at '+M.m.toExponential(4)+' kg = Planck mass ÷ √2, where both are '+M.len.toExponential(4)+' m = √2 Planck lengths: below that length, a probe heavy enough to see it would hide it in a black hole'; }

  // 8 Planck's own numbers (1899): the natural units from the constants he had then, in centimetres and grams, with his b (= h) and G
  const P1899={b:6.885e-27, a:4.866e-11, c:3.0e10, f:6.685e-8};
  function units1899(useHbar=false){ const b=useHbar?hb*1e7:P1899.b, f=P1899.f, cc=P1899.c; return {l:Math.sqrt(b*f/Math.pow(cc,3)), m:Math.sqrt(b*cc/f), t:Math.sqrt(b*f/Math.pow(cc,5)), T:P1899.a*Math.sqrt(Math.pow(cc,5)/(b*f))}; }
  function checkPlanck1899(useHbar=false){ const P=units1899(useHbar); const mod={l:Math.sqrt(h*G/Math.pow(c,3))*100, m:Math.sqrt(h*c/G)*1000, t:Math.sqrt(h*G/Math.pow(c,5))}; const r=['l','m','t'].map(k=>P[k]/mod[k]); if(!r.every(q=>Math.abs(q-1)<0.03)) throw Error('the 1899 units differ from today’s h-based ones by factors '+r.map(q=>q.toFixed(2)).join(', '));
    return 'Planck’s own numbers: with the constants he had in 1899 (his b, our h, 6.885e-27 erg·s; gravitation 6.685e-8; light 3.0e10 cm/s) the natural length is '+P.l.toExponential(3)+' cm, mass '+P.m.toExponential(3)+' g, time '+P.t.toExponential(3)+' s, temperature '+P.T.toExponential(2)+' K; today’s values built the same way (from h, not ħ) differ by '+r.map(q=>((q-1)*100).toFixed(1)+'%').join(', ')+', almost all from his h being 3.9% high'; }

  // 9 your body in Planck units
  const BODY={height:1.75,beat:60/70,mass:70,temp:310.15};
  function checkBody(withC=true){ const U=units(); const n={len:BODY.height/U.lP, beat:BODY.beat/U.tP, mass:BODY.mass/U.mP, temp:BODY.temp/U.TP}; const tPx=withC?U.tP:Math.sqrt(hb*G); const cross=BODY.height/c/tPx; if(!(Math.abs(cross/n.len-1)<1e-9)) throw Error('light crosses your body in '+cross.toExponential(2)+' “Planck times” but you are '+n.len.toExponential(2)+' Planck lengths tall: a Planck time built without c is not a time');
    const pos=Math.log10(n.len)/(Math.log10(n.len)+Math.log10(4.40e26/BODY.height));
    return 'your body in Planck units: 1.75 m tall is '+n.len.toExponential(2)+' Planck lengths; one heartbeat (70 a minute) is '+n.beat.toExponential(2)+' Planck times; 70 kg is '+n.mass.toExponential(2)+' Planck masses; 37 °C is '+n.temp.toExponential(2)+' Planck temperatures; light crosses you in exactly as many Planck times as you are Planck lengths tall; on a log scale your height sits '+(pos*100).toFixed(0)+'% of the way from the Planck length to the edge of the observable universe'; }

  // 10 your body's glow: skin at 33 °C radiates in the far infrared
  function band(T,l1,l2){ const B=l=>1/(Math.pow(l,5)*Math.expm1(h*c/(l*kB*T))); const tot=SIG*Math.pow(T,4)/Math.PI/(2*h*c*c); const lo=Math.log(l1), hi=Math.log(l2); const part=simpson(u=>{ const l=Math.exp(u); return B(l)*l; },lo,hi,20000); return part/tot; }
  function checkGlow(T=306.15){ const A=1.8, eps=0.98, Tr=293.15, P=eps*A*SIG*(Math.pow(T,4)-Math.pow(Tr,4)), peak=WB/T, ir=band(T,8e-6,14e-6), vis=band(T,4e-7,7e-7);
    if(!(ir>0.3&&vis<1e-20&&peak>8e-6&&peak<11e-6)) throw Error('the glow is not where a warm body’s should be: peak '+(peak*1e6).toFixed(1)+' µm, thermal-camera band '+(ir*100).toFixed(0)+'%');
    return 'your body’s glow: skin at 33 °C is a black body peaking at '+(peak*1e6).toFixed(2)+' µm; '+(ir*100).toFixed(0)+'% of its light falls in the 8–14 µm band thermal cameras see, and a fraction '+vis.toExponential(0)+' in visible light (you do not glow to the eye); unclothed in a 20 °C room, 1.8 m² of skin loses about '+P.toFixed(0)+' W net by radiation alone (model: emissivity 0.98, no clothes, no air currents)'; }

  // 11 the smallest measurable length: a sharper probe needs more momentum, but more energy curves space and blurs the spot
  function blur(p,grav=true){ return hb/(2*p)+(grav?2*G*p/Math.pow(c,3):0); }
  function checkSmallest(grav=true){ let best=Infinity, bp=0; for(let lp=-12;lp<=12;lp+=0.0005){ const p=Math.pow(10,lp), v=blur(p,grav); if(v<best){ best=v; bp=p; } } const U=units(); if(bp>=Math.pow(10,11.99)) throw Error('no smallest length: the blur keeps shrinking as the probe gets harder (down to '+best.toExponential(1)+' m)');
    if(!(Math.abs(best/(2*U.lP)-1)<1e-4)) throw Error('min '+best);
    return 'the smallest measurable length: to see a spot of size Δx you need momentum ≳ ħ/2Δx, but that much energy curves space by about 2GΔp/c³; adding the two blurs and searching all momenta, the sharpest possible view is '+best.toExponential(4)+' m = 2 Planck lengths, reached at '+(bp*c/e/1e9).toExponential(2)+' GeV (a heuristic argument, not a theorem)'; }

  // 12 a black hole evaporating (Hawking): dM/dt = −ħc⁴ / (15360 π G² M²)
  function life(M0,law='hawking'){ const k=hb*Math.pow(c,4)/(15360*Math.PI*G*G); const rate=M=>law==='hawking'?k/(M*M):k/M; let M=M0, t=0; const n=200000, dM=M0/n; for(let i=0;i<n;i++){ const Mm=M-dM/2; t+=dM/rate(Mm); M-=dM; } return t; }
  function checkEvaporate(law='hawking'){ const Ms=[1e9,1e10,1e11,1e12], T=Ms.map(m=>life(m,law)); const f=fit(Ms.map(Math.log),T.map(Math.log)); const ana=5120*Math.PI*G*G*Math.pow(1e11,3)/(hb*Math.pow(c,4)); if(!(Math.abs(f.b-3)<1e-3)) throw Error('lifetime grows as mass^'+f.b.toFixed(2)+', not mass³');
    if(!(Math.abs(T[2]/ana-1)<1e-4)) throw Error('lifetime');
    const Th=hb*Math.pow(c,3)/(8*Math.PI*G*1e11*kB); return 'a black hole evaporating: losing mass as ħc⁴/(15360πG²M²) (photons only), a 10¹¹ kg hole at '+Th.toExponential(2)+' K lasts '+(T[2]/3.156e16).toFixed(2)+' billion years (formula 5120πG²M³/ħc⁴: '+(ana/3.156e16).toFixed(2)+'), and lifetime grows as mass^'+f.b.toFixed(4)+'; a Planck-mass hole would last about 5120π Planck times, '+(5120*Math.PI*CODATA.tP).toExponential(1)+' s, where the formula itself stops being trustworthy'; }

  // 13 quanta in a box: an electron in a 1 nm box, Schrödinger's equation solved on a grid
  function boxLevels(N=4000,L=1e-9,action=hb,k=5){ const dx=L/(N+1), t=action*action/(2*me*dx*dx); const d=2*t, o=-t; const count=E=>{ let q=d-E, n=q<0?1:0; for(let i=1;i<N;i++){ q=d-E-o*o/(q===0?1e-300:q); if(q<0) n++; } return n; }; const out=[]; for(let j=1;j<=k;j++){ let a=0, b=4*t; for(let it=0;it<200;it++){ const m=(a+b)/2; if(count(m)>=j) b=m; else a=m; } out.push((a+b)/2); } return out; }
  function checkBox(action=hb){ const E=boxLevels(4000,1e-9,action), L=1e-9, an=E.map((_,i)=>Math.pow(i+1,2)*h*h/(8*me*L*L)); const worst=Math.max(...E.map((v,i)=>Math.abs(v/an[i]-1))); if(!(worst<1e-3)) throw Error('the levels miss n²h²/8mL² by up to '+(worst*100).toFixed(1)+'%');
    return 'quanta in a box: Schrödinger’s equation for an electron in a 1 nm box, solved on 4,000 points (eigenvalues by Sturm bisection), allows only the energies '+E.map(v=>(v/e).toFixed(4)).join(', ')+' eV, in the ratios '+E.map(v=>(v/E[0]).toFixed(3)).join(' : ')+' = 1 : 4 : 9 : 16 : 25, matching n²h²/8mL² within '+(worst*100).toFixed(3)+'%; nothing in between'; }

  // 14 quanta shared at random: an Einstein solid; single quanta hop between oscillators, and the exponential share appears by itself
  function solid({N=1000,q=2000,steps=1000000,seed=1,trade=true,keep=false}={}){ const r=lcg(seed), n=new Int32Array(N).fill(q/N); const fr=[];
    if(trade) for(let s=0;s<steps;s++){ const i=Math.floor(r()*N); if(n[i]===0) continue; const j=Math.floor(r()*N); n[i]--; n[j]++; if(keep&&s%8000===0) fr.push(Array.from(n)); }
    const H={}; for(const v of n) H[v]=(H[v]||0)+1; const p=q/(N+q); let tv=0; const mx=Math.max(...n,10); for(let k=0;k<=mx+5;k++){ tv+=Math.abs((H[k]||0)/N-(1-p)*Math.pow(p,k)); } return {tv:tv/2,H,n,fr,p}; }
  function checkShare(blind=false){ const out=[1,2,3].map(s=>[solid({seed:s,trade:!blind}).tv,solid({seed:s,trade:false}).tv]); const mg=Math.max(...out.map(o=>o[0])), mc=Math.min(...out.map(o=>o[1])); if(!(mg<0.06)) throw Error('the share did not settle into the exponential: distance '+mg.toFixed(2)); if(!(mc>0.4)) throw Error('control: oscillators that never trade already matched');
    return 'quanta shared at random: 1,000 oscillators start with 2 quanta each; at every step one quantum hops from a random oscillator to another; in 3 runs the share settles into the exponential (Boltzmann–Planck) law nobody imposed, P(n) = (1 − p)pⁿ with p = 2/3 (distance '+out.map(o=>o[0].toFixed(3)).join(', ')+' out of 1); oscillators that never trade stay all alike (distance '+out.map(o=>o[1].toFixed(2)).join(', ')+'): temperature is what the trading makes'; }

  const CHECKS=[['1','checkUnits'],['2','checkStefan'],['3','checkWien'],['4','checkOscillator'],['5','checkCMB'],['6','checkSun'],['7','checkMeet'],['8','checkPlanck1899'],['9','checkBody'],['10','checkGlow'],['11','checkSmallest'],['12','checkEvaporate'],['13','checkBox']];
  const API={lcg,fit,c,h,hb,G,kB,e,me,SIG,WB,CODATA,simpson,units,checkUnits,X3,checkStefan,wienX,peakLambda,checkWien,oscMC,checkOscillator,checkCMB,checkSun,meet,checkMeet,P1899,units1899,checkPlanck1899,BODY,checkBody,band,checkGlow,blur,checkSmallest,life,checkEvaporate,boxLevels,checkBox,solid,checkShare,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkShare();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=PLANCK_LIB;
