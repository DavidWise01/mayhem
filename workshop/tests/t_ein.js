const N=require('/home/claude/mayhem/einsteinlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,250)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('C',N.checkCondensate(),Date.now()-t);}catch(e){console.log('C FAIL',e.message,Date.now()-t);}
const faults=[
 ['photo: energy grows with intensity',()=>N.checkPhoto((f,phi,I=1)=>{ const K=N.h*f*Math.sqrt(I)-phi*N.e; return K>0?K/N.e:null; })],
 ['brownian: ballistic',()=>N.checkBrownian((n,T,R)=>N.walk(n,T,R,.95))],
 ['muons: no dilation',()=>N.checkMuons((n,R)=>N.muons(n,R,false))],
 ['velocity: Galilean',()=>N.checkVelocity((u,v)=>u+v)],
 ['emc2: masses swapped',()=>N.checkEmc2((a,b)=>b-a)],
 ['mercury: Newtonian orbit',()=>N.checkMercury(b=>N.precess(0))],
 ['light: Newtonian half',()=>N.checkLight(m=>N.deflect(m)/2)],
 ['gps: Moon GM',()=>N.checkGPS(4.9e12)],
 ['solid: classical everywhere',()=>N.checkSolid(x=>1)],
 ['AB: no stimulated emission',()=>N.checkAB((nu,T)=>N.fromAB(nu,T,false))],
 ['gw: circular orbit',()=>N.checkGW((P,e,m1,m2)=>N.pdot(P,0,m1,m2))],
 ['bell: classical strategy passed off',()=>N.checkBell(()=>N.lhvMax())],
 ['condensate: no crowd rule',()=>N.checkCondensate(o=>N.condense(Object.assign({},o,{boson:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,70)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
