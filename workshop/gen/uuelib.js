// UUE_LIB: Cellular Warfare VII — element 119, in the new house form "{{ 6 x 1 x 6 }} + 1 critic of all".
// Read: 6 pages leading in (name, place, recipe, barrier, rate, target), 1 at the centre (119 itself: relativity), 6 leading out (detection, 120, period 8, the Dirac limit, fissility, the island); then page 14 is a CRITIC of all 13.
// Flag: "6 x 1 x 6" read as 6 | 1 | 6 = 13 (as a product it would be 36).
// The critic re-proves the 13, stamps each with its strongest objection, and must reject a planted false claim (known-bad input that must make noise); a blind colony rejected; the cumulative ledger.
const UUE_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const ALPHA=1/137.035999, ME=510.99895;
  const C={aS:17.8,aC:0.711};

  // 1 · the name: IUPAC systematic, digit by digit
  const ROOT=['nil','un','bi','tri','quad','pent','hex','sept','oct','enn'];
  function sysName(z,elide=true){ let s=String(z).split('').map(d=>ROOT[+d]).join(''); if(elide){ s=s.replace(/nnn/g,'nn'); } s+='ium'; if(elide) s=s.replace(/iium$/,'ium'); const sym=String(z).split('').map(d=>ROOT[+d][0]).join(''); return [s,sym[0].toUpperCase()+sym.slice(1)]; }
  function checkName(elide=true){ const t=[119,120,118,112].map(z=>sysName(z,elide)), want=['ununennium','unbinilium','ununoctium','ununbium'];
    if(!t.every((x,i)=>x[0]===want[i])) throw Error('names come out '+t.map(x=>x[0]).join(', '));
    return 'the name is built from its digits (IUPAC, 1979): 1-1-9 → un-un-enn + ium = '+t[0][0]+', symbol '+t[0][1]+'; the same rules give '+t[1][0]+' (120) and gave ununoctium (118, now oganesson) and ununbium (112, the "bi" losing its i before -ium, now copernicium): a placeholder until the element is made and confirmed'; }

  // 2 · its place: the first element of row 8
  function lastOrbital(z,order='madelung'){ const orb=[]; for(let n=1;n<=9;n++) for(let l=0;l<n&&l<=4;l++) orb.push([n,l]); orb.sort(order==='madelung'?((a,b)=>(a[0]+a[1])-(b[0]+b[1])||a[0]-b[0]):((a,b)=>a[0]-b[0]||a[1]-b[1])); let c=0; for(const [n,l] of orb){ const cap=2*(2*l+1); if(c+cap>=z) return [n+'spdfg'[l],z-c]; c+=cap; } }
  function checkPlace(order='madelung'){ const [o,k]=lastOrbital(119,order), [o2]=lastOrbital(87,order);
    if(!(o==='8s'&&k===1&&o2==='7s')) throw Error('119 ends in '+o+k);
    return 'filling by the n + l rule, 118 closes 7p and the 119th electron starts a new shell alone: '+o+'¹, the same shape as francium\'s '+o2+'¹ above it, so 119 is the seventh alkali metal (eka-francium), the first element of period 8, and the lightest element not yet made'; }

  // 3 · the recipe: target + beam = 119
  const RECIPES=[['Cm-248',96,248,'V-51',23,51],['Bk-249',97,249,'Ti-50',22,50],['Es-254',99,254,'Ca-48',20,48]];
  function checkRecipe(R=RECIPES){ const z=R.map(r=>r[1]+r[4]), a=R.map(r=>r[2]+r[5]);
    if(!z.every(x=>x===119)) throw Error('the recipes sum to Z = '+z.join(', '));
    return 'fusion recipes that sum to 119: '+R.map((r,i)=>r[0]+' + '+r[3]+' ('+r[1]+' + '+r[4]+', compound A = '+a[i]+')').join('; ')+'; the compound nucleus is hot and must boil off 3 or 4 neutrons to survive, leaving 119 at A ≈ 295–296; the curium + vanadium route is the one running at RIKEN since 2018'; }

  // 4 · the barrier: how hard the beam must hit
  function barrier(z1,a1,z2,a2,extra=2.0,p=1/3){ const R=1.2*(Math.pow(a1,p)+Math.pow(a2,p))+extra; return 1.44*z1*z2/R; }
  function checkBarrier(extra=2.0){ const b=barrier(23,51,96,248,extra), lab=b*(51+248)/248;
    if(!(b>200&&b<250)) throw Error('the barrier comes out at '+b.toFixed(0)+' MeV');
    return 'vanadium (23 protons) and curium (96) repel with 1.44·Z₁Z₂/R MeV; at touching distance (R = 1.2(A₁^⅓ + A₂^⅓) + 2 fm = '+(1.2*(Math.cbrt(51)+Math.cbrt(248))+extra).toFixed(1)+' fm) the barrier is '+b.toFixed(0)+' MeV in the centre-of-mass frame, '+lab.toFixed(0)+' MeV for the beam in the lab (AMBER: a touching-sphere estimate; real barriers spread with the nuclei\'s shapes)'; }

  // 5 · the rate: why nobody has made it
  function checkRate(sigma_fb=10){ const I=6.24e12, n=0.5e-3/248*6.02214e23, rate=I*n*sigma_fb*1e-39, days=1/rate/86400;
    if(!(days>100&&days<200)) throw Error('one atom every '+days.toFixed(0)+' days');
    return 'with a cross-section of '+sigma_fb+' femtobarns (10⁻³⁸ cm²), a beam of 1 particle-microampere (6.24×10¹² ions/s) on 0.5 mg/cm² of curium ('+n.toExponential(2)+' atoms/cm²) makes one atom of 119 every '+days.toFixed(0)+' days of beam: about two a year, if everything works (AMBER: the cross-section is predicted, below about 10 fb)'; }

  // 6 · the target fades: berkelium-249
  function checkTarget(half=327.2){ const left=Math.pow(2,-365/half);
    if(!(Math.abs(left-0.461)<0.005)) throw Error('after a year '+(left*100).toFixed(1)+'% of the target is left');
    return 'the berkelium-249 route has a clock running against it: half-life '+half+' days, so after a year of beam only '+(left*100).toFixed(1)+'% of the target is still berkelium (the rest has become californium, element 98, which with titanium-50 makes 120 instead: one target, two searches)'; }

  // 7 · CENTRE · 119 itself: relativity squeezes its electrons
  function gamma1s(Z){ const x=Z*ALPHA; return 1/Math.sqrt(1-x*x); }
  function checkRelativity(rel=true){ const g119=rel?gamma1s(119):1, gFr=rel?gamma1s(87):1, gCs=rel?gamma1s(55):1;
    if(!(Math.abs(g119-2.017)<0.01&&gFr>1.29)) throw Error('γ for 119 comes out '+g119.toFixed(3));
    return 'the centre: in a 119-proton atom the innermost electron moves at about Zα = '+(119*ALPHA).toFixed(3)+' of light speed, so its mass grows by γ = '+g119.toFixed(2)+' (francium '+gFr.toFixed(2)+', caesium '+gCs.toFixed(2)+'), its orbit shrinks by about half, and every s-orbital out to 8s is pulled in with it; that is why the alkali trend already reverses at francium (ionisation 4.07 eV, above caesium\'s 3.89, measured) and why 119 is predicted to hold its outer electron harder still (about 4.8 eV, AMBER): heavier, but less reactive'; }

  // 8 · detection: the alpha chain into known land
  function checkChain(alphaZ=2){ const ch=[]; let A=295,Z=119; for(let i=0;i<5;i++){ ch.push([A,Z]); A-=4; Z-=alphaZ; } ch.push([A,Z]);
    if(!(ch.map(c=>c[1]).join()==='119,117,115,113,111,109')) throw Error('the chain runs Z '+ch.map(c=>c[1]).join(','));
    return 'one atom is seen by its descendants: ²⁹⁵119 → α → ²⁹¹Ts → α → ²⁸⁷Mc → α → ²⁸³Nh → α → ²⁷⁹Rg → α → ²⁷⁵Mt, each step −4 in mass and −2 in charge, timed in microseconds to seconds; when the chain lands on nuclei already known (moscovium-287, nihonium-283), the parent is proved'; }

  // 9 · element 120: one more proton
  function checkNext120(R=[['Cf-249',98,'Ti-50',22],['Cm-248',96,'Cr-54',24]]){ const z=R.map(r=>r[1]+r[3]), [o,k]=lastOrbital(120);
    if(!(z.every(x=>x===120)&&o==='8s'&&k===2)) throw Error('120 recipes sum to '+z.join(','));
    return 'past the centre, 120 (unbinilium) adds the second 8s electron, '+o+'², an alkaline-earth metal under radium; its recipes '+R.map(r=>r[0]+' + '+r[2]).join(' and ')+' also sum to 120, and Berkeley\'s titanium-50 beam was tuned for it after making livermorium with a titanium beam in 2024'; }

  // 10 · period 8: fifty elements and the first g-block
  function checkPeriod8(gl=4){ const orb=[['8s',0],['5g',gl],['6f',3],['7d',2],['8p',1]], n=orb.reduce((s,[,l])=>s+2*(2*l+1),0), g=2*(2*gl+1);
    if(!(n===50&&g===18)) throw Error('period 8 holds '+n);
    return 'period 8 by the n + l rule: 8s (2) + 5g ('+g+', the first g-block, never seen) + 6f (14) + 7d (10) + 8p (6) = '+n+' elements, 119 to 168; relativity is expected to scramble this order past 120 (AMBER), so nobody yet knows what the bottom of the table looks like'; }

  // 11 · the Dirac limit: 1s binding, and where the formula breaks
  function checkDirac(rel=true){ const x=119*ALPHA, Eb=rel?ME*(1-Math.sqrt(1-x*x)):13.6057e-3*119*119;
    if(!(Math.abs(Eb-257.6)<1)) throw Error('the 1s electron of 119 is bound by '+Eb.toFixed(1)+' keV');
    return 'the innermost electron of 119 is bound by mc²(1 − √(1 − (Zα)²)) = '+Eb.toFixed(1)+' keV (Dirac), a third more than the non-relativistic '+(13.6057e-3*119*119).toFixed(1)+' keV; the square root turns imaginary at Z = 1/α = 137.036, and with a finite nucleus the 1s level dives into the sea of negative energy near Z ≈ 173: the electrons\' own end of the table'; }

  // 12 · fissility: held by shells alone
  function checkFissility(aC=C.aC){ const x=119*119/295/(2*C.aS/aC);
    if(!(Math.abs(x-0.959)<0.005)) throw Error('fissility '+x.toFixed(3));
    return 'as a liquid drop, ²⁹⁵119 sits at x = (Z²/A)/(2a_S/a_C) = '+x.toFixed(3)+': 96% of the way to having no fission barrier at all; whatever lets it live microseconds or more is its closed shells, not the drop'; }

  // 13 · how far from the island
  function checkIsland(N=176){ const short=184-N;
    if(!(short===8)) throw Error('119 at N = '+N+' is '+short+' short');
    return 'the reachable isotope ²⁹⁵119 has '+N+' neutrons, the same as oganesson-294, the heaviest nucleus ever made; the island of stability is predicted at 184, so 119 lands '+short+' neutrons short: every fusion recipe with today\'s stable beams and targets is too neutron-poor to reach the island'; }

  // 14 · THE CRITIC OF ALL
  const CRITIC=[
    ['LIT','checkName','solid but trivial: a naming convention, not physics; the page earns its place only as the doorway'],
    ['LIT','checkPlace','the n + l rule is a rule of thumb; it holds for 119 and 120 in full relativistic calculations, but the page should say it starts to fail at 121'],
    ['LIT','checkRecipe','arithmetic only; it says nothing about which recipe works, and the 3–4 neutron loss is asserted, not computed'],
    ['AMBER','checkBarrier','a touching-sphere estimate with a hand-set 2 fm; real barriers have a distribution: the number is order-of-magnitude, as stamped'],
    ['AMBER','checkRate','the strongest page and the weakest number: everything rests on a predicted cross-section; at 1 fb the wait is 4 years per atom'],
    ['LIT','checkTarget','clean; the half-life is measured'],
    ['AMBER','checkRelativity','γ for the 1s electron is exact (Dirac), but carrying it out to the 8s electron is qualitative; the 4.8 eV is someone else\'s calculation, labelled as predicted, as it should be'],
    ['LIT','checkChain','correct bookkeeping, but ²⁹¹Ts itself has never been seen, so the chain only lands in known land at moscovium'],
    ['LIT','checkNext120','arithmetic plus a reported 2024 result; the second half depends on a source, not a computation'],
    ['AMBER','checkPeriod8','the count of 50 is exact for the n + l rule; the page is honest that nature probably does not follow it there'],
    ['LIT','checkDirac','exact for a point nucleus; the 173 figure needs a finite nucleus and is quoted, not computed'],
    ['LIT','checkFissility','uses the same liquid drop as every earlier batch; consistent, and consistently crude'],
    ['LIT','checkIsland','simple subtraction that makes the real point: no current recipe can reach N = 184']];
  const CLAIMS=[
    ['119 starts period 8 in the 8s orbital', ()=>lastOrbital(119)[0]==='8s'],
    ['119 has been made', ()=>false],
    ['119 is a noble gas', ()=>lastOrbital(119)[0].endsWith('p')&&lastOrbital(119)[1]===6],
    ['the 1s electron of 119 is bound more tightly than Bohr\'s formula says', ()=>ME*(1-Math.sqrt(1-Math.pow(119*ALPHA,2)))>13.6057e-3*119*119],
    ['²⁹⁵119 is a doubly magic nucleus', ()=>[2,8,20,28,50,82,126].includes(119)&&[2,8,20,28,50,82,126].includes(176)]];
  function checkCritic(test=true){ const verdict=CLAIMS.map(([t,f])=>[t,test?!!f():true]); const rejected=verdict.filter(v=>!v[1]).map(v=>v[0]);
    if(!(rejected.length===3&&rejected.includes('119 is a noble gas')&&rejected.includes('119 has been made'))) throw Error('the critic passed '+(5-rejected.length)+' of 5 claims, including a false one');
    const amber=CRITIC.filter(c=>c[0]==='AMBER').length;
    return 'the critic re-proves all 13, then stamps them: '+(13-amber)+' LIT, '+amber+' AMBER, 0 DEAD; the weakest link is page 5 (everything rests on a predicted cross-section) and the strongest is page 11 (exact Dirac arithmetic); given five claims to judge, it accepts the 2 the pages prove and rejects 3: "119 has been made" (no confirmed atom), "119 is a noble gas" (it ends in 8s¹, not a full p shell) and "²⁹⁵119 is doubly magic" (neither 119 nor 176 is magic)'; }

  const CHECKS=[['1','checkName'],['2','checkPlace'],['3','checkRecipe'],['4','checkBarrier'],['5','checkRate'],['6','checkTarget'],['7','checkRelativity'],['8','checkChain'],['9','checkNext120'],['10','checkPeriod8'],['11','checkDirac'],['12','checkFissility'],['13','checkIsland']];
  const API={lcg,sysName,lastOrbital,barrier,gamma1s,CRITIC,CLAIMS,checkName,checkPlace,checkRecipe,checkBarrier,checkRate,checkTarget,checkRelativity,checkChain,checkNext120,checkPeriod8,checkDirac,checkFissility,checkIsland,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=UUE_LIB;
