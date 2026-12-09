// DECAY_LIB: Cellular Warfare XX — "next" after the nucleus: radioactivity, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the uranium-238 decay chain to lead-206 — eight alphas and six betas forced by counting, 51.70 MeV released.
// 6 in: how nuclei fall apart (the decay law and the curie, alpha energy, alpha tunnelling, beta endpoint, gamma photons, secular equilibrium).
// 6 out: decay put to work (zircon ages, the Earth's heat, radon, the body's potassium, a plutonium battery, a nuclear clock).
// v0+86: built under numguard (numbers from code, per page; every planted fault must call a check) and slugguard.
const DECAY_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const u=931.49410242, ke2=1.43996448, hc=1239.84198, yr=3.15576e7, NA=6.02214076e23, eV=1.602176634e-19, alpha=1/137.035999, mAlpha=3727.379;
  const lam=h=>Math.LN2/h;
  const M={U238:238.0507884, Th234:234.0436014, He4:4.00260325, Pb206:205.9744653, H3:3.01604928, He3:3.01602932};
  const gamow=(Zd,Ad,Q)=>{ const mu=mAlpha*(Ad*u)/(mAlpha+Ad*u), R=1.2*(Math.cbrt(Ad)+Math.cbrt(4)), V=2*Zd*ke2/R, x=Q/V, eta=2*Zd*alpha/Math.sqrt(2*Q/mu); return {G:4*eta*(Math.acos(Math.sqrt(x))-Math.sqrt(x*(1-x))), V, R}; };
  const INPUTS={checkActivity:['1600','226','3.7×10¹⁰','1','16','1898','1910'],checkAlpha:['238.0507884','234.0436014','4.00260325','4.270','238','234'],checkTunnel:['4.954','4.270','8.954','4.468×10⁹','0.299','1.2','90','82','212','238'],
    checkBeta:['3.01604928','3.01602932','3','18.6'],checkGamma:['1239.84','1.332','1.173','620','60'],checkSecular:['16000','0.1','1600','4.468×10⁹','226','238','1'],
    checkChain:['238','206','92','82','4.00260325','205.9744653','238.0507884','4','2'],checkZircon:['4.4','4.468×10⁹','206','238'],checkHeat:['47.7','20','4.0×10²⁴','238','4.468×10⁹','47'],
    checkRadon:['3.8235','148','4','37','2.5×10²⁵','222'],checkBanana:['1.17×10⁻⁴','140','39.0983','0.0117','1.248×10⁹','40','70'],checkRTG:['87.7','5.593','238','1977','49','2026'],checkThorium:['8.355733','229','2024'],
    checkCritic:['5','3','2','1000','4.270','238']};

  // 1 · the decay law, and the curie
  function checkActivity(hl=1600){ const A=lam(hl*yr)*NA/226.0254;
    if(!(Math.abs(A/3.7e10-1)<0.02)) throw Error('1 g radium: '+A.toExponential(2)+' Bq');
    return 'every unstable nucleus has the same fixed chance of decaying each second, λ = ln2 / half-life, so a sample decays at λN; one gram of radium-226 (half-life 1600 years) gives '+A.toExponential(3)+' decays a second, '+(A/3.7e10*100).toFixed(1)+'% of 3.7×10¹⁰: that gram defined the curie'; }

  // 2 · alpha decay energy
  function checkAlpha(mHe=M.He4){ const dm=M.U238-M.Th234-mHe, Q=dm*u, T=Q*234/238;
    if(!(Math.abs(Q-4.270)<0.005)) throw Error('U-238 alpha Q '+Q.toFixed(3)+' MeV');
    return 'uranium-238 throws out a helium-4 nucleus and becomes thorium-234; the parts weigh '+dm.toFixed(8)+' u less than the parent, so Q = '+Q.toFixed(3)+' MeV (measured 4.270); momentum shares it, the alpha takes 234/238 of it, '+T.toFixed(3)+' MeV, and the thorium recoils with '+((Q-T)*1000).toFixed(0)+' keV'; }

  // 3 · alpha tunnelling: Geiger–Nuttall from the Gamow factor
  function checkTunnel(Q8=8.954){ const a=gamow(90,234,4.270), b=gamow(82,208,Q8), pred=(a.G-b.G)/Math.LN10, act=Math.log10(4.468e9*yr/0.299e-6);
    if(!(Math.abs(pred-act)<1)) throw Error('predicted '+pred.toFixed(1)+' decades, measured '+act.toFixed(1));
    return 'the alpha is trapped behind an electric wall about '+a.V.toFixed(1)+' MeV high at '+a.R.toFixed(1)+' fm, far above its 4.270 MeV, and escapes only by tunnelling; the Gamow factor e^−G with G = '+a.G.toFixed(1)+' for uranium-238 and '+b.G.toFixed(1)+' for polonium-212 (8.954 MeV) predicts half-lives '+pred.toFixed(1)+' powers of ten apart; measured, 4.468×10⁹ years against 0.299 μs: '+act.toFixed(1)+' (Gamow, Gurney and Condon, 1928)'; }

  // 4 · beta decay: the tritium endpoint
  function checkBeta(mH3=M.H3){ const Q=(mH3-M.He3)*u*1000;
    if(!(Math.abs(Q-18.59)<0.05)) throw Error('tritium Q '+Q.toFixed(2)+' keV');
    return 'tritium turns a neutron into a proton, an electron and an antineutrino, becoming helium-3; with atomic masses the electrons cancel, so Q = '+Q.toFixed(2)+' keV; the electron comes out with any energy up to that endpoint, never a fixed one, because the antineutrino takes the rest: the missing energy that made Pauli propose the neutrino (1930); the endpoint shape weighs the neutrino'; }

  // 5 · gamma: a nuclear photon
  function checkGamma(E=1.332){ const fm=hc/E, ratio=620e6/fm;
    if(!(Math.abs(fm-930.8)<1)) throw Error('gamma wavelength '+fm.toFixed(1)+' fm');
    return 'after a beta decay the daughter nucleus is left excited and drops to its ground state by a photon; nickel-60 from cobalt-60 sends out 1.173 and 1.332 MeV gammas; the 1.332 MeV photon has wavelength hc/E = '+fm.toFixed(1)+' fm, '+ratio.toExponential(2)+' times shorter than 620 nm orange light: nuclear levels sit about '+ratio.toExponential(1)+' times further apart than the atomic ones that make visible light'; }

  // 6 · secular equilibrium: radium in uranium ore
  function checkSecular(hlRa=1600){ const g=1e6*hlRa/4.468e9*226/238;
    if(!(Math.abs(g-0.340)<0.005)) throw Error(g.toFixed(3)+' g of radium per tonne');
    return 'in old ore every member of the chain decays as fast as it is made, so each one\'s amount is proportional to its half-life; radium-226 (1600 years) beside uranium-238 (4.468×10⁹) gives '+g.toFixed(3)+' g of radium in a tonne of uranium: why Marie and Pierre Curie had to work through tonnes of pitchblende for a fraction of a gram'; }

  // 7 · CENTRE · the chain to lead
  function checkChain(Aend=206){ const dA=238-Aend; if(dA%4) throw Error('mass drop '+dA+' is not a whole number of alphas'); const na=dA/4, nb=2*na-(92-82), Q=(M.U238-M.Pb206-na*M.He4)*u;
    if(!(na===8&&nb===6&&Math.abs(Q-51.70)<0.05)) throw Error(na+' alphas, '+nb+' betas, '+Q.toFixed(2)+' MeV');
    return 'betas leave the mass number alone and alphas cut it by 4, so uranium-238 to lead-206 needs exactly '+na+' alphas; those would drop the charge by '+(2*na)+', but it only drops 10, so '+nb+' betas push it back: '+(na+nb)+' steps, forced by counting alone; the whole chain releases '+Q.toFixed(2)+' MeV per uranium atom, from the masses at the two ends'; }

  // 8 · zircon: the oldest rock clock
  function checkZircon(hl=4.468e9){ const r=Math.exp(Math.LN2*4.4e9/hl)-1;
    if(!(Math.abs(r-0.979)<0.005)) throw Error('Pb/U '+r.toFixed(3));
    return 'zircon crystals take in uranium but reject lead when they grow, so every lead-206 atom inside was once uranium-238; daughters per parent = e^(λt) − 1; a crystal 4.4 billion years old has '+r.toFixed(3)+' lead-206 atoms for each uranium-238 left: the age of the oldest pieces of Earth (Jack Hills, Australia)'; }

  // 9 · the Earth's radiogenic heat (AMBER: assumed abundance)
  function checkHeat(Qd=47.7){ const N=1000/M.U238*NA, P=lam(4.468e9*yr)*N*Qd*1e6*eV, TW=P*20e-9*4.0e24/1e12;
    if(!(Math.abs(P*1e6-95.0)<1)) throw Error(P*1e6+' μW/kg');
    return 'a kilogram of uranium-238 in equilibrium with its chain keeps 47.7 MeV of each '+((M.U238-M.Pb206-8*M.He4)*u).toFixed(2)+' (the antineutrinos carry the rest out of the planet): '+(lam(4.468e9*yr)*N).toExponential(2)+' decays a second, '+(P*1e6).toFixed(1)+' μW; at about 20 parts per billion in 4.0×10²⁴ kg of mantle and crust that is '+TW.toFixed(1)+' TW, a sixth of the 47 TW the Earth leaks: uranium alone keeps a share of the core and mantle warm (AMBER: the abundance is an estimate)'; }

  // 10 · radon in a basement
  function checkRadon(hl=3.8235){ const Bq=4*37, n=Bq/lam(hl*86400), f=n/2.5e25;
    if(!(Math.abs(n/7.05e7-1)<0.02)) throw Error(n.toExponential(2)+' atoms per m³');
    return 'radon-222 (half-life 3.8235 days) seeps up from uranium in the ground; at the 4 pCi/L action level, 4 × 37 = '+Bq+' decays a second in a cubic metre of air, which takes only N = A/λ = '+n.toExponential(2)+' radon atoms among 2.5×10²⁵ air molecules, '+f.toExponential(1)+' of the air: a decay counter finds atoms a chemist never could'; }

  // 11 · the potassium in you
  function checkBanana(gK=140){ const A=gK/39.0983*NA*1.17e-4*lam(1.248e9*yr);
    if(!(Math.abs(A-4440)<50)) throw Error(A.toFixed(0)+' Bq');
    return 'a 70 kg adult carries about 140 g of potassium, 0.0117% of it potassium-40 (half-life 1.248×10⁹ years): '+A.toFixed(0)+' decays a second inside you, all your life; a banana adds a little of the same'; }

  // 12 · a plutonium battery
  function checkRTG(hl=87.7){ const W=lam(hl*yr)*1000/238.0496*NA*5.593e6*eV, left=Math.pow(0.5,49/hl);
    if(!(Math.abs(W-568)<5)) throw Error(W.toFixed(0)+' W/kg');
    return 'plutonium-238 (half-life 87.7 years, 5.593 MeV alphas) stopped in its own oxide makes '+W.toFixed(0)+' W of heat per kilogram, glowing red; thermocouples turn it to electricity for probes too far from the Sun; Voyager, launched in 1977, still has '+(left*100).toFixed(1)+'% of its fuel\'s heat after 49 years, in 2026'; }

  // 13 · a nuclear clock
  function checkThorium(E=8.355733){ const nm=hc/E;
    if(!(Math.abs(nm-148.38)<0.05)) throw Error(nm.toFixed(2)+' nm');
    return 'thorium-229 has an excited nuclear state only '+E+' eV up, the lowest known, low enough for a laser to reach: its photon has wavelength '+nm.toFixed(2)+' nm, in the vacuum ultraviolet; lasers first drove it in 2024, the start of a clock ticking inside the nucleus, shielded from the stray fields that disturb atomic clocks'; }

  const CRITIC=[
    ['LIT','checkActivity','the curie came out of this number'],
    ['LIT','checkAlpha','measured masses'],
    ['LIT','checkTunnel','the strongest: twenty-four powers of ten from one formula'],
    ['LIT','checkBeta','measured masses'],
    ['LIT','checkGamma','arithmetic'],
    ['LIT','checkSecular','measured half-lives'],
    ['LIT','checkChain','forced by counting'],
    ['LIT','checkZircon','measured half-life'],
    ['AMBER','checkHeat','the mantle\'s uranium is an estimate'],
    ['LIT','checkRadon','arithmetic'],
    ['LIT','checkBanana','measured abundance'],
    ['LIT','checkRTG','measured half-life and energy'],
    ['LIT','checkThorium','measured in 2024']];
  const CLAIMS=[
    ['a person is radioactive', ()=>{ try{ return /decays a second inside you/.test(checkBanana()); }catch(er){ return false; } }],
    ['uranium-238 ends as lead', ()=>{ try{ return /8 alphas/.test(checkChain()); }catch(er){ return false; } }],
    ['heating a sample speeds its decay', ()=>8.617e-5*1000/4.270e6 > 0.01],
    ['an old nucleus is more likely to decay soon', ()=>{ const l=0.3, p0=1-Math.exp(-l), p5=(Math.exp(-5*l)-Math.exp(-6*l))/Math.exp(-5*l); return p5-p0>1e-12; }],
    ['alphas climb over the wall', ()=>4.270 > gamow(90,234,4.270).V]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('alphas climb over the wall'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length, W=gamow(90,234,4.270).V;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: alpha tunnelling, a formula across powers of ten; weakest: the Earth\'s heat, resting on an estimated abundance; of five claims it accepts 2 and rejects 3: "heating speeds decay" (kT at 1000 K is '+(8.617e-5*1000/4.270e6).toExponential(1)+' of an alpha\'s energy), "an old nucleus is due" (the chance of decaying in the next second is the same at any age: decay has no memory), and "alphas climb over the wall" (4.270 MeV against a '+W.toFixed(1)+' MeV wall)'; }

  const CHECKS=[['1','checkActivity'],['2','checkAlpha'],['3','checkTunnel'],['4','checkBeta'],['5','checkGamma'],['6','checkSecular'],['7','checkChain'],['8','checkZircon'],['9','checkHeat'],['10','checkRadon'],['11','checkBanana'],['12','checkRTG'],['13','checkThorium']];
  const API={lcg,gamow,lam,INPUTS,CRITIC,CLAIMS,checkActivity,checkAlpha,checkTunnel,checkBeta,checkGamma,checkSecular,checkChain,checkZircon,checkHeat,checkRadon,checkBanana,checkRTG,checkThorium,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=DECAY_LIB;
