const N=require('/home/claude/mayhem/julialib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,230)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkSwarm(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['circle: c = 0.1',()=>N.checkCircle([.1,0])],
 ['basilica: escape counted as bounded',()=>N.checkBasilica(()=>0)],
 ['dendrite: c = −1 passed off',()=>N.checkDendrite((cx,cy,n,m)=>N.grid(-1,0,n,m))],
 ['dust: c inside',()=>N.checkDust((cx,cy,n,m)=>N.grid(-.5,.1,n,m))],
 ['airplane: c = −1.75',()=>N.checkAirplane(-1.75)],
 ['green: log2 instead of 2^n',()=>N.checkGreen((x,y,cx,cy)=>N.green(x,y,cx,cy)*1.01+1e-3)],
 ['one cycle: wrong loop',()=>N.checkOneCycle((cx,cy)=>[[0,0]])],
 ['siegel: rational angle',()=>N.checkSiegel(.6)],
 ['cauli: c = 0.24',()=>N.checkCauli(.24)],
 ['symmetry: z ↦ conj z',()=>N.checkSymmetry((x,y,cx,cy)=>N.esc(x,-y,cx,cy,200))],
 ['dimension: filled cells counted',()=>N.checkDimension((cx,cy)=>cx===0?1:2)],
 ['brolin: one branch',()=>N.checkBrolin((w,d)=>{ let P=[w]; for(let i=0;i<d;i++){ P=P.flatMap(p=>[Math.sqrt(p+2),Math.sqrt(p+2)*.5]); } return P; })],
 ['radius: 1.5',()=>N.checkRadius(()=>1.5)],
 ['swarm: no coin',()=>N.checkSwarm(o=>N.swarm(Object.assign({},o,{coin:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,70)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
