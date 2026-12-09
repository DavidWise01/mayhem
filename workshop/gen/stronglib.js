// STRONG_LIB: Cellular Warfare XVIII — "next" after the weak force: the strong force, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the proton's mass budget: its three quarks' own masses are under 1% of it; the rest is the energy of confinement.
// 6 in: colour and its consequences (eight gluons, R counts colours, α_s runs down, Λ_QCD, the string between quarks, confinement scale).
// 6 out: what the force builds (the light pion, the deuteron, quark–gluon plasma, the 27 states of three quarks, the Ω⁻ predicted, the top that never binds).
// v0+84: built under numguard (numbers from code, per page) and slugguard. Distinct from the older QCD_LIB shelf.
const STRONG_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const hbc=0.1973269804, hbarGeVs=6.582119569e-25, MZ=91.1876, asZ=0.1179, kB=1.380649e-23, eV=1.602176634e-19;
  const mp=938.27208816, mn=939.56542052, md=1875.61294257, mu=2.16, mdq=4.67, rp=0.8409;
  const INPUTS={checkGluons:[],checkR:[],checkRunning:['0.1179','10','0.18','91.19'],checkLambda:['0.1179','210','330'],checkString:['0.18'],checkScale:['0.8409'],
    checkCentre:['2.16','4.67','938.27','0.8409'],checkPion:['250','92.1','139.6'],checkDeuteron:[],checkPlasma:['155'],checkMultiplets:[],checkOmega:['1232','1384.6','1533.4','1672.45'],checkTop:['1.42','0.2','0.142'],checkCritic:[]};

  // 1 · eight gluons
  function checkGluons(N=3){ const n=N*N-1;
    if(n!==8) throw Error(n+' gluons');
    return 'quarks carry one of '+N+' colours, and the force between them is carried by gluons that themselves carry a colour and an anticolour; of the '+N*N+' combinations one is colourless and does not exist as a gluon, leaving N² − 1 = '+n+': eight gluons, and because they are coloured themselves, gluons pull on each other (unlike photons)'; }

  // 2 · R counts colours
  function checkR(N=3){ const q=[2/3,-1/3,-1/3,2/3,-1/3], R=k=>N*q.slice(0,k).reduce((s,x)=>s+x*x,0);
    if(!(Math.abs(R(3)-2)<1e-12&&Math.abs(R(5)-11/3)<1e-12)) throw Error('R(uds) = '+R(3).toFixed(3));
    return 'at a collider the ratio R = σ(e⁺e⁻ → hadrons)/σ(e⁺e⁻ → μ⁺μ⁻) adds up the squared charges of every quark light enough to make, times the number of colours: with u, d, s it is '+R(3).toFixed(3)+', with c '+R(4).toFixed(3)+', with b '+R(5).toFixed(3)+'; the measured steps match only if there are '+N+' colours'; }

  // 3 · α_s runs down
  function checkRunning(Q=10,nf=5){ const b0=11-2*nf/3, a=asZ/(1+asZ*b0/(4*Math.PI)*Math.log(Q*Q/(MZ*MZ)));
    if(!(Math.abs(a-0.1729)<0.002)) throw Error('α_s('+Q+' GeV) = '+a.toFixed(4));
    return 'gluons pull on each other, and that turns screening into anti-screening: the strong coupling falls as energy rises, α_s(Q) = α_s(M_Z)/(1 + α_s b₀ ln(Q²/M_Z²)/4π) with b₀ = 11 − 2n_f/3 = '+b0.toFixed(3)+'; from 0.1179 at the Z it climbs to '+a.toFixed(3)+' at '+Q+' GeV at one loop (measured near 0.18): asymptotic freedom (Gross, Wilczek, Politzer, 1973)'; }

  // 4 · Λ_QCD
  function checkLambda(nf=5){ const b0=11-2*nf/3, L=MZ*Math.exp(-2*Math.PI/(b0*asZ))*1000;
    if(!(Math.abs(L-87.3)<0.5)) throw Error('Λ = '+L.toFixed(1)+' MeV');
    return 'run the coupling down instead and at one loop it blows up at Λ_QCD = M_Z e^(−2π/(b₀α_s)) = '+L.toFixed(1)+' MeV: below that energy the strong force is too strong for the series to mean anything, and that scale, not any quark mass, sets the size of protons'; }

  // 5 · the string between two quarks
  function checkString(k2=0.18){ const k=k2/hbc, F=k*1e9*eV/1e-15, t=F/9.80665/1000;
    if(!(Math.abs(k-0.912)<0.005)) throw Error('tension '+k.toFixed(3)+' GeV/fm');
    return 'pull two quarks apart and the gluon field between them narrows into a tube with constant tension σ = 0.18 GeV² = '+k.toFixed(3)+' GeV per fermi: a pull of '+(F/1000).toFixed(0)+' kN, about '+t.toFixed(0)+' tonnes, at every distance; stretch it past about a fermi and it is cheaper to make a new quark pair than to stretch further, so the string snaps into two hadrons, never a free quark'; }

  // 6 · the confinement scale
  function checkScale(R=rp){ const E=3*hbc*1000/R;
    if(!(Math.abs(E-704)<2)) throw Error('3ħc/R = '+E.toFixed(0)+' MeV');
    return 'squeeze three quarks into a proton\'s radius ('+R+' fm) and each must carry momentum near ħc/R, about '+(hbc*1000/R).toFixed(0)+' MeV; for three of them that is 3ħc/R = '+E.toFixed(0)+' MeV of motion alone, already most of the proton\'s '+mp.toFixed(0)+' MeV, before counting the gluon field (AMBER: an uncertainty estimate, not a calculation)'; }

  // 7 · CENTRE · the proton's mass budget
  function checkCentre(m1=mu){ const q=2*m1+mdq, f=q/mp*100;
    if(!(Math.abs(f-0.958)<0.01)) throw Error('quark share '+f.toFixed(3)+'%');
    return 'add up what the Higgs gives a proton\'s three quarks, 2 × 2.16 + 4.67 = '+q.toFixed(2)+' MeV, and compare with the proton\'s 938.27 MeV: '+f.toFixed(2)+'%; the other '+(100-f).toFixed(2)+'% is the energy of quarks moving inside a fermi and of the gluon field holding them, mass made of motion and field by E = mc² (lattice calculations reproduce it to about 2%)'; }

  // 8 · the light pion
  function checkPion(cond=250){ const m=Math.sqrt((mu+mdq)*Math.pow(cond,3))/92.1;
    if(!(Math.abs(m-112.2)<0.5)) throw Error('m_π = '+m.toFixed(1)+' MeV');
    return 'if quarks had no mass at all the pion would weigh nothing: it is the ripple of a broken symmetry of the strong force; with the light quarks\' small masses the Gell-Mann–Oakes–Renner relation m_π² f_π² = (m_u + m_d)|⟨q̄q⟩| gives '+m.toFixed(0)+' MeV (with a condensate of (250 MeV)³ and f_π = 92.1 MeV), against 139.6: why the pion is '+(mp/139.6).toFixed(1)+' times lighter than a proton (AMBER: the condensate is uncertain)'; }

  // 9 · the deuteron
  function checkDeuteron(m2=md){ const B=mp+mn-m2;
    if(!(Math.abs(B-2.2246)<0.0002)) throw Error('binding '+B.toFixed(4)+' MeV');
    return 'a proton and a neutron held by the strong force\'s leftover, the deuteron, weighs '+B.toFixed(4)+' MeV less than the two apart: that is its binding energy, '+(B/m2*100).toFixed(2)+'% of its mass, while '+(100*(mp-2*mu-mdq)/mp).toFixed(0)+'% of each proton is field and motion energy: nuclei are loosely held compared with what is inside a nucleon'; }

  // 10 · quark–gluon plasma
  function checkPlasma(T=155){ const K=T*1e6*eV/kB;
    if(!(Math.abs(K/1.7987e12-1)<1e-3)) throw Error('T = '+K.toExponential(3)+' K');
    return 'heat nuclear matter past about '+T+' MeV per particle, '+K.toExponential(2)+' K, and protons and neutrons melt into a soup of free quarks and gluons, the state of the whole universe for its first ten-millionths of a second; made at RHIC (2005) and the LHC, it flows like a nearly perfect liquid'; }

  // 11 · the 27 states of three quarks
  function checkMultiplets(N=3){ const total=N*N*N, sym=N*(N+1)*(N+2)/6, anti=N*(N-1)*(N-2)/6, mixed=(total-sym-anti)/2;
    if(!(total===27&&sym===10&&mixed===8&&anti===1)) throw Error(total+' = '+sym+' + '+mixed+' + '+mixed+' + '+anti);
    return 'three light flavours combined three at a time give '+N+'³ = '+total+' states, splitting by symmetry into '+sym+' + '+mixed+' + '+mixed+' + '+anti+': the decuplet of ten (the Δ, Σ*, Ξ*, Ω), two octets (the proton and neutron sit in one) and a singlet; Gell-Mann\'s eightfold way (1961) sorted the particle zoo this way before quarks were believed'; }

  // 12 · the Ω⁻ predicted
  function checkOmega(steps=1){ const d=[1232,1384.6,1533.4], gaps=[d[1]-d[0],d[2]-d[1]], pred=d[2]+steps*gaps[1], meas=1672.45, off=(pred/meas-1)*100;
    if(!(Math.abs(off)<1)) throw Error('Ω predicted '+pred.toFixed(1)+' MeV');
    return 'the decuplet\'s masses climb in equal steps as strange quarks are added, Δ 1232, Σ* 1384.6, Ξ* 1533.4 MeV, steps of '+gaps.map(x=>x.toFixed(1)).join(' and ')+'; one more step predicts the missing tenth member at '+pred.toFixed(1)+' MeV: the Ω⁻, found in 1964 at 1672.45 MeV ('+off.toFixed(1)+'%), with three strange quarks and exactly the predicted properties'; }

  // 13 · the top quark never binds
  function checkTop(G=1.42){ const tt=hbarGeVs/G, th=hbarGeVs/0.2;
    if(!(Math.abs(th/tt-7.1)<0.1)) throw Error('ratio '+(th/tt).toFixed(2));
    return 'the top quark decays in ħ/Γ_t = '+tt.toExponential(2)+' s (Γ_t = 1.42 GeV), while the strong force needs about ħ/Λ ~ '+th.toExponential(1)+' s (with Λ ~ 0.2 GeV) to bind a quark into a hadron: the top dies '+(th/tt).toFixed(0)+' times too fast to ever be confined, the only quark ever seen bare (AMBER: the binding time is a scale, not a sharp number)'; }

  const CRITIC=[
    ['LIT','checkGluons','group counting'],
    ['LIT','checkR','charge counting, matched by measured steps'],
    ['LIT','checkRunning','one loop, within a few per cent of measurement'],
    ['LIT','checkLambda','one-loop definition, as stated'],
    ['LIT','checkString','from the measured tension'],
    ['AMBER','checkScale','an uncertainty estimate'],
    ['LIT','checkCentre','the strongest page: the 1% is plain arithmetic'],
    ['AMBER','checkPion','the condensate is uncertain'],
    ['LIT','checkDeuteron','mass arithmetic'],
    ['LIT','checkPlasma','conversion of a measured transition'],
    ['LIT','checkMultiplets','counting'],
    ['LIT','checkOmega','a prediction made before discovery'],
    ['AMBER','checkTop','the binding time is a scale']];
  const CLAIMS=[
    ['there are eight gluons', ()=>3*3-1===8],
    ['the Higgs gives a proton\'s quarks about 1% of its mass', ()=>Math.abs((2*mu+mdq)/mp-0.0096)<0.001],
    ['a single quark can be pulled out on its own', ()=>0.18/hbc*2<0.28],
    ['the strong force gets stronger at higher energy', ()=>asZ/(1+asZ*(23/3)/(4*Math.PI)*Math.log(1e6/(MZ*MZ)))>asZ],
    ['a proton is three quarks and nothing else', ()=>(2*mu+mdq)/mp>0.9]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]), e2=0.18/hbc*2;
    if(!(rej.length===3&&rej.includes('a single quark can be pulled out on its own'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the centre (the 1% is arithmetic) and the Ω⁻ predicted before it was found; weakest: the confinement estimate, the pion and the top\'s binding time; of five claims it accepts 2 and rejects 3: "a single quark can be pulled out" (stretching the string 2 fm stores '+e2.toFixed(2)+' GeV, enough to make new quark pairs, so it snaps), "the strong force strengthens at high energy" (page 3: it weakens), and "a proton is just three quarks" (page 7)'; }

  const CHECKS=[['1','checkGluons'],['2','checkR'],['3','checkRunning'],['4','checkLambda'],['5','checkString'],['6','checkScale'],['7','checkCentre'],['8','checkPion'],['9','checkDeuteron'],['10','checkPlasma'],['11','checkMultiplets'],['12','checkOmega'],['13','checkTop']];
  const API={lcg,hbc,MZ,asZ,mp,INPUTS,CRITIC,CLAIMS,checkGluons,checkR,checkRunning,checkLambda,checkString,checkScale,checkCentre,checkPion,checkDeuteron,checkPlasma,checkMultiplets,checkOmega,checkTop,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=STRONG_LIB;
