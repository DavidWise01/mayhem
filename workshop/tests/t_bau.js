const N=require('/home/claude/mayhem/bauhauslib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
const faults=[
 ['vdp: no pumping',()=>N.checkVdp((mu,x0)=>N.vdpAmp(0,x0))],
 ['henon: wrong b',()=>N.checkHenon((a,b,n)=>N.henonLyap(a,.25,n))],
 ['cat: determinant −1 map',()=>N.checkCat(n=>{ const P=new Int32Array(n*n); for(let y=0;y<n;y++) for(let x=0;x<n;x++) P[y*n+x]=((x+y)%n)*n+((x+2*y)%n); let c=Int32Array.from({length:n*n},(_,i)=>i),k=0; do{ const q=new Int32Array(n*n); for(let i=0;i<n*n;i++) q[i]=P[c[i]]; c=q; k++; }while(c.some((v,i)=>v!==i)&&k<10000); return k; })],
 ['boltzmann: leaks energy',()=>N.checkBoltzmann((n,s,R,sp)=>{ const E=N.exchange(n,s,R,sp); E[0]*=.9; return E; })],
 ['foucault: Coriolis doubled',()=>N.checkFoucault((Oz,T)=>N.foucault(2*Oz,T))],
 ['polarizers: probability cos not cos²',()=>N.checkPolarizers((n,ph,R)=>{ let t=0; for(let p=0;p<ph;p++){ let ang=R()*Math.PI, ok=true; for(let k=0;k<n&&ok;k++){ const a=n<2?0:k*Math.PI/(2*(n-1)); if(R()<Math.abs(Math.cos(a-ang))) ang=a; else ok=false; } if(ok) t++; } return t/ph; })],
 ['rutherford: force falls as 1/r³',()=>N.checkRutherford(b=>{ let st=[-2000,b,Math.SQRT2,0]; const f=([x,y,vx,vy])=>{ const r=Math.hypot(x,y), a=1/r**4; return [vx,vy,a*x,a*y]; }; while(Math.hypot(st[0],st[1])<4000&&!(st[0]>0&&Math.hypot(st[0],st[1])>2000)){ const r=Math.hypot(st[0],st[1]); st=N.rk4(f,st,Math.min(5,2e-3*Math.max(1,r))); } return Math.atan2(st[3],st[2]); })],
 ['grover: oracle without diffusion',()=>N.checkGrover((n,k,t)=>k===0?1/64:1/64)],
 ['prisoners: start at box 0',()=>N.checkPrisoners((R,c)=>{ if(!c) return N.prisoners(R,false); const n=100, box=[...Array(n).keys()]; for(let i=n-1;i>0;i--){ const j=(R()*(i+1))|0; [box[i],box[j]]=[box[j],box[i]]; } for(let p=0;p<n;p++){ let b=0, f=false; for(let t=0;t<50;t++){ if(box[b]===p){ f=true; break; } b=box[b]; } if(!f) return false; } return true; })],
 ['golomb: allows a repeated distance',()=>N.checkGolomb(n=>n<2?0:n===2?1:N.golomb(n)-1)],
 ['isbn: weights 1 everywhere',()=>N.checkISBN(d=>d.reduce((s,v)=>s+v,0)%11===0)],
 ['fft: twiddle sign flipped',()=>N.checkFFT((re,im)=>{ const [a,b]=N.dft(re,im.map(v=>-v)); return [a,b.map(v=>-v)].map((x,i)=>i?x:x.map((v,k)=>k===3?v+1e-6:v)); })],
 ['stern-gerlach: classical spin keeps memory',()=>N.checkSG((A,R)=>{ return A.length===3&&A[1]!==0?true:N.sgChain(A,R); })],
 ['two squares: tests p%4==3',()=>N.checkTwoSq(p=>p%4===3?[1,1]:N.twoSq(p))],
 ['naming: never collapse',()=>N.checkNaming(o=>N.naming(Object.assign({},o,{collapse:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); console.log(N.checkAll(U).slice(0,80));
