// probes: required
const N=require('/home/claude/mayhem/crlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const MEAS={hessRiseWithHeight:1, scaleHeightKm:8.4, muonsAtGround:1, showerParticles10EeV:1e10, perKm2PerYrAbove10EeV:1, omgEeV:320, cmbK:2.7255, augerSigma:5.2, augerAmpPct:6.5, amaterasuEeV:244, galBuG:3, hillasBR:108, muonExcessPct:30, lhcTeV:13.6, hotspotSigma:4.0, chanceTop:0.10};
const faults=[
 ['hess: the balloon never rose (no air thinned)',()=>N.checkHess(8.4,0),['the radiation rose with height up to about 5300 m',()=>MEAS.hessRiseWithHeight>0&&MEAS.scaleHeightKm<20]],
 ['muons: no time dilation',()=>N.checkMuons(false),['muons from the upper air are counted at the ground',()=>MEAS.muonsAtGround>0]],
 ['shower: one particle per TeV per GeV slip (×10⁻⁶)',()=>N.checkShower(1e13),['a 10 EeV shower holds about 10¹⁰ particles',()=>MEAS.showerParticles10EeV>1e8]],
 ['spectrum: a flat spectrum',()=>N.checkSpectrum(0.5),['above 10 EeV about one particle per km² per year',()=>MEAS.perKm2PerYrAbove10EeV<10]],
 ['omg: energy in MeV for eV (×10⁻⁶)',()=>N.checkOMG(3.2e14),['the Fly’s Eye measured 320 EeV',()=>MEAS.omgEeV>100]],
 ['gzk: the background at 2.7 mK',()=>N.checkGZK(0.0027255),['the background is at 2.7255 K',()=>MEAS.cmbK>1]],
 ['auger: a 2σ dipole called an observation',()=>N.checkAuger(6.5,2),['Auger’s dipole is above 5.2σ',()=>MEAS.augerSigma>5]],
 ['amaterasu: EeV read as PeV',()=>N.checkAmaterasu(2.44e17),['Amaterasu measured 244 EeV',()=>MEAS.amaterasuEeV>100]],
 ['deflection: the field in milligauss',()=>N.checkDeflection(3000),['galactic fields are about 3 µG',()=>MEAS.galBuG<10]],
 ['hillas: no energy to reach',()=>N.checkHillas(1e9),['the particles reach 10²⁰ eV; B×R must be about 108 µG·kpc',()=>MEAS.hillasBR>1]],
 ['muonpuzzle: no excess',()=>N.checkMuonPuzzle(0,5),['Auger finds 30–60% more muons than models',()=>MEAS.muonExcessPct>10]],
 ['collider: energy a thousand times lower',()=>N.checkCollider(3.2e17),['the LHC collides at 13.6 TeV; the Oh-My-God particle carried 320 EeV',()=>MEAS.omgEeV*1e18>MEAS.lhcTeV*1e12*1e3]],
 ['what: declared identified',()=>N.checkWhat(true),['the strongest single-source hint (the Centaurus A region) is about 4σ, below discovery',()=>MEAS.hotspotSigma<5]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: muons reach the ground only because their clocks slow',()=>MEAS.muonsAtGround>0]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only near chance',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<1.5*MEAS.chanceTop; }]],
 ['auger: amplitude read as 0.065%',()=>N.checkAuger(0.065,0.05),['the dipole amplitude is 6.5% at 5.2σ',()=>MEAS.augerAmpPct>1&&MEAS.augerSigma>5]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
