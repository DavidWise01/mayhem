// Plant one fault per steward in a copy of sims.js; the self-checks must throw for every one.
const fs=require('fs'), vm=require('vm'); const src=fs.readFileSync('/home/claude/mayhem/sims.js','utf8');
const plants=[['I rule 90 not 30','(30>>((l<<2)|(c<<1)|r))','(90>>((l<<2)|(c<<1)|r))'],['II logistic off by 0.1%','r*x*(1-x)','r*x*(1-x)*1.001'],
 ['III sandpile topples 3','g[i]-=4','g[i]-=3'],['IV nim uses OR','reduce((a,b)=>a^b,0)','reduce((a,b)=>a|b,0)'],['V lorenz rho 280','x*(28-z)-y','x*(280-z)-y'],
 ['VI sucker gets 1','CD:[0,5]','CD:[1,5]'],['VII pendulum Euler','return s.map((v,i)=>v+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])); }','return s.map((v,i)=>v+dt*k1[i]); }'],['VIII ant back wrong turn','d=(d+(g[i]?1:3))&3; steps--;','d=(d+(g[i]?3:1))&3; steps--;']];
for(const [n,a,b] of plants){ if(!src.includes(a)){ console.log(n,'PLANT DID NOT APPLY'); continue; } const ctx={module:{}}; vm.createContext(ctx); vm.runInContext(src.replace(a,b)+';this.S=MAYHEM_SIMS;',ctx);
  let msg='NOT CAUGHT'; try{ ctx.S.selfChecks(); }catch(e){ msg='caught: '+e.message.slice(0,60); } console.log(n.padEnd(26),msg); }
