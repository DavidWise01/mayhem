// WALKUP_LIB: Cellular Warfare V — walk it up. As written: "walk it up from 0-119.5, 119.5-239.5, 239.5-360".
// Read: the reverse of the last fall (heavy nuclei down to lead): build nuclei UP the mass scale, A = 0 → 360, in three arcs of the circle:
// arc I 0–119.5 (fusion: hydrogen to iron, up to tin), arc II 119.5–239.5 (neutron capture: up to lead and on to plutonium-239), arc III 239.5–360 (superheavy: shells, the island, the edge).
// Arc widths 119.5, 120, 120.5 (flagged: not equal, but they sum to 360). 13 steps with planted faults; the fourteenth: the slow neutron walk from iron ends in the lead–bismuth cycle by itself; a blind colony rejected; the cumulative ledger.
const WALKUP_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const C={aV:15.75,aS:17.8,aC:0.711,aA:23.7,aP:11.18};
  const B=(A,Z,c=C)=>{ const N=A-Z; let b=c.aV*A-c.aS*Math.pow(A,2/3)-c.aC*Z*(Z-1)/Math.pow(A,1/3)-c.aA*(N-Z)*(N-Z)/A; const d=c.aP/Math.sqrt(A); if(Z%2===0&&N%2===0) b+=d; else if(Z%2&&N%2) b-=d; return b; };
  const U=931.494, mH=1.00782503, mHe=4.00260325;
  const bestZ=(A,c=C)=>{ let z=1,v=-1e9; for(let Z=1;Z<A&&Z<200;Z++){ const b=B(A,Z,c); if(b>v){v=b;z=Z;} } return z; };

  // 1 · the three arcs
  const ARCS=[[1,119.5],[119.51,239.5],[239.51,360]]; // 2026-12-07 key: {{ orange braces 1–119.50 }} [[ green boxes 119.51–239.50 ]] (( blue osmosis 239.51–360.00 ))
  function checkArcs(arcs=ARCS){ const w=arcs.map(([a,b])=>+(b-a).toFixed(2)), joins=arcs.slice(1).map((a,i)=>+(a[0]-arcs[i][1]).toFixed(2)), span=+(arcs[2][1]-arcs[0][0]).toFixed(2);
    if(!(arcs[0][0]===1&&arcs[2][1]===360&&joins.every(j=>j===0.01))) throw Error('the arcs start at '+arcs[0][0]+' and join with gaps '+joins.join(', '));
    return 'the walk in three bands, read as mass number A: {{ orange braces 1–119.50 }}, [[ green boxes 119.51–239.50 ]], (( blue osmosis 239.51–360.00 )): widths '+w.join(', ')+', each joined to the next at a 0.01 step (so every value to two decimals belongs to exactly one band), spanning '+span+' from 1 to 360; starting at 1 is right physically, since the lightest nucleus, hydrogen, has A = 1 and nothing has A = 0; band I builds by fusion to iron and on to tin, band II by neutron capture to lead and plutonium-239, band III into the superheavy, where the walk must end'; }

  // 2 · arc I · hydrogen burns to helium
  function checkPP(n=4){ const q=(n*mH-mHe)*U;
    if(!(Math.abs(q-26.73)<0.02)) throw Error(n+' hydrogens to helium releases '+q.toFixed(2)+' MeV');
    return 'arc I, step 1: four hydrogen atoms (1.00782503 u each) weigh more than one helium-4 (4.00260325 u); the difference, '+((n*mH-mHe)).toFixed(6)+' u, is '+q.toFixed(2)+' MeV per helium made: the Sun, 0.7% of its fuel\'s mass turned to light'; }

  // 3 · arc I · three heliums make carbon
  function checkTripleAlpha(n=3){ const q=(n*mHe-12)*U;
    if(!(Math.abs(q-7.275)<0.005)) throw Error(n+' alphas to carbon-12 releases '+q.toFixed(3)+' MeV');
    return 'arc I, step 2: there is no stable nucleus of mass 5 or 8, so the walk jumps: three helium-4 fuse into carbon-12 (mass exactly 12 u by definition), releasing '+q.toFixed(3)+' MeV; it works only because carbon-12 has an excited state just above 7.275 MeV (7.654 MeV, the Hoyle state) that makes the three-body meeting resonate'; }

  // 4 · arc I · the alpha ladder to nickel-56, doubly magic
  function checkLadder(step=4){ const k=(56-12)/step, A=12+k*step, Z=6+k*2;
    if(!(k===11&&A===56&&Z===28)) throw Error('the ladder reaches A = '+A+', Z = '+Z);
    return 'arc I, step 3: from carbon-12, add helium-4 after helium-4 (O-16, Ne-20, Mg-24, Si-28, … ) '+k+' more times and the ladder stops at A = '+A+', Z = '+Z+': nickel-56, 28 protons and 28 neutrons, doubly magic; it then decays twice (β⁺) to iron-56, which is why iron is so common: 14 heliums in all'; }

  // 5 · arc I · the iron wall: the Coulomb barrier
  function checkWall(p=1/3){ const R=1.2*(Math.pow(4,p)+Math.pow(56,p)), E=1.44*2*26/R, kT=8.617e-5*3.5e9/1e6;
    if(!(Math.abs(E-11.5)<0.3)) throw Error('the barrier comes out at '+E.toFixed(1)+' MeV');
    return 'arc I ends at the iron wall: beyond iron, fusion no longer releases energy (the binding peak), and charged particles must climb the Coulomb barrier, 1.44·Z₁Z₂/R MeV with R = 1.2(A₁^⅓ + A₂^⅓) fm: '+E.toFixed(1)+' MeV for helium on iron, '+(E/kT).toFixed(0)+' times the thermal energy even in a 3.5-billion-kelvin core; neutrons carry no charge and feel no wall, so from here the walk goes by neutron capture'; }

  // 6 · arc II · the slow neutron walk (s-process) from iron
  function swalk(mode,r,steps=3000,alphaQ=4){ let A=56,Z=26; const path=[[A,Z,'']]; for(let i=0;i<steps;i++){ const qb=B(A,Z+1)-B(A,Z)+0.782, qa=B(A-4,Z-2)+28.296-B(A,Z); let s;
      if(mode==='sense'){ if(qa>alphaQ) s='α'; else if(qb>0) s='β'; else s='n'; } else s=['α','β','n'][Math.floor(r()*3)];
      if(s==='α'){A-=4;Z-=2;} else if(s==='β') Z++; else A++; path.push([A,Z,s]); if(A>360||Z<1||A<Z) break; } return path; }
  function checkSlow(alphaQ=4){ const p=swalk('sense',lcg(1),3000,alphaQ), tail=p.slice(-60), zs=[...new Set(tail.map(x=>x[1]))].sort((a,b)=>a-b), maxA=Math.max(...p.map(x=>x[0]));
    if(!(zs[0]>=82&&zs[zs.length-1]<=84&&maxA<=212)) throw Error('the slow walk ends cycling through Z = '+zs.join(', ')+' (max A '+maxA+')');
    const cross=[50,82,126].map(n=>{ const q=p.find(x=>x[0]-x[1]===n); return q?q[0]+'/'+q[1]:'-'; });
    return 'arc II, the slow walk (s-process): from iron-56, take a neutron when nothing else pays, beta-decay whenever that releases energy, alpha-decay when that releases more than 4 MeV; with nothing but the liquid drop it climbs the valley through N = 50, 82, 126 (first at A/Z '+cross.join(', ')+'), crosses 119.5, and ends forever cycling through Z = '+zs.join(', ')+', at most A = '+maxA+': lead, bismuth and polonium, where slow capture really ends in stars (Bi-209 + n → Po-210 → α → Pb-206)'; }

  // 7 · arc II · the bottlenecks: abundance peaks at closed neutron shells
  function checkPeaks(peaks=[[88,38,'Sr-88'],[138,56,'Ba-138'],[208,82,'Pb-208']]){ const N=peaks.map(([A,Z])=>A-Z);
    if(N.join()!=='50,82,126') throw Error('the peak nuclei have N = '+N.join(', '));
    return 'a closed neutron shell is hard to add to (few states to capture into), so the slow walk lingers there and the universe piles up at strontium-88, barium-138 and lead-208, with N = '+N.join(', ')+': the three s-process abundance peaks, one in each of the closed shells, two of them on either side of your 119.5'; }

  // 8 · arc II ends at 239.5: plutonium-239
  function checkPu(betas=2){ const A=238+1, Z=92+betas;
    if(!(A===239&&Z===94)) throw Error('uranium-238 + n becomes A = '+A+', Z = '+Z);
    return 'arc II closes at 239.5: uranium-238 takes one neutron (A = 239), then two beta decays, U-239 (23.5 minutes) → Np-239 (2.36 days) → Pu-239, Z = '+Z+': plutonium-239, half-life 24,110 years, the last mass in the second arc'; }

  // 9 · splitting releases energy (the drop's view)
  function checkFission(c=C){ const q=B(141,56,c)+B(92,36,c)-B(236,92,c);
    if(!(q>140&&q<200)) throw Error('fission releases '+q.toFixed(0)+' MeV');
    return 'why the heavy end splits: U-235 + n → U-236 → Ba-141 + Kr-92 + 3n; the liquid drop gives the two fragments '+q.toFixed(0)+' MeV more binding than the uranium (AMBER: measured about 170 MeV to the fragments, 200 in all): the walk up past iron stored energy, and fission spends it'; }

  // 10 · the electrons' table at 119: period 8 begins, then the g-block
  function nextOrbitals(order='madelung'){ const orb=[]; for(let n=1;n<=9;n++) for(let l=0;l<n&&l<=4;l++) orb.push([n,l]); orb.sort(order==='madelung'?((a,b)=>(a[0]+a[1])-(b[0]+b[1])||a[0]-b[0]):((a,b)=>a[0]-b[0]||a[1]-b[1]));
    let z=0; const out=[]; for(const [n,l] of orb){ const s=z+1; z+=2*(2*l+1); if(z>118&&out.length<3) out.push([n+'spdfg'[l],s,z]); } return out; }
  function checkElement119(order='madelung'){ const o=nextOrbitals(order);
    if(!(o[0][0]==='8s'&&o[0][1]===119&&o[1][0]==='5g'&&o[1][1]===121)) throw Error('after 118 comes '+o.map(x=>x[0]).join(', '));
    return 'your first boundary, 119.5, is also the edge of the known table: elements stop at 118; filling by Madelung\'s n + l rule, 119 and 120 open a new row in '+o[0][0]+', and 121 would begin the '+o[1][0]+' orbitals, the first g-block, 18 elements wide (121–138), never seen (AMBER beyond 118: relativity is expected to blur this order)'; }

  // 11 · arc III · the next magic number: the simple model cannot reach it
  function levels(kappa,mu,Nmax){ const L=[]; for(let N=0;N<=Nmax;N++) for(let l=N;l>=0;l-=2) for(const s of [1,-1]){ const j=l+s/2; if(j<0) continue; const ls=s>0?l/2:-(l+1)/2; L.push({d:2*j+1,E:N+1.5-2*kappa*ls-kappa*mu*(l*(l+1)-N*(N+3)/2)}); } return L.sort((a,b)=>a.E-b.E); }
  function gaps(kappa,mu,g,Nmax=9){ const L=levels(kappa,mu,Nmax); let c=0; const out=[]; for(let i=0;i<L.length-1;i++){ c+=L[i].d; if(L[i+1].E-L[i].E>g) out.push(c); } return out; }
  function checkNext(mu=0.35){ const low=gaps(0.0637,mu,0.35).filter(x=>x<=126), hi=gaps(0.0637,mu,0.3).filter(x=>x>126&&x<260);
    if(!(low.join()==='2,8,20,28,50,82,126'&&!hi.includes(184))) throw Error('model gives '+low.join(',')+' then '+hi.join(','));
    return 'arc III needs the next magic number; the same simple shell model that got 2 to 126 right gives '+(hi.length?hi.join(' and '):'no clear gap')+' above 126, not the 184 that fuller models (with a realistic flat-bottomed well) predict for neutrons: the simple model is DEAD past 126, and this page says so instead of bending it'; }

  // 12 · arc III · the island of stability
  function checkIsland(Z=114,N=184){ const A=Z+N, z0=bestZ(A), x=Z*Z/A/(2*C.aS/C.aC);
    if(!(A===298&&A>239.5&&A<360&&Math.abs(z0-Z)<=3)) throw Error('the island sits at A = '+A);
    return 'the predicted island of stability: '+Z+' protons and '+N+' neutrons, A = '+A+', inside arc III; the liquid drop\'s own valley at A = 298 lies at Z = '+z0+', two short, and the drop alone is already '+(x*100).toFixed(0)+'% of the way to splitting by itself: anything living there would be held together by its closed shells, not by the drop (AMBER: predicted, not yet reached)'; }

  // 13 · arc III · the edge at 360
  function fissility(A,c=C){ const z=bestZ(A,c); return z*z/A/(2*c.aS/c.aC); }
  function checkEdge(c=C){ const x360=fissility(360,c); let A1=300; while(fissility(A1,c)<1&&A1<600) A1++;
    if(!(x360>0.9&&x360<1&&A1>360&&A1<420)) throw Error('at 360 the drop is at x = '+x360.toFixed(3)+'; x = 1 at A = '+A1);
    return 'the walk ends at 360: along the valley, the drop\'s fissility x = (Z²/A)/(2a_S/a_C) reaches '+x360.toFixed(3)+' at A = 360 and 1 at about A = '+A1+', where the fission barrier vanishes and a nucleus cannot hold its shape even for an instant; 360 is about where the liquid drop runs out of room (real superheavies fission much earlier unless shells hold them)'; }

  // 14 · the walk itself: from iron, slow capture ends in the lead cycle; blind steps and no-alpha walks do not
  function checkWalk(blind=false){ const ends=[], blinds=[], noas=[]; for(let s=0;s<8;s++){ const p=swalk(blind?'blind':'sense',lcg(10+s),3000); ends.push(p[p.length-1]); const q=swalk('blind',lcg(10+s),3000); blinds.push(q[q.length-1]); const w=swalk('sense',lcg(10+s),3000,1e9); noas.push(w[w.length-1]); }
    const inCycle=e=>e[1]>=82&&e[1]<=84&&e[0]>=200&&e[0]<=212; const a=ends.filter(inCycle).length, b=blinds.filter(inCycle).length, c=noas.filter(inCycle).length, cA=Math.max(...noas.map(e=>e[0]));
    if(!(a===8)) throw Error('only '+a+' of 8 walks end in the lead cycle'); if(!(b===0&&c===0)) throw Error('control');
    return 'the walk up, run: 8 slow walks from iron-56 (neutron when nothing pays, β⁻ when it pays, α above 4 MeV), nothing but the liquid drop: '+a+' of 8 end cycling at lead–bismuth–polonium; walks taking random steps (control) '+b+' of 8; walks never allowed to alpha-decay (second control) '+c+' of 8, running on to A = '+cA+' (the fast r-process path into arc III): the walk up finds its own ceiling, and alpha decay is what makes it'; }

  const CHECKS=[['1','checkArcs'],['2','checkPP'],['3','checkTripleAlpha'],['4','checkLadder'],['5','checkWall'],['6','checkSlow'],['7','checkPeaks'],['8','checkPu'],['9','checkFission'],['10','checkElement119'],['11','checkNext'],['12','checkIsland'],['13','checkEdge']];
  const API={lcg,C,B,bestZ,ARCS,swalk,nextOrbitals,levels,gaps,fissility,checkArcs,checkPP,checkTripleAlpha,checkLadder,checkWall,checkSlow,checkPeaks,checkPu,checkFission,checkElement119,checkNext,checkIsland,checkEdge,checkWalk,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkWalk();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=WALKUP_LIB;
