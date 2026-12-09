const N=require('/home/claude/mayhem/nslib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,300)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkCascade(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
if(process.argv[2]==='faults'){
const faults=[
 ['poiseuille: flow ∝ h²',()=>N.checkPoiseuille((G,h,mu)=>G*h*h/(12*mu))],
 ['plate: layer grows with t',()=>N.checkPlate(1)],
 ['project: pressure step skipped',()=>N.checkProject(false)],
 ['dalembert: real cylinder drag claimed',()=>N.checkDAlembert(1.2)],
 ['taylor-green: e^(-νt)',()=>N.checkTaylorGreen(1)],
 ['energy: −νZ',()=>N.checkEnergy(1)],
 ['inviscid: enstrophy grows',()=>N.checkInviscid(true)],
 ['cavity: whirl at the centre',()=>N.checkCavity([.5,.5])],
 ['couette: straight-line profile',()=>N.checkCouette('linear')],
 ['lamb-oseen: core grows with t',()=>N.checkLambOseen(1)],
 ['polygon: NΓ/4πR²',()=>N.checkPolygon(n=>n/(4*Math.PI))],
 ['ekman: no turning',()=>N.checkEkman(0)],
 ['burgers: core √(ν/α)',()=>N.checkBurgers((nu,a)=>Math.sqrt(nu/a))],
 ['cascade: linear flow passed off',()=>N.checkCascade(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); } }
