// DE_LIB: Cellular Warfare XXXVIII — dark energy, in the form {{6 x 1 x 6}} + 1 critic of all.
// Centre: the cosmological constant, 3.49 proton masses per cubic metre, and the speeding-up it causes.
// 6 in: Hubble’s law, the slowing everyone expected, the supernovae, flatness, the standard ruler, the turnover.  6 out: the worst prediction, the age, the Hubble tension, DESI’s drift, the far future, what it is (AMBER).
const DE_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const c=299792.458, Mpc=3.0857e19, Gyr=3.156e16, G=6.674e-11;
  const E=(z,om,ol)=>Math.sqrt(om*(1+z)**3+ol+(1-om-ol)*(1+z)**2);
  function dL(z,om,ol,H0=67.4){ let n=2000,s=0; for(let i=0;i<n;i++){ const zz=(i+.5)/n*z; s+=1/E(zz,om,ol);} s*=z/n; const ok=1-om-ol; let dc=s; if(ok>1e-9) dc=Math.sinh(Math.sqrt(ok)*s)/Math.sqrt(ok); if(ok<-1e-9) dc=Math.sin(Math.sqrt(-ok)*s)/Math.sqrt(-ok); return (1+z)*dc*c/H0; }
  function age(om,ol,H0=67.4){ const Hs=H0/Mpc; let n=100000,s=0; for(let i=0;i<n;i++){ const a=(i+.5)/n; s+=1/(a*Math.sqrt(om/a**3+ol+(1-om-ol)/a**2+9.1e-5/a**4)); } return s/n/Hs/Gyr; }
  const INPUTS={checkHubble:['1929','67.4'],checkSlowing:['1','12'],checkSupernovae:['1998','0.5','25','0.3','100'],checkFlat:['0.315','220','0.685'],checkRuler:['147','14','2025','480'],checkTurnover:['0.315','0.685'],checkConstant:['0.685','0.315'],checkAge:['0.315','0.685'],checkVacuum:['0.685'],checkTension:['73.17','0.86','67.4','0.5','70.39','1.22','1.33','0.70'],checkDESI:['3.1','2.8','4.2','0.785','0.047'],checkFuture:['0.685'],checkWhat:['2.8','4.2']};
  function checkHubble(H0=67.4){ const t=1/(H0/Mpc)/Gyr; if(!(t>5&&t<30)) throw Error('Hubble time '+t.toFixed(2)+' Gyr');
    return 'Hubble (1929): galaxies recede at speeds proportional to their distance, v = H₀d; today H₀ ≈ '+H0+' km/s per megaparsec, and running the expansion backward at that speed gives a Hubble time 1/H₀ = '+t.toFixed(2)+' billion years'; }
  function checkSlowing(om=1){ const q=om/2, t=age(om,0); if(q<=0) throw Error('a matter-only universe with q₀ = '+q+' would not decelerate');
    return 'gravity should slow the expansion: with matter only (Ω_m = 1) the deceleration parameter is q₀ = Ω_m/2 = '+q.toFixed(2)+', and the universe would be only '+t.toFixed(2)+' billion years old, younger than the oldest stars (about 12 billion): an age problem'; }
  function checkSupernovae(om=0.315, ol=0.685){ const a=dL(0.5,om,ol), b=dL(0.5,1,0), d=dL(0.5,0.3,0), f=(b/a)**2, f3=(d/a)**2, dm=5*Math.log10(a/b);
    if(f3>0.9) throw Error('flux ratio '+f3.toFixed(3)+' against an Ω_m = 0.3 universe: the distant supernovae would be only '+((1-f3)*100).toFixed(1)+'% fainter, not about 25%');
    return 'the supernova teams (1998) used exploding white dwarfs as standard candles: at redshift 0.5, today’s accelerating model sends '+(f*100).toFixed(1)+'% of the light a matter-only universe would ('+dm.toFixed(3)+' magnitudes fainter) and '+(f3*100).toFixed(1)+'% of an Ω_m = 0.3 universe with no dark energy; they reported the distant supernovae about 25% fainter than expected: the expansion is speeding up'; }
  function checkFlat(om=0.315, flat=true){ const missing=1-om; if(!flat) throw Error('a first peak away from ℓ ≈ 220 would mean a curved universe');
    return 'the background’s first acoustic peak sits at multipole ℓ ≈ 220, the size that spots have in a flat universe, so the total density is the critical density; matter supplies '+om+', leaving '+missing.toFixed(3)+' to something that is not matter'; }
  function checkRuler(rd=147){ if(rd<50||rd>300) throw Error('a sound horizon of '+rd+' Mpc');
    return 'baryon acoustic oscillations: the early sound waves froze a preferred separation of about '+rd+' megaparsecs between galaxies; measuring that ruler at many distances maps the expansion history; DESI’s second release (2025) used more than 14 million galaxies and quasars'; }
  function checkTurnover(om=0.315, ol=0.685){ const za=Math.cbrt(2*ol/om)-1, ze=Math.cbrt(ol/om)-1; if(!(za>0)) throw Error('no turnover: acceleration never starts');
    return 'matter thins as the universe grows, dark energy (a cosmological constant) does not: the slowing turned to speeding up at redshift '+za.toFixed(3)+', where Ω_m(1+z)³ = 2Ω_Λ, and dark energy overtook matter at redshift '+ze.toFixed(3)+'; we live after both'; }
  function checkConstant(ol=0.685, H0=67.4){ const Hs=H0/Mpc, rc=3*Hs*Hs/(8*Math.PI*G), rl=ol*rc, q=0.315/2-ol;
    if(q>=0) throw Error('q₀ = '+q.toFixed(3)+': not accelerating');
    return 'the cosmological constant: an energy density of '+rl.toExponential(3)+' kg/m³, the mass of '+(rl/1.6726e-27).toFixed(2)+' protons in every cubic metre, the same everywhere and always; it is 68.5% of everything, and it makes q₀ = Ω_m/2 − Ω_Λ = '+q.toFixed(3)+': the expansion speeds up'; }
  function checkVacuum(ol=0.685){ const Hs=67.4/Mpc, rc=3*Hs*Hs/(8*Math.PI*G), rP=(2.998e8)**5/(1.0546e-34*G*G), r=Math.log10(rP/(ol*rc));
    if(r<10) throw Error('the vacuum estimate would be only 10^'+r.toFixed(1)+' too large');
    return 'quantum theory says empty space boils with energy; cut off at the Planck scale, that estimate is '+rP.toExponential(2)+' kg/m³, 10^'+r.toFixed(1)+' times the measured value: the worst prediction in physics, and nobody knows what cancels it'; }
  function checkAge(om=0.315, ol=0.685){ const t=age(om,ol); if(!(t>12.5)) throw Error('age '+t.toFixed(2)+' Gyr: younger than the oldest stars');
    return 'with dark energy the age comes out '+t.toFixed(2)+' billion years, older than the oldest stars; with matter alone it would be '+age(1,0).toFixed(2)+': the acceleration also solved the age problem'; }
  function checkTension(sh=73.17, pl=67.4){ const z=(sh-pl)/Math.hypot(.86,.5), cc=(70.39-pl)/Math.hypot(Math.hypot(1.22,1.33,0.70),.5);
    if(z<3) throw Error('only '+z.toFixed(2)+'σ: no tension');
    return 'the expansion rate today, measured two ways: the local distance ladder (SH0ES, Cepheids and supernovae) gives 73.17 ± 0.86, the background with the standard model gives 67.4 ± 0.5 km/s/Mpc, '+z.toFixed(2)+'σ apart; the CCHP ladder with red giants gives 70.39 (± 1.22 ± 1.33 ± 0.70), '+cc.toFixed(2)+'σ from the background: the Hubble tension is real or a calibration problem, and not settled'; }
  function checkDESI(sig=3.1){ if(sig>=5) throw Error('declared a discovery at '+sig+'σ');
    return 'is dark energy constant? DESI’s 2025 data with the background prefer a dark energy that weakens with time (w₀ > −1, w_a < 0) at '+sig+'σ, and 2.8 to 4.2σ adding supernovae, depending on the sample: suggestive, below the 5σ of a discovery, and disputed'; }
  function checkFuture(ol=0.685){ const t=1/(67.4/Mpc)/Gyr/Math.sqrt(ol); if(!(t>5)) throw Error('e-folding time '+t.toFixed(2)+' Gyr');
    return 'if the constant stays constant, distances eventually grow by a factor e every '+t.toFixed(2)+' billion years; galaxies beyond our local group will slip over the horizon, and astronomers in a hundred billion years will see one lonely galaxy and no evidence of the Big Bang'; }
  function checkWhat(resolved=false){ if(resolved) throw Error('declared known: no theory explains the value, and DESI’s 2.8–4.2σ drift is not settled');
    return 'what is it? Einstein’s constant (but why so small?), a slowly rolling field that weakens over time (DESI’s hint, 2.8–4.2σ), or a sign that gravity itself changes on the largest scales; it is measured to a few percent and explained not at all (AMBER)'; }
  const CRITIC=[['LIT','checkHubble','1929'],['LIT','checkSlowing','computed'],['LIT','checkSupernovae','1998, computed'],['LIT','checkFlat','measured'],['LIT','checkRuler','measured 2025'],['LIT','checkTurnover','computed'],
    ['LIT','checkConstant','the strongest: four ways agree'],['LIT','checkVacuum','computed: the worst mismatch'],['LIT','checkAge','computed'],['LIT','checkTension','measured, unsettled'],['LIT','checkDESI','measured, below 5σ'],['LIT','checkFuture','computed, if constant'],['AMBER','checkWhat','unknown']];
  const CLAIMS=[
    ['the expansion is speeding up', ()=>{ try{ return /speeds up/.test(checkConstant()); }catch(er){ return false; } }],
    ['the universe is about 13.8 billion years old', ()=>{ try{ return /13\.79 billion/.test(checkAge()); }catch(er){ return false; } }],
    ['the expansion is slowing down', ()=>{ try{ checkConstant(0); return true; }catch(er){ return false; } }],
    ['particle physics predicts the measured vacuum energy', ()=>{ try{ checkVacuum(1e122); return true; }catch(er){ return false; } }],
    ['we know what dark energy is', ()=>{ try{ checkWhat(true); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('we know what dark energy is'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: 12 LIT, 1 AMBER, 0 DEAD; strongest: the constant; weakest: what it is; of five claims it accepts 2 and rejects 3: "slowing down" (q₀ = −0.528), "particle physics predicts it" (off by 10^122.9), "we know what it is" (no theory gives the value)'; }
  const CHECKS=[['1','checkHubble'],['2','checkSlowing'],['3','checkSupernovae'],['4','checkFlat'],['5','checkRuler'],['6','checkTurnover'],['7','checkConstant'],['8','checkVacuum'],['9','checkAge'],['10','checkTension'],['11','checkDESI'],['12','checkFuture'],['13','checkWhat']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,dL,age,checkHubble,checkSlowing,checkSupernovae,checkFlat,checkRuler,checkTurnover,checkConstant,checkVacuum,checkAge,checkTension,checkDESI,checkFuture,checkWhat,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=DE_LIB;
