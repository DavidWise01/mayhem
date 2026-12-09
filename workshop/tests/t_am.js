// probes: required
const N=require('/home/claude/mayhem/amlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const MEAS={pairThresholdMeV:1.022, trackAfterPlateCm:5, petLineKeV:511, psBindingEV:6.8, bevatronGeV:6.2, basePpt:16, fissionMeV:200, tofPs:500, cMps:299792458, alphaG:0.75, etaCMB:6.12e-10, epsK:2.228e-3, dcpNO:[-1.38,0.30], chanceTop:0.10};
const faults=[
 ['dirac: one electron mass as the pair threshold',()=>N.checkDirac(1),['gamma rays make pairs only above 1.022 MeV',()=>Math.abs(0.511-MEAS.pairThresholdMeV)>0.3]],
 ['anderson: the track read as a proton',()=>N.checkAnderson(938.27208816),['the track ran on at least 5 cm after the plate',()=>MEAS.trackAfterPlateCm>1]],
 ['annihilation: one photon at rest',()=>N.checkAnnihilation(1),['PET detectors record pairs of 511 keV photons',()=>Math.abs(1022-MEAS.petLineKeV)>100]],
 ['positronium: hydrogen’s reduced mass',()=>N.checkPositronium(1),['positronium binds at about 6.8 eV',()=>Math.abs(13.6-MEAS.psBindingEV)>3]],
 ['antiproton: the collider threshold 2mₚc² for a fixed target',()=>N.checkAntiproton(2),['the Bevatron was built for 6.2 GeV',()=>MEAS.bevatronGeV>3]],
 ['twins: 16 ppb read for 16 ppt',()=>N.checkTwins(16000),['BASE reported 16 parts per trillion',()=>MEAS.basePpt<100]],
 ['centre: only the antimatter gram counted',()=>N.checkAnnihilationEnergy(1e-3),['each annihilation releases both partners’ rest energy, 2 × 511 keV',()=>Math.abs(2*MEAS.petLineKeV-1022)<1]],
 ['centre: fission converting all its mass',()=>N.checkAnnihilationEnergy(2e-3,1),['fission releases about 200 MeV per 235 nucleons',()=>MEAS.fissionMeV/(235*931.494)<0.01]],
 ['pet: the factor ½ dropped',()=>N.checkPET(1),['500 ps of timing difference places the point cΔt/2 away',()=>Math.abs(MEAS.cMps*MEAS.tofPs*1e-12*100-MEAS.cMps*MEAS.tofPs*1e-12/2*100)>5]],
 ['fall: antigravity',()=>N.checkFall(-1),['ALPHA-g measured 0.75 g, downward',()=>MEAS.alphaG>0]],
 ['eta: a symmetric universe',()=>N.checkEta(0),['the cosmic background gives 6.12×10⁻¹⁰',()=>MEAS.etaCMB>1e-11]],
 ['sakharov: CP conserved',()=>N.checkSakharov(0),['kaons show |ε| = 2.228×10⁻³',()=>MEAS.epsK>1e-4]],
 ['neutrino: normal-ordering interval claimed to exclude zero',()=>N.checkNeutrinoCP(0.1,0.3),['the measured normal-ordering interval runs from −1.38π to 0.30π',()=>MEAS.dcpNO[0]<0&&MEAS.dcpNO[1]>0]],
 ['whymatter: declared resolved',()=>N.checkWhyMatter(true),['η is measured but no mechanism; the neutrino interval still includes zero',()=>MEAS.dcpNO[0]<0&&MEAS.dcpNO[1]>0]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: ALPHA-g measured a downward fall',()=>MEAS.alphaG>0]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only near chance',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<1.5*MEAS.chanceTop; }]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
