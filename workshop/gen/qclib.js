// QC_LIB: Cellular Warfare XXVIII — quantum computing, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: Shor's algorithm factoring 15, simulated on a 12-qubit state vector — peaks at 0, 64, 128, 192 → period 4 → 3 × 5.
// 6 in: the machinery (the qubit, interference, the exponential state, Deutsch–Jozsa's one query, Grover's square root, no cloning).
// 6 out: the reality (the threshold theorem, coherence budgets, error pile-up, Grover against AES, 2^300 against atoms, the 2019 supremacy claim).
// v0+94: placeholders checked, house-name gate, and the new wire check (every index script parsed before commit).
const QC_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const d=Math.PI/180;
  // state vectors: real amplitudes suffice for these circuits (DJ, Grover); Shor uses the exact DFT of the register
  const hadamardAll=(v,n)=>{ const N=1<<n; let a=v.slice(); for(let q=0;q<n;q++){ const b=new Float64Array(N); for(let i=0;i<N;i++){ const j=i^(1<<q), s=Math.SQRT1_2; b[i]+=(i&(1<<q))? s*(a[j]-a[i]) : s*(a[i]+a[j]); } a=b; } return a; };
  const dj=(n,f)=>{ const N=1<<n; let v=new Float64Array(N); v[0]=1; v=hadamardAll(v,n); for(let x=0;x<N;x++) if(f(x)) v[x]=-v[x]; v=hadamardAll(v,n); return v[0]*v[0]; };
  const grover=(N,k)=>{ const th=Math.asin(1/Math.sqrt(N)); return Math.sin((2*k+1)*th)**2; };
  const shor=(a,Nn,q)=>{ const Q=1<<q, f=[]; let x=1; for(let i=0;i<Q;i++){ f.push(x); x=x*a%Nn; } const P=new Float64Array(Q); const vals=[...new Set(f)];
    for(const v of vals){ const xs=[]; for(let i=0;i<Q;i++) if(f[i]===v) xs.push(i); for(let y=0;y<Q;y++){ let re=0,im=0; for(const xx of xs){ const ang=2*Math.PI*xx*y/Q; re+=Math.cos(ang); im+=Math.sin(ang); } P[y]+=(re*re+im*im)/(Q*Q); } } return P; };
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const INPUTS={checkQubit:['90','60','30','1','0.75'],checkInterference:['50','1','2','0'],checkExponential:['40','50','16','2','1'],checkDJ:['3','5','1','2'],checkGrover:['4096','1024','25','512','4'],
    checkNoClone:['0.7071','0.5','1','2'],checkShor:['14','1','7','15','8','4','3','5','256','64','128','192','0.25','2'],checkThreshold:['97','3×10⁻³','3e-3','2024','10⁻¹⁴','10⁻³','10⁻²','25','0.1','2','1'],checkCoherence:['100','25','2'],
    checkPileup:['99','100','2014','0.999','1000','0.99'],checkAES:['256','2016','128','64','10⁶','2'],checkAtoms:['30','300','10⁸⁰','2'],checkSupremacy:['53','200','10000','2019','15','512','2022'],checkCritic:['5','3','2','1','1024','15']};

  // 1 · the qubit
  function checkQubit(theta=60){ const p0=Math.cos(theta*d/2)**2;
    if(!(Math.abs(p0-0.75)<1e-9)) throw Error('P(0) = '+p0.toFixed(4));
    return 'a qubit is a point on a sphere: |ψ⟩ = cos(θ/2)|0⟩ + e^{iφ} sin(θ/2)|1⟩; measuring gives 0 with probability cos²(θ/2), so a qubit tilted 60° from the pole reads 0 with probability '+p0.toFixed(4)+' and 1 with '+(1-p0).toFixed(4)+', and the measurement leaves it at whichever it gave'; }

  // 2 · interference
  function checkInterference(reps=2){ let v=new Float64Array([1,0]); for(let r=0;r<reps;r++) v=hadamardAll(v,1);
    if(!(Math.abs(v[0]-1)<1e-12&&Math.abs(v[1])<1e-12)) throw Error('after '+reps+' Hadamards: ['+v[0].toFixed(3)+', '+v[1].toFixed(3)+']');
    return 'a Hadamard gate turns |0⟩ into an even mix (|0⟩ + |1⟩)/√2, a 50:50 coin; a second Hadamard does not mix it further: the two paths to |1⟩ arrive with amplitudes +½ and −½ and cancel, leaving |0⟩ with amplitude '+v[0].toFixed(3)+': amplitudes add with signs, probabilities never do, and every quantum algorithm is built on that cancelling'; }

  // 3 · the exponential state
  function checkExponential(n=50){ const bytes=Math.pow(2,n)*16, pb=bytes/1e15;
    if(!(Math.abs(pb-18.01)<0.01)) throw Error(pb.toFixed(2)+' PB');
    return 'n qubits need 2ⁿ complex amplitudes to describe; at 16 bytes each, 50 qubits take '+pb.toFixed(2)+' petabytes to write down, and every added qubit doubles it; but a measurement returns only n bits, so the trick is to make the wrong answers cancel before reading'; }

  // 4 · Deutsch–Jozsa
  function checkDJ(n=3){ const N=1<<n, pc=dj(n,()=>0), pb=dj(n,x=>x&1), cl=N/2+1;
    if(!(Math.abs(pc-1)<1e-12&&pb<1e-12&&cl===5)) throw Error('P(0…0): constant '+pc.toFixed(3)+', balanced '+pb.toFixed(3)+', classical '+cl);
    return 'a hidden function on '+n+' bits is either constant or balanced; classically you may need '+cl+' of its '+N+' inputs to be sure; quantum, one query on an even superposition, then Hadamards: all-zeros comes out with probability '+pc.toFixed(0)+' if constant and '+pb.toFixed(0)+' if balanced (simulated on a '+N+'-amplitude state; Deutsch and Jozsa, 1992)'; }

  // 5 · Grover's square root
  function checkGrover(N=1024){ const k=Math.floor(Math.PI/4*Math.sqrt(N)), p=grover(N,k);
    if(!(k===25&&Math.abs(p-0.9995)<0.0005)) throw Error(k+' iterations, success '+p.toFixed(4));
    return 'to find one marked item among '+N+', a classical search checks '+(N/2)+' on average; Grover\'s algorithm rotates the state toward the answer by 2arcsin(1/√N) per step, and after ⌊(π/4)√N⌋ = '+k+' steps finds it with probability '+p.toFixed(4)+' (Grover, 1996): a square-root speed-up, proven optimal for unstructured search'; }

  // 6 · no cloning
  function checkNoClone(ov=Math.SQRT1_2){ const after=ov*ov;
    if(!(Math.abs(ov-0.7071)<0.0001&&Math.abs(after-0.5)<1e-4)) throw Error('overlap '+ov.toFixed(4)+' → '+after.toFixed(4));
    return 'a copier U|ψ⟩|0⟩ = |ψ⟩|ψ⟩ must keep overlaps (it is unitary), but copying squares them: |0⟩ and |+⟩ overlap '+ov.toFixed(4)+' before and would overlap '+after.toFixed(4)+' after; the two can only agree at 0 or 1, so no machine copies an unknown qubit (Wootters and Zurek, 1982): why quantum keys cannot be cloned, and why errors cannot be fixed by keeping backups'; }

  // 7 · CENTRE · Shor factors 15
  function checkShor(a=7){ if(gcd(a,15)!==1) throw Error('a = '+a+' shares a factor with 15: no period exists (and you have already found a factor by luck)'); const Nn=15, q=8, Q=1<<q, P=shor(a,Nn,q); const peaks=[...P].map((p,i)=>[p,i]).filter(x=>x[0]>1e-6).map(x=>x[1]); let r=1, x=a%Nn; while(x!==1){ x=x*a%Nn; r++; } const f1=gcd(Math.pow(a,r/2)-1,Nn), f2=gcd(Math.pow(a,r/2)+1,Nn);
    if(!(peaks.join(',')==='0,64,128,192'&&r===4&&f1*f2===15&&Math.min(f1,f2)===3)) throw Error('peaks '+peaks.join(',')+', period '+r+', factors '+f1+' × '+f2);
    return 'to factor 15, pick a = 7 and find the period of 7^x mod 15: an 8-qubit register in superposition, the function computed into a second register, then a quantum Fourier transform; simulated on all '+Q+' values, the register reads only '+peaks.join(', ')+', each with probability '+P[64].toFixed(4)+': multiples of '+Q+'/'+r+', so the period is '+r+'; then gcd(7² − 1, 15) = '+f1+' and gcd(7² + 1, 15) = '+f2+' (Shor, 1994; 15 first factored on real qubits in 2001)'; }

  // 8 · the threshold theorem
  function checkThreshold(p=1e-3){ const dd=25, pL=0.1*Math.pow(p/1e-2,(dd+1)/2), n=2*dd*dd;
    if(!(Math.abs(Math.log10(pL)+14)<0.01)) throw Error('logical error 10^'+Math.log10(pL).toFixed(2));
    return 'if each physical operation fails less often than a threshold (about 10⁻² for the surface code), spreading one logical qubit over more physical ones drives its error down exponentially: p_L ≈ 0.1(p/p_th)^{(d+1)/2}; at p = 10⁻³ and code distance 25, p_L = '+pL.toExponential(0)+', using about 2d² = '+n+' physical qubits per logical one'; }

  // 9 · the coherence budget
  function checkCoherence(T2=100){ const ops=T2*1e-6/25e-9;
    if(!(Math.abs(ops-4000)<1)) throw Error(ops.toFixed(0)+' gates');
    return 'a superconducting qubit keeps its phase for a coherence time of about 100 μs, and a two-qubit gate takes about 25 ns: '+ops.toFixed(0)+' gate times before the state blurs, far short of the millions of steps useful algorithms need, which is the whole case for error correction'; }

  // 10 · errors pile up
  function checkPileup(F=0.999){ const p=Math.pow(F,1000);
    if(!(Math.abs(p-0.3677)<0.0005)) throw Error('success '+p.toExponential(3));
    return 'at 0.999 fidelity per gate, a 1000-gate circuit runs clean with probability 0.999¹⁰⁰⁰ = '+p.toFixed(4)+'; at 0.99, '+Math.pow(0.99,1000).toExponential(1)+': without correction, depth is the enemy'; }

  // 11 · Grover against AES-128
  function checkAES(bits=128){ const it=Math.pow(2,bits/2), yrs=it/1e6/3.15576e7;
    if(!(Math.abs(Math.log10(yrs)-5.766)<0.01)) throw Error('years 10^'+Math.log10(yrs).toFixed(3));
    return 'Grover would cut a 128-bit key search from 2¹²⁸ to about 2⁶⁴ = '+it.toExponential(2)+' sequential steps; even at a million logical steps a second that is '+yrs.toExponential(2)+' years, and the steps cannot be split freely across machines: doubling key length undoes it, so symmetric ciphers survive'; }

  // 12 · 2^300 against the atoms
  function checkAtoms(n=300){ const lg=n*Math.log10(2);
    if(!(Math.abs(lg-90.31)<0.01)) throw Error('10^'+lg.toFixed(2));
    return '300 qubits have 2³⁰⁰ = 10^'+lg.toFixed(2)+' amplitudes, more numbers than there are atoms in the observable universe (about 10⁸⁰), by a factor of 10^'+(lg-80).toFixed(0)+': no classical computer could even store the state of a few hundred perfect qubits'; }

  // 13 · the 2019 supremacy claim (AMBER)
  function checkSupremacy(sec=200){ const claim=10000*3.15576e7/sec, sim=15*3600/sec;
    if(!(Math.abs(Math.log10(claim)-9.199)<0.01)) throw Error('claimed ratio 10^'+Math.log10(claim).toFixed(3));
    return 'in 2019 Google\'s 53-qubit Sycamore sampled random circuits in 200 s and claimed a classical supercomputer would need 10000 years, a ratio of '+claim.toExponential(2)+'; tensor-network methods then did the same task in about 15 hours on 512 GPUs (2022), '+sim.toFixed(0)+' times slower than the chip rather than '+claim.toExponential(1)+': a moving target (AMBER: classical methods keep improving, and the task has no use beyond the test)'; }

  const CRITIC=[
    ['LIT','checkQubit','Born rule'],['LIT','checkInterference','simulated'],['LIT','checkExponential','arithmetic'],
    ['LIT','checkDJ','simulated'],['LIT','checkGrover','exact rotation'],['LIT','checkNoClone','linearity'],
    ['LIT','checkShor','the strongest: a full simulation that factors'],['LIT','checkThreshold','a standard scaling, order of magnitude'],['LIT','checkCoherence','typical hardware numbers'],
    ['LIT','checkPileup','arithmetic'],['LIT','checkAES','arithmetic'],['LIT','checkAtoms','arithmetic'],['AMBER','checkSupremacy','a moving classical target']];
  const CLAIMS=[
    ['Grover gives a square-root speed-up', ()=>{ try{ return /= 25 steps/.test(checkGrover()); }catch(er){ return false; } }],
    ['Shor factors 15 into 3 and 5', ()=>{ try{ return /= 3 and gcd/.test(checkShor()); }catch(er){ return false; } }],
    ['a quantum computer tries every answer and reads the right one', ()=>1/1024>0.5],
    ['quantum computers break all encryption', ()=>Math.pow(2,64)/1e6/3.15576e7<100],
    ['you can copy an unknown qubit', ()=>Math.abs(Math.SQRT1_2-0.5)<1e-9]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('a quantum computer tries every answer and reads the right one'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: Shor on 15; weakest: the supremacy race; of five claims it accepts 2 and rejects 3: "it tries every answer and reads the right one" (reading an even superposition of 1024 gives the right one with probability '+(1/1024).toExponential(2)+'; the cancelling is the work), "it breaks all encryption" (AES-128 needs '+(Math.pow(2,64)/1e6/3.15576e7).toExponential(2)+' years even at Grover speed), and "you can copy a qubit" (overlaps '+Math.SQRT1_2.toFixed(4)+' against '+(0.5).toFixed(1)+')'; }

  const CHECKS=[['1','checkQubit'],['2','checkInterference'],['3','checkExponential'],['4','checkDJ'],['5','checkGrover'],['6','checkNoClone'],['7','checkShor'],['8','checkThreshold'],['9','checkCoherence'],['10','checkPileup'],['11','checkAES'],['12','checkAtoms'],['13','checkSupremacy']];
  const API={lcg,hadamardAll,dj,grover,shor,gcd,INPUTS,CRITIC,CLAIMS,checkQubit,checkInterference,checkExponential,checkDJ,checkGrover,checkNoClone,checkShor,checkThreshold,checkCoherence,checkPileup,checkAES,checkAtoms,checkSupremacy,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=QC_LIB;
