// Eight new spheres for Mayhem, one more for each steward. Pure functions + LIT checks (no DOM),
// embedded verbatim in each page and run by the Node test.
const NEW_SIMS=(function(){
  'use strict';
  // I · Rule 110
  function ca(rule,W,seedAt){ let row=new Uint8Array(W); row[seedAt]=1; return { row:()=>row, step(){ const n=new Uint8Array(W); for(let i=0;i<W;i++){ const l=i?row[i-1]:0, c=row[i], r=i<W-1?row[i+1]:0; n[i]=(rule>>((l<<2)|(c<<1)|r))&1; } row=n; return row; } }; }
  function checkRule110(){ const want={'111':0,'110':1,'101':1,'100':0,'011':1,'010':1,'001':1,'000':0};
    for(const k in want){ const v=(110>>parseInt(k,2))&1; if(v!==want[k]) throw Error('neighbourhood '+k+' gives '+v); }
    const a=ca(110,120,100); for(let t=0;t<60;t++){ const r=a.step(); for(let i=101;i<120;i++) if(r[i]) throw Error('grew to the right at step '+t); }
    let live=0; for(const v of a.row()) live+=v; if(live<20) throw Error('did not grow left');
    return 'all 8 neighbourhoods match 01101110; from one cell it grows only to the left (60 steps, '+live+' live)'; }
  // II · Feigenbaum, from superstable parameters: f^(2^n)(1/2) = 1/2
  const f=(r,x)=>r*x*(1-x);
  function g(r,n){ let x=.5; for(let i=0;i<(1<<n);i++) x=f(r,x); return x-.5; }
  function superstable(n,guess){ let r=guess; for(let it=0;it<60;it++){ const h=1e-9, y=g(r,n), d=(g(r+h,n)-y)/h; const s=y/d; r-=s; if(Math.abs(s)<1e-14) break; } return r; }
  function ladder(k){ const R=[superstable(0,2.1),superstable(1,3.2)]; for(let n=2;n<k;n++) R.push(superstable(n,R[n-1]+(R[n-1]-R[n-2])/4.669)); return R; }
  function checkFeigenbaum(){ const R=ladder(7), d=[]; for(let i=1;i<R.length-1;i++) d.push((R[i]-R[i-1])/(R[i+1]-R[i]));
    if(Math.abs(R[0]-2)>1e-9||Math.abs(R[1]-(1+Math.sqrt(5)))>1e-9) throw Error('not the logistic map: R0 '+R[0]+', R1 '+R[1]);
    const last=d[d.length-1], err=Math.abs(last-4.669201609)/4.669201609; if(err>.002) throw Error('delta '+last.toFixed(5)+' is '+(err*100).toFixed(2)+'% off');
    return 'superstable r = '+R.slice(0,5).map(v=>v.toFixed(6)).join(', ')+'…; ratio '+last.toFixed(5)+' vs 4.66920 ('+(err*100).toFixed(3)+'% off)'; }
  // III · the abelian sandpile: the order of drops does not matter
  function pile(W,H){ const g=new Uint8Array(W*H); return { g, drop(x,y){ g[y*W+x]++; const st=[y*W+x]; while(st.length){ const i=st.pop(); if(g[i]<4) continue; g[i]-=4; const x0=i%W, y0=(i/W)|0; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const nx=x0+dx, ny=y0+dy; if(nx<0||ny<0||nx>=W||ny>=H) continue; const j=ny*W+nx; g[j]++; if(g[j]>=4) st.push(j); } if(g[i]>=4) st.push(i); } } }; }
  function checkAbelian(){ const W=31,H=31, A=pile(W,H), B=pile(W,H);
    for(let i=0;i<400;i++) A.drop(10,15); for(let i=0;i<400;i++) A.drop(20,15);
    for(let i=0;i<400;i++){ B.drop(20,15); B.drop(10,15); }
    for(let i=0;i<W*H;i++) if(A.g[i]!==B.g[i]) throw Error('orders disagree at cell '+i);
    const C=pile(31,31); for(let i=0;i<1500;i++) C.drop(15,15); for(let y=0;y<31;y++) for(let x=0;x<31;x++) if(C.g[y*31+x]!==C.g[y*31+30-x]||C.g[y*31+x]!==C.g[x*31+y]) throw Error('a centre pile is not symmetric at '+x+','+y);
    return '400 grains at each of two points, dropped in two different orders: identical tables, cell for cell; 1,500 at the centre: mirror-symmetric both ways'; }
  // IV · Sprague-Grundy for the subtraction game {1,3,4}
  function grundy(n,S=[1,3,4]){ const G=[0]; for(let i=1;i<=n;i++){ const seen=new Set(S.filter(s=>s<=i).map(s=>G[i-s])); let m=0; while(seen.has(m)) m++; G.push(m); } return G; }
  function checkGrundy(){ const G=grundy(70), P=[0,1,0,1,2,3,2]; for(let i=0;i<=70;i++) if(G[i]!==P[i%7]) throw Error('G('+i+') = '+G[i]);
    return 'Grundy values for take 1, 3 or 4 repeat 0,1,0,1,2,3,2 with period 7 (checked to 70)'; }
  // V · Rössler attractor (RK4)
  function ross(p,dt,a=.2,b=.2,c=5.7){ const F=([x,y,z])=>[-y-z,x+a*y,b+z*(x-c)];
    const k1=F(p),k2=F(p.map((v,i)=>v+dt/2*k1[i])),k3=F(p.map((v,i)=>v+dt/2*k2[i])),k4=F(p.map((v,i)=>v+dt*k3[i])); return p.map((v,i)=>v+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])); }
  function checkRossler(){ let p=[1,1,0], lo=1e9, hi=-1e9, zmax=0; for(let i=0;i<60000;i++){ p=ross(p,.01); if(i>5000){ lo=Math.min(lo,p[0]); hi=Math.max(hi,p[0]); zmax=Math.max(zmax,p[2]); } }
    if(!(lo>-12&&lo<-6&&hi>8&&hi<14&&zmax>10&&zmax<30)) throw Error('left the attractor: x '+lo.toFixed(1)+'..'+hi.toFixed(1)+', z max '+zmax.toFixed(1));
    return '60,000 RK4 steps: x stays in '+lo.toFixed(1)+'..'+hi.toFixed(1)+', z peaks at '+zmax.toFixed(1)+' (bounded spiral with fold)'; }
  // VI · hawk-dove replicator dynamics, V=2 C=4 -> hawks settle at V/C
  function replicate(p,V,C,dt){ const fH=p*(V-C)/2+(1-p)*V, fD=(1-p)*V/2; return p+dt*p*(1-p)*(fH-fD); }
  function checkHawkDove(){ const out=[]; for(const p0 of [.05,.5,.95]){ let p=p0; for(let i=0;i<20000;i++) p=replicate(p,2,4,.01); if(Math.abs(p-.5)>1e-3) throw Error('from '+p0+' settled at '+p); out.push(p.toFixed(4)); }
    return 'V=2, C=4: from 5%, 50% and 95% hawks the population settles at '+out.join(', ')+' = V/C'; }
  // VII · pendulum period against amplitude (RK4 vs the exact AGM formula)
  function agm(a,b){ for(let i=0;i<30;i++){ const m=(a+b)/2; b=Math.sqrt(a*b); a=m; } return a; }
  function exactPeriod(th0,g=9.81,L=1){ return 2*Math.PI*Math.sqrt(L/g)/agm(1,Math.cos(th0/2)); }
  function swing(th,w,dt,g=9.81,L=1){ const F=([t,v])=>[v,-g/L*Math.sin(t)]; const s=[th,w], k1=F(s),k2=F(s.map((v,i)=>v+dt/2*k1[i])),k3=F(s.map((v,i)=>v+dt/2*k2[i])),k4=F(s.map((v,i)=>v+dt*k3[i])); return s.map((v,i)=>v+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])); }
  function measured(th0){ let s=[th0,0], t=0, dt=.0005, prev=s[1], cross=0, t0=0; while(cross<3&&t<60){ s=swing(s[0],s[1],dt); t+=dt; if(prev<0&&s[1]>=0){ cross++; if(cross===1) t0=t; } prev=s[1]; } return (t-t0)/2; }
  function checkPendulum(){ const rows=[]; for(const deg of [5,90,170]){ const th=deg*Math.PI/180, a=measured(th), e=exactPeriod(th), err=Math.abs(a-e)/e; if(err>.002) throw Error(deg+'°: '+a.toFixed(4)+' s vs '+e.toFixed(4)); rows.push(deg+'° '+e.toFixed(3)+' s'); }
    return 'RK4 periods match 2π√(L/g)/AGM(1,cos θ/2) within 0.2%: '+rows.join(', '); }
  // VIII · a four-colour turmite (LLRR), reversible like Langton's ant
  function turmite(rule,W,H){ const g=new Uint8Array(W*H), n=rule.length; let x=W>>1,y=H>>1,d=0,steps=0; const DX=[0,1,0,-1],DY=[-1,0,1,0];
    return { g, get x(){return x;}, get y(){return y;}, get steps(){return steps;},
      step(){ const i=y*W+x, c=g[i]; d=(d+(rule[c]==='R'?1:3))&3; g[i]=(c+1)%n; x=(x+DX[d]+W)%W; y=(y+DY[d]+H)%H; steps++; },
      back(){ x=(x-DX[d]+W)%W; y=(y-DY[d]+H)%H; const i=y*W+x; g[i]=(g[i]+n-1)%n; d=(d+(rule[g[i]]==='R'?3:1))&3; steps--; },
      used(){ let k=0; for(const v of g) if(v) k++; return k; } }; }
  function checkTurmite(){ const t=turmite('LLRR',60,60); for(let i=0;i<3000;i++) t.step(); const mid=t.used(); for(let i=0;i<3000;i++) t.back();
    if(t.used()!==0||t.x!==30||t.y!==30) throw Error('did not run backwards to an empty grid');
    const L=turmite('RL',40,40); for(let i=0;i<600;i++) L.step(); let ones=0; for(const v of L.g) ones+=v;
    return 'LLRR: 3,000 steps forward ('+mid+' cells painted) and 3,000 back to an empty grid; "RL" is Langton\'s ant ('+ones+' black after 600)'; }
  return {ca,checkRule110,f,ladder,checkFeigenbaum,pile,checkAbelian,grundy,checkGrundy,ross,checkRossler,replicate,checkHawkDove,exactPeriod,swing,checkPendulum,turmite,checkTurmite};
})();
if(typeof module!=='undefined') module.exports=NEW_SIMS;
