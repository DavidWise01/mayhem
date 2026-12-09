const N=require('/home/claude/mayhem/newtonlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,420)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkGather(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['moon: force weakens as 1/r',()=>N.checkMoon(1)],
 ['kepler: force as 1/r',()=>N.checkKepler(1)],
 ['shell: force as 1/r³',()=>N.checkShell(3)],
 ['prism: all colours bend alike',()=>N.checkPrism(false)],
 ['rings: radius ∝ number',()=>N.checkRings('linear')],
 ['newton: fixed-slope iteration',()=>N.checkNewton('fixed')],
 ['cooling: linear cooling',()=>N.checkCooling('linear')],
 ['sound: Newton’s isothermal value',()=>N.checkSound(1)],
 ['tree: compact (Eden) growth',()=>N.checkTree('eden')],
 ['displace: silver throws out iron',()=>N.checkDisplace([['silver','iron']])],
 ['pyx: linear tolerance',()=>N.checkPyx('linear')],
 ['transmute: linear accumulation',()=>N.checkTransmute('linear')],
 ['diamond: refractive index alone',()=>N.checkDiamond('index')],
 ['gather: control passed off',()=>N.checkGather(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,110)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
