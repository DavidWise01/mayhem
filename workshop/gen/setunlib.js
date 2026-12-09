// SETUN_LIB: thirteen pages on balanced ternary and the Soviet Setun computer (Moscow State University, 1958), and the fourteenth (the trit war: three species in cyclic dominance; all thirteen; the cumulative ledger).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const SETUN_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // trits are -1, 0, +1, least significant first
  function toBT(n){ const t=[]; let x=n; while(x!==0){ let r=((x%3)+3)%3; if(r===2) r=-1; t.push(r); x=(x-r)/3; } return t; }
  const fromBT=t=>t.reduce((s,d,i)=>s+d*3**i,0);
  const show=t=>t.length?t.slice().reverse().map(d=>d>0?'+':d<0?'−':'0').join(''):'0';
  // 1 every integer, one way
  function checkTrits(enc=toBT){ const seen=new Map(); for(let n=-100000;n<=100000;n++){ const t=enc(n); if(t.some(d=>d!==-1&&d!==0&&d!==1)) throw Error('digit out of range at '+n); if(t.length&&t[t.length-1]===0) throw Error('leading zero'); if(fromBT(t)!==n) throw Error('round trip fails at '+n); const k=t.join(','); if(seen.has(k)) throw Error('two numbers share '+show(t)); seen.set(k,n); }
    return 'balanced ternary: digits −, 0, + (worth −1, 0, +1 times a power of 3); every whole number from −100,000 to 100,000 has exactly one way to be written ('+show(toBT(-100000))+' for −100,000, '+show(toBT(42))+' for 42), and converting back always gives the number: positive and negative numbers share one notation, no sign needed'; }
  // 2 negation flips every trit
  function checkNeg(neg=t=>t.map(d=>-d)){ const R=lcg(2); for(let i=0;i<100000;i++){ const n=Math.floor((R()-.5)*2e9), t=toBT(n); if(fromBT(neg(t))!==-n) throw Error('negation failed at '+n); } if(fromBT(neg([]))!==0) throw Error('zero');
    return 'to negate a number in balanced ternary, swap every + and − (checked on 100,000 random numbers up to ±10⁹); zero has one form only, so there is no “minus zero” as in ones’-complement binary, and no special sign bit: one of the reasons Setun’s designers chose it'; }
  // 3 truncation is rounding
  function fracBT(x,k){ const t=[]; let r=x; for(let i=0;i<k;i++){ r*=3; let d=Math.round(r); if(d>1) d=1; if(d<-1) d=-1; t.push(d); r-=d; } return t; }
  function checkRound(trunc=(t,j)=>t.slice(0,j)){ const R=lcg(3); for(let i=0;i<20000;i++){ const x=(R()-.5)*.999; const t=fracBT(x,30), j=1+((R()*10)|0), v=trunc(t,j).reduce((s,d,k)=>s+d*3**(-k-1),0); if(!(Math.abs(x-v)<=.5*3**(-j)+1e-12)) throw Error('cutting at '+j+' trits is not rounding: '+x); }
    return 'in balanced ternary, chopping off digits is the same as rounding to the nearest: for 20,000 random fractions cut after 1 to 10 trits, the error never exceeds half a unit in the last place; in binary, chopping always rounds toward −∞ and needs extra logic to round properly'; }
  // 4 radix economy
  function economy(b,N=1e6){ let s=0; for(let n=1;n<=N;n+=97) s+=b*Math.max(1,Math.ceil(Math.log(n+1)/Math.log(b)-1e-12)); return s; }
  function checkEconomy(f=economy){ const E=[2,3,4,5,10].map(b=>f(b)); if(!(E[1]<E[0]&&E[1]<E[2]&&E[1]<E[3]&&E[1]<E[4])) throw Error('3 not cheapest: '+E); const cont=b=>b/Math.log(b); let best=2; for(let b=2;b<4;b+=.001) if(cont(b)<cont(best)) best=b; if(Math.abs(best-Math.E)>.002) throw Error('continuous optimum '+best);
    return 'radix economy: the cost of writing numbers is (number of digit values) × (number of digits); averaged over numbers up to a million, base 3 costs '+(E[1]/E[0]).toFixed(4)+' of base 2, and beats 4, 5 and 10; for a continuous base the optimum is b/ln b at b = '+best.toFixed(3)+' = e, and 3 is the whole number closest to it'; }
  // 5 the trit adder
  function addBT(a,b){ const n=Math.max(a.length,b.length), o=[]; let c=0; for(let i=0;i<n;i++){ let s=(a[i]||0)+(b[i]||0)+c; c=0; if(s>1){ s-=3; c=1; } else if(s<-1){ s+=3; c=-1; } o.push(s); } if(c) o.push(c); while(o.length&&o[o.length-1]===0) o.pop(); return o; }
  function checkAdder(add=addBT){ const R=lcg(5); let maxc=0; for(let i=0;i<100000;i++){ const a=Math.floor((R()-.5)*3**18), b=Math.floor((R()-.5)*3**18), s=add(toBT(a),toBT(b)); if(fromBT(s)!==a+b) throw Error(a+' + '+b); }
    for(const x of [-1,0,1]) for(const y of [-1,0,1]) for(const z of [-1,0,1]){ const s=x+y+z; const c=s>1?1:s<-1?-1:0; maxc=Math.max(maxc,Math.abs(c)); }
    return 'Setun’s adder: add two trits and an incoming carry; the sum is always between −3 and +3, so the digit is one of −, 0, + and the carry is never bigger than one trit (all 27 cases); adding 100,000 random pairs of 18-trit words this way always gives the right answer'; }
  // 6 multiplication
  function mulBT(a,b){ let acc=[]; for(let i=0;i<b.length;i++){ if(!b[i]) continue; const part=Array(i).fill(0).concat(b[i]>0?a:a.map(d=>-d)); acc=addBT(acc,part); } return acc; }
  function checkMul(mul=mulBT){ const R=lcg(6); for(let i=0;i<20000;i++){ const a=BigInt(Math.floor((R()-.5)*2e6)), b=BigInt(Math.floor((R()-.5)*2e6)), p=mul(toBT(Number(a)),toBT(Number(b))); let v=0n; p.forEach((d,k)=>{ v+=BigInt(d)*3n**BigInt(k); }); if(v!==a*b) throw Error(a+' × '+b); }
    return 'multiplying in balanced ternary is shift-and-add where each digit of the multiplier says add, skip, or subtract (multiplying by − just flips signs), with no special handling for negative numbers: 20,000 random products of numbers up to ±10⁶, all exact against big-integer arithmetic'; }
  // 7 the 18-trit word
  function checkWord(trits=18){ const max=(3**trits-1)/2, bitsEq=trits*Math.log2(3); if(max!==193710244) throw Error('range '+max); const t=toBT(max); if(t.length!==18||!t.every(d=>d===1)) throw Error('max word not all +');
    return 'an 18-trit Setun word holds every whole number from −'+max.toLocaleString('en')+' to +'+max.toLocaleString('en')+' (all +’s is the largest), as much information as '+bitsEq.toFixed(2)+' bits, against ±131,072 for 18 bits; a trit carries log₂3 = 1.585 bits'; }
  // 8 three-valued logic
  const AND=Math.min, OR=Math.max, NOT=x=>-x, IMP=(a,b)=>Math.min(1,1-a+b); // Kleene and Łukasiewicz on {−1, 0, 1}
  function checkLogic(not=NOT){ const V=[-1,0,1]; for(const a of V) for(const b of V){ if(not(AND(a,b))!==OR(not(a),not(b))) throw Error('De Morgan fails'); if(not(not(a))!==a) throw Error('double negation'); }
    if(OR(0,not(0))!==0) throw Error('excluded middle should fail at 0'); if(AND(1,not(1))!==-1) throw Error();
    return 'Setun’s designers built logic with three truth values, false (−), unknown (0), true (+): AND is the minimum, OR the maximum, NOT flips the sign; De Morgan’s laws and double negation hold in all 9 cases, but “A or not A” is no longer always true: for unknown it stays unknown (Kleene, 1938; Łukasiewicz, 1920)'; }
  // 9 ternary Gray code
  function gray(n){ if(n===0) return [[]]; const prev=gray(n-1), out=[]; for(const d of [-1,0,1]){ const seq=(d===0)?prev.slice().reverse():prev; for(const w of seq) out.push(w.concat([d])); } return out; }
  function checkGray(f=gray){ const G=f(7); if(G.length!==3**7) throw Error('length'); const s=new Set(G.map(w=>w.join(','))); if(s.size!==G.length) throw Error('repeats'); for(let i=1;i<G.length;i++){ let diff=0, step=0; for(let k=0;k<7;k++) if(G[i][k]!==G[i-1][k]){ diff++; step=Math.abs(G[i][k]-G[i-1][k]); } if(diff!==1||step!==1) throw Error('step '+i+' changes '+diff+' trits by '+step); }
    return 'a ternary Gray code: all 2,187 words of 7 trits in an order where each next word changes exactly one trit by exactly one step (− ↔ 0 or 0 ↔ +), built by reflecting the middle third; it is what a rotary encoder on a ternary machine would use, so a misread can only be off by one'; }
  // 10 the twelve coins
  function coinCodes(){ const all=[]; for(let a=-1;a<=1;a++) for(let b=-1;b<=1;b++) for(let c=-1;c<=1;c++){ const v=[a,b,c]; if(v.every(x=>!x)) continue; const f=v.find(x=>x); if(f>0) all.push(v); } // 13 codes up to sign
    const pick=all.filter(v=>!(v[0]===1&&v[1]===1&&v[2]===1)); // drop (+,+,+): 12 codes
    for(let mask=0;mask<4096;mask++){ const C=pick.map((v,i)=>mask>>i&1?v.map(x=>-x):v); if([0,1,2].every(w=>C.filter(v=>v[w]===1).length===4&&C.filter(v=>v[w]===-1).length===4)) return C; } return null; }
  function checkCoins(codes=coinCodes){ const C=codes(); if(!C||C.length!==12) throw Error('no balanced code'); for(let w=0;w<3;w++){ const L=C.filter(v=>v[w]===1).length, Rr=C.filter(v=>v[w]===-1).length; if(L!==Rr) throw Error('pans unequal in weighing '+(w+1)); }
    const seen=new Set(); for(let i=0;i<12;i++) for(const s of [1,-1]){ const out=[0,1,2].map(w=>C[i][w]*s).join(','); if(seen.has(out)) throw Error('two cases look alike'); seen.add(out); }
    return 'the twelve-coin puzzle: one coin is heavier or lighter; give each coin a 3-trit code and put it left (+), right (−) or off (0) in each of three weighings, decided before you start: each pan always holds 4 coins, and the three tips (left down, balanced, right down) spell the odd coin’s code or its negative, so all 24 possibilities (12 coins × heavier or lighter) give different results: 3³ = 27 outcomes are enough'; }
  // 11 comparison
  function cmpBT(a,b){ const n=Math.max(a.length,b.length); for(let i=n-1;i>=0;i--){ const x=a[i]||0, y=b[i]||0; if(x!==y) return x<y?-1:1; } return 0; }
  function checkCompare(cmp=cmpBT){ const R=lcg(11); for(let i=0;i<50000;i++){ const a=Math.floor((R()-.5)*2e6), b=Math.floor((R()-.5)*2e6), c=cmp(toBT(a),toBT(b)); if(c!==Math.sign(a-b)) throw Error(a+' vs '+b); }
    return 'comparing two balanced-ternary numbers needs no sign logic: read from the top, and the first place they differ decides (− < 0 < +); the sign of any number is just its leading nonzero trit; checked on 50,000 random pairs'; }
  // 12 packing trits into bytes
  function pack5(t){ let v=0; for(let i=4;i>=0;i--) v=v*3+(t[i]+1); return v; } function unpack5(v){ const t=[]; for(let i=0;i<5;i++){ t.push(v%3-1); v=(v/3)|0; } return t; }
  function checkPack(p=pack5){ for(let m=0;m<243;m++){ const t=unpack5(m); if(p(t)!==m) throw Error('pack '+m); if(p(t)>255) throw Error('overflow'); } const eff=5*Math.log2(3)/8;
    return 'storing trits on binary hardware: 5 trits have 3⁵ = 243 patterns, which fit in one 8-bit byte (256), so every 5-trit group packs and unpacks exactly (all 243 checked), using '+(eff*100).toFixed(1)+'% of the byte’s capacity; that is how ternary data and Setun emulators live on binary machines today'; }
  // 13 two ways to write a half
  function checkHalf(target=.5){ const k=40; let a=0, b=1; for(let i=1;i<=k;i++){ a+=3**(-i); b-=3**(-i); } if(!(Math.abs(a-target)<=1e-15&&Math.abs(b-target)<=1e-15)) throw Error('half '+a+' '+b); const t=fracBT(.5,10); if(!t.every(d=>d===1)) throw Error('expansion of ½');
    return 'balanced ternary writes every whole number one way only, but some fractions two ways: ½ = 0.++++… = 1.−−−−… (both sums reach 0.5 to within 10⁻¹⁵), just as 0.999… = 1 in decimal; these are exactly the halfway points where rounding has to choose'; }
  // 14 the trit war: cyclic dominance on a grid vs well mixed
  function tritWar({n=60,sweeps=400,R,mixed=false}){ const N=n*n, g=new Int8Array(N); for(let i=0;i<N;i++) g[i]=((R()*3)|0)-1; const beats=(a,b)=>(a===1&&b===0)||(a===0&&b===-1)||(a===-1&&b===1); let extinct=-1;
    for(let s=0;s<sweeps;s++){ for(let k=0;k<N;k++){ const i=(R()*N)|0; let j; if(mixed) j=(R()*N)|0; else { const x=i%n, y=(i/n)|0, d=(R()*4)|0; j=d===0?y*n+(x+1)%n:d===1?y*n+(x+n-1)%n:d===2?((y+1)%n)*n+x:((y+n-1)%n)*n+x; } if(beats(g[i],g[j])) g[j]=g[i]; }
      const c=[0,0,0]; for(let i=0;i<N;i++) c[g[i]+1]++; if(extinct<0&&c.some(v=>v===0)) extinct=s; }
    const c=[0,0,0]; for(let i=0;i<N;i++) c[g[i]+1]++; return {counts:c,extinct,grid:g}; }
  function checkWar(f=tritWar){ let coexist=0, lost=0; for(let s=0;s<3;s++){ const a=f({R:lcg(70+s),n:30,sweeps:1200}); if(a.extinct<0) coexist++; const b=f({R:lcg(70+s),n:30,sweeps:1200,mixed:true}); if(b.extinct>=0) lost++; }
    if(coexist<3) throw Error('grid species died out ('+coexist+'/3 coexisted)'); if(lost<2) throw Error('control: mixed populations kept all three ('+lost+'/3 lost one)');
    return 'the trit war: three kinds, −, 0 and +, each beating one other in a circle (+ beats 0, 0 beats −, − beats +: rock, paper, scissors); 900 of them on a 30 × 30 grid where each only fights its neighbours: all three survive 1,200 rounds in 3 of 3 runs, chasing each other in spiral waves nobody designed; the same 900 mixed so anyone can meet anyone (control): in '+lost+' of 3 runs one kind is wiped out (Kerr, Riley, Feldman and Bohannan, 2002, saw the same with bacteria)'; }
  const CHECKS=[['1','checkTrits'],['2','checkNeg'],['3','checkRound'],['4','checkEconomy'],['5','checkAdder'],['6','checkMul'],['7','checkWord'],['8','checkLogic'],['9','checkGray'],['10','checkCoins'],['11','checkCompare'],['12','checkPack'],['13','checkHalf']];
  const API={lcg,toBT,fromBT,show,checkTrits,checkNeg,fracBT,checkRound,economy,checkEconomy,addBT,checkAdder,mulBT,checkMul,checkWord,AND,OR,NOT,IMP,checkLogic,gray,checkGray,coinCodes,checkCoins,cmpBT,checkCompare,pack5,unpack5,checkPack,checkHalf,tritWar,checkWar,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const w=checkWar();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+w+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=SETUN_LIB;
