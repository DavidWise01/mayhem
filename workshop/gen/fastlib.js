// FAST_LIB: Cellular Warfare VI — the fast walk (r-process). "next" after v0+70, which ended at slot 360.1: "add the fast neutron walk as its own climb to the edge".
// The slow walk stops at lead–bismuth; only a flood of neutrons, captured faster than anything can decay, reaches thorium, uranium, gold and the third arc.
// 13 laws of the flood with planted faults; the fourteenth: a neutron flood carries iron to uranium, the slow walk with the same neutrons and a blind walk do not; a blind colony rejected; the cumulative ledger.
const FAST_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const C={aV:15.75,aS:17.8,aC:0.711,aA:23.7,aP:11.18};
  const B=(A,Z,c=C)=>{ const N=A-Z; let b=c.aV*A-c.aS*Math.pow(A,2/3)-c.aC*Z*(Z-1)/Math.pow(A,1/3)-c.aA*(N-Z)*(N-Z)/A; const d=c.aP/Math.sqrt(A); if(Z%2===0&&N%2===0) b+=d; else if(Z%2&&N%2) b-=d; return b; };
  const Sn=(A,Z)=>B(A,Z)-B(A-1,Z);
  const bestZ=(A)=>{ let z=1,v=-1e9; for(let Z=1;Z<A&&Z<200;Z++){ const b=B(A,Z); if(b>v){v=b;z=Z;} } return z; };
  const L238=Math.LN2/4.468e9, L235=Math.LN2/7.04e8, L232=Math.LN2/1.405e10;

  // the fast walk: capture while the next neutron is bound by more than snMin, else beta; then freeze-out (beta at fixed A to the valley)
  function rwalk(flood,snMin=2,A0=56,Z0=26){ let A=A0,Z=Z0,used=0; const path=[[A,Z,'']]; while(used<flood){ if(Sn(A+1,Z)>snMin){ A++; used++; path.push([A,Z,'n']); } else { Z++; path.push([A,Z,'β']); } }
    const top=path.length-1; while(B(A,Z+1)-B(A,Z)+0.782>0){ Z++; path.push([A,Z,'f']); } return {A,Z,path,top}; }
  function swalk(flood,A0=56,Z0=26){ let A=A0,Z=Z0,used=0; const path=[[A,Z]]; let guard=0; while(used<flood&&guard++<5000){ const qb=B(A,Z+1)-B(A,Z)+0.782, qa=B(A-4,Z-2)+28.296-B(A,Z); if(qa>4){A-=4;Z-=2;} else if(qb>0) Z++; else { A++; used++; } path.push([A,Z]); } return {A,Z,path}; }
  function bwalk(flood,r,A0=56,Z0=26){ let A=A0,Z=Z0,used=0,g=0; const path=[[A,Z]]; while(used<flood&&g++<5000){ const u=r(); if(u<1/3){ A++; used++; } else if(u<2/3) Z++; else if(A>8&&Z>2){ A-=4; Z-=2; } path.push([A,Z]); } while(B(A,Z+1)-B(A,Z)+0.782>0){ Z++; path.push([A,Z]); } while(Z>1&&B(A,Z-1)-B(A,Z)-0.782>0){ Z--; path.push([A,Z]); } return {A,Z,path}; }

  // 1 · the free neutron cannot wait
  function checkNeutron(mn=1.00866491595){ const q=(mn-1.007276466621-0.000548579909)*931.494, tau=879.4, half=tau*Math.LN2;
    if(!(Math.abs(q-0.782)<0.002)) throw Error('a free neutron decays with '+q.toFixed(3)+' MeV');
    return 'a free neutron outweighs a proton plus an electron, so it decays (Q = '+q.toFixed(3)+' MeV) with a mean life of '+tau+' s (half-life '+(half/60).toFixed(1)+' minutes): a neutron flood must be used within minutes, so the fast walk happens in seconds, in an explosion'; }

  // 2 · the drip line: how many neutrons a nucleus can hold
  function drip(Z,c=C){ let N=Z; while(B(Z+N+1,Z,c)-B(Z+N,Z,c)>0&&N<400) N++; return N; }
  function checkDrip(aA=C.aA){ const c=Object.assign({},C,{aA}), d=[26,50,82].map(z=>drip(z,c));
    if(!(d[0]===48&&d[1]===102&&d[2]===176)) throw Error('the drip lines come out at N = '+d.join(', '));
    return 'keep adding neutrons and one finally won\'t stick (separation energy below 0): in the liquid drop, iron holds up to N = '+d[0]+', tin to '+d[1]+', lead to '+d[2]+', about twice their stable neutron counts (AMBER: the drop is crude at the drip line; real limits are still being measured)'; }

  // 3 · the race: capture against decay
  function checkRace(sv=3e-17){ const tb=0.1, nR=1e20, nS=1e8, perBetaR=nR*sv*tb, tS=1/(nS*sv)/3.156e7;
    if(!(perBetaR>100&&perBetaR<1e4&&tS>1&&tS<100)) throw Error('captures per beta '+perBetaR.toExponential(1)+', slow gap '+tS.toFixed(1)+' y');
    return 'who wins the race: with σv ≈ 3×10⁻¹⁷ cm³/s, a flood of 10²⁰ neutrons per cm³ gives '+perBetaR.toFixed(0)+' captures in the 0.1 s a neutron-rich nucleus takes to beta-decay (fast walk); the slow walk\'s 10⁸ per cm³ gives one capture every '+tS.toFixed(0)+' years, so everything unstable decays first'; }

  // 4 · how many neutrons to reach uranium
  function checkFlood(flood=180){ const w=rwalk(flood);
    if(!(w.Z===92&&w.A===236)) throw Error(flood+' neutrons carry iron to A = '+w.A+', Z = '+w.Z);
    return 'flood one iron-56 with '+flood+' neutrons, capturing while the next is bound by more than 2 MeV and beta-decaying when not; when the flood stops, the nucleus decays at fixed mass back to the valley and lands on A = '+w.A+', Z = '+w.Z+': uranium; 150 neutrons would stop at lead, 250 overshoot into the superheavy'; }

  // 5 · how far from the valley the fast walk runs
  function checkExcess(snMin=2){ const w=rwalk(180,snMin), ex=Math.max(...w.path.slice(0,w.top+1).map(p=>p[0]-2*p[1])), top=w.path[w.top], valley=top[0]-2*bestZ(top[0]);
    if(!(ex===72&&ex>valley+10)) throw Error('the walk runs '+ex+' neutrons past N = Z');
    return 'the fast walk hugs the edge: at its most neutron-rich it carries '+ex+' more neutrons than protons (N − Z), against '+valley+' for a stable nucleus of the same mass ('+top[0]+'): nuclei no lab has made, living milliseconds'; }

  // 6 · freeze-out: the flood stops, everything decays at fixed mass
  function checkFreeze(M=[130,195,197]){ const z=M.map(a=>bestZ(a));
    if(!(z[0]===54&&z[1]===78&&z[2]===79)) throw Error('the valley at A 130/195/197 is Z '+z.join('/'));
    return 'when the flood stops, each nucleus beta-decays at constant mass to the valley floor: mass 130 lands on Z = '+z[0]+' (xenon), 195 on '+z[1]+' (platinum-195), 197 on '+z[2]+' (gold-197, the only stable gold): the r-process peaks at 130 and 195 become xenon, tellurium, platinum and gold'; }

  // 7 · thorium and uranium exist only because of the fast walk
  function checkOnlyFast(flood=180){ const s=swalk(flood), f=rwalk(flood);
    if(!(Math.max(...s.path.map(p=>p[1]))<=84&&f.Z>=90)) throw Error('with '+flood+' neutrons: slow walk to Z '+Math.max(...s.path.map(p=>p[1]))+', fast walk to Z '+f.Z);
    return 'give the slow walk the same 180 neutrons: it never passes Z = '+Math.max(...s.path.map(p=>p[1]))+' (polonium) and keeps circling at lead; the fast walk ends at Z = '+f.Z+': every atom of thorium and uranium on Earth was made fast'; }

  // 8 · uranium clocks: the share of uranium-235 when the Earth formed
  function checkU235(l235=L235){ const r=0.007252*Math.exp((l235-L238)*4.567e9), f=r/(1+r);
    if(!(Math.abs(f-0.243)<0.003)) throw Error('U-235 was '+(f*100).toFixed(1)+'% at Earth\'s birth');
    return 'uranium-235 (half-life 704 million years) dies faster than uranium-238 (4.47 billion), so today\'s 0.72% was larger in the past: 4.567 billion years ago, when the Earth formed, it was '+(f*100).toFixed(1)+'% of all uranium'; }

  // 9 · Oklo: a natural reactor two billion years ago
  function checkOklo(t=2.0e9){ const r=0.007252*Math.exp((L235-L238)*t), f=r/(1+r);
    if(!(Math.abs(f-0.0365)<0.002)) throw Error('2 billion years ago U-235 was '+(f*100).toFixed(2)+'%');
    return 'two billion years ago uranium was '+(f*100).toFixed(2)+'% uranium-235, the enrichment of a modern power reactor; in Gabon, groundwater slowed neutrons in a uranium seam and it ran as a natural fission reactor (Oklo, found 1972 by its missing U-235)'; }

  // 10 · what's left: half the uranium, most of the thorium
  function checkLeft(h238=4.468){ const u=Math.pow(2,-4.567/h238), th=Math.pow(2,-4.567/14.05), u5=Math.pow(2,-4.567/0.704);
    if(!(Math.abs(u-0.49)<0.01&&Math.abs(th-0.798)<0.005)) throw Error('left: U-238 '+(u*100).toFixed(0)+'%');
    return 'of the fast walk\'s gift to the young Earth, '+(th*100).toFixed(0)+'% of the thorium-232 remains (half-life 14.05 billion years, longer than the universe has existed), '+(u*100).toFixed(0)+'% of the uranium-238 (its half-life is almost exactly the Earth\'s age) and '+(u5*100).toFixed(1)+'% of the uranium-235'; }

  // 11 · overshoot: the flood that reaches the island, and fission recycling
  function checkOvershoot(flood=250){ const w=rwalk(flood), x=w.Z*w.Z/w.A/(2*C.aS/C.aC);
    if(!(w.Z>=110&&x>0.8)) throw Error(flood+' neutrons reach Z '+w.Z);
    return 'with '+flood+' neutrons the fast walk overshoots to A = '+w.A+', Z = '+w.Z+', beside the island of 114, where the drop is '+(x*100).toFixed(0)+'% of the way to splitting: such nuclei fission back to mass ≈ 130 and feed the walk again (fission recycling), which is why the fast walk has a ceiling too'; }

  // 12 · how neutron-rich the birthplace must be
  function checkYe(flood=180){ const ye=26/(56+flood);
    if(!(Math.abs(ye-0.110)<0.002)) throw Error('the electron fraction comes out at '+ye.toFixed(3));
    return 'one iron seed and '+flood+' free neutrons make matter with only '+ye.toFixed(3)+' protons per nucleon (electron fraction Yₑ), against 0.5 in ordinary stars: only the inside of a neutron star is that neutron-rich, so the fast walk happens when neutron stars are torn open, in a collision'; }

  // 13 · gold: made fast
  function checkGold(flood=150){ const f=rwalk(flood), s=swalk(400), sAu=s.path.some(p=>p[1]===79&&p[0]===197);
    if(!(f.Z===82&&bestZ(197)===79)) throw Error('the flood lands on Z '+f.Z);
    return 'gold-197 sits on the valley floor at A = 197; the fast walk passes straight over mass 197 on its way (with 150 neutrons it lands on lead, A = '+f.A+'), and the slow walk '+(sAu?'touches it':'mostly steps around it')+': most of the gold on Earth was made fast, in the same collisions as the uranium'; }

  // 14 · the flood carries iron to uranium; the slow walk and a blind walk do not
  function checkFast(blind=false){ const fl=[170,175,180,185,190]; const r=lcg(3); let a=0,b=0,c=0; const ends=[];
    for(const f of fl){ const w=blind?bwalk(f,r):rwalk(f); ends.push(w.A+'/'+w.Z); if(w.Z>=88) a++; const s=swalk(f); if(s.Z>=88) b++; const x=bwalk(f,r); if(x.Z>=88) c++; }
    if(!(a===5)) throw Error('only '+a+' of 5 floods reach radium–uranium'); if(!(b===0&&c===0)) throw Error('control');
    return 'floods of 170 to 190 neutrons on iron-56, capture while bound by more than 2 MeV, beta otherwise, then freeze-out: '+a+' of 5 end at Z ≥ 88 (A/Z '+ends.join(', ')+'); the slow walk with the same neutrons (control) '+b+' of 5; capture, beta or alpha chosen at random with the same neutrons (second control) '+c+' of 5: only the flood, run by the drop\'s own binding, builds the heaviest natural elements'; }

  const CHECKS=[['1','checkNeutron'],['2','checkDrip'],['3','checkRace'],['4','checkFlood'],['5','checkExcess'],['6','checkFreeze'],['7','checkOnlyFast'],['8','checkU235'],['9','checkOklo'],['10','checkLeft'],['11','checkOvershoot'],['12','checkYe'],['13','checkGold']];
  const API={lcg,C,B,Sn,bestZ,rwalk,swalk,bwalk,drip,checkNeutron,checkDrip,checkRace,checkFlood,checkExcess,checkFreeze,checkOnlyFast,checkU235,checkOklo,checkLeft,checkOvershoot,checkYe,checkGold,checkFast,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkFast();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=FAST_LIB;
