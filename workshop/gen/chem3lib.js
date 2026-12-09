// CHEMIII_LIB: Cellular Warfare III — the third shell, sodium to argon, in the house bracket style: (1|1)(1|2)(1|3)(1|4)(1|5)(1|6)(1|7)[1|8].
// Continues "(1)[2](3|4)(5|6)(7)[8](9)[1|0] chemical interactions": the next eight, then five laws of the battlefield (Gibbs, pH, Nernst, Graham, equilibrium).
// The fourteenth closes last turn's two open slots: bond energy decides who keeps the hydrogen (red fluorine vs blue chlorine), against a blind first-come control; a blind colony rejected; the cumulative ledger.
const CHEMIII_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const E=1.602176634e-19, NA=6.02214076e23, EPS0=8.8541878128e-12, F=96485.332, R=8.314462618;

  // 11 · Na · gives one to chlorine: the salt crystal's lattice energy (Born-Lande)
  function checkSodium(M=1.74756){ const r0=2.814e-10, n=8, U=NA*M*E*E/(4*Math.PI*EPS0*r0)*(1-1/n)/1000;
    if(!(Math.abs(U/787-1)<0.06)) throw Error('the salt lattice holds '+U.toFixed(0)+' kJ/mol');
    return 'sodium (1|1): one past neon\'s closure, it hands its electron to chlorine and the two ions lock into a cube; every Na⁺ feels all the Cl⁻ and Na⁺ around it, summed by the Madelung constant 1.74756, so the crystal holds U = N_A·M·e²/(4πε₀r₀)·(1 − 1/n) = '+U.toFixed(0)+' kJ/mol (Born–Landé, r₀ = 2.814 Å, n = 8; measured 787): the reason salt melts only at 801 °C'; }

  // 12 · Mg · the flare metal: energy per gram
  function checkMagnesium(perO2=false){ const dHf=-601.6, kJg=(perO2?2:1)*-dHf/24.305;
    if(!(Math.abs(kJg-24.75)<0.1)) throw Error('magnesium gives '+kJg.toFixed(1)+' kJ per gram');
    return 'magnesium (1|2): two past neon, it gives both away to oxygen; 2Mg + O₂ → 2MgO releases 601.6 kJ per mole of MgO, '+kJg.toFixed(2)+' kJ per gram of metal, so hot and so white that it lights flares and burns even in carbon dioxide (it takes the oxygen out of CO₂ itself)'; }

  // 13 · Al · thermite: aluminium robs iron of its oxygen
  function checkAluminium(fe2o3=-824.2){ const dH=-1675.7-fe2o3;
    if(!(Math.abs(dH-(-851.5))<1)) throw Error('thermite gives '+dH.toFixed(1)+' kJ');
    return 'aluminium (1|3): three past neon, and it wants oxygen more than iron does: 2Al + Fe₂O₃ → Al₂O₃ + 2Fe gives ΔH = ΔH_f(Al₂O₃) − ΔH_f(Fe₂O₃) = −1675.7 − (−824.2) = '+dH.toFixed(1)+' kJ (Goldschmidt, 1893), enough to melt the iron it frees: it welds railway track'; }

  // 14 · Si · the diamond lattice: why silicon is light and open
  function checkSilicon(kind='diamond'){ const f=kind==='diamond'?Math.PI*Math.sqrt(3)/16:Math.PI/(3*Math.sqrt(2));
    if(!(Math.abs(f-0.3401)<0.001)) throw Error('the lattice fills '+(f*100).toFixed(1)+'% of space');
    return 'silicon (1|4): four outer electrons, four bonds, like carbon below it; each atom sits at the centre of a tetrahedron of four others (the diamond lattice), and touching spheres there fill only π√3/16 = '+(f*100).toFixed(2)+'% of space, against 74.05% for the tightest packing: an open cage whose band gap (1.12 eV) lets light free its electrons, the chip and the solar cell'; }

  // 15 · P · the cell's spending money: ATP turned over per day
  function checkPhosphorus(kJperKcal=4.184){ const day=2000*kJperKcal, cap=0.5, mol=day*cap/30.5, kg=mol*507.18/1000;
    if(!(kg>50&&kg<100)) throw Error('a day\'s ATP comes to '+kg.toFixed(0)+' kg');
    return 'phosphorus (1|5): in every cell it holds the energy cheque, ATP, whose last phosphate bond releases about 30.5 kJ/mol when it breaks; a 2,000-kcal day ('+day.toFixed(0)+' kJ) with about half captured as ATP means '+mol.toFixed(0)+' mol made and spent, '+kg.toFixed(0)+' kg of ATP turned over in a day, about your own weight, from a few tens of grams kept on hand (AMBER: the half is approximate)'; }

  // 16 · S · the lead-acid battery: six cells of 2.04 V
  function checkSulfur(cells=6){ const E0=1.685-(-0.356), V=cells*E0;
    if(!(Math.abs(V-12.25)<0.1)) throw Error('the battery gives '+V.toFixed(2)+' V');
    return 'sulfur (1|6): two short of argon, it rides in sulfate, SO₄²⁻, and runs the car battery: Pb + PbO₂ + 2H₂SO₄ → 2PbSO₄ + 2H₂O, cathode +1.685 V, anode −0.356 V, so each cell gives '+E0.toFixed(3)+' V and six in series '+V.toFixed(2)+' V, the "12-volt" battery'; }

  // 17 · Cl · Faraday: chlorine from salt water, per amp-hour
  function checkChlorine(ePerCl2=2){ const mol=3600/F/ePerCl2, g=mol*70.906;
    if(!(Math.abs(g-1.323)<0.005)) throw Error('an amp-hour makes '+g.toFixed(3)+' g of chlorine');
    return 'chlorine (1|7): one short of argon, made by pulling electrons out of salt water: 2Cl⁻ → Cl₂ + 2e⁻, so one amp-hour (3,600 coulombs, '+(3600/F).toFixed(4)+' mol of electrons) makes '+mol.toFixed(4)+' mol, '+g.toFixed(3)+' g of chlorine (Faraday, 1834): the chlor-alkali industry, counted in electrons'; }

  // 18 · Ar [1|8] · the third closure: valence as distance to 10 or 18
  function checkArgon(closed=[10,18]){ const d=[11,12,13,14,15,16,17,18].map(z=>Math.min(...closed.map(c=>Math.abs(z-c)))), want=[1,2,3,4,3,2,1,0];
    if(d.join()!==want.join()) throw Error('the eight need '+d.join(', '));
    return 'argon [1|8]: the third shell closes at 18, so sodium to argon sit at '+d.join(', ')+' electrons from the nearest closure (10 or 18): exactly their usual valences, Na 1, Mg 2, Al 3, Si 4, P 3, S 2, Cl 1, Ar 0; the same 1-2-3-4-3-2-1-0 as the row above, which is why the table is a table'; }

  // ΔG · Gibbs: when a change goes by itself
  function checkGibbs(sgn=1){ const dH=6010, dS=sgn*22.0, T=dH/dS, g=(t)=>dH-t*dS;
    if(!(Math.abs(T-273.2)<0.5&&g(263)>0&&g(283)<0)) throw Error('ice would melt at '+T.toFixed(1)+' K');
    return 'Gibbs (1876): a change goes by itself when ΔG = ΔH − TΔS < 0; melting ice costs ΔH = 6.01 kJ/mol but gains ΔS = 22.0 J/(mol·K) of disorder, so the two cancel at T = ΔH/ΔS = '+T.toFixed(1)+' K, 0 °C: at −10 °C ΔG = +'+g(263).toFixed(0)+' J (stays ice), at +10 °C ΔG = '+g(283).toFixed(0)+' J (melts); every battle in chemistry is energy against disorder'; }

  // pH · a weak acid only half-fights
  function checkAcid(weak=true){ const Ka=Math.pow(10,-4.76), C=0.1, h=weak?(-Ka+Math.sqrt(Ka*Ka+4*Ka*C))/2:C, pH=-Math.log10(h);
    if(!(Math.abs(pH-2.88)<0.02)) throw Error('0.1 M acetic acid comes out at pH '+pH.toFixed(2));
    return 'pH: vinegar\'s acetic acid gives up its proton only partly (Kₐ = 10^−4.76); solving x²/(0.1 − x) = Kₐ for 0.1 mol/L gives [H⁺] = '+(h*1000).toFixed(2)+' mmol/L, pH '+pH.toFixed(2)+', not the 1.00 of a strong acid that surrenders every proton: only '+(h/C*100).toFixed(1)+'% of its molecules fight'; }

  // E · Nernst: a battery's voltage depends on what's left
  function checkNernst(n=2){ const E0=1.10, Q=0.01, Ecell=E0-(R*298.15/(n*F))*Math.log(Q);
    if(!(Math.abs(Ecell-1.159)<0.002)) throw Error('the cell gives '+Ecell.toFixed(3)+' V');
    return 'Nernst (1889): a zinc–copper cell gives 1.10 V with equal concentrations; with copper ions 100 times richer than zinc ions (Q = 0.01), E = E° − (RT/nF) ln Q with n = 2 electrons gives '+Ecell.toFixed(3)+' V: the battery pushes harder while its enemy is well supplied and fades as the supplies run down'; }

  // √m · Graham: the light escape first
  function checkGraham(rootLaw=true){ const r=rootLaw?Math.sqrt(32/2.016):32/2.016;
    if(!(Math.abs(r-3.98)<0.02)) throw Error('hydrogen escapes '+r.toFixed(2)+'× faster than oxygen');
    return 'Graham (1848): at the same temperature every gas molecule carries the same average kinetic energy, so speed goes as 1/√mass and hydrogen (2.016) leaks through a pinhole '+r.toFixed(2)+'× faster than oxygen (32.00): how uranium isotopes were first separated, and why hydrogen balloons go flat overnight'; }

  // K · equilibrium: the war ends in a truce, not a victory
  function checkEquilibrium(square=true){ const K=50.0, s=Math.sqrt(K), x=square?s/(2+s):K/(2+K), HI=2*x;
    const Kback=HI*HI/((1-x)*(1-x)); if(!(Math.abs(Kback-50)<0.01&&Math.abs(HI-1.559)<0.002)) throw Error('the truce leaves '+HI.toFixed(3)+' M HI (K back '+Kback.toFixed(1)+')');
    return 'equilibrium (Guldberg & Waage, 1864): H₂ + I₂ ⇌ 2HI with K = [HI]²/[H₂][I₂] = 50; starting from 1 mol/L of each, the fighting stops at [HI] = '+HI.toFixed(3)+' and [H₂] = [I₂] = '+(1-x).toFixed(3)+': not a victory but a truce, where forward and backward reactions run at the same rate (check: '+Kback.toFixed(2)+')'; }

  // 14 · who keeps the hydrogen: bond energy decides (closes last turn's slots 14.1 and 14.2)
  const BOND={F:570,Cl:432};
  function contest(seed,energy,keep,strength=BOND){ const r=lcg(seed), N=16, A=[], occ=new Map();
    const put=(e,s)=>{ let x,y; do{ x=Math.floor(r()*N); y=Math.floor(r()*N); }while(occ.has(x+','+y)); const a={e,s,x,y,p:null}; A.push(a); occ.set(x+','+y,a); };
    for(let i=0;i<24;i++) put('H',-1); for(let i=0;i<24;i++){ put('F',0); put('Cl',1); }
    const S={A,N,turn:0,swaps:0}; const D=[[1,0],[-1,0],[0,1],[0,-1]];
    S.step=()=>{ for(const a of A){ if(a.p) continue; const d=D[Math.floor(r()*4)], x=(a.x+d[0]+N)%N, y=(a.y+d[1]+N)%N; if(occ.has(x+','+y)) continue; occ.delete(a.x+','+a.y); a.x=x; a.y=y; occ.set(x+','+y,a); }
      for(const h of A){ if(h.e!=='H') continue; for(const [dx,dy] of D){ const o=occ.get(((h.x+dx+N)%N)+','+((h.y+dy+N)%N)); if(!o||o.e==='H') continue;
          if(!h.p&&!o.p){ h.p=o; o.p=h; break; }
          if(energy&&h.p&&!o.p&&strength[o.e]>strength[h.p.e]){ h.p.p=null; h.p=o; o.p=h; S.swaps++; break; } } }
      S.turn++; };
    S.share=()=>{ let red=0,tot=0; for(const h of A) if(h.e==='H'&&h.p){ tot++; if(h.p.s===0) red++; } return tot?red/tot:0.5; };
    if(!keep) for(let t=0;t<800;t++) S.step(); return S; }
  function checkCompete(blind=false){ let a=0,b=0,c=0; for(let s=0;s<12;s++){ a+=contest(70+s,!blind).share(); b+=contest(70+s,false).share(); c+=contest(70+s,true,false,{F:432,Cl:432}).share(); } a/=12; b/=12; c/=12;
    if(!(a>0.85)) throw Error('red keeps only '+(a*100).toFixed(0)+'% of the hydrogen'); if(!(b>0.35&&b<0.65&&c>0.35&&c<0.65)) throw Error('control');
    return '24 hydrogens, 24 red fluorines and 24 blue chlorines wandering a 16 × 16 board for 800 turns; a free halogen touching a bonded hydrogen may steal it only if its own bond is stronger (H–F 570 > H–Cl 432 kJ/mol): red ends holding '+(a*100).toFixed(0)+'% of the hydrogen; with no stealing, first come first served (control), red holds '+(b*100).toFixed(0)+'%; with equal bonds (second control) '+(c*100).toFixed(0)+'%: the strongest bond wins the war, and nothing else needs to be told'; }

  const CHECKS=[['11','checkSodium'],['12','checkMagnesium'],['13','checkAluminium'],['14','checkSilicon'],['15','checkPhosphorus'],['16','checkSulfur'],['17','checkChlorine'],['18','checkArgon'],['ΔG','checkGibbs'],['pH','checkAcid'],['E','checkNernst'],['√m','checkGraham'],['K','checkEquilibrium']];
  const API={lcg,BOND,contest,checkSodium,checkMagnesium,checkAluminium,checkSilicon,checkPhosphorus,checkSulfur,checkChlorine,checkArgon,checkGibbs,checkAcid,checkNernst,checkGraham,checkEquilibrium,checkCompete,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCompete();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=CHEMIII_LIB;
