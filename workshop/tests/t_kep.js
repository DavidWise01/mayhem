const N=require('/home/claude/mayhem/keplerlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,260)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkHoneycomb(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['third: Saturn at 12 AU',()=>N.checkThird(N.PL.map(p=>p[0]==='Saturn'?[p[0],12,p[2],p[3]]:p))],
 ['equation: one Newton step',()=>N.checkEquation(1)],
 ['ellipse: inverse-cube force',()=>N.checkEllipse(3)],
 ['solids: cube ratio 1/2',()=>N.checkSolids(Object.assign({},N.INR,{cube:.5}))],
 ['packing: claims 0.78',()=>N.checkPacking(.78)],
 ['snowflake: rule prefers one direction',()=>N.checkSnowflake((n,dir)=>n===1&&dir!==0)],
 ['barrel: optimum claimed at 2',()=>N.checkBarrel(2)],
 ['light: claims falls as 1/r',()=>N.checkLight(1)],
 ['stars: count the faces twice',()=>N.checkStars((V,E,F)=>V-E+2*F)],
 ['triangle: φ = 1.6',()=>N.checkTriangle(1.6)],
 ['music: Mars a fourth',()=>N.checkMusic(Object.assign({},N.HARM,{Mars:[4,3]}))],
 ['cannon: search too short',()=>N.checkCannon(20)],
 ['conjunction: Saturn year 25',()=>N.checkConjunction(11.862,25)],
 ['honeycomb: no relaxing',()=>N.checkHoneycomb(o=>N.honeycomb(Object.assign({},o,{iters:0})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
