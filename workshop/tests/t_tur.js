const N=require('/home/claude/mayhem/turinglib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,240)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkPattern(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['beaver: one rule miswritten',()=>N.checkBeaver(Object.assign({},N.BB,{4:Object.assign({},N.BB[4],{D:[[1,'R','D'],[1,'R','A']]})}))],
 ['universal: interpreter ignores moves left',()=>N.checkUniversal((M,tape)=>{ const m={}; for(const s in M) m[s]=M[s].map(e=>e&&[e[0],e[1]==='L'?'S':e[1],e[2]]); return N.runTable(m,tape,2000); })],
 ['diagonal: copied, not flipped',()=>N.checkDiagonal(r=>N.diagonal(r,false))],
 ['enigma: a reflector with a fixed point',()=>N.checkEnigma('YRUHQSLDPXNGOKMIEBFZCWVJAT'.replace('Y','A').replace(/^A/,'A'))],
 ['crib: self-encryption allowed',()=>N.checkCrib(true)],
 ['ban: German treated as random',()=>N.checkBan(1/26)],
 ['computable: digits from floating point',()=>N.checkComputable(n=>(Math.SQRT2.toFixed(15)+'0'.repeat(n)).replace('.','').slice(0,n).split('').map(Number))],
 ['zeta: theta without its 1/48t term',()=>N.checkZeta(t=>{ const th=x=>x/2*Math.log(x/(2*Math.PI))-x/2-Math.PI/8; const a=Math.sqrt(t/(2*Math.PI)), M=Math.floor(a); let s=0; for(let n=1;n<=M;n++) s+=Math.cos(th(t)-t*Math.log(n))/Math.sqrt(n); return 2*s; })],
 ['morph: inhibitor no faster',()=>N.checkMorph(1)],
 ['phyllo: 100 degrees',()=>N.checkPhyllo(100)],
 ['church: times as plus',()=>N.checkChurch(N.PLUS)],
 ['routine: inner loop one short',()=>N.checkRoutine(r=>r-1)],
 ['keys: 11 cables claimed',()=>N.checkKeys(11)],
 ['pattern: equal diffusion',()=>N.checkPattern(o=>N.pattern(Object.assign({},o,{Dv:1})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
