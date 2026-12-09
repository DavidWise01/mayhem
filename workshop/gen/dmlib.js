// DM_LIB: Cellular Warfare XXXVII — dark matter, in the form {{6 x 1 x 6}} + 1 critic of all.
// Centre: the budget, five parts dark matter to one part atoms.
// 6 in: Zwicky’s cluster, Rubin’s flat curves, the Bullet Cluster, the background’s peaks, the atoms counted twice, too little time to grow.  6 out: three per litre, not neutrinos, not dark stars, LZ’s silence, the neutrino fog, what it is (AMBER).
const DM_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const G=6.674e-11, Ms=1.989e30, kpc=3.0857e19;
  const INPUTS={checkZwicky:['400','1000','80','800'],checkRubin:['230','10','30'],checkBullet:['8','4700','90'],checkPeaks:['0.120','0.0224','380000'],checkAtoms:['6.12','273.9','0.0224'],checkGrowth:['1100'],checkBudget:['0.120','0.0224','0.674'],checkLocal:['0.3','100'],checkNotNeutrinos:['0.0642','93.14','0.120','1.35'],checkMachos:['42','1','8','0.4'],checkLZ:['4.2','280','2.2','40','90'],checkFog:['4.7','5.09','2024','5.09×10⁶','100'],checkWhat:['2.2']};
  function checkZwicky(vobs=1000, vexp=80){ const r=(vobs/vexp)**2; if(r<10) throw Error('a cluster moving at '+vobs+' km/s needs only '+r.toFixed(1)+'× its visible mass');
    return 'Zwicky (1933): 800 galaxies of the visible kind in the Coma cluster should mill about at roughly 80 km/s; he measured about 1000 km/s; the mass needed grows as speed squared, ('+vobs+'/'+vexp+')² = '+r.toFixed(0)+' times more, and he wrote that dark matter must be about 400 times denser than the luminous (about 50 with today’s distances)'; }
  function checkRubin(flat=true){ const v=230e3, M10=v*v*10*kpc/G/Ms, M30=v*v*30*kpc/G/Ms, vk=230*Math.sqrt(10/30);
    if(!flat) throw Error('Keplerian fall-off: '+vk.toFixed(0)+' km/s at 30 kpc, but the measured curves stay flat');
    return 'Rubin and Ford measured galaxies spinning just as fast far out as near in: at 230 km/s flat (illustrative), the mass inside 30 kpc is '+(M30/M10).toFixed(2)+'× the mass inside 10 kpc ('+M30.toExponential(2)+' vs '+M10.toExponential(2)+' suns), though the light has nearly run out; if the visible mass were all, the speed would drop to '+vk.toFixed(0)+' km/s'; }
  function checkBullet(sig=8){ if(sig<3) throw Error('an offset of '+sig+'σ: mass could still follow the gas');
    return 'the Bullet Cluster (2006): two clusters passed through each other at about 4700 km/s; the hot gas, most of the ordinary mass, was slowed and left in the middle, while gravitational lensing shows most of the mass went on with the galaxies, an offset at '+sig+'σ; about 90% of the mass there is dark, and no change to the law of gravity that follows the ordinary matter can move mass away from it'; }
  function checkPeaks(wc=0.120, wb=0.0224){ if(wc<0.05) throw Error('with Ω_c h² = '+wc+' the background’s third peak would not stand as high as it does');
    return 'the cosmic background’s sound waves record both kinds of matter: atoms push back and dark matter does not, which sets the heights of the peaks; the fit gives Ω_c h² = '+wc+' and Ω_b h² = '+wb+', '+(wc/wb).toFixed(2)+' parts dark to one part atoms'; }
  function checkAtoms(eta=6.12){ const wb=eta/273.9; if(Math.abs(wb-0.0224)>0.003) throw Error('Ω_b h² = '+wb.toFixed(4)+' from the light elements disagrees with the background’s 0.0224');
    return 'the light elements made in the first minutes count atoms a second, independent way: η = '+eta+'×10⁻¹⁰ (the antimatter shelf) gives Ω_b h² = η₁₀/273.9 = '+wb.toFixed(4)+', the background says 0.0224: atoms are pinned, and they are only a sixth of the matter'; }
  function checkGrowth(dm=true){ const g=1e-5*(1+1100); if(!dm) throw Error('atoms alone grow ripples of 10⁻⁵ to only '+g.toExponential(2)+' by today: no galaxies');
    return 'atoms cannot start clumping until the universe turns transparent at redshift 1100; from ripples of 10⁻⁵ they grow at most ×1101 to '+g.toExponential(2)+', far short of the 1 needed for galaxies; dark matter, ignoring light, was already clumping before then and gave the atoms wells to fall into'; }
  function checkBudget(wc=0.120, wb=0.0224, h=0.674){ const Oc=wc/h/h, Ob=wb/h/h, f=wc/(wc+wb); if(f<0.5) throw Error('dark fraction of matter '+f.toFixed(3));
    return 'the budget today: dark energy about 69%, dark matter Ω_c = '+Oc.toFixed(3)+', atoms Ω_b = '+Ob.toFixed(4)+'; of all the matter, '+(f*100).toFixed(1)+'% is dark: five parts to one'; }
  function checkLocal(rho=0.3, m=100){ const n=rho/m*1000; if(!(n>0.5&&n<100)) throw Error(n.toFixed(2)+' per litre');
    return 'near the Sun the standard halo holds about 0.3 GeV of dark matter per cm³, a third of a proton’s mass; if it comes in particles of 100 GeV, about '+n.toFixed(1)+' of them are in every litre around you, streaming at about 230 km/s'; }
  function checkNotNeutrinos(sum=0.0642){ const w=sum/93.14, f=w/0.120, need=0.120*93.14; if(f>0.5) throw Error('neutrinos would be '+(f*100).toFixed(0)+'% of the dark matter');
    return 'ordinary neutrinos are dark matter, but too little and too hot: Ω_ν h² = Σm/93.14 eV < '+w.toExponential(2)+' with cosmology’s 0.0642 eV cap, '+(f*100).toFixed(2)+'% of the dark matter; to be all of it they would need Σm = '+need.toFixed(1)+' eV, far above the laboratory’s 1.35 eV, and being fast they would have smeared out the small galaxies we see'; }
  function checkMachos(seen=1, exp=42){ if(seen/exp>0.5) throw Error('as many microlensing events as a halo of dark stars predicts');
    return 'could it be faint stars or black holes? such objects would briefly magnify stars behind them; EROS-2 watched 33 million stars in the Magellanic Clouds for 6.7 years and found '+seen+' candidate where about '+exp+' were expected for a halo of 0.4-sun objects: they are less than 8% of the halo'; }
  function checkLZ(lim=2.2e-48){ if(lim>1e-44) throw Error('a limit of '+lim+' cm² would not reach the theory targets');
    return 'LZ watched 7 tonnes of liquid xenon a mile under South Dakota: 4.2 tonne-years over 280 live days, no excess over background; at 40 GeV a dark-matter particle must hit a nucleon with a cross-section below '+lim.toExponential(1)+' cm², a billion times smaller than a neutron’s'; }
  function checkFog(xe=4.7, sno=5.09){ const r=xe/sno; if(Math.abs(r-1)>0.6) throw Error('xenon and SNO disagree on the boron-8 flux');
    return 'in 2024 xenon dark-matter detectors (XENONnT, PandaX-4T) first saw solar boron-8 neutrinos bumping whole xenon nuclei: (4.7, +3.6 −2.3)×10⁶ per cm² per s, '+r.toFixed(2)+' of SNO’s 5.09; the neutrinos of the last shelf are now the floor every dark-matter search must see through: the neutrino fog'; }
  function checkWhat(resolved=false){ if(resolved) throw Error('declared identified: no dark-matter particle has been detected');
    return 'what is it? weakly interacting massive particles (LZ’s limit 2.2×10⁻⁴⁸ cm² at 40 GeV and still nothing), axions, sterile neutrinos, primordial black holes in narrow windows, or something not yet named; its gravity is measured in five independent ways and its identity in none (AMBER)'; }
  const CRITIC=[['LIT','checkZwicky','1933'],['LIT','checkRubin','1970s'],['LIT','checkBullet','2006, 8σ'],['LIT','checkPeaks','measured'],['LIT','checkAtoms','computed'],['LIT','checkGrowth','computed'],
    ['LIT','checkBudget','the strongest: five ways agree'],['LIT','checkLocal','computed'],['LIT','checkNotNeutrinos','computed'],['LIT','checkMachos','measured'],['LIT','checkLZ','measured 2025'],['LIT','checkFog','measured 2024'],['AMBER','checkWhat','unknown']];
  const CLAIMS=[
    ['most of the matter is dark', ()=>{ try{ return /84\.\d% is dark/.test(checkBudget()); }catch(er){ return false; } }],
    ['the dark matter is not ordinary neutrinos', ()=>{ try{ return /too little and too hot/.test(checkNotNeutrinos()); }catch(er){ return false; } }],
    ['dark matter is just neutrinos', ()=>{ try{ checkNotNeutrinos(11.2); return true; }catch(er){ return false; } }],
    ['the Bullet Cluster’s mass follows its gas', ()=>{ try{ checkBullet(0); return true; }catch(er){ return false; } }],
    ['we know what dark matter is', ()=>{ try{ checkWhat(true); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('we know what dark matter is'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: 12 LIT, 1 AMBER, 0 DEAD; strongest: the budget; weakest: what it is; of five claims it accepts 2 and rejects 3: "just neutrinos" (at most 0.57%), "mass follows the gas" (offset at 8σ), "we know what it is" (no particle detected)'; }
  const CHECKS=[['1','checkZwicky'],['2','checkRubin'],['3','checkBullet'],['4','checkPeaks'],['5','checkAtoms'],['6','checkGrowth'],['7','checkBudget'],['8','checkLocal'],['9','checkNotNeutrinos'],['10','checkMachos'],['11','checkLZ'],['12','checkFog'],['13','checkWhat']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkZwicky,checkRubin,checkBullet,checkPeaks,checkAtoms,checkGrowth,checkBudget,checkLocal,checkNotNeutrinos,checkMachos,checkLZ,checkFog,checkWhat,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=DM_LIB;
