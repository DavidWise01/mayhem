const N=require('/home/claude/mayhem/blueprintlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
const faults=[
 ['books: equal offsets',()=>N.checkBooks(n=>[...Array(n)].map((_,i)=>i*.25))],
 ['petersburg: cap counted twice',()=>N.checkPetersburg(k=>N.petersburgTrunc(k)+.5)],
 ['box: counts boxes not coins',()=>N.checkBox(()=>.5)],
 ['beauty: one awakening each',()=>N.checkBeauty((T,R)=>{ let h=0; for(let t=0;t<T;t++) if(R()<.5) h++; return {perAwakening:h/T,perRun:h/T}; })],
 ['horn: radius not squared',()=>N.checkHorn(L=>({V:Math.PI*Math.log(L),A:N.horn(L).A}))],
 ['takagi: drops the 1/2^n',()=>N.checkTakagi(x=>{ let s=0,p=1; for(let n=0;n<52;n++){ const y=p*x; s+=Math.abs(y-Math.round(y))/(n+1); p*=2; } return s; })],
 ['cantor: linear ramp',()=>N.checkCantor(x=>x)],
 ['thomae: 1/p instead of 1/q',()=>N.checkThomae((p,q)=>{ const g=N.gcd(p,q); return 1/Math.max(1,p/g); })],
 ['rearrange: natural order only',()=>N.checkRearrange((t,n)=>{ let a=0; for(let k=1;k<=n;k++) a+=(k%2?1:-1)/k; return a; })],
 ['hotel: a + b collides',()=>N.checkHotel((a,b)=>a*b+a+b)],
 ['regression: slope 1',()=>N.checkRegress((n,rho,R)=>N.regress(n,1-1e-9,R))],
 ['birthday: no collisions until N/2',()=>N.checkBirthday((Nn,R)=>Nn/2)],
 ['sylvester: counts all lines',()=>N.checkSG(P=>0)],
 ['erdos: longest increasing only',()=>N.checkES(a=>{ const n=a.length, up=new Array(n).fill(1); for(let i=0;i<n;i++) for(let j=0;j<i;j++) if(a[j]<a[i]) up[i]=Math.max(up[i],up[j]+1); return Math.max(...up); })],
 ['voter: coin flips',()=>N.checkVoter(o=>N.voter(Object.assign({},o,{copy:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); console.log(N.checkAll(U).slice(0,80));
