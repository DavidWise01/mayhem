// probes: required
const N=require('/home/claude/mayhem/qhlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
// independent measured data the probes compare against (not the lib's own constants)
const MEAS={n2DEG:3e15, mGaAs:0.067, RK:25812.807, RKhalf:12906.404, eMillikan:1.602e-19, vFgraphene:1.0e6, shotNoiseCharge:1.602e-19/3, HgTeTrivial:5.5, HgTeInvert:6.3, QAHmaxK:2, hKibble:6.626069934e-34, gMajoranaPredicted:77.481};
const h=6.62607015e-34, e=1.602176634e-19, hb=h/(2*Math.PI), me=9.1093837e-31, kB=1.380649e-23;
const qwz=m=>0.5*(Math.sign(m+2)+Math.sign(m-2))-Math.sign(m);   // closed-form Chern number of the same model, from the band signs at the four symmetric points
const faults=[
 ['hall: density per cm² typed as per m²',()=>N.checkHall(3e11),['Hall resistance 10⁴ times the measured 2DEG value',()=>(1/(3e11*e))/(1/(MEAS.n2DEG*e))>100]],
 ['cyclotron: free-electron mass in GaAs',()=>N.checkCyclotron(1),['GaAs effective mass is measured at 0.067',()=>Math.abs(1-MEAS.mGaAs)>0.5]],
 ['landau: pairs carry the charge',()=>N.checkLandau(2),['electron pairs would put the step at h/4e², far from the measured R_K',()=>Math.abs(h/(4*e*e)-MEAS.RK)>1000]],
 ['filling: density in cm⁻² taken as m⁻²',()=>N.checkFilling(3e11),['at that field the level spacing is below the heat at 1.5 K',()=>hb*e*(3e11*h/(2*e))/(MEAS.mGaAs*me) < kB*1.5]],
 ['chern: mass 3, a trivial band',()=>N.checkChern(3),['closed-form band-sign count gives Chern 0 for |m| > 2',()=>qwz(3)===0&&Math.abs(qwz(1))===1]],
 ['plateaus: spin counted twice (4 channels at ν = 2)',()=>N.checkPlateaus(4),['the ν = 2 plateau measures R_K/2, not R_K/4',()=>Math.abs(MEAS.RK/4-MEAS.RKhalf)>1000]],
 ['centre: carrier charge 2e',()=>N.checkKlitzing(2),['R_K would be a quarter of the measured 25812.807 Ω',()=>Math.abs(h/(4*e*e)-MEAS.RK)>1000]],
 ['centre: Josephson constant e/h in the ohm chain',()=>N.checkKlitzing(1,1),['the recovered charge would be twice Millikan’s',()=>Math.abs(2/((e/h)*MEAS.RK)/MEAS.eMillikan-1)>0.5]],
 ['graphene: Fermi velocity 10⁴ m/s',()=>N.checkGraphene(1e4),['graphene’s measured Fermi velocity is about 10⁶ m/s',()=>MEAS.vFgraphene/1e4>10]],
 ['fractional: whole-electron quasiparticles at ν = 1/3',()=>N.checkFractional(1),['shot noise measured e/3',()=>Math.abs(e-MEAS.shotNoiseCharge)/MEAS.shotNoiseCharge>1]],
 ['qsh: a 5.5 nm HgTe well',()=>N.checkQSH(5.5),['König 2007 measured the 5.5 nm well insulating, below the 6.3 nm inversion',()=>MEAS.HgTeTrivial<MEAS.HgTeInvert]],
 ['qah: zero-field quantisation at 77 K',()=>N.checkQAH(77),['zero-field quantisation reported only below about 2 K',()=>77>MEAS.QAHmaxK]],
 ['kibble: the factor 4 dropped',()=>N.checkKibble(1),['the Kibble-balance value of h is 6.626×10⁻³⁴',()=>Math.abs(1/((2*e/h)**2*MEAS.RK)/MEAS.hKibble-1)>0.5]],
 ['majorana: e²/h taken as the Majorana signature',()=>N.checkMajorana(1),['a Majorana zero mode predicts 2e²/h, twice e²/h',()=>Math.abs(e*e/h*1e6-MEAS.gMajoranaPredicted)>10]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 5 is false: R_K was held at zero field (2013)',()=>MEAS.QAHmaxK>0.03]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only at chance (about 10%)',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<0.15; }]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
