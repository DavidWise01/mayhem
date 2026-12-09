const fs=require('fs'),vm=require('vm');const src=fs.readFileSync('/home/claude/mayhem/newsims.js','utf8');
const P=[['I rule 111 not 110','v=(110>>parseInt(k,2))&1','v=(111>>parseInt(k,2))&1','checkRule110'],
 ['II map off 0.1%','const f=(r,x)=>r*x*(1-x);','const f=(r,x)=>r*x*(1-x)*1.001;','checkFeigenbaum'],
 ['III no topple to left','[[1,0],[-1,0],[0,1],[0,-1]]','[[1,0],[1,0],[0,1],[0,-1]]','checkAbelian'],
 ['IV mex starts at 1','let m=0; while(seen.has(m)) m++;','let m=1; while(seen.has(m)) m++;','checkGrundy'],
 ['V c=15','c=5.7','c=15','checkRossler'],
 ['VI dove payoff full V','fD=(1-p)*V/2','fD=(1-p)*V','checkHawkDove'],
 ['VII small-angle sine','-g/L*Math.sin(t)','-g/L*t','checkPendulum'],
 ['VIII back turns wrong','d=(d+(rule[g[i]]===\'R\'?3:1))&3; steps--;','d=(d+(rule[g[i]]===\'R\'?1:3))&3; steps--;','checkTurmite']];
for(const [n,a,b,fn] of P){ if(!src.includes(a)){ console.log(n,'PLANT DID NOT APPLY'); continue; } const c={module:{}}; vm.createContext(c); vm.runInContext(src.replace(a,b)+';this.N=NEW_SIMS;',c);
  let m='NOT CAUGHT'; try{ c.N[fn](); }catch(e){ m='caught: '+e.message.slice(0,70); } console.log(n.padEnd(24),m); }
