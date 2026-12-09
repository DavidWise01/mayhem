// BAUHAUS_LIB: fourteen Bauhaus subjects and the fifteenth (the naming game: a population agreeing on a word with no one in charge, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const BAUHAUS_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const rk4=(f,y,h)=>{ const k1=f(y), k2=f(y.map((v,i)=>v+h/2*k1[i])), k3=f(y.map((v,i)=>v+h/2*k2[i])), k4=f(y.map((v,i)=>v+h*k3[i])); return y.map((v,i)=>v+h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])); };
  // 1 van der Pol
  function vdpAmp(mu,x0,T=200,h=.01){ const f=([x,v])=>[v,mu*(1-x*x)*v-x]; let y=[x0,0], amp=0; for(let t=0;t<T;t+=h){ y=rk4(f,y,h); if(t>T-30) amp=Math.max(amp,Math.abs(y[0])); } return amp; }
  function checkVdp(f=vdpAmp){ const a=f(.1,.5), b=f(.1,3); if(Math.abs(a-2)>.02||Math.abs(b-2)>.02) throw Error('limit-cycle amplitude '+a.toFixed(4)+' and '+b.toFixed(4)+', expected 2');
    const c=f(0,.5); if(Math.abs(c-.5)>.01) throw Error('control: with μ = 0 the swing changed to '+c);
    return 'van der Pol’s oscillator (μ = 0.1): started small (0.5) or large (3.0), both settle onto the same loop of amplitude '+a.toFixed(3)+' and '+b.toFixed(3)+' (theory 2 for small μ); with μ = 0 (control, no pumping) a swing of 0.5 stays '+c.toFixed(3); }
  // 2 the Hénon map
  function henonLyap(a=1.4,b=.3,n=100000){ let x=.1,y=.1, v1=[1,0], v2=[0,1], s1=0, s2=0;
    for(let i=0;i<n+100;i++){ const J=[[-2*a*x,1],[b,0]]; [x,y]=[1-a*x*x+y,b*x]; let u1=[J[0][0]*v1[0]+J[0][1]*v1[1],J[1][0]*v1[0]+J[1][1]*v1[1]], u2=[J[0][0]*v2[0]+J[0][1]*v2[1],J[1][0]*v2[0]+J[1][1]*v2[1]];
      const n1=Math.hypot(...u1); u1=u1.map(v=>v/n1); const d=u2[0]*u1[0]+u2[1]*u1[1]; u2=[u2[0]-d*u1[0],u2[1]-d*u1[1]]; const n2=Math.hypot(...u2); u2=u2.map(v=>v/n2); if(i>=100){ s1+=Math.log(n1); s2+=Math.log(n2); } v1=u1; v2=u2; } return [s1/n,s2/n]; }
  function checkHenon(f=henonLyap){ const [l1,l2]=f(); if(Math.abs(l1-.419)>.01) throw Error('largest Lyapunov exponent '+l1.toFixed(4)+', expected 0.419'); if(Math.abs(l1+l2-Math.log(.3))>1e-6) throw Error('exponents sum to '+(l1+l2)+', not ln 0.3');
    const [p1]=f(.2,.3,20000); if(!(p1<0)) throw Error('control: a = 0.2 should settle to a fixed point, got λ = '+p1);
    return 'Hénon’s map (a = 1.4, b = 0.3): nearby starts drift apart at λ₁ = '+l1.toFixed(4)+' per step (chaos), while the area shrinks exactly as λ₁ + λ₂ = ln 0.3 = −1.2040; at a = 0.2 (control) it settles, λ₁ = '+p1.toFixed(3); }
  // 3 Arnold's cat map
  function catPeriod(N){ const P=new Int32Array(N*N); for(let y=0;y<N;y++) for(let x=0;x<N;x++) P[y*N+x]=((x+2*y)%N)*N+((x+y)%N); // (x, y) → (x + y, x + 2y): the matrix [[1,1],[1,2]], determinant 1
    let cur=Int32Array.from({length:N*N},(_,i)=>i), k=0; do{ const nx=new Int32Array(N*N); for(let i=0;i<N*N;i++) nx[i]=P[cur[i]]; cur=nx; k++; }while(cur.some((v,i)=>v!==i)&&k<10000); return k; }
  function matOrder(N){ let M=[[1,0],[0,1]], k=0; const A=[[1,1],[1,2]]; do{ M=[[(M[0][0]*A[0][0]+M[0][1]*A[1][0])%N,(M[0][0]*A[0][1]+M[0][1]*A[1][1])%N],[(M[1][0]*A[0][0]+M[1][1]*A[1][0])%N,(M[1][0]*A[0][1]+M[1][1]*A[1][1])%N]]; k++; }while(!(M[0][0]%N===1%N&&M[0][1]===0&&M[1][0]===0&&M[1][1]%N===1%N)&&k<10000); return k; }
  function checkCat(f=catPeriod){ for(const N of [5,10,32,64,101]){ const a=f(N), b=matOrder(N); if(a!==b) throw Error('N = '+N+': picture returns after '+a+' steps, the matrix has order '+b); }
    if(f(32)!==24||f(64)!==48) throw Error('powers of two: '+f(32)+', '+f(64)+' (expected half the Pisano period, 3·2^(k−2))');
    return 'Arnold’s cat map stretches a picture and wraps it round, scrambling it beyond recognition, yet a 101 × 101 picture comes back exactly after '+f(101)+' steps and a 64 × 64 one after 48 (half the Fibonacci Pisano period), the order of [[1,1],[1,2]] mod N, computed both ways'; }
  // 4 the Boltzmann exchange
  function exchange(N,steps,R,split=true){ const E=new Float64Array(N).fill(1); for(let s=0;s<steps;s++){ const i=(R()*N)|0; let j=(R()*N)|0; if(j===i) j=(j+1)%N; const tot=E[i]+E[j], u=split?R():.5; E[i]=u*tot; E[j]=tot-E[i]; } return E; }
  function checkBoltzmann(f=exchange){ const E=f(5000,400000,lcg(4)), tot=E.reduce((a,b)=>a+b,0); if(Math.abs(tot-5000)>1e-6) throw Error('energy created or lost: '+tot);
    const p1=E.filter(e=>e>1).length/5000, p2=E.filter(e=>e>2).length/5000, v=E.reduce((a,e)=>a+(e-1)**2,0)/5000; if(Math.abs(p1-Math.exp(-1))>.02||Math.abs(p2-Math.exp(-2))>.015) throw Error('not exponential: P(E > 1) = '+p1+', P(E > 2) = '+p2); if(Math.abs(v-1)>.08) throw Error('variance '+v);
    const C=f(5000,400000,lcg(4),false); const sd=Math.sqrt(C.reduce((a,e)=>a+(e-1)**2,0)/5000); if(sd>.01) throw Error('control: equal sharing spread the energy anyway');
    return '5,000 particles each start with 1 unit of energy; random pairs pool theirs and split it at random: energy is kept exactly, and the shares settle into Boltzmann’s exponential law, '+(p1*100).toFixed(1)+'% above average (e⁻¹ = 36.8%), '+(p2*100).toFixed(1)+'% above twice (e⁻² = 13.5%); splitting fifty-fifty (control) keeps everyone equal'; }
  // 5 Foucault's pendulum
  function foucault(Oz,T=120,h=.01){ const f=([x,y,vx,vy])=>[vx,vy,-x+2*Oz*vy,-y-2*Oz*vx]; let st=[1,0,0,0]; let sxx=0,syy=0,sxy=0;
    for(let t=0;t<T;t+=h){ st=rk4(f,st,h); if(t>T-TAU){ sxx+=st[0]*st[0]; syy+=st[1]*st[1]; sxy+=st[0]*st[1]; } } // the swing plane is the long axis of the last swing
    return .5*Math.atan2(2*sxy,sxx-syy); }
  function checkFoucault(f=foucault){ const Oz=.01, T=120, ang=f(Oz,T), want=-Oz*(T-PI); /* the swing plane is read over the last swing, centred π before the end */ if(Math.abs(ang-want)>.02) throw Error('swing plane turned '+ang.toFixed(4)+' rad, expected −Ω sin φ · t = '+want.toFixed(4));
    const z=f(0,T); if(Math.abs(z)>1e-6) throw Error('control: on a non-turning Earth the plane still turned');
    const phi=48.846*PI/180, sid=23.9345, per=sid/Math.sin(phi);
    return 'a pendulum on a turning floor: its swing plane turns at −Ω sin φ, '+(-ang).toFixed(3)+' rad over the run (theory '+(-want).toFixed(3)+'); on a still floor (control) it does not turn; in Paris (48.85° N) one full turn takes '+per.toFixed(1)+' hours'; }
  // 6 three polarizers
  const malus=N=>N<2?.5:.5*Math.cos(PI/(2*(N-1)))**(2*(N-1)); // N filters stepping from 0° to 90° in equal turns
  function polarizers(N,photons,R){ let through=0; for(let p=0;p<photons;p++){ let ang=R()*PI, alive=true; for(let k=0;k<N&&alive;k++){ const a=N<2?0:k*PI/(2*(N-1)); if(R()<Math.cos(a-ang)**2) ang=a; else alive=false; } if(alive) through++; } return through/photons; }
  function checkPolarizers(f=polarizers){ const c=f(2,100000,lcg(2)); if(c>0) throw Error('two crossed filters let '+c+' through');
    const o=f(1,100000,lcg(1)); if(Math.abs(o-.5)>.005) throw Error('one filter passed '+o+' of unpolarised light');
    for(const N of [3,4,11]){ const m=f(N,200000,lcg(N)), th=malus(N); if(Math.abs(m-th)>.005) throw Error(N+' filters: '+m+', Malus gives '+th); }
    return 'one polarizer passes half of ordinary light; two crossed at 90° pass none; slip a third between them at 45° and '+(malus(3)*100).toFixed(1)+'% gets through (200,000 photons, each kept with chance cos²: '+(f(3,200000,lcg(3))*100).toFixed(1)+'%); eleven filters stepping round to 90° pass '+(malus(11)*100).toFixed(1)+'%, and a hundred pass '+(malus(100)*100).toFixed(1)+'%'; }
  // 7 Rutherford scattering
  function scatter(b,k=1,E=1){ let st=[-2000,b,Math.sqrt(2*E),0]; const f=([x,y,vx,vy])=>{ const r=Math.hypot(x,y), a=k/r**3; return [vx,vy,a*x,a*y]; };
    while(Math.hypot(st[0],st[1])<4000&&!(st[0]>0&&Math.hypot(st[0],st[1])>2000)){ const r=Math.hypot(st[0],st[1]); st=rk4(f,st,Math.min(5,2e-3*Math.max(1,r))); } return Math.atan2(st[3],st[2]); }
  function checkRutherford(f=scatter){ const out=[]; for(const b of [.2,.5,1,2]){ const th=f(b), want=2*Math.atan(1/(2*b)); if(Math.abs(th-want)>2e-3) throw Error('aim '+b+': bent '+th.toFixed(5)+' rad, Rutherford says '+want.toFixed(5)); out.push((th*180/PI).toFixed(1)+'°'); }
    return 'α particles fired past a nucleus, traced step by step: aimed 0.2, 0.5, 1 and 2 units off-centre they bend '+out.join(', ')+', matching Rutherford’s tan(θ/2) = k/(2Eb) to a thousandth of a radian (Geiger and Marsden, 1909)'; }
  // 8 Grover's search
  function grover(n,k,target){ const N=1<<n; let a=new Float64Array(N).fill(1/Math.sqrt(N)); for(let it=0;it<k;it++){ a[target]=-a[target]; const m=a.reduce((s,v)=>s+v,0)/N; for(let i=0;i<N;i++) a[i]=2*m-a[i]; } return a[target]**2; }
  function checkGrover(f=grover){ const n=6, N=64, th=Math.asin(1/8); for(let k=0;k<=12;k++){ const p=f(n,k,37), w=Math.sin((2*k+1)*th)**2; if(Math.abs(p-w)>1e-12) throw Error('after '+k+' rounds '+p+' vs sin²((2k+1)θ) = '+w); }
    const best=Math.floor(PI/4*Math.sqrt(N)); if(best!==6) throw Error('best count '+best); if(!(f(n,12,37)<f(n,6,37))) throw Error('overcooking should hurt');
    return 'a quantum search through 64 drawers: after the best 6 rounds the right drawer is read out '+(f(n,6,37)*100).toFixed(2)+'% of the time (a blind guess: 1.56%, and 6 rounds is about π/4·√64); the simulated amplitudes match sin²((2k + 1)θ) to 10⁻¹² for 0–12 rounds, and 12 rounds overshoots to '+(f(n,12,37)*100).toFixed(1)+'%'; }
  // 9 the 100 prisoners
  function prisoners(R,cycle=true){ const n=100, box=[...Array(n).keys()]; for(let i=n-1;i>0;i--){ const j=(R()*(i+1))|0; [box[i],box[j]]=[box[j],box[i]]; }
    for(let p=0;p<n;p++){ let found=false; if(cycle){ let b=p; for(let t=0;t<50;t++){ if(box[b]===p){ found=true; break; } b=box[b]; } } else { const seen=new Set(); while(seen.size<50) seen.add((R()*n)|0); for(const b of seen) if(box[b]===p){ found=true; break; } } if(!found) return false; } return true; }
  function checkPrisoners(f=prisoners){ let th=1; for(let k=51;k<=100;k++) th-=1/k; const R=lcg(100), T=20000; let w=0; for(let i=0;i<T;i++) if(f(R)) w++; if(Math.abs(w/T-th)>.01) throw Error('loop strategy freed them '+w/T+', theory '+th);
    let r=0; for(let i=0;i<2000;i++) if(f(R,false)) r++; if(r>0) throw Error('control: random guessing freed them');
    return '100 prisoners, 100 boxes, 50 looks each, all must find their own number: following the loop that starts at your own box frees everyone '+(w/T*100).toFixed(1)+'% of the time (theory 1 − Σ 1/k for k = 51…100 = '+(th*100).toFixed(2)+'%); random looking (control) never did in 2,000 tries (chance 2⁻¹⁰⁰)'; }
  // 10 Golomb rulers
  function golomb(n){ if(n===1) return 0; for(let L=n-1;;L++){ const marks=[0], used=new Uint8Array(L+1); const go=()=>{ if(marks.length===n) return marks[n-1]===L; const last=marks[marks.length-1]; for(let m=last+1;m<=L-(n-marks.length-1);m++){ let ok=true; const ds=[]; for(const x of marks){ const d=m-x; if(used[d]||ds.includes(d)){ ok=false; break; } ds.push(d); } if(!ok) continue; for(const d of ds) used[d]=1; marks.push(m); if(go()) return true; marks.pop(); for(const d of ds) used[d]=0; } return false; }; if(go()) return L; } }
  function checkGolomb(f=golomb){ const want=[0,1,3,6,11,17,25]; for(let n=1;n<=7;n++){ const L=f(n); if(L!==want[n-1]) throw Error(n+' marks: shortest ruler '+L+', known '+want[n-1]); }
    return 'rulers with marks where no two pairs are the same distance apart: the shortest for 2 to 7 marks are 1, 3, 6, 11, 17, 25 long (found by exhaustive search; 0 1 4 6 is the 4-mark one, measuring every length 1–6 exactly once)'; }
  // 11 the ISBN check digit
  const isbnOK=d=>d.reduce((s,v,i)=>s+(10-i)*v,0)%11===0;
  function isbnMake(R){ const d=[...Array(9)].map(()=>(R()*10)|0); let s=0; for(let i=0;i<9;i++) s+=(10-i)*d[i]; d.push((11-s%11)%11); return d; }
  function checkISBN(ok=isbnOK){ const R=lcg(11); let books=0, subs=0, swaps=0; while(books<2000){ const d=isbnMake(R); if(d[9]===10&&books%2) continue; books++; if(!ok(d)) throw Error('a valid number was rejected');
      for(let i=0;i<10;i++) for(let v=0;v<=10;v++){ if(v===d[i]||(v===10&&i<9)) continue; const e=d.slice(); e[i]=v; if(ok(e)) throw Error('a single wrong digit slipped through'); subs++; }
      for(let i=0;i<9;i++){ if(d[i]===d[i+1]) continue; const e=d.slice(); [e[i],e[i+1]]=[e[i+1],e[i]]; if(ok(e)) throw Error('a swap slipped through'); swaps++; } }
    const plain=d=>d.reduce((s,v)=>s+v,0)%10===0; let miss=0, tot=0; for(let t=0;t<500;t++){ const d=[...Array(10)].map(()=>(R()*10)|0); for(let i=0;i<9;i++){ if(d[i]===d[i+1]) continue; const e=d.slice(); [e[i],e[i+1]]=[e[i+1],e[i]]; tot++; if(plain(d)===plain(e)) miss++; } } if(miss!==tot) throw Error('control check behaved oddly');
    return 'ISBN-10 weights its digits 10, 9 … 1 and asks for a multiple of 11: across 2,000 books it caught all '+subs.toLocaleString('en')+' single wrong digits and all '+swaps.toLocaleString('en')+' swaps of neighbouring digits; a plain digit sum (control) misses every swap'; }
  // 12 the fast Fourier transform
  function fft(re,im){ const n=re.length; if(n===1) return [re.slice(),im.slice()]; const er=[],ei=[],or=[],oi=[]; for(let i=0;i<n;i+=2){ er.push(re[i]); ei.push(im[i]); or.push(re[i+1]); oi.push(im[i+1]); } const [Er,Ei]=fft(er,ei), [Or,Oi]=fft(or,oi), Rr=new Array(n), Ri=new Array(n);
    for(let k=0;k<n/2;k++){ const a=-TAU*k/n, c=Math.cos(a), s=Math.sin(a), tr=c*Or[k]-s*Oi[k], ti=c*Oi[k]+s*Or[k]; Rr[k]=Er[k]+tr; Ri[k]=Ei[k]+ti; Rr[k+n/2]=Er[k]-tr; Ri[k+n/2]=Ei[k]-ti; } return [Rr,Ri]; }
  function dft(re,im){ const n=re.length, Rr=new Array(n).fill(0), Ri=new Array(n).fill(0); for(let k=0;k<n;k++) for(let j=0;j<n;j++){ const a=-TAU*k*j/n; Rr[k]+=re[j]*Math.cos(a)-im[j]*Math.sin(a); Ri[k]+=re[j]*Math.sin(a)+im[j]*Math.cos(a); } return [Rr,Ri]; }
  function checkFFT(f=fft){ const n=1024, R=lcg(12), re=[...Array(n)].map(()=>R()-.5), im=[...Array(n)].map(()=>R()-.5); const [a,b]=f(re,im), [c,d]=dft(re,im); let err=0; for(let k=0;k<n;k++) err=Math.max(err,Math.abs(a[k]-c[k]),Math.abs(b[k]-d[k])); if(err>1e-9) throw Error('FFT and slow DFT differ by '+err);
    const E1=re.reduce((s,v,i)=>s+v*v+im[i]*im[i],0), E2=a.reduce((s,v,i)=>s+v*v+b[i]*b[i],0)/n; if(Math.abs(E1-E2)>1e-9) throw Error('Parseval fails');
    const [x,y]=f(a,b.map(v=>-v)); let back=0; for(let i=0;i<n;i++) back=Math.max(back,Math.abs(x[i]/n-re[i]),Math.abs(-y[i]/n-im[i])); if(back>1e-12) throw Error('inverse does not return the signal');
    return 'the fast Fourier transform of 1,024 random samples agrees with the slow textbook sum to '+err.toExponential(1)+' while doing about 10,000 multiplications instead of 1,000,000; energy is the same in both domains (Parseval), and transforming back returns the signal to 10⁻¹²'; }
  // 13 Stern–Gerlach in sequence
  function sgChain(angles,R){ // spin starts up along the first axis; each magnet measures along its angle; returns the fraction ending "up" along the last
    let dir=angles[0]; for(let k=1;k<angles.length;k++){ const p=Math.cos((angles[k]-dir)/2)**2; dir=R()<p?angles[k]:angles[k]+PI; } return Math.abs(Math.cos((dir-angles[angles.length-1])/2))>.5; }
  function checkSG(f=sgChain){ const run=(A,T=100000)=>{ const R=lcg(A.length*7+1); let u=0; for(let i=0;i<T;i++) if(f(A,R)) u++; return u/T; };
    const zz=run([0,0,0]); if(zz!==1) throw Error('measuring z twice should repeat the answer'); const zxz=run([0,PI/2,0]); if(Math.abs(zxz-.5)>.006) throw Error('z, x, z: '+zxz); const th=run([0,PI/3]); if(Math.abs(th-Math.cos(PI/6)**2)>.006) throw Error('60° magnet: '+th);
    return 'silver atoms through Stern–Gerlach magnets: measure up along z twice and it is up again 100% of the time; slip an x magnet between and the final z is a coin toss ('+(zxz*100).toFixed(1)+'%); tilt the second magnet 60° and '+(th*100).toFixed(1)+'% stay up (cos² 30° = 75%)'; }
  // 14 Fermat's two squares
  function twoSq(p){ for(let a=1;2*a*a<=p;a++){ const b=Math.round(Math.sqrt(p-a*a)); if(b*b+a*a===p) return [a,b]; } return null; }
  function checkTwoSq(f=twoSq){ let c=0; for(let p=2;p<10000;p++){ let pr=true; for(let d=2;d*d<=p;d++) if(p%d===0){ pr=false; break; } if(!pr) continue; const r=f(p), want=p===2||p%4===1; if(!!r!==want) throw Error(p+': '+(r?'is':'is not')+' a sum of two squares'); if(r){ c++; let n=0; for(let a=1;2*a*a<=p;a++){ const b=Math.round(Math.sqrt(p-a*a)); if(a*a+b*b===p) n++; } if(n!==1) throw Error(p+' has '+n+' ways'); } }
    return 'every prime below 10,000 that leaves 1 on division by 4 is a sum of two squares in exactly one way ('+c+' of them, e.g. 9,973 = '+f(9973).map(v=>v+'²').join(' + ')+'), and no prime that leaves 3 is (Fermat, 1640; Euler’s proof, 1749)'; }
  // ============ the fifteenth: the naming game (Steels 1995; Baronchelli et al. 2006) ============
  function naming({N=200,steps=60000,R,collapse=true}){ const inv=[...Array(N)].map(()=>[]); let next=0, wins=0, recent=[];
    const step=()=>{ const s=(R()*N)|0; let h=(R()*N)|0; if(h===s) h=(h+1)%N; if(!inv[s].length) inv[s].push(next++); const w=inv[s][(R()*inv[s].length)|0];
      const ok=inv[h].includes(w); if(ok&&collapse){ inv[s]=[w]; inv[h]=[w]; } else if(!ok) inv[h].push(w); recent.push(ok?1:0); if(recent.length>1000) recent.shift(); return ok; };
    for(let t=0;t<steps;t++) step(); const words=()=>{ const S=new Set(); for(const a of inv) for(const w of a) S.add(w); return S.size; };
    return {inv,step,words,rate:()=>recent.reduce((a,b)=>a+b,0)/Math.max(1,recent.length),N,invented:()=>next}; }
  function checkNaming(f=naming){ const on=f({R:lcg(31)}), off=f({R:lcg(31),collapse:false});
    if(on.words()!==1) throw Error('after 60,000 conversations the group still uses '+on.words()+' words'); if(on.rate()<.99) throw Error('success rate only '+on.rate());
    if(off.words()<10) throw Error('control: agents who never drop words agreed on one anyway');
    return 'the naming game: 200 agents, no dictionary and no leader; a speaker says a word, and if the listener knows it both forget every other word; after 60,000 chats '+on.invented()+' invented words have collapsed to 1 and '+(on.rate()*100).toFixed(0)+'% of chats succeed; agents who never let go of words (control) still carry '+off.words(); }
  const CHECKS=[['1','checkVdp'],['2','checkHenon'],['3','checkCat'],['4','checkBoltzmann'],['5','checkFoucault'],['6','checkPolarizers'],['7','checkRutherford'],['8','checkGrover'],['9','checkPrisoners'],['10','checkGolomb'],['11','checkISBN'],['12','checkFFT'],['13','checkSG'],['14','checkTwoSq']];
  const API={PI,TAU,lcg,rk4,vdpAmp,checkVdp,henonLyap,checkHenon,catPeriod,matOrder,checkCat,exchange,checkBoltzmann,foucault,checkFoucault,malus,polarizers,checkPolarizers,scatter,checkRutherford,grover,checkGrover,prisoners,checkPrisoners,golomb,checkGolomb,isbnOK,isbnMake,checkISBN,fft,dft,checkFFT,sgChain,checkSG,twoSq,checkTwoSq,naming,checkNaming,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const ng=checkNaming();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+ng+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=BAUHAUS_LIB;
