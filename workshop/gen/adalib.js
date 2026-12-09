// ADA_LIB: thirteen pages on base 10 around Ada Lovelace and the Analytical Engine, and the fourteenth (carries that cascade: a sandpile organising itself to the edge; all thirteen; the cumulative ledger).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const ADA_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gcd=(a,b)=>{ a=a<0n?-a:a; b=b<0n?-b:b; while(b){ [a,b]=[b,a%b]; } return a; };
  const Q=(n,d=1n)=>{ n=BigInt(n); d=BigInt(d); if(d<0n){ n=-n; d=-d; } const g=gcd(n,d)||1n; return [n/g,d/g]; };
  const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]), mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]), div=(x,y)=>Q(x[0]*y[1],x[1]*y[0]), neg=x=>[-x[0],x[1]];
  const qs=x=>x[1]===1n?String(x[0]):x[0]+'/'+x[1];
  const toDec=n=>{ const d=[]; if(n===0) return [0]; while(n>0){ d.unshift(n%10); n=Math.floor(n/10); } return d; };
  // 1 place value
  function checkPlace(to=toDec){ const R=lcg(1); let zeros=0; for(let i=0;i<50000;i++){ const n=Math.floor(R()*1e9), d=to(n); if(d.some(x=>x<0||x>9||x!==Math.floor(x))) throw Error('digit out of range at '+n); let v=0; for(const x of d) v=v*10+x; if(v!==n) throw Error('round trip fails at '+n); if(d.slice(1).includes(0)) zeros++; }
    return 'base 10 with a zero: 50,000 random numbers up to a billion written as digits 0–9 and read back exactly; '+(zeros/500).toFixed(0)+'% of them need a zero in the middle to hold an empty place, the sign that came from India through al-Khwarizmi to Europe'; }
  // 2 the Difference Engine: tabulate a polynomial with additions only
  function tabulate(coef,n,order=coef.length-1){ const p=x=>coef.reduce((a,c,i)=>a+c*x**i,0); let D=[]; for(let k=0;k<=order;k++) D.push(p(k)); for(let j=1;j<=order;j++) for(let k=order;k>=j;k--) D[k]-=D[k-1]; const out=[]; for(let x=0;x<n;x++){ out.push(D[0]); for(let j=0;j<order;j++) D[j]+=D[j+1]; } return out; }
  function checkDifference(tab=tabulate){ const tests=[[[41,1,1],1000],[[0,0,0,1],300],[[7,-3,0,2,1],200]]; let adds=0; for(const [c,n] of tests){ const t=tab(c,n); for(let x=0;x<n;x++){ const v=c.reduce((a,q,i)=>a+q*x**i,0); if(t[x]!==v) throw Error('row '+x+' of '+c.join(',')+': '+t[x]+' vs '+v); } adds+=n*(c.length-1); }
    return 'the Difference Engine’s trick: once the first row of differences is set, every value of a polynomial follows by additions alone; x² + x + 41 for x = 0 to 999 (Babbage’s demonstration formula), the cubes to 299 and a quartic to 199, all '+adds.toLocaleString('en')+' additions exact, no multiplication anywhere'; }
  // 3 Note G: the Bernoulli numbers by Ada's own equation, her numbering B1, B3, B5, B7, …
  function modernB(m){ const B=[Q(1)]; for(let n=1;n<=m;n++){ let s=Q(0); let c=1n; for(let k=0;k<n;k++){ s=add(s,mul(Q(c),B[k])); c=c*BigInt(n+1-k)/BigInt(k+1); } B.push(div(neg(s),Q(n+1))); } return B; }
  const binom=(n,k)=>{ let c=1n; for(let i=0;i<k;i++) c=c*BigInt(n-i)/BigInt(i+1); return c; };
  // her equation (8): 0 = -½·(2n-1)/(2n+1) + B1·(2n/2) + B3·C(2n,3)/4 + … + B(2n-1); so B(2n-1) is found from the earlier ones
  function adaB(N,first=(n)=>Q(2*n-1,2*n+1)){ const A=[]; for(let n=1;n<=N;n++){ let s=mul(Q(-1,2),first(n)); for(let k=1;k<n;k++) s=add(s,mul(Q(binom(2*n,2*k-1),2*k),A[k-1])); A.push(neg(s)); } return A; }
  function checkBernoulli(first){ const A=adaB(8,first), M=modernB(16); for(let k=1;k<=8;k++){ const m=M[2*k]; if(A[k-1][0]!==m[0]||A[k-1][1]!==m[1]) throw Error('B'+(2*k-1)+' (her numbering) = '+qs(A[k-1])+', should be '+qs(m)); }
    return 'Note G: Ada’s equation gives each Bernoulli number from the ones before it; run exactly in fractions it yields B1 = 1/6, B3 = −1/30, B5 = 1/42, B7 = −1/30 (her target, the fourth) and on to B15 = '+qs(A[7])+', every one equal to the modern value (B2, B4, … in today’s numbering)'; }
  // 4 carries: 50-digit addition, rippling vs anticipated
  function rippleAdd(a,b){ const n=a.length, s=new Array(n+1).fill(0); let c=0, steps=0, chain=0; for(let i=n-1;i>=0;i--){ const t=a[i]+b[i]+c; s[i+1]=t%10; c=t>=10?1:0; chain=c?chain+1:0; steps=Math.max(steps,chain); } s[0]=c; return {s,steps}; }
  function anticipate(a,b){ const n=a.length, g=[], p=[]; for(let i=0;i<n;i++){ g.push(a[i]+b[i]>=10); p.push(a[i]+b[i]===9); } const s=new Array(n+1).fill(0); let c=false; for(let i=n-1;i>=0;i--){ s[i+1]=(a[i]+b[i]+(c?1:0))%10; c=g[i]||(p[i]&&c); } s[0]=c?1:0; return {s}; }
  function checkCarry(f=anticipate){ const R=lcg(4), dig=()=>Array.from({length:50},()=>Math.floor(R()*10)); let worst=0; const big=d=>BigInt(d.join('')); const cases=[[Array(50).fill(9),Array(49).fill(0).concat([1])]]; for(let i=0;i<20000;i++) cases.push([dig(),dig()]);
    for(const [a,b] of cases){ const s=f(a,b).s, r=rippleAdd(a,b); worst=Math.max(worst,r.steps); if(big(s)!==big(a)+big(b)||big(r.s)!==big(a)+big(b)) throw Error('sum wrong'); }
    return '50-digit decimal addition, as in the Engine’s store: 20,000 random sums plus 999…9 + 1, all exact against big-integer arithmetic; a carry rippling digit by digit can take '+worst+' steps (all fifty places turning over), which is why Babbage designed “anticipating carriage”, deciding every carry at once from which places are 9s'; }
  // 5 repeating decimals
  const period=n=>{ while(n%2===0) n/=2; while(n%5===0) n/=5; if(n===1) return 0; let r=10%n, k=1; while(r!==1){ r=r*10%n; k++; } return k; };
  function checkReptend(claim=[7,17,19,23,29,47,59,61,97]){ const isP=n=>{ if(n<2) return false; for(let k=2;k*k<=n;k++) if(n%k===0) return false; return true; }; const full=[]; for(let p=3;p<100;p++) if(isP(p)&&p!==5&&period(p)===p-1) full.push(p); if(full.join()!==claim.join()) throw Error('full-period primes: '+full.join(',')+' vs claimed '+claim.join(','));
    for(let k=1;k<=6;k++){ const s=String(142857*k); if(k<7&&!('142857142857'.includes(s))) throw Error('142857 × '+k+' not a rotation'); } if(period(7)!==6||period(13)!==6||period(41)!==5) throw Error('periods');
    return 'repeating decimals: 1/7 = 0.142857142857…, period 6, and 142857 × 2, 3, 4, 5, 6 are its rotations (285714, 428571, …); the primes below 100 whose reciprocals repeat with the longest possible period are '+full.join(', ')+' (13 only manages 6, 41 only 5)'; }
  // 6 casting out nines
  const droot=n=>{ n=BigInt(n); return n===0n?0:Number((n-1n)%9n+1n); };
  function checkNines(m=9){ const R=lcg(6), red=n=>{ let d=String(n).split('').reduce((x,c)=>x+ +c,0); return d%m; }; let caught=0, tot=0, trans=0, ttot=0; for(let i=0;i<20000;i++){ const a=Math.floor(R()*1e6), b=Math.floor(R()*1e6), p=BigInt(a)*BigInt(b); if(red(p)!==(red(a)*red(b))%m) throw Error('residue of a product is not the product of residues mod '+m);
      const s=p.toString().split(''), j=Math.floor(R()*s.length), o=s[j]; let d; do{ d=String(Math.floor(R()*10)); }while(d===o||(j===0&&d==='0')); const e=s.slice(); e[j]=d; tot++; if(red(e.join(''))!==red(p)) caught++; if(j+1<s.length&&s[j]!==s[j+1]){ const t=s.slice(); [t[j],t[j+1]]=[t[j+1],t[j]]; ttot++; if(red(t.join(''))!==red(p)) trans++; } }
    if(!(caught/tot>.97&&caught<tot)) throw Error('single-digit errors caught '+caught+'/'+tot); if(trans!==0) throw Error('a transposition was caught?');
    return 'casting out nines: the digit sum of a product matches the product of the digit sums (20,000 products checked); a wrong digit is caught '+(100*caught/tot).toFixed(1)+'% of the time (it misses only a 0 written as 9 or the reverse) but a swap of two neighbouring digits is never caught (0 of '+ttot.toLocaleString('en')+')'; }
  // 7 Briggs's logarithms
  const L5=x=>Math.round(Math.log10(x)*1e5)/1e5;
  function checkBriggs(log=L5){ if(log(2)!==0.30103) throw Error('log 2 = '+log(2)); const R=lcg(7); let worst=0; for(let i=0;i<2000;i++){ const a=1+R()*9, b=1+R()*9, p=10**(log(a)+log(b)), e=Math.abs(p/(a*b)-1); worst=Math.max(worst,e); } if(!(worst<3e-5)) throw Error('multiplying by adding logs is off by '+worst);
    return 'base-10 logarithms (Briggs, 1617): with five-place logs, log 2 = 0.30103, and multiplying by adding logs is good to '+(worst*100).toFixed(4)+'% in 2,000 trials; the tables the Difference Engine was built to print without error'; }
  // 8 cards that repeat
  function engineSum(n,start=1){ let V1=0, V2=start, cards=0, ops=0; const deck=[()=>{ V1+=V2*V2; },()=>{ V2+=1; },()=>{}]; while(V2<=n){ for(const c of deck){ c(); ops++; } cards=deck.length; } return {v:V1,cards,ops}; }
  function checkLoop(f=engineSum){ for(const n of [1,10,100,1000]){ const r=f(n), c=n*(n+1)*(2*n+1)/6; if(r.v!==c) throw Error('sum of squares to '+n+': '+r.v+' vs '+c); if(r.cards!==3) throw Error('cards'); }
    return 'the Engine could go back and repeat a set of operation cards (the Notes call such repeats “cycles”, and Ada wrote a notation for them): one deck of 3 cards sums the squares 1² + … + n² for n = 1, 10, 100, 1000, matching n(n+1)(2n+1)/6 every time; the deck stays 3 cards while the work grows to 3,000 operations, a loop'; }
  // 9 Benford
  function checkBenford(expect=d=>Math.log10(1+1/d)){ const c=new Array(10).fill(0); let lg=0; const L2=Math.log10(2); for(let n=1;n<=10000;n++){ lg+=L2; const f=lg-Math.floor(lg); c[Math.floor(10**f)]++; } for(let d=1;d<=9;d++){ if(!(Math.abs(c[d]/1e4-expect(d))<.004)) throw Error('digit '+d+': '+c[d]/1e4+' vs '+expect(d)); }
    return 'first digits: of 2¹ … 2¹⁰⁰⁰⁰, '+(c[1]/100).toFixed(1)+'% begin with 1 and only '+(c[9]/100).toFixed(1)+'% with 9, matching log₁₀(1 + 1/d) (30.1% … 4.6%), a law that only appears once numbers are written in a base'; }
  // 10 divisibility rules
  const rules={3:n=>String(n).split('').reduce((a,d)=>a+ +d,0)%3===0, 9:n=>String(n).split('').reduce((a,d)=>a+ +d,0)%9===0, 11:n=>String(n).split('').reverse().reduce((a,d,i)=>a+(i%2?-d:+d),0)%11===0, 7:n=>{ while(n>=70){ n=Math.floor(n/10)-2*(n%10); if(n<0) n=-n; } return n%7===0; }};
  function checkRules(R7=rules[7]){ const Rr=Object.assign({},rules,{7:R7}); for(let n=1;n<=100000;n++) for(const k of [3,7,9,11]) if(Rr[k](n)!==(n%k===0)) throw Error('rule for '+k+' wrong at '+n);
    return 'divisibility rules that only work in base 10: 3 and 9 by the digit sum, 11 by the alternating sum, 7 by “drop the last digit and subtract twice it”, each right for every number from 1 to 100,000'; }
  // 11 0.1 in binary
  function checkPointOne(eq=(a,b)=>a===b){ if(eq(0.1+0.2,0.3)) throw Error('binary floating point claimed exact for 0.1 + 0.2'); let s=0; for(let i=0;i<10;i++) s+=0.1; if(eq(s,1)) throw Error('ten 0.1s claimed to make 1'); let exact=0; for(let k=1;k<=9;k++){ const [a,b]=Q(k,10); if((b&(b-1n))===0n) exact++; } if(exact!==1) throw Error('tenths exact in binary: '+exact); let t=0n; for(let i=0;i<10;i++) t+=1n; if(t!==10n) throw Error('decimal');
    return 'why a decimal engine: in binary floating point 0.1 + 0.2 = '+(0.1+0.2)+' and ten 0.1s make '+s+'; of the tenths 0.1 … 0.9 only 0.5 is exact in binary, while counted in tenths (as Babbage’s wheels did) every one is exact'; }
  // 12 the store: 50 digits
  function checkStore(cap=50,claim=41){ let f=1n, n=1; while((f*BigInt(n+1)).toString().length<=cap){ n++; f*=BigInt(n); } if(n!==claim) throw Error('largest factorial in '+cap+' digits is '+n+'!, not '+claim+'!');
    return 'the store: with 50 decimal digits a column holds up to 41! ('+f.toString().length+' digits) but not 42! ('+(f*42n).toString().length+'); the fractions of Note G, up to B7 = −1/30, need only a few'; }
  // 13 Luhn
  const luhnSum=(s,double=true)=>s.split('').reverse().reduce((a,c,i)=>{ let d=+c; if(double&&i%2===1){ d*=2; if(d>9) d-=9; } return a+d; },0)%10;
  function checkLuhn(double=true){ const R=lcg(13); let single=0, st=0, tr=0, tt=0; const miss=new Set(); for(let i=0;i<20000;i++){ let s=''; for(let k=0;k<15;k++) s+=Math.floor(R()*10); const c=(10-luhnSum(s+'0',double))%10; s+=c; if(luhnSum(s,double)!==0) throw Error('check digit');
      const j=Math.floor(R()*16); let d; do{ d=String(Math.floor(R()*10)); }while(d===s[j]); st++; if(luhnSum(s.slice(0,j)+d+s.slice(j+1),double)!==0) single++;
      if(s[j]!==s[j+1]&&j<15){ tt++; const t=s.slice(0,j)+s[j+1]+s[j]+s.slice(j+2); if(luhnSum(t,double)!==0) tr++; else miss.add([s[j],s[j+1]].sort().join('')); } }
    if(single!==st) throw Error('a single wrong digit slipped through'); if(!(tr/tt>.95)) throw Error('swaps caught only '+tr+'/'+tt); if([...miss].join()!=='09') throw Error('missed swaps '+[...miss]);
    return 'a modern base-10 check digit (Luhn, 1954): every one of 20,000 single wrong digits is caught, and '+(100*tr/tt).toFixed(1)+'% of swapped neighbours, missing only 09 ↔ 90; better than casting out nines on page 6'; }
  // 14 the sandpile: carries that cascade (Bak, Tang and Wiesenfeld, 1987)
  function sandpile({N=48,grains=30000,diss=0,R=lcg(14)}={}){ const Z=new Uint8Array(N*N), S=[], st=[]; for(let g=0;g<grains;g++){ const i=Math.floor(R()*N*N); Z[i]++; let size=0; if(Z[i]>=4) st.push(i); while(st.length){ const j=st.pop(); if(Z[j]<4) continue; Z[j]-=4; size++; if(Z[j]>=4) st.push(j); const x=j%N, y=(j-x)/N; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx, Y=y+dy; if(X<0||Y<0||X>=N||Y>=N) continue; if(diss&&R()<diss) continue; const k=Y*N+X; Z[k]++; if(Z[k]>=4) st.push(k); } } if(g>=grains/2) S.push(size); } let m=0; for(const v of Z) m+=v; return {density:m/(N*N),sizes:S,Z}; }
  function checkSandpile(f=sandpile){ const a=f({}), b=f({diss:.1}); const big=s=>s.sizes.filter(v=>v>=200).length, mx=s=>Math.max(...s.sizes);
    if(!(a.density>2.0&&a.density<2.2)) throw Error('density '+a.density); if(!(mx(a)>1000&&big(a)>100)) throw Error('no large avalanches: max '+mx(a)); if(!(mx(b)*5<mx(a)&&big(b)*20<big(a))) throw Error('control (leaky carries) avalanches as large: '+mx(b));
    return 'carries that cascade: drop 30,000 grains one at a time on a 48 × 48 board; any square holding 4 hands one to each neighbour, like a digit overflowing; nobody tunes it, yet the board settles at '+a.density.toFixed(3)+' grains per square (the critical value is near 2.125) and avalanches come in every size, from none to '+mx(a).toLocaleString('en')+' topplings ('+big(a)+' of 200 or more); when 10% of passed grains leak away (control) the largest is '+mx(b)+' and only '+big(b)+' reach 200 (Bak, Tang and Wiesenfeld, 1987)'; }
  const CHECKS=[['1','checkPlace'],['2','checkDifference'],['3','checkBernoulli'],['4','checkCarry'],['5','checkReptend'],['6','checkNines'],['7','checkBriggs'],['8','checkLoop'],['9','checkBenford'],['10','checkRules'],['11','checkPointOne'],['12','checkStore'],['13','checkLuhn']];
  const API={lcg,Q,qs,toDec,checkPlace,tabulate,checkDifference,modernB,adaB,checkBernoulli,rippleAdd,anticipate,checkCarry,period,checkReptend,droot,checkNines,L5,checkBriggs,engineSum,checkLoop,checkBenford,rules,checkRules,checkPointOne,checkStore,luhnSum,checkLuhn,sandpile,checkSandpile,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkSandpile();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=ADA_LIB;
