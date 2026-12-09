// The eight stewards of Mayhem as small pure simulations (no DOM), plus the self-checks that make them LIT.
// Shared verbatim by the page block and the Node test, so the test exercises the exact code that ships.
const MAYHEM_SIMS=(function(){
  'use strict';
  // I · Rule 30
  function rule30(W){ let row=new Uint8Array(W); row[W>>1]=1;
    return { row:()=>row, step(){ const n=new Uint8Array(W); for(let i=0;i<W;i++){ const l=row[(i+W-1)%W],c=row[i],r=row[(i+1)%W]; n[i]=(30>>((l<<2)|(c<<1)|r))&1; } row=n; return row; } }; }
  // II · logistic map, r sweeping
  const logistic=(r,x)=>r*x*(1-x);
  function attractor(r,burn,keep){ let x=.5; for(let i=0;i<burn;i++) x=logistic(r,x); const out=[]; for(let i=0;i<keep;i++){ x=logistic(r,x); out.push(x); } return out; }
  function period(r){ const a=attractor(r,3000,64); for(let p=1;p<=32;p++){ let ok=true; for(let i=p;i<a.length;i++) if(Math.abs(a[i]-a[i-p])>1e-6){ ok=false; break; } if(ok) return p; } return 0; }
  // III · Bak-Tang-Wiesenfeld sandpile
  function sandpile(W,H){ const g=new Uint8Array(W*H); let lost=0, added=0;
    return { g, W, H, get lost(){return lost;}, get added(){return added;},
      drop(x,y){ g[y*W+x]++; added++; let size=0, st=[y*W+x];
        while(st.length){ const i=st.pop(); if(g[i]<4) continue; g[i]-=4; size++; const x0=i%W, y0=(i/W)|0;
          for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const nx=x0+dx, ny=y0+dy; if(nx<0||ny<0||nx>=W||ny>=H){ lost++; continue; } const j=ny*W+nx; g[j]++; if(g[j]>=4) st.push(j); } if(g[i]>=4) st.push(i); }
        return size; },
      total(){ let s=0; for(const v of g) s+=v; return s; } }; }
  // IV · Nim
  const nimSum=h=>h.reduce((a,b)=>a^b,0);
  function perfectMove(h){ const s=nimSum(h); if(s===0){ const i=h.findIndex(v=>v>0); return [i,1]; } for(let i=0;i<h.length;i++){ const t=h[i]^s; if(t<h[i]) return [i,h[i]-t]; } return [0,1]; }
  // V · Lorenz (RK4)
  function lorenzStep(p,dt){ const f=([x,y,z])=>[10*(y-x),x*(28-z)-y,x*y-8/3*z];
    const k1=f(p), k2=f(p.map((v,i)=>v+dt/2*k1[i])), k3=f(p.map((v,i)=>v+dt/2*k2[i])), k4=f(p.map((v,i)=>v+dt*k3[i]));
    return p.map((v,i)=>v+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])); }
  // VI · iterated prisoner's dilemma, T5 R3 P1 S0
  const PAY={CC:[3,3],CD:[0,5],DC:[5,0],DD:[1,1]};
  const STRATS={
    'Tit-for-Tat':(me,them)=>them.length?them[them.length-1]:'C', 'Always Defect':()=>'D', 'Always Cooperate':()=>'C',
    'Grim':(me,them)=>them.includes('D')?'D':'C', 'Pavlov':(me,them)=>{ if(!me.length) return 'C'; const a=me[me.length-1], b=them[them.length-1]; return a===b?'C':'D'; },
    'Random':(me,them,R)=>R()<.5?'C':'D' };
  function match(a,b,rounds,R){ const ha=[],hb=[]; let sa=0,sb=0; for(let i=0;i<rounds;i++){ const x=STRATS[a](ha,hb,R), y=STRATS[b](hb,ha,R), p=PAY[x+y]; sa+=p[0]; sb+=p[1]; ha.push(x); hb.push(y); } return [sa,sb]; }
  // VII · double pendulum (equal masses and lengths, RK4)
  function dpDeriv([t1,w1,t2,w2],g=9.81,l=1){ const d=t1-t2, den=3-Math.cos(2*d);
    const a1=(-g*3*Math.sin(t1)-g*Math.sin(t1-2*t2)-2*Math.sin(d)*(w2*w2*l+w1*w1*l*Math.cos(d)))/(l*den);
    const a2=(2*Math.sin(d)*(w1*w1*l*2+g*2*Math.cos(t1)+w2*w2*l*Math.cos(d)))/(l*den);
    return [w1,a1,w2,a2]; }
  function dpStep(s,dt){ const k1=dpDeriv(s), k2=dpDeriv(s.map((v,i)=>v+dt/2*k1[i])), k3=dpDeriv(s.map((v,i)=>v+dt/2*k2[i])), k4=dpDeriv(s.map((v,i)=>v+dt*k3[i]));
    return s.map((v,i)=>v+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])); }
  function dpEnergy([t1,w1,t2,w2],g=9.81,l=1){ const T=.5*l*l*(2*w1*w1+w2*w2+2*w1*w2*Math.cos(t1-t2)), V=-g*l*(2*Math.cos(t1)+Math.cos(t2)); return T+V; }
  // VIII · Langton's ant (reversible)
  function ant(W,H){ const g=new Uint8Array(W*H); let x=W>>1, y=H>>1, d=0, steps=0; const DX=[0,1,0,-1], DY=[-1,0,1,0];
    return { g, get x(){return x;}, get y(){return y;}, get steps(){return steps;},
      step(){ const i=y*W+x; d=(d+(g[i]?3:1))&3; g[i]^=1; x=(x+DX[d]+W)%W; y=(y+DY[d]+H)%H; steps++; },
      back(){ x=(x-DX[d]+W)%W; y=(y-DY[d]+H)%H; const i=y*W+x; g[i]^=1; d=(d+(g[i]?1:3))&3; steps--; },
      black(){ let n=0; for(const v of g) n+=v; return n; } }; }

  // ---- self-checks: each must hold, or the page says FAIL and throws (the house rule)
  function selfChecks(){ const out=[];
    const ok=(name,cond,detail)=>{ if(!cond) throw Error(name+' failed: '+detail); out.push(name+': '+detail); };
    { const r=rule30(101); let col=''; for(let i=0;i<31;i++){ col+=r.row()[50]; r.step(); } ok('I Rule 30',col==='1101110011000101100100111010111','centre column of 31 rows matches the known sequence'); }
    { const a=attractor(2.5,2000,4); ok('II Logistic',Math.abs(a[3]-.6)<1e-9&&period(3.2)===2&&period(3.5)===4,'r=2.5 settles at 0.6; r=3.2 has period 2; r=3.5 has period 4'); }
    { const s=sandpile(21,21); for(let i=0;i<3000;i++) s.drop(10,10); let stable=true; for(const v of s.g) if(v>=4) stable=false; ok('III Sandpile',stable&&s.total()+s.lost===s.added,'3000 grains: every cell below 4, grains in = grains on table + grains off the edge'); }
    { ok('IV Nim',nimSum([3,4,5])===2&&nimSum(perfectMove([3,4,5]).length?[3,4,5].map((v,i)=>i===perfectMove([3,4,5])[0]?v-perfectMove([3,4,5])[1]:v):[1])===0,'nim-sum of 3,4,5 is 2; the perfect move leaves nim-sum 0'); }
    { let p=[1,1,1]; for(let i=0;i<20000;i++) p=lorenzStep(p,.005); ok('V Lorenz',p.every(Number.isFinite)&&Math.abs(p[0])<30&&p[2]>0&&p[2]<60,'20,000 RK4 steps stay on the bounded attractor'); }
    { const [a,b]=match('Tit-for-Tat','Always Defect',10); const [c,d]=match('Tit-for-Tat','Always Cooperate',10); ok('VI Dilemma',a===9&&b===14&&c===30&&d===30,'TFT vs Always Defect 10 rounds = 9 to 14; TFT vs Always Cooperate = 30 to 30'); }
    { let s=[2,0,2.5,0]; const e0=dpEnergy(s); for(let i=0;i<4000;i++) s=dpStep(s,.002); const drift=Math.abs((dpEnergy(s)-e0)/e0); ok('VII Pendulum',drift<.005,'energy drift '+(drift*100).toFixed(3)+'% over 4,000 RK4 steps'); }
    { const a=ant(40,40); for(let i=0;i<600;i++) a.step(); const mid=a.black(); for(let i=0;i<600;i++) a.back(); ok('VIII Langton',mid>0&&a.black()===0&&a.x===20&&a.y===20,'600 steps forward then 600 back returns to an empty grid at the start'); }
    return out; }
  return {rule30,logistic,attractor,period,sandpile,nimSum,perfectMove,lorenzStep,PAY,STRATS,match,dpStep,dpEnergy,ant,selfChecks};
})();
if(typeof module!=='undefined') module.exports=MAYHEM_SIMS;
