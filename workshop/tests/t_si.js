// probes: required
const N=require('/home/claude/mayhem/silib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
// measured data the probes compare against, taken before or apart from the 2019 fixing
const MEAS={csEssen1955:9192631830, cEvenson1972:299792456.2, hKibble2017:6.626069934e-34, eCODATA2014:1.6021766208e-19, eCODATA2014u:9.8e-28, R_AGT:8.3144598, NAavogadro:6.02214076e23, NAavogadroRel:1.2e-8,
  photopicPeakNm:555, grandKdriftKg:50e-9, kibbleRel:9.1e-9, si28MolarMass:0.02797692653, gpsFactoryOffset:4.4673e-10, opticalBestRel:1e-18, redefineDecision:2030, faradayCODATA2014:96485.33289};
const faults=[
 ['second: the hydrogen line taken for caesium',()=>N.checkSecond(1420405751.768),['Essen and Parry measured caesium at 9192631830 Hz',()=>Math.abs(MEAS.csEssen1955-1420405751.768)>1e9]],
 ['metre: c rounded to 3×10⁸',()=>N.checkMetre(3e8),['laser measurement 1972: 299792456.2 m/s',()=>Math.abs(3e8-MEAS.cEvenson1972)>1000]],
 ['kilogram: ħ in place of h',()=>N.checkKilogram(6.62607015e-34/(2*Math.PI)),['Kibble balance measured h = 6.626×10⁻³⁴, not ħ',()=>Math.abs(6.62607015e-34/(2*Math.PI)/MEAS.hKibble2017-1)>0.5]],
 ['ampere: e rounded to 1.6×10⁻¹⁹',()=>N.checkAmpere(1.6e-19),['measured e differs from 1.6×10⁻¹⁹ by far more than its uncertainty',()=>Math.abs(1.6e-19-MEAS.eCODATA2014)>100*MEAS.eCODATA2014u]],
 ['kelvin: the molar gas constant taken for k',()=>N.checkKelvin(8.314),['acoustic gas thermometry gives k = R/N_A ≈ 1.38×10⁻²³',()=>Math.abs(MEAS.R_AGT/MEAS.NAavogadro-8.314)>1]],
 ['mole: N_A rounded to 6.022×10²³',()=>N.checkMole(6.022e23),['the silicon-sphere count fixed N_A to 1.2×10⁻⁸; the rounding is 2.3×10⁻⁵ off',()=>Math.abs(6.022e23/MEAS.NAavogadro-1)>100*MEAS.NAavogadroRel]],
 ['centre: the 1990 Josephson convention kept as exact',()=>N.checkSI(483597.9e9),['2e/h from the 2019 values differs from 483597.9 GHz/V',()=>Math.abs(2*1.602176634e-19/6.62607015e-34-483597.9e9)>1e4]],
 ['centre: Faraday with N_A rounded',()=>N.checkSI(undefined,6.022e23),['measured Faraday constant 96485.33289 C/mol',()=>Math.abs(1.602176634e-19*6.022e23-MEAS.faradayCODATA2014)>1]],
 ['candela: 600 THz as the defining light',()=>N.checkCandela(600e12),['the daylight eye peaks near 555 nm, not 500',()=>Math.abs(299792458/600e12*1e9-MEAS.photopicPeakNm)>30]],
 ['grand K: a drift of 5 μg',()=>N.checkGrandK(5e-9),['periodic verifications measured about 50 μg',()=>Math.abs(5e-9-MEAS.grandKdriftKg)>2e-8]],
 ['sphere: natural silicon’s molar mass',()=>N.checkSphere(0.0280855),['the sphere is enriched silicon-28, molar mass 27.977 g/mol',()=>Math.abs(0.0280855-MEAS.si28MolarMass)>1e-4]],
 ['gps: special relativity only',()=>N.checkGPS(false),['the satellites are built with a positive offset of 4.4673×10⁻¹⁰',()=>MEAS.gpsFactoryOffset>0]],
 ['optical: caesium-level uncertainty claimed for optical clocks',()=>N.checkOptical(1e-16),['optical clocks measured near 10⁻¹⁸',()=>1e-16/MEAS.opticalBestRel>10]],
 ['redefine: decided in 2026',()=>N.checkRedefine(2026),['the roadmap sets the decision at the 2030 conference',()=>MEAS.redefineDecision>2026]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: c was fixed in 1983 at a value inside the last measurements’ reach (1972: 299792456.2 ± 1.1 m/s, within 2σ)',()=>Math.abs(299792458-MEAS.cEvenson1972)<2*1.1]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only at chance (about 10%)',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<0.15; }]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
