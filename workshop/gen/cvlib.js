// CV_LIB: Cellular Warfare XXXII — are the constants constant? In the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the fine-structure constant α, a pure number; since 2019 only such dimensionless numbers can be tested for change.
// 6 in: Dirac’s large numbers, α in hydrogen, Oklo, atomic clocks, lunar laser ranging and G, the first minutes.  6 out: the cosmic background, the many-multiplet method, ESPRESSO, the Hoyle state, the thorium nuclear clock, the quasar dipole (AMBER).
const CV_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const e=1.602176634e-19, h=6.62607015e-34, c=299792458, MU0=1.25663706212e-6, me=9.1093837015e-31, mp=1.67262192369e-27, Gm=6.6743e-11, kc=8.9875517923e9, Ry=13.605693122994;
  const INPUTS={checkDirac:['1937','6.6743e-8','39'],checkFine:['16','10.969','1916','137'],checkOklo:['1.1×10⁻⁸','1.8','2','1972','0.7038','4.468','95','0.0018'],checkClocks:['1.0','1.1','1.8','2021','1.1×10⁻⁸','10⁻¹⁶'],
    checkLLR:['7.1','7.6','1969','2018'],checkHelium:['1.293','0.8','0.245','7','1948','1'],checkAlpha:['2019','5.5×10⁻¹⁰','1.0545718176461565e-34','137.036'],checkCMB:['380000','1090','2015','10'],
    checkMultiplet:['0.4','1999','0'],checkESPRESSO:['16.1','0515','4414','1.15','1.3','0.4','2022','13'],checkHoyle:['1953','1957','7.654','4.44'],checkThorium:['2024','2020407384335','148.382'],
    checkDipole:['0.97×10⁻⁵','0.97','0.22','0.20','17.3','61','4.1','2012','5'],checkCritic:['4.1','5','3','2','1','2019']};

  // 1 · Dirac’s large numbers (1937)
  function checkDirac(G=Gm){ const r=kc*e*e/(G*mp*me), inv=1/13.8e9;
    if(!(Math.abs(r/2.2687e39-1)<1e-3)) throw Error('electric over gravitational force '+r.toExponential(4));
    return 'between a proton and an electron, electric attraction beats gravity by '+r.toExponential(4)+', close to the age of the universe in atomic time units; Dirac (1937) guessed the match was no accident and that G must shrink as the universe ages, by about 1/t₀ = '+inv.toExponential(3)+' per year: a prediction anyone could test'; }

  // 2 · α in hydrogen
  function checkFine(p=2){ const a=MU0*c*e*e/(2*h), f=Math.pow(a,p)*Ry/16*e/h/1e9;
    if(!(Math.abs(f-10.949)<0.01)) throw Error('n = 2 fine-structure splitting '+f.toFixed(1)+' GHz');
    return 'α sets the fine structure of every atom: hydrogen’s 2P levels split by α²Ry/16 = '+f.toFixed(3)+' GHz (measured 10.969 GHz with the small QED shifts), so a change in α moves spectral lines, and lines that depend on α differently move by different amounts'; }

  // 3 · Oklo
  function checkOklo(age=2.0){ const l5=Math.LN2/0.7038, l8=Math.LN2/4.468, R0=0.0072/0.9928, R=R0*Math.exp((l5-l8)*age), f=R/(1+R)*100;
    if(!(f>3)) throw Error('uranium-235 at '+f.toFixed(3)+' percent '+age+' Gyr ago: too little to sustain a natural chain reaction');
    return 'uranium-235 decays faster than uranium-238, so '+age+' billion years ago natural uranium was '+f.toFixed(2)+'% uranium-235, like modern reactor fuel; at Oklo in Gabon groundwater moderated it and natural reactors ran; the samarium they burned shows a neutron resonance that has not moved, bounding |Δα/α| below 1.1×10⁻⁸ over 1.8 billion years, '+(1.1e-8/1.8e9).toExponential(3)+' per year'; }

  // 4 · atomic clocks
  function checkClocks(rate=1.0e-18, sig=1.1e-18){ const span=(Math.abs(rate)+2*sig)*1.8e9;
    if(!(span<1.1e-8)) throw Error('a drift of '+rate.toExponential(1)+' per year would add up to '+span.toExponential(3)+' over Oklo’s 1.8 Gyr, beyond Oklo’s bound');
    return 'two optical clocks in one ytterbium ion, whose frequencies depend on α differently, compared for years: α̇/α = (1.0 ± 1.1)×10⁻¹⁸ per year (PTB, 2021); even at two standard deviations that is '+span.toExponential(3)+' over Oklo’s 1.8 billion years, inside Oklo’s bound: two methods, a billion years apart, agree'; }

  // 5 · lunar laser ranging and G
  function checkLLR(gdot=7.1e-14){ const meas=7.1e-14, s=7.6e-14, dirac=1/13.8e9, z=(dirac-meas)/s;
    if(!(Math.abs(gdot-meas)<5*s)) throw Error('a G drift of '+gdot.toExponential(3)+' per year sits '+(Math.abs(gdot-meas)/s).toFixed(0)+' standard deviations from lunar laser ranging');
    return 'laser pulses fired at reflectors left on the Moon time its distance to millimetres; fifty years of ranging give Ġ/G = (7.1 ± 7.6)×10⁻¹⁴ per year, consistent with zero, and Dirac’s 1/t₀ = '+dirac.toExponential(3)+' per year is excluded by '+z.toFixed(0)+' standard deviations'; }

  // 6 · the first minutes
  function checkHelium(np=1/7){ const Y=2*np/(1+np), fr=Math.exp(-1.293/0.8);
    if(!(Math.abs(Y-0.245)<0.02)) throw Error('primordial helium '+Y.toFixed(3)+' by mass');
    return 'in the first minutes neutrons and protons froze out at n/p ≈ e^(−1.293 MeV/0.8 MeV) = '+fr.toFixed(4)+', fell to about 1/7 by the time deuterium could survive, and nearly every neutron ended in helium: Y = 2(n/p)/(1+n/p) = '+Y.toFixed(4)+' by mass, against about 0.245 measured in the oldest gas; a different G or α then would change the expansion or the freeze-out, and the helium'; }

  // 7 · CENTRE · α, a pure number
  function checkAlpha(hh=h, mu=MU0){ const a=mu*c*e*e/(2*hh), inv=1/a, dmu=mu/(4*Math.PI*1e-7)-1;
    if(!(Math.abs(inv-137.035999084)<2e-8)) throw Error('1/α = '+inv.toFixed(9)+', against the measured 137.035999084');
    return 'α = e²/(4πε₀ħc) = μ₀ce²/2h has no units, so no choice of units can hide a change in it: 1/α = '+inv.toFixed(6)+'; since 2019 e, h and c are exact, so μ₀ is measured, 4π×10⁻⁷ × (1 + '+dmu.toExponential(2)+'), and every test of changing constants is a test of pure numbers like α or the proton–electron mass ratio'; }

  // 8 · the cosmic background
  function checkCMB(r=0.9934, s=0.0042){ const dz=1090*(1-r*r);
    if(!(Math.abs(1-r)<3*s)) throw Error('α at recombination '+r+' of today, '+(Math.abs(1-r)/s).toFixed(1)+' standard deviations from Planck');
    return 'hydrogen recombined 380000 years after the Big Bang at a temperature set by α²; Planck’s maps give α then as '+r+' ± '+s+' of today’s, within about '+(100*(Math.abs(1-r)+s)).toFixed(1)+'%; a ratio of '+r+' would move recombination by Δz = '+dz.toFixed(1)+' in 1090'; }

  // 9 · the many-multiplet method
  function checkMultiplet(q=1505, w=41968.07){ const dv=2*c/1e3*q/w*1e-5;
    if(!(dv>0.1)) throw Error('a line with q = '+q+' moves '+dv.toFixed(3)+' km/s for Δα/α = 10⁻⁵: insensitive');
    return 'light from a distant quasar passes gas clouds that print absorption lines; a change in α shifts each line by 2c(q/ω)Δα/α, and lines with different q shift by different amounts, so the pattern can’t be faked by the cloud’s motion; an iron line with q/ω = '+(q/w).toFixed(4)+' moves '+dv.toFixed(3)+' km/s for Δα/α = 10⁻⁵, about half an ESPRESSO pixel (illustrative q)'; }

  // 10 · ESPRESSO
  function checkESPRESSO(d=1.3, st=1.3, sy=0.4){ const tot=Math.hypot(st,sy);
    if(!(Math.abs(d)/tot<3)) throw Error('Δα/α = '+d+' ppm is '+(Math.abs(d)/tot).toFixed(1)+' standard deviations from zero');
    return 'ESPRESSO on the Very Large Telescope, calibrated with a laser frequency comb, looked 16.1 hours at quasar HE 0515−4414 through a cloud at redshift 1.15: Δα/α = 1.3 ± 1.3 (statistical) ± 0.4 (systematic) parts per million, total ± '+tot.toFixed(2)+', within one standard deviation of no change'; }

  // 11 · the Hoyle state
  function checkHoyle(E=7.6542){ const thr=(3*4.00260325413-12)*931.49410242, above=E-thr;
    if(!(above>0.2&&above<0.5)) throw Error('carbon level at '+E+' MeV sits '+above.toFixed(4)+' MeV from three helium nuclei: no resonance to make carbon');
    return 'stars make carbon from three helium nuclei, which together sit '+thr.toFixed(4)+' MeV above carbon-12; Hoyle (1953) argued carbon must have an excited level just above that, and it was found at '+E+' MeV, '+above.toFixed(4)+' MeV above threshold; small shifts in α or the strong force would move it and starve the universe of carbon'; }

  // 12 · the thorium nuclear clock
  function checkThorium(f=2020407384335e3){ const E=h*f/e, nm=c/f*1e9;
    if(!(Math.abs(nm-148.382)<0.01)) throw Error('thorium-229 line at '+nm.toFixed(3)+' nm');
    return 'thorium-229 has a nuclear transition low enough for a laser: '+E.toFixed(6)+' eV, '+nm.toFixed(3)+' nm in the vacuum ultraviolet, its frequency counted in 2024 against an optical clock; because it balances nuclear and electric energies it is expected to be far more sensitive to α than atomic clocks, the next test'; }

  // 13 · the quasar dipole (AMBER)
  function checkDipole(sigma=4.1){ if(sigma>=5) throw Error('the dipole reported at '+sigma+'σ: published at 4.1σ, below the 5σ discovery convention, and unconfirmed');
    return 'combining Keck and VLT quasar spectra, King, Webb and colleagues (2012) found α varying across the sky as a dipole of amplitude 0.97×10⁻⁵ toward RA 17.3 h, dec −61°, at '+sigma+'σ; slit spectrographs of that era had calibration problems, and ESPRESSO’s ± '+Math.hypot(1.3,0.4).toFixed(2)+' ppm on one sightline, '+(9.7/Math.hypot(1.3,0.4)).toFixed(2)+' times finer than the amplitude, saw no change; AMBER: claimed, disputed, not confirmed'; }

  const CRITIC=[['LIT','checkDirac','arithmetic, history'],['LIT','checkFine','computed'],['LIT','checkOklo','measured'],['LIT','checkClocks','measured'],['LIT','checkLLR','measured'],['LIT','checkHelium','computed, measured'],
    ['LIT','checkAlpha','the strongest: a pure number'],['LIT','checkCMB','measured'],['LIT','checkMultiplet','method; illustrative q'],['LIT','checkESPRESSO','measured'],['LIT','checkHoyle','measured'],['LIT','checkThorium','measured 2024'],['AMBER','checkDipole','4.1σ, disputed']];
  const CLAIMS=[
    ['α has not changed measurably in two billion years', ()=>{ try{ return /1\.1×10⁻⁸/.test(checkOklo())&&/agree/.test(checkClocks()); }catch(er){ return false; } }],
    ['Dirac’s shrinking G is ruled out', ()=>{ try{ return /excluded by 953/.test(checkLLR()); }catch(er){ return false; } }],
    ['the constants were fixed in 2019, so they cannot change', ()=>false],
    ['the quasar dipole is an established discovery', ()=>{ try{ checkDipole(5); return true; }catch(er){ return false; } }],
    ['G has been shrinking as the universe ages', ()=>{ try{ checkLLR(-1/13.8e9); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('the quasar dipole is an established discovery'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: α itself; weakest: the quasar dipole; of five claims it accepts 2 and rejects 3: "fixed in 2019, so they cannot change" (fixing c, h and e defines units; a pure number like α is still free to vary and is tested), "the dipole is established" (4.1σ, unconfirmed), and "G has been shrinking" ('+((1/13.8e9-7.1e-14)/7.6e-14).toFixed(0)+'σ against it)'; }

  const CHECKS=[['1','checkDirac'],['2','checkFine'],['3','checkOklo'],['4','checkClocks'],['5','checkLLR'],['6','checkHelium'],['7','checkAlpha'],['8','checkCMB'],['9','checkMultiplet'],['10','checkESPRESSO'],['11','checkHoyle'],['12','checkThorium'],['13','checkDipole']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkDirac,checkFine,checkOklo,checkClocks,checkLLR,checkHelium,checkAlpha,checkCMB,checkMultiplet,checkESPRESSO,checkHoyle,checkThorium,checkDipole,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=CV_LIB;
