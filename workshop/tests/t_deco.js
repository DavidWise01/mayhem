const N=require('/home/claude/mayhem/decolib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
const faults=[
 ['urn: replaces without adding',()=>N.checkUrn(n=>{ const P=new Float64Array(n+1); for(let k=0;k<=n;k++){ let c=1; for(let i=1;i<=k;i++) c=c*(n-k+i)/i; P[k]=c/2**n; } return P; })],
 ['pancake: flips only the top 2',()=>N.checkPancake(n=>({max:N.pancakeNumber(n).max+(n>4?1:0),count:N.pancakeNumber(n).count}))],
 ['frobenius: forgets the 20s',()=>N.checkFrobenius(c=>N.frobenius(c.filter(x=>x!==20)))],
 ['egypt: floor instead of ceiling',()=>N.checkEgypt((p,q)=>{ p=BigInt(p); q=BigInt(q); const o=[]; let g=0; while(p>0n&&g++<40){ const d=q/p+(q%p?0n:0n)||1n; o.push(d); [p,q]=[p*d-q,q*d]; if(p<0n) break; } return o; })],
 ['gasket: wrong reflection',()=>N.checkGasket(()=>{ const q=N.gasket(); q.push([-1,2,2,4]); return q; })],
 ['tautochrone: straight ramp passed as cycloid',()=>N.checkTautochrone((c,y)=>N.slideTime(N.RAMP,y))],
 ['konigsberg: rule used as brute force with a wrong degree count',()=>N.checkKonigsberg((n,E)=>true)],
 ['amicable: counts n itself as a divisor',()=>N.checkAmicable(N=>{ const s=new Uint32Array(N*2+1); for(let d=1;d<=N*2;d++) for(let m=d;m<=N*2;m+=d) s[m]+=d; const o=[]; for(let a=2;a<=N;a++){ const b=s[a]; if(b>a&&b<=2*N&&s[b]===a) o.push([a,b]); } return o; })],
 ['isoperimetric: area doubled',()=>N.checkIsoperimetric(P=>N.polyArea(P)*2)],
 ['steiner: one junction in the centre',()=>N.checkSteiner(()=>({len:2*Math.SQRT2,angles:[90,90,90]}))],
 ['lucas: starts at s = 3',()=>N.checkLucas(p=>{ if(p===2) return true; const M=(1n<<BigInt(p))-1n; let s=3n; for(let i=0;i<p-2;i++) s=(s*s-2n)%M; return s===0n; })],
 ['langford: counts mirrors twice',()=>N.checkLangford(n=>N.langford(n)*2)],
 ['bloom: single hash used k times',()=>N.checkBloom((m,k,n,R)=>N.bloom(m,1,n,R))],
 ['parking: cars of length 0.9',()=>N.checkParking((L,R)=>{ let p=0; const st=[L]; while(st.length){ const g=st.pop(); if(g<.9) continue; const x=R()*(g-.9); p++; st.push(x,g-.9-x); } return p/L; })],
 ['lanes: random sidesteps',()=>N.checkLanes(o=>N.lanes(Object.assign({},o,{smart:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); console.log(N.checkAll(U).slice(0,80));
