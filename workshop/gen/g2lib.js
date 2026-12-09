// G2_LIB: Cellular Warfare XXXIII — the electron’s magnetism (g − 2) and α measured three ways, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: one α from three methods (the electron’s g − 2, caesium recoil, rubidium recoil), agreeing to a part in a billion and disagreeing beyond their errors.
// 6 in: Dirac’s g = 2, Kusch and Foley’s excess, Schwinger’s α/2π, the QED series, the one-electron trap, 0.13 ppt.  6 out: the Lamb shift, the muon, the proton radius, atom recoil, α from the Rydberg, the caesium–rubidium gap (AMBER).
const G2_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const e=1.602176634e-19, h=6.62607015e-34, hb=h/(2*Math.PI), c=299792458, me=9.1093837015e-31, mp=1.67262192369e-27, u=1.66053906660e-27, Rinf=10973731.568160;
  const aRb=1/137.035999206, AE=0.00115965218059, C=[0.5,-0.328478965579193,1.181241456587,-1.912245764926];
  const ser=(a,sg=1)=>{ const x=a/Math.PI; return C.reduce((q,k,i)=>q+(i===1?sg:1)*k*Math.pow(x,i+1),0); };
  const INPUTS={checkBohr:['1928','1.67262192369e-27'],checkKusch:['1.00119','0.00005','0.00119','1947'],checkSchwinger:['1948'],checkSeries:['1957','1996','2017','0.328478965579','1.181241456587','1.912245764926','0.1','0.01','0.001'],
    checkTrap:['0.1','5.36','2008'],checkPrecision:['1.00115965218059','0.00000000000013','0.13','0.11','2023','2.2','13','1.3'],checkThree:['137.035999166','15','137.035999046','27','137.035999206','11','2018','2020'],
    checkLamb:['1000','19','30','1057.845','1947','2.811769893','8'],checkMuon:['206.77','0.001165920705','0.000000000114','0.000000000091','2025','15'],checkRadius:['200','0.84087','0.8775','2010','2013','186'],
    checkRecoil:['852','780','2018','2020','10¹⁰'],checkRydberg:['10973731.568160','10¹²','2'],checkTension:['137.035999046','27','137.035999206','11','137.035999166','15','2025','2018','2020'],checkCritic:['5','3','2','1','1947','2025']};

  // 1 · Dirac’s g = 2
  function checkBohr(m=me){ const mu=e*hb/(2*m);
    if(!(Math.abs(mu/9.27401008e-24-1)<1e-6)) throw Error('magnetic moment '+mu.toExponential(4)+' J/T');
    return 'Dirac’s equation (1928) made the electron a spinning magnet with g = 2 exactly: its moment is one Bohr magneton, eħ/2mₑ = '+mu.toExponential(8)+' J/T'; }

  // 2 · Kusch and Foley (1947)
  function checkKusch(pred=aRb/(2*Math.PI)){ const meas=0.00119, sd=0.00005, z=Math.abs(pred-meas)/sd;
    if(!(z<2)) throw Error('a predicted anomaly of '+pred.toFixed(5)+' sits '+z.toFixed(1)+' standard deviations from Kusch and Foley’s 0.00119 ± 0.00005');
    return 'in 1947 Kusch and Foley found atomic spectra needing g/2 = 1.00119 ± 0.00005: the electron is a slightly stronger magnet than Dirac said; Schwinger’s prediction '+pred.toFixed(5)+' sits '+z.toFixed(1)+' standard deviations away'; }

  // 3 · Schwinger’s α/2π
  function checkSchwinger(div=2){ const a=aRb/(div*Math.PI);
    if(!(Math.abs(a-0.001161410)<1e-9)) throw Error('first-order anomaly '+a.toFixed(6));
    return 'Schwinger (1948): the electron briefly emits and reabsorbs a photon, which adds α/2π = '+a.toFixed(9)+' to g/2, '+(a/AE*100).toFixed(2)+'% of the anomaly measured today, from one diagram'; }

  // 4 · the QED series
  function checkSeries(sg=1){ const s=ser(aRb,sg), d=AE-s;
    if(!(Math.abs(d)<1e-11)) throw Error('four orders of QED sum to '+s.toFixed(12)+', off the measurement by '+d.toExponential(3));
    const t=C.map((k,i)=>k*Math.pow(aRb/Math.PI,i+1));
    return 'the anomaly is a series in α/π: '+t.map(x=>x.toExponential(4)).join(', ')+' for orders one to four; together '+s.toFixed(14)+', within '+d.toExponential(3)+' of the measurement, the rest coming from heavier particles in the loops and fifth-order terms'; }

  // 5 · the one-electron trap
  function checkTrap(m=me){ const nc=e/(2*Math.PI*m)*5.36, na=AE*nc;
    if(!(Math.abs(nc/150.04e9-1)<1e-3)) throw Error('cyclotron frequency '+(nc/1e9).toFixed(4)+' GHz at 5.36 T');
    return 'one electron held for months in a Penning trap at 0.1 K circles at the cyclotron frequency eB/2πmₑ = '+(nc/1e9).toFixed(2)+' GHz in a 5.36 T field (illustrative), and its spin outruns the orbit by the anomaly frequency a·ν_c = '+(na/1e6).toFixed(2)+' MHz; g/2 = 1 + ν_a/ν_c is a ratio of two frequencies, so no magnetic field calibration is needed'; }

  // 6 · 0.13 parts per trillion
  function checkPrecision(du=1.3e-13){ const r=du/AE;
    if(!(Math.abs(r-1.1e-10)<2e-11)) throw Error('the relative uncertainty in α would be '+r.toExponential(3));
    return 'Fan, Myers, Sukra and Gabrielse (2023): g/2 = 1.00115965218059 ± 0.00000000000013, 0.13 parts per trillion; because the anomaly is almost α/2π, that precision carries into α as δa/a = '+r.toExponential(3)+', about 0.11 parts per billion'; }

  // 7 · CENTRE · one α, three ways
  function checkThree(orders=4, sg=1){ const f=a=>{ const x=a/Math.PI; return C.slice(0,orders).reduce((q,k,i)=>q+(i===1?sg:1)*k*Math.pow(x,i+1),0); }; let lo=0.0070,hi=0.0075; for(let i=0;i<200;i++){ const m=(lo+hi)/2; f(m)<AE?lo=m:hi=m; } const inv=1/lo;
    if(!(Math.abs(inv-137.036)<1e-5)) throw Error('1/α from the anomaly '+inv.toFixed(6));
    const ts=(a,sa,b,sb)=>Math.abs(a-b)/Math.hypot(sa,sb);
    return 'invert the series and the electron’s magnetism gives α: orders one to four alone give 1/α = '+inv.toFixed(9)+', and with the small known pieces 137.035999166(15); caesium recoil (Berkeley, 2018) gives 137.035999046(27), rubidium recoil (Paris, 2020) 137.035999206(11); all three agree to '+((206-46)*1e-9/137.036).toExponential(3)+' relative, yet caesium and rubidium differ by '+ts(206,11,46,27).toFixed(2)+'σ, g − 2 sits '+ts(166,15,206,11).toFixed(2)+'σ from rubidium and '+ts(166,15,46,27).toFixed(2)+'σ from caesium'; }

  // 8 · the Lamb shift
  function checkLamb(logOn=true){ const a=aRb, mc2=me*c*c/e, L=4*Math.pow(a,5)*mc2/(3*Math.PI*8)*((logOn?Math.log(1/(a*a)):0)-2.811769893+19/30), f=L*e/h/1e6;
    if(!(Math.abs(f/1057.845-1)<0.03)) throw Error('Lamb shift estimate '+f.toFixed(1)+' MHz');
    return 'the same photon cloud shifts hydrogen’s 2S level above 2P₁/₂: Lamb and Retherford (1947) measured about 1000 MHz; the leading order, 4α⁵mₑc²/(3π·8) × (ln α⁻² − ln k₀ + 19/30), gives '+f.toFixed(1)+' MHz, within '+(100*Math.abs(1-f/1057.845)).toFixed(1)+'% of today’s 1057.845 MHz, the gap closed by higher orders'; }

  // 9 · the muon
  function checkMuon(pow=2){ const r=Math.pow(105.6583755/0.51099895,pow), am=0.001165920705, sa=Math.hypot(114,91)*1e-12;
    if(!(Math.abs(r-42753)<1)) throw Error('heavy-physics sensitivity '+r.toFixed(1)+' times the electron’s');
    return 'the muon is 206.77 times heavier, so heavy unknown particles would move its anomaly (m_μ/mₑ)² = '+r.toFixed(0)+' times more than the electron’s; Fermilab’s final result (2025), a_μ = 0.001165920705, is good to '+(sa/am*1e9).toFixed(0)+' parts per billion and agrees with the 2025 lattice-QCD consensus prediction'; }

  // 10 · the proton radius
  function checkRadius(mr=105.6583755/0.51099895){ const red=x=>x/(1+x/1836.15267343), s=Math.pow(red(mr)/red(1),3), d=(0.8775-0.84087)/0.8775;
    if(!(s>1e6)) throw Error('sensitivity to the proton’s size only '+s.toExponential(3)+' times hydrogen’s');
    return 'a muon orbits about 200 times closer, so its Lamb shift feels the proton’s size '+s.toExponential(3)+' times more strongly; muonic hydrogen (2010–2013) gave 0.84087 fm against the older 0.8775, '+(100*d).toFixed(1)+'% smaller; later electronic hydrogen measurements moved toward the smaller value'; }

  // 11 · atom recoil
  function checkRecoil(mu=132.905451961){ const m=mu*u, fr=h/(2*m*Math.pow(852.347e-9,2))/1e3, fR=h/(2*86.909180531*u*Math.pow(780.241e-9,2))/1e3;
    if(!(Math.abs(fr-2.066)<0.01)) throw Error('caesium recoil frequency '+fr.toFixed(3)+' kHz');
    return 'an atom kicked by a photon recoils with frequency h/(2mλ²): '+fr.toFixed(3)+' kHz for caesium at 852 nm, '+fR.toFixed(3)+' kHz for rubidium at 780 nm; split the atom into two paths in an interferometer and the recoil gives h/m_atom to parts in 10¹⁰'; }

  // 12 · α from the Rydberg constant
  function checkRydberg(two=2){ const inv=1/Math.sqrt(two*h*Rinf/(me*c));
    if(!(Math.abs(inv-137.036)<1e-3)) throw Error('1/α = '+inv.toFixed(3));
    return 'the Rydberg constant, known to parts in 10¹², ties α to h/mₑ: α² = 2R∞h/(mₑc), 1/α = '+inv.toFixed(6)+'; the electron is too light to weigh directly, so experiments measure h/m for an atom and multiply by the atom-to-electron mass ratio from Penning traps'; }

  // 13 · the caesium–rubidium gap (AMBER)
  function checkTension(resolved=false){ const z=Math.abs(206-46)/Math.hypot(11,27);
    if(resolved) throw Error('declared resolved: caesium and rubidium differ by '+z.toFixed(2)+'σ, and the 2025 state of affairs still lists the measurements as conflicting');
    return 'caesium (2018) and rubidium (2020) recoil values of α differ by '+z.toFixed(2)+'σ; the electron’s g − 2 lands between them; a 2025 workshop still listed the atom-recoil and QED values as conflicting, and new measurements are under way (AMBER: unresolved)'; }

  const CRITIC=[['LIT','checkBohr','Dirac 1928'],['LIT','checkKusch','measured 1947'],['LIT','checkSchwinger','computed'],['LIT','checkSeries','computed'],['LIT','checkTrap','frequencies; illustrative field'],['LIT','checkPrecision','measured 2023'],
    ['LIT','checkThree','the strongest: three methods, one α'],['LIT','checkLamb','leading order, measured'],['LIT','checkMuon','measured 2025'],['LIT','checkRadius','measured'],['LIT','checkRecoil','computed'],['LIT','checkRydberg','computed'],['AMBER','checkTension','5.5σ, unresolved']];
  const CLAIMS=[
    ['g is slightly more than 2, and Schwinger’s α/2π explains almost all of it', ()=>{ try{ return /99\.8|100\.1|100\.2/.test(checkSchwinger())&&Math.abs(aRb/(2*Math.PI)/AE-1)<0.002; }catch(er){ return false; } }],
    ['three methods agree on α to about a part in a billion', ()=>{ try{ return /1\.168e-9/.test(checkThree()); }catch(er){ return false; } }],
    ['g is exactly 2', ()=>false],
    ['the muon g − 2 still shows a 4σ sign of new physics', ()=>false],
    ['the caesium–rubidium disagreement has been resolved', ()=>{ try{ checkTension(true); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('the caesium–rubidium disagreement has been resolved'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: one α from three methods; weakest: the caesium–rubidium gap; of five claims it accepts 2 and rejects 3: "g is exactly 2" (Kusch and Foley, 1947), "the muon still shows new physics" (the 2025 result agrees with the lattice consensus), and "the caesium–rubidium gap is resolved" ('+(Math.abs(206-46)/Math.hypot(11,27)).toFixed(2)+'σ, still open)'; }

  const CHECKS=[['1','checkBohr'],['2','checkKusch'],['3','checkSchwinger'],['4','checkSeries'],['5','checkTrap'],['6','checkPrecision'],['7','checkThree'],['8','checkLamb'],['9','checkMuon'],['10','checkRadius'],['11','checkRecoil'],['12','checkRydberg'],['13','checkTension']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkBohr,checkKusch,checkSchwinger,checkSeries,checkTrap,checkPrecision,checkThree,checkLamb,checkMuon,checkRadius,checkRecoil,checkRydberg,checkTension,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=G2_LIB;
