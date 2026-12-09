const N=require('/home/claude/mayhem/babbagelib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,330)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkEvolve(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['table error: claimed invisible',()=>N.checkTableError(false)],
 ['vigenere: claimed unbreakable',()=>N.checkVigenere(true)],
 ['law: induction claimed safe',()=>N.checkLaw(true)],
 ['gauge: speed ∝ gauge',()=>N.checkGauge(2140/1435)],
 ['lighthouse: 2^n codes',()=>N.checkLighthouse(n=>2**n)],
 ['tic-tac-toe: first player wins',()=>N.checkTicTacToe(1)],
 ['decide: deck without conditionals',()=>N.checkDecide(N.NOBRANCH)],
 ['assurance: mean = median',()=>N.checkAssurance('median')],
 ['growth: error grows as n',()=>N.checkGrowth((n,k)=>BigInt(n))],
 ['mill: multiples not shifted',()=>N.checkMill(false)],
 ['labour: no saving',()=>N.checkLabour(0)],
 ['elevens: nines used',()=>N.checkElevens(9)],
 ['witness: one witness enough',()=>N.checkWitness(1)],
 ['evolve: blind search passed off',()=>N.checkEvolve(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,100)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
