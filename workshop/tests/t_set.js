const N=require('/home/claude/mayhem/setunlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,230)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('W',N.checkWar(),Date.now()-t);}catch(e){console.log('W FAIL',e.message,Date.now()-t);}
const faults=[
 ['trits: ordinary ternary digits 0,1,2',()=>N.checkTrits(n=>{ const t=[]; let x=Math.abs(n); while(x){ t.push(x%3); x=(x/3)|0; } return t; })],
 ['negation: flip only the top trit',()=>N.checkNeg(t=>t.map((d,i)=>i===t.length-1?-d:d))],
 ['rounding: keep one trit too few',()=>N.checkRound((t,j)=>t.slice(0,j-1))],
 ['economy: digits counted, not cost',()=>N.checkEconomy(b=>N.economy(b)/b)],
 ['adder: drop the carry',()=>N.checkAdder((a,b)=>{ const o=[]; for(let i=0;i<Math.max(a.length,b.length);i++){ let s=(a[i]||0)+(b[i]||0); if(s>1) s-=3; if(s<-1) s+=3; o.push(s); } return o; })],
 ['multiply: ignore negative digits',()=>N.checkMul((a,b)=>N.mulBT(a,b.map(d=>Math.max(0,d))))],
 ['word: 17 trits',()=>N.checkWord(17)],
 ['logic: NOT as 1 − x',()=>N.checkLogic(x=>1-x)],
 ['gray: plain counting order',()=>N.checkGray(n=>{ const o=[]; for(let m=0;m<3**n;m++){ let x=m; const w=[]; for(let i=0;i<n;i++){ w.push(x%3-1); x=(x/3)|0; } o.push(w); } return o; })],
 ['coins: keep the all-plus code',()=>N.checkCoins(()=>{ const C=N.coinCodes(); C[0]=[1,1,1]; return C; })],
 ['compare: read from the bottom',()=>N.checkCompare((a,b)=>{ for(let i=0;i<Math.max(a.length,b.length);i++){ const x=a[i]||0, y=b[i]||0; if(x!==y) return x<y?-1:1; } return 0; })],
 ['pack: 6 trits in a byte',()=>N.checkPack(t=>N.pack5(t)+243*(t[0]+1))],
 ['half: one third',()=>N.checkHalf(1/3)],
 ['war: everyone mixed',()=>N.checkWar(o=>N.tritWar(Object.assign({},o,{mixed:true})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,70)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
