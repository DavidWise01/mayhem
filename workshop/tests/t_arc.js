const N=require('/home/claude/mayhem/archimedeslib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,250)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkShoal(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['lever: weight times distance squared',()=>N.checkLever((m,x)=>m*x*x)],
 ['pi: arithmetic mean',()=>N.checkPi((a,b)=>(a+b)/2)],
 ['circle: whole circumference times radius',()=>N.checkCircle(n=>n*Math.sin(Math.PI/n)*Math.cos(Math.PI/n)*1.0001)],
 ['parabola: 3/2',()=>N.checkParabola(3/2)],
 ['sphere: 3/4',()=>N.checkSphere(3/4)],
 ['crown: densities averaged by mass',()=>N.checkCrown((m,s)=>m/(GOLD=19.3,(1-s)*19.3+s*10.49))],
 ['centroid: halfway down the median',()=>N.checkCentroid(1/2)],
 ['spiral: one half',()=>N.checkSpiral(1/2)],
 ['sand: a hundred times more grains per seed',()=>N.checkSand(1e6)],
 ['cattle: 1/2 + 1/4 for the white bulls',()=>N.checkCattle([1n,2n,1n,4n])],
 ['solids: a made-up 4.5.6 solid',()=>N.checkSolids(N.SOLIDS.concat([['fake',[4,5,6],20]]))],
 ['mirror: a round mirror',()=>N.checkMirror('circle')],
 ['method: cone radius halved',()=>N.checkMethod(x=>x/2)],
 ['shoal: pure noise',()=>N.checkShoal(o=>N.shoal(Object.assign({},o,{eta:2*Math.PI})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
