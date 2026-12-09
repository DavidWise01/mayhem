// HY_LIB: Cellular Warfare XXXIV — hydrogen, the most-measured atom, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the Rydberg constant and the proton radius, two unknowns that one line cannot separate.
// 6 in: Balmer, Bohr, reduced mass and deuterium, Dirac, the Lamb shift, the two-photon line.  6 out: muonic hydrogen, the settling, antihydrogen 1S–2S, the 21 cm line, antihydrogen’s hyperfine splitting, the remaining tension (AMBER).
const HY_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const c=299792458, h=6.62607015e-34, e=1.602176634e-19, me=9.1093837015e-31, kB=1.380649e-23, mH=1.6735575e-27, a=1/137.035999166, R=10973731.568160, MP=1836.15267343, MD=3670.48296788;
  const cR=c*R, F12=2466061413187035, red=x=>1/(1+1/x), L1=r=>8171.636+1.5645*r*r;
  const dirac=(n,j,al)=>{ const k=j+0.5, d=k-Math.sqrt(k*k-al*al); return 1/Math.sqrt(1+Math.pow(al/(n-d),2)); };
  const fD=(al=a)=>(dirac(2,.5,al)-dirac(1,.5,al))*me*c*c/h*red(MP);
  const sg=(x,sx,y,sy)=>Math.abs(x-y)/Math.hypot(sx,sy);
  const INPUTS={checkBalmer:['1885','4'],checkBohr:['13.5984','1913','2'],checkIsotope:['0.75','670.994334606','2010','2.5'],checkDirac:['2466061413187035','1928'],checkLamb:['8171.636','1.5645','7/8','2.5','1947'],
    checkTwoPhoton:['300','5.8','2466061413187035','2011','1.3','15','10'],checkTwoUnknowns:['0.8775','0.84087','15','2013'],checkMuonic:['0.84087','0.00039','0.8775','0.0051','2010','2013'],checkSettled:['0.8433','0.0031','0.8533','2026','8','9','10'],
    checkAnti:['2466','2018'],check21cm:['1951','1420405751768'],checkAntiHfs:['2026','1420','7'],checkTension:['0.8584','0.0051','2022','2026'],checkCritic:['15','0.8775','33.3','5','3','2','1']};

  // 1 · Balmer’s red line
  function checkBalmer(up=3){ const nm=1/(R*red(MP)*(1/4-1/(up*up)))*1e9;
    if(!(Math.abs(nm-656.470)<0.01)) throw Error('Balmer line at '+nm.toFixed(3)+' nm: not the red H-alpha');
    return 'Balmer (1885) found hydrogen’s visible lines fit one rule, 1/λ = R(1/2² − 1/n²); for n = 3 it gives '+nm.toFixed(3)+' nm in vacuum, the red H-alpha line that colours glowing nebulae'; }

  // 2 · Bohr
  function checkBohr(Z=1){ const E=Z*Z*h*cR*red(MP)/e;
    if(!(Math.abs(E-13.5983)<0.001)) throw Error('ionisation energy '+E.toFixed(3)+' eV');
    return 'Bohr (1913): the electron sits on orbits of fixed energy −hcR/n²; with the proton’s finite mass (the reduced mass) the ionisation energy is '+E.toFixed(5)+' eV, against 13.5984 eV measured'; }

  // 3 · reduced mass and deuterium
  function checkIsotope(md=MD){ const s=0.75*cR*(red(md)-red(MP))/1e9;
    if(!(Math.abs(s/670.994334606-1)<1e-4)) throw Error('hydrogen–deuterium 1S–2S shift '+s.toFixed(3)+' GHz');
    return 'the heavier deuteron drags the electron less, so deuterium’s 1S–2S line sits higher by 0.75cR∞(μ_D − μ_H) = '+s.toFixed(4)+' GHz on the reduced masses alone, against 670.994334606 GHz measured (2010); the '+((s-670.994334606)*1e3).toFixed(1)+' MHz left over is the deuteron’s size and structure'; }

  // 4 · Dirac
  function checkDirac(al=a){ const f=fD(al), off=(F12-f)/1e9, bohr=(F12-0.75*cR*red(MP))/1e9;
    if(!(Math.abs(off)<10)) throw Error('1S–2S off by '+off.toFixed(2)+' GHz');
    return 'Bohr with the reduced mass misses the measured 1S–2S frequency by '+bohr.toFixed(2)+' GHz; Dirac’s relativistic levels close it to '+off.toFixed(3)+' GHz'; }

  // 5 · the 1S Lamb shift
  function checkLamb(scale=1, r=0.84087){ const L=L1(r)*scale, rest=(F12-(fD()-7/8*L*1e6))/1e6;
    if(!(Math.abs(rest)<100)) throw Error('after the Lamb shift, '+rest.toFixed(1)+' MHz still unexplained');
    return 'quantum electrodynamics lifts the 1S level by about '+L1(r).toFixed(3)+' MHz (the proton’s size contributes '+(1.5645*r*r).toFixed(4)+' MHz of it); taking 7/8 of the 1S shift off Dirac’s line leaves '+rest.toFixed(1)+' MHz, about '+(rest*1e6/F12).toExponential(1)+' of the line, for recoil and higher-order terms'; }

  // 6 · the two-photon line
  function checkTwoPhoton(n=2, v=300){ const nm=c/(F12/n)*1e9, d1=v/c*F12/1e9, d2=v*v/2/c/c*F12/1e3, vth=Math.sqrt(8*kB*5.8/(Math.PI*mH));
    if(!(Math.abs(nm-243.135)<0.01)) throw Error('laser at '+nm.toFixed(3)+' nm');
    return 'two photons at '+nm.toFixed(3)+' nm, fired from opposite sides, drive 1S–2S together: their first-order Doppler shifts ('+d1.toFixed(3)+' GHz at 300 m/s) cancel, leaving the second-order shift, '+d2.toFixed(3)+' kHz; even at 5.8 K hydrogen’s mean speed is '+vth.toFixed(0)+' m/s; Parthey et al. (2011): 2466061413187035 ± 10 Hz, '+(10/F12).toExponential(2)+' relative'; }

  // 7 · CENTRE · two unknowns
  function checkTwoUnknowns(coef=1.5645, unc=10){ const dL=coef*(0.8775**2-0.84087**2), dR=4/3*7/8*dL*1e6, rel=dR/cR, lim=unc/F12;
    if(!(rel/lim>100)) throw Error('the radius would move R∞ by '+rel.toExponential(3)+' relative, not far above the line’s '+lim.toExponential(3));
    return 'one line, two unknowns: every hydrogen frequency depends on the Rydberg constant and on the proton’s size; between the two disputed radii the 1S Lamb shift moves by '+(dL*1e3).toFixed(1)+' kHz, shifting the inferred cR∞ by '+(dR/1e3).toFixed(1)+' kHz, '+rel.toExponential(3)+' relative, '+(rel/lim).toFixed(0)+' times the 1S–2S line’s own uncertainty; so a second line is needed, and the second lines are where the trouble was'; }

  // 8 · muonic hydrogen
  function checkMuonic(oldUnc=0.0051){ const z=sg(0.8775,oldUnc,0.84087,0.00039);
    if(!(z>5)) throw Error('radii '+z.toFixed(2)+'σ apart: no puzzle');
    return 'muonic hydrogen (2010, 2013) gave 0.84087 ± 0.00039 fm; the value from hydrogen spectroscopy and electron scattering was 0.8775 ± 0.0051 fm, '+z.toFixed(2)+' standard deviations away: the proton-radius puzzle'; }

  // 9 · the settling
  function checkSettled(rp=0.8433){ const z=sg(rp,0.0031,0.84087,0.00039);
    if(!(z<2)) throw Error('a 2S–nS radius of '+rp+' fm sits '+z.toFixed(2)+'σ from muonic hydrogen');
    return 'newer electronic-hydrogen measurements moved toward the muonic value; the 2026 2S–nS result, 0.8433 ± 0.0031 fm, sits '+z.toFixed(2)+'σ from muonic hydrogen and agrees with CODATA 2022'; }

  // 10 · antihydrogen 1S–2S
  function checkAnti(diff=0){ const lim=2e-12, abs=lim*F12/1e3;
    if(!(Math.abs(diff)<=lim)) throw Error('an antihydrogen line '+diff.toExponential(1)+' off hydrogen’s exceeds the measured agreement of 2×10⁻¹²');
    return 'antihydrogen, an antiproton with a positron, trapped at CERN, shows the same 1S–2S line as hydrogen to 2 parts in 10¹² (ALPHA, 2018): within '+abs.toFixed(2)+' kHz of 2466 THz, as CPT symmetry requires'; }

  // 11 · the 21 cm line
  function check21cm(f=1420405751.768){ const cm=c/f*100;
    if(!(Math.abs(cm-21.106)<0.01)) throw Error('hyperfine wavelength '+cm.toFixed(3)+' cm');
    return 'the electron’s and proton’s spins flip between aligned and opposed at '+f+' Hz, a wavelength of '+cm.toFixed(3)+' cm; hydrogen masers run on it, and radio telescopes map the galaxy’s cold hydrogen with it'; }

  // 12 · antihydrogen’s hyperfine splitting
  function checkAntiHfs(ppm=4){ const abs=ppm*1e-6*1420405751.768/1e3, gap=ppm*1e-6/7e-13;
    if(!(ppm>=1)) throw Error('antihydrogen hyperfine claimed to '+ppm+' ppm');
    return 'ALPHA measured antihydrogen’s ground-state hyperfine splitting to '+ppm+' parts per million (2026), '+abs.toFixed(2)+' kHz, matching hydrogen’s; hydrogen’s is known to 7 parts in 10¹³, '+gap.toExponential(2)+' times finer: room for antimatter to catch up'; }

  // 13 · the remaining tension (AMBER)
  function checkTension(resolved=false){ const a8=sg(0.8584,0.0051,0.8433,0.0031), m8=sg(0.8584,0.0051,0.84087,0.00039);
    if(resolved) throw Error('declared resolved: the 2S–8D radius still sits '+a8.toFixed(2)+'σ from the 2026 2S–nS value');
    return 'not every line agrees: the 2S–8D measurement (2022) gave 0.8584 ± 0.0051 fm, '+m8.toFixed(2)+'σ from muonic hydrogen and '+a8.toFixed(2)+'σ from the same group’s 2026 2S–nS value; whether the cause is an experimental effect or something in the theory is open (AMBER)'; }

  const CRITIC=[['LIT','checkBalmer','measured 1885'],['LIT','checkBohr','computed'],['LIT','checkIsotope','computed, measured'],['LIT','checkDirac','computed'],['LIT','checkLamb','computed'],['LIT','checkTwoPhoton','measured 2011'],
    ['LIT','checkTwoUnknowns','the strongest: why two lines'],['LIT','checkMuonic','measured'],['LIT','checkSettled','measured 2026'],['LIT','checkAnti','measured 2018'],['LIT','check21cm','measured'],['LIT','checkAntiHfs','measured 2026'],['AMBER','checkTension','2.5σ, open']];
  const CLAIMS=[
    ['hydrogen’s 1S–2S line is known to about 15 digits', ()=>{ try{ return /4\.06e-15/.test(checkTwoPhoton()); }catch(er){ return false; } }],
    ['antihydrogen’s 1S–2S line matches hydrogen’s to parts in 10¹²', ()=>{ try{ return /2 parts in 10¹²/.test(checkAnti()); }catch(er){ return false; } }],
    ['Bohr’s model gets the 1S–2S line right to 15 digits', ()=>{ try{ return Math.abs(F12-0.75*cR*red(MP))/F12<1e-14; }catch(er){ return false; } }],
    ['the proton’s radius is 0.8775 fm, as electron measurements once said', ()=>{ try{ checkSettled(0.8775); return true; }catch(er){ return false; } }],
    ['every hydrogen measurement now agrees', ()=>{ try{ checkTension(true); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('every hydrogen measurement now agrees'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: why one line cannot fix two unknowns; weakest: the 2S–8D tension; of five claims it accepts 2 and rejects 3: "Bohr gets 15 digits" (off by '+((F12-0.75*cR*red(MP))/F12).toExponential(2)+'), "the proton is 0.8775 fm" ('+sg(0.8775,0.0031,0.84087,0.00039).toFixed(1)+'σ from the muonic value at today’s precision), and "every line agrees" (2S–8D, '+sg(0.8584,0.0051,0.8433,0.0031).toFixed(2)+'σ)'; }

  const CHECKS=[['1','checkBalmer'],['2','checkBohr'],['3','checkIsotope'],['4','checkDirac'],['5','checkLamb'],['6','checkTwoPhoton'],['7','checkTwoUnknowns'],['8','checkMuonic'],['9','checkSettled'],['10','checkAnti'],['11','check21cm'],['12','checkAntiHfs'],['13','checkTension']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkBalmer,checkBohr,checkIsotope,checkDirac,checkLamb,checkTwoPhoton,checkTwoUnknowns,checkMuonic,checkSettled,checkAnti,check21cm,checkAntiHfs,checkTension,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HY_LIB;
