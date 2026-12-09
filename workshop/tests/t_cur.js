const N=require('/home/claude/mayhem/curielib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,260)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkLaw(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['decay: rate claimed 2%',()=>N.checkDecay(-Math.log(1-.02))],
 ['memory: atoms that age',()=>N.checkMemory(2)],
 ['counts: a clockwork source',()=>N.checkCounts('clock')],
 ['curie: half-life 1,000 years',()=>N.checkCurie(1000)],
 ['equilibrium: Bateman without the decay of the parent',()=>N.checkEquilibrium((t,l1,l2)=>1-Math.exp(-l1*t))],
 ['carbon: half-life 5,000',()=>N.checkCarbon(5000)],
 ['shield: law claims e^-0.4x',()=>N.checkShield(.4)],
 ['curie law: 1/T²',()=>N.checkCurieLaw(2)],
 ['curie point: Tc mislabelled 0.8',()=>N.checkCuriePoint(.8)],
 ['fit: background ignored',()=>N.checkFit(0)],
 ['age: half-life 0.7 billion',()=>N.checkAge(7.04e8)],
 ['heat: daughters forgotten',()=>N.checkHeat({'Ra-226':4.871})],
 ['geiger: energies scrambled',()=>N.checkGeiger(N.GN.map((d,i)=>[d[0],d[1],N.GN[(i+4)%9][2],d[3]]))],
 ['law: clockwork atoms',()=>N.checkLaw(o=>N.ensemble(Object.assign({},o,{mode:'clock'})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
