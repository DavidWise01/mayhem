const N=require('/home/claude/mayhem/shannonlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,250)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkFireflies(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['bits: base 3',()=>N.checkBits(n=>{ const b=[]; while(n>0){ b.unshift(n%3); n=Math.floor(n/3); } return b; })],
 ['relays: carry by OR',()=>N.checkRelays((x,y,c)=>N.OR(N.OR(x,y),c))],
 ['entropy: natural log',()=>N.checkEntropy(P=>-P.reduce((a,p)=>a+(p>0?p*Math.log(p):0),0))],
 ['huffman: a prefix clash',()=>N.checkHuffman(P=>{ const c=N.huffman(P); c.Z=c.E.slice(0,-1)||'1'; return c; })],
 ['typical: coin really 20%',()=>N.checkTypical(.2)],
 ['repetition: vote takes the first copy',()=>N.checkRepetition(a=>a[0])],
 ['hamming: two check columns swapped',()=>N.checkHamming([[0,1,1,0,1,0,1],[1,0,1,0,0,1,1],[0,0,0,1,1,1,1]])],
 ['capacity: forgets the noise',()=>N.checkCapacity(p=>1-p)],
 ['sampling: too slow',()=>N.checkSampling(5)],
 ['pad: key reused',()=>N.checkPad(true)],
 ['theseus: no memory',()=>N.checkTheseus(false)],
 ['juggle: dwell forgotten',()=>N.checkJuggle((F,D,V,N2,H)=>F*H===V*N2)],
 ['games: misses a winning line',()=>N.checkGames(()=>({games:255168,positions:5478,value:1}))],
 ['fireflies: no coupling',()=>N.checkFireflies(o=>N.fireflies(Object.assign({},o,{K:0})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
