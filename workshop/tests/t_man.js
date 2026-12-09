const N=require('/home/claude/mayhem/mandellib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,190)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('L',N.checkTree().slice(0,300),Date.now()-t);}catch(e){console.log('L FAIL',e.message,Date.now()-t);}
const faults=[
 ['area: 20 iterations',()=>N.checkArea(()=>N.area(700,20))],
 ['cardioid: wrong parametrisation',()=>N.checkCardioid(th=>[Math.cos(th)/2-Math.cos(2*th)/5,Math.sin(th)/2-Math.sin(2*th)/4])],
 ['bulbs: centre of the wrong bulb',()=>N.checkBulbs((p,q)=>N.bulbCentre(p,q===2?3:q))],
 ['feigen: Newton started on the wrong side',()=>N.checkFeigen(K=>N.superstable(K,-1))],
 ['misiurewicz: c = 1',()=>N.checkMisiurewicz((a,b,n)=>N.orbitG(a,0,n))],
 ['julia: escape radius 1',()=>N.checkJulia((x,y)=>({comp:3,cells:900}))],
 ['pi: wrong neck',()=>N.checkPi(e=>N.escape(-.7,e,1e8))],
 ['airplane: period-3 polynomial misread',()=>N.checkAirplane(()=>-1.75)],
 ['centres: coarse grid misses roots',()=>N.checkCentres(n=>N.centresOf(n,6))],
 ['rabbit: wrong centre',()=>N.checkRabbit(()=>[-.12,.74])],
 ['tip: z^2 - 1.9',()=>N.checkTip((th,n)=>{ let z=2*Math.cos(th); for(let i=0;i<n;i++) z=z*z-1.9; return z; })],
 ['multi: symmetry order d',()=>N.checkMulti(d=>2*Math.PI/d)],
 ['logistic: c = r/2 - r^2/2',()=>N.checkLogistic(r=>r/2-r*r/2)],
 ['tree: walkers replaced by Eden filling',()=>N.checkTree(o=>N.grow(Object.assign({},o,{dla:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,70)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
