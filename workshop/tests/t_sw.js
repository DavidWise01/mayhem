// probes: required
const N=require('/home/claude/mayhem/swlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const MEAS={windKms:400, windDays:4.3, standoffRE:10, explorer1Year:1958, greenNm:557.7, redNm:630.0, carringtonHours:17.6, quebecDst:589, may2024Dst:412, densityRisePct:50, lostOf49:38, nearMissKms:3000, c14RisePct:1.2, l1Mkm:1.5, chanceTop:0.10, carringtonDstLo:850};
const faults=[
 ['wind: m/s read as km/s (÷1000)',()=>N.checkWind(0.4),['the solar wind blows at about 400 km/s and arrives in about 4 days',()=>MEAS.windKms>100&&MEAS.windDays<10]],
 ['magnetopause: field in µT read as nT (÷1000)',()=>N.checkMagnetopause(31.2),['the day-side magnetopause sits near 10 Earth radii',()=>MEAS.standoffRE>5]],
 ['belts: a 10 GeV proton at L = 1.5',()=>N.checkBelts(1.5,1e5),['Explorer 1 found trapped particles in 1958',()=>MEAS.explorer1Year===1958]],
 ['aurora: both lines at 557.7 nm',()=>N.checkAurora(557.7,557.7),['oxygen glows at 557.7 nm and 630.0 nm',()=>MEAS.redNm-MEAS.greenNm>50]],
 ['carrington: days read as hours (×24)',()=>N.checkCarrington(17.6*24),['the Carrington cloud arrived in 17.6 hours',()=>MEAS.carringtonHours<24]],
 ['quebec: Dst of −58.9 nT',()=>N.checkQuebec(58.9),['the 1989 storm reached −589 nT',()=>MEAS.quebecDst>300]],
 ['dst: no field drop',()=>N.checkDst(0),['May 2024 reached −412 nT',()=>MEAS.may2024Dst>0]],
 ['starlink: no density rise',()=>N.checkStarlink(38,49,0,0),['the air at 200–400 km thickened by about 50–125%',()=>MEAS.densityRisePct>0&&MEAS.lostOf49===38]],
 ['may2024: called Carrington-class',()=>N.checkMay2024(900),['May 2024 was −412 nT, the Carrington storm about −850 or more',()=>MEAS.may2024Dst<MEAS.carringtonDstLo]],
 ['nearmiss: an ordinary 400 km/s cloud',()=>N.checkNearMiss(400),['the July 2012 cloud left at more than 3000 km/s',()=>MEAS.nearMissKms>1500]],
 ['miyake: rise read as 0.12%',()=>N.checkMiyake(0.12),['the 774 rise was about 1.2%',()=>MEAS.c14RisePct>1]],
 ['warning: L1 at 1.5 thousand km',()=>N.checkWarning(0.0015,400),['L1 is about 1.5 million km sunward',()=>MEAS.l1Mkm>1]],
 ['next: declared predicted',()=>N.checkNext(true),['the Carrington storm’s own strength is uncertain: about 850–1100 nT',()=>MEAS.carringtonDstLo<900]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: May 2024 was −412, under half of Carrington',()=>MEAS.may2024Dst/900<0.5]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only near chance',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<1.5*MEAS.chanceTop; }]],
 ['carrington: a slow cloud called a superstorm',()=>N.checkCarrington(104),['the Carrington cloud averaged about 2360 km/s',()=>MEAS.carringtonHours<24]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
