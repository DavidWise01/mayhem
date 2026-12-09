const N=require('/home/claude/mayhem/noetherlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,260)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkIsing(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['energy: driven by the clock',()=>N.checkEnergy(.2)],
 ['momentum: an outside field',()=>N.checkMomentum(.3)],
 ['angular: a sideways push',()=>N.checkAngular(.01)],
 ['areas: a sideways push',()=>N.checkAreas(.01)],
 ['lenz: 1/r^2.05',()=>N.checkLenz(2.05)],
 ['centre: an outside field',()=>N.checkCentre(.3)],
 ['charge: an absorbing potential',()=>N.checkCharge(.5)],
 ['top: Euler equation sign flipped',()=>N.checkTop(-1)],
 ['invariants: wrong last coefficient',()=>N.checkInvariants(k=>k===4?3:k)],
 ['chains: bound one too tight',()=>N.checkChains(n=>N.omega(n)-1)],
 ['drum: the rectangle is square',()=>N.checkDrum(1)],
 ['string: friction',()=>N.checkString(.001)],
 ['kirchhoff: a leak to ground',()=>N.checkKirchhoff(.3)],
 ['ising: a field favouring up',()=>N.checkIsing(o=>{ const r=N.ising(o); return {m:Math.abs(r.m)}; })],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
