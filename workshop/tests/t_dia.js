const N=require('/home/claude/mayhem/diatomlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,300)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkPores(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['shrink: both daughters keep full size',()=>N.checkShrink(false)],
 ['clock: shrinks 1 µm per step',()=>N.checkClock(1)],
 ['bloom: yield doubled in the books',()=>N.checkBloom(2e6)],
 ['oxygen: land numbers used',()=>N.checkOxygen(104.9*1.5)],
 ['sinking: speed claimed proportional to radius',()=>N.checkSinking(1)],
 ['grating: cosine instead of sine',()=>N.checkGrating((l,d)=>Math.acos(l/d)*180/Math.PI)],
 ['glide: D = v²/λ',()=>N.checkGlide((v,l)=>v*v/l)],
 ['uptake: per volume as 1/r',()=>N.checkUptake(-1)],
 ['light: attenuation 0.2 assumed',()=>N.checkLight(.2)],
 ['sverdrup: break-even 5',()=>N.checkSverdrup(5)],
 ['mm: Lineweaver–Burk',()=>N.checkMM('lb')],
 ['grazers: sign flipped',()=>N.checkGrazers(-1)],
 ['coast: drag a million times weaker',()=>N.checkCoast(1e-6)],
 ['pores: no asymmetry',()=>N.checkPores(o=>N.pores(Object.assign({},o,{g:0})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
