const N=require('/home/claude/mayhem/bracelib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,420)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkJane(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['triangle: no brace',()=>N.checkTriangle(false)],
 ['grid: enough braces counted, not placed',()=>N.checkGrid((n,c)=>c.length>=2*n-1)],
 ['buckle: brace claimed to double the load',()=>N.checkBuckle(2)],
 ['catenary: parabola claimed',()=>N.checkCatenary('parabola')],
 ['guys: two guys in a line',()=>N.checkGuys([90,270])],
 ['tensegrity: 120° claimed',()=>N.checkTensegrity(120)],
 ['brace angle: 45° claimed',()=>N.checkBraceAngle(45)],
 ['truss: depth ignored',()=>N.checkTruss((P,L,h)=>P*L/4)],
 ['wire: force as diameter²',()=>N.checkWire(2)],
 ['catalan: 2^n claimed',()=>N.checkCatalan(n=>2**n)],
 ['bell: 2^(n-1) claimed',()=>N.checkBell(n=>2**(n-1))],
 ['table: claimed steady at the start',()=>N.checkTable(true)],
 ['damper: tuned to exactly 1',()=>N.checkDamper(1)],
 ['jane: blind',()=>N.checkJane(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
