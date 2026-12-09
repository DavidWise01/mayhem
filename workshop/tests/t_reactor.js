const N=require('/home/claude/mayhem/reactorlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['eta: uranium-238 absorbs ten times more',()=>N.checkEta(26.8)],
 ['moderator: mass 24 for carbon',()=>N.checkModerator(24)],
 ['ratio: water absorbs ten times less',()=>N.checkRatio(0.0664)],
 ['enrich: 0.35% read for 3.5%',()=>N.checkEnrich(0.0035)],
 ['prompt: lifetime 10⁻² s',()=>N.checkPrompt(1e-2)],
 ['delay: slowest group ten times faster',()=>N.checkDelay(0.124)],
 ['centre: reactivity 0.01, past one dollar',()=>N.checkInhour(0.01)],
 ['centre: reactivity 0.0001',()=>N.checkInhour(0.0001)],
 ['fuel: 300 MW thermal',()=>N.checkFuel(3e8)],
 ['decay: coefficient ten times low',()=>N.checkDecay(0.00622)],
 ['xenon: iodine half-life 65.7 h',()=>N.checkXenon(65.7)],
 ['prompt critical: half a dollar',()=>N.checkPromptCrit(0.5)],
 ['cherenkov: vacuum index 1.0',()=>N.checkCherenkov(1.0)],
 ['antineutrinos: 0.6 per fission',()=>N.checkAntinu(0.6)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
