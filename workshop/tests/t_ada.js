const N=require('/home/claude/mayhem/adalib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,230)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkSandpile(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['place: base 9',()=>N.checkPlace(n=>{ const d=[]; while(n>0){ d.unshift(n%9); n=Math.floor(n/9); } return d; })],
 ['difference: one order short',()=>N.checkDifference((c,n)=>N.tabulate(c,n,c.length-2))],
 ['bernoulli: Note G operation 4 divided the wrong way round',()=>N.checkBernoulli(n=>N.Q(2*n+1,2*n-1))],
 ['carry: final carry dropped',()=>N.checkCarry((a,b)=>{ const r=N.anticipate(a,b); r.s[0]=0; return r; })],
 ['reptend: 13 claimed full period',()=>N.checkReptend([7,13,17,19,23,29,47,59,61,97])],
 ['nines: casting out eights',()=>N.checkNines(8)],
 ['briggs: natural logs used',()=>N.checkBriggs(x=>Math.round(Math.log(x)*1e5)/1e5)],
 ['loop: deck starts at 2',()=>N.checkLoop(n=>N.engineSum(n,2))],
 ['benford: all digits equally likely',()=>N.checkBenford(()=>1/9)],
 ['rules: 7 by digit sum',()=>N.checkRules(n=>String(n).split('').reduce((a,d)=>a+ +d,0)%7===0)],
 ['point one: floats compared loosely',()=>N.checkPointOne((a,b)=>Math.abs(a-b)<1e-9)],
 ['store: 40 digits, 41! claimed',()=>N.checkStore(40,41)],
 ['luhn: no doubling',()=>N.checkLuhn(false)],
 ['sandpile: leaky carries',()=>N.checkSandpile(o=>N.sandpile(Object.assign({},o,{diss:.1})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
