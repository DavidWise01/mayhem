const N=require('/home/claude/mayhem/toruslib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,400)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkSync(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['vessel: straight-pipe hoop stress',()=>N.checkVessel((p,R,r)=>p*r)],
 ['inertia: thin hoop MR²',()=>N.checkInertia((R,r)=>R*R)],
 ['hoop: tension halved',()=>N.checkHoop((l,v)=>l*v*v/2)],
 ['drift: grad-B term only',()=>N.checkDrift((q,B,R,a,b)=>b*b/2/(q*B*R))],
 ['euler: edges left unglued',()=>N.checkEuler(false)],
 ['wrap: rational slope passed as irrational',()=>N.checkWrap(3/2)],
 ['seven: eight regions',()=>N.checkSeven(8)],
 ['walk: non-lazy rate claimed',()=>N.checkWalk(n=>Math.cos(2*Math.PI/n))],
 ['pappus: area × R',()=>N.checkPappus((R,r)=>Math.PI*r*r*R)],
 ['gauss-bonnet: outside only',()=>N.checkGaussBonnet([-Math.PI/2,Math.PI/2])],
 ['villarceau: wrong tilt',()=>N.checkVillarceau(.25)],
 ['knot: crossings p(q-1)',()=>N.checkKnot((p,q)=>p*(q-1))],
 ['coil: uniform field claimed',()=>N.checkCoil((n,s)=>n/(2*Math.PI*2))],
 ['sync: coupling below threshold',()=>N.checkSync(.5)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
