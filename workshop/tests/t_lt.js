// probes: required
const N=require('/home/claude/mayhem/ltlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,160)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,120));}catch(e){console.log('S FAIL',e.message);}
const MEAS={breakdownMVm:3, stormFieldKVm:10, strokeC:5, leaderKms:200, peakKA:30, channelK:30000, sunK:5800, soundMs:343, pauseMs:40, scaleKm:7.2, spriteLoKm:50, spriteHiKm:90, ionoKm:90, runawayMVm:0.28, megaKm:829, oldKm:768, megaS:7.4, chanceTop:0.10};
const faults=[
 ['rod: no sharp point (h/r = 1)',()=>N.checkRod(10000,1,1),['a storm field of 10 kV/m is 300 times short of breakdown',()=>MEAS.breakdownMVm*1e3/MEAS.stormFieldKVm===300]],
 ['cloud: kilovolts read as megavolts',()=>N.checkCloud(5,0.1),['a stroke lowers about 5 C',()=>MEAS.strokeC===5]],
 ['leader: faster than the return stroke',()=>N.checkLeader(2e5),['the leader averages about 200 km/s',()=>MEAS.leaderKms<1e5]],
 ['return: channel at 3000 K',()=>N.checkReturn(30,3000),['the channel reaches about 30000 K, above the Sun’s 5800 K',()=>MEAS.channelK>MEAS.sunK]],
 ['thunder: sound at light speed',()=>N.checkThunder(299792458),['sound travels 343 m/s',()=>MEAS.soundMs<1e3]],
 ['flicker: zero strokes',()=>N.checkFlicker(0),['strokes come about 40 ms apart',()=>MEAS.pauseMs>0]],
 ['breakdown: air that does not thin (h = 0)',()=>N.checkBreakdown(0),['the scale height is about 7.2 km',()=>MEAS.scaleKm>0]],
 ['sprites: layer upside down',()=>N.checkSprites(90,50),['sprites glow between 50 and 90 km',()=>MEAS.spriteHiKm>MEAS.spriteLoKm]],
 ['elves: pulse still below the ionosphere',()=>N.checkElves(90,0.1),['the ionosphere starts near 90 km',()=>MEAS.ionoKm===90]],
 ['tgf: runaway at the breakdown field',()=>N.checkTGF(3),['the runaway threshold is 0.28 MV/m, below breakdown',()=>MEAS.runawayMVm<MEAS.breakdownMVm]],
 ['megaflash: the old record called the new',()=>N.checkMegaflash(700),['the record is 829 km, the old one 768',()=>MEAS.megaKm>MEAS.oldKm]],
 ['blue: zero distance',()=>N.checkBlue(0),['thunder covers a kilometre in about 3 s',()=>1e3/MEAS.soundMs<3]],
 ['ball: declared understood',()=>N.checkBall(true),['the 2012 ball lasted 1.64 s',()=>MEAS.megaS>1]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: the storm field is 300 times short',()=>MEAS.stormFieldKVm*300/1e3===MEAS.breakdownMVm]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only near chance',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<1.5*MEAS.chanceTop; }]],
 ['cloud: a cloud at zero volts',()=>N.checkCloud(5,0),['a stroke carries about 30 kA at peak',()=>MEAS.peakKA===30]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
