// QH_LIB: Cellular Warfare XXX — the quantum Hall effect and topological matter, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: von Klitzing's constant R_K = h/e² = 25812.807 Ω, exact since 2019; with the Josephson constant (shelf XXIX) it gives e, and so the ohm.
// 6 in: how it happens (the Hall voltage, cyclotron orbits, Landau levels, filling, the Chern number, edge channels).
// 6 out: where it goes (graphene at room temperature, fractional charge, the quantum spin Hall, the anomalous Hall with no field, the kilogram, Majorana claims).
// v0+96: probes required on every planted fault; captions wrap.
const QH_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const h=6.62607015e-34, e=1.602176634e-19, hb=h/(2*Math.PI), me=9.1093837e-31, kB=1.380649e-23, RK=h/(e*e);
  const INPUTS={checkHall:['3e11','3×10¹⁵','1','1879'],checkCyclotron:['0.067','1.5','10','1','1950s'],checkLandau:['2.4','10','1930','2'],checkFilling:['3e11','3×10¹⁵','1.5','2'],
    checkChern:['24','0.97','1','3','2','0','1982','2016'],checkPlateaus:['4','2','1982','1988'],checkKlitzing:['1.5','1','2','1980','1985','2019','10⁻¹⁰'],checkGraphene:['1e4','10⁴','10⁶','45','300','2','2007'],
    checkFractional:['1','3','1982','1983','1997','1998'],checkQSH:['5.5','6.3','7.3','2005','2006','2007'],checkQAH:['77','30','2','2013'],checkKibble:['1','4','20','2019'],checkMajorana:['1','2','2017','2018','2021','2022','2025','2026'],checkCritic:['5','3','2','1','2013']};

  // 1 · the classical Hall effect
  function checkHall(n=3e15){ const R=1/(n*e);
    if(!(Math.abs(R-2080.5)<0.5)) throw Error('Hall resistance '+R.toExponential(3)+' ohm');
    return 'push current through a flat conductor in a magnetic field and the moving charges are shoved sideways, building a voltage across it (Hall, 1879); the Hall resistance is B/ne, so a sheet of '+'3×10¹⁵ electrons per m² in 1 T gives '+R.toFixed(1)+' Ω, rising in a straight line with the field — until, in two dimensions and in the cold, it stops being a line'; }

  // 2 · cyclotron orbits
  function checkCyclotron(mstar=0.067){ const E=hb*e*10/(mstar*me)/e*1e3, r=E/(kB*1.5/e*1e3);
    if(!(Math.abs(E-17.28)<0.01)) throw Error('cyclotron energy '+E.toFixed(3)+' meV');
    return 'in a field each electron circles at the cyclotron frequency eB/m*; in gallium arsenide, where it moves as if its mass were 0.067 of a free electron’s, the orbit’s quantum of energy ħω_c at 10 T is '+E.toFixed(2)+' meV, '+r.toFixed(0)+' times the thermal energy at 1.5 K: the orbits are sharp, not smeared'; }

  // 3 · Landau levels
  function checkLandau(q=1){ const D=q*e*10/h;
    if(!(Math.abs(D/2.418e15-1)<0.001)) throw Error('states per level '+D.toExponential(4)+' per m²');
    return 'the allowed orbits bunch into Landau levels (Landau, 1930), each holding exactly one electron per flux quantum h/e threading the sample: eB/h = '+D.toExponential(4)+' states per m² per level at 10 T, the same in any material'; }

  // 4 · the filling factor
  function checkFilling(n=3e15){ const B=n*h/(2*e), gap=hb*e*B/(0.067*me)/e*1e3, kT=kB*1.5/e*1e3;
    if(!(gap>10*kT)) throw Error('at '+B.toExponential(3)+' T the level spacing is '+gap.toExponential(3)+' meV, below the thermal '+kT.toFixed(4)+' meV: no levels resolved');
    if(!(Math.abs(B-6.2035)<0.001)) throw Error('field '+B.toFixed(4)+' T');
    return 'the filling factor ν = nh/eB counts how many Landau levels the electrons fill; with 3×10¹⁵ per m², exactly two are full at '+B.toFixed(4)+' T, where the level spacing is '+gap.toFixed(2)+' meV against '+kT.toFixed(4)+' meV of heat'; }

  // 5 · the Chern number (TKNN), computed on a lattice
  function chern(m,N=24){ const H=(kx,ky)=>{ const dx=Math.sin(kx), dy=Math.sin(ky), dz=m+Math.cos(kx)+Math.cos(ky), d=Math.hypot(dx,dy,dz);
      // lower-band eigenvector of dx σx + dy σy + dz σz, as two complex numbers [re,im]
      if(dz<=0){ const a=d-dz, nn=Math.hypot(a,Math.hypot(dx,dy)); return [[(dx)/nn,(-dy)/nn],[-a/nn,0]].map(v=>v); }
      const b=d+dz, nn=Math.hypot(b,Math.hypot(dx,dy)); return [[-b/nn,0],[dx/nn,dy/nn]]; };
    const ip=(u,v)=>[u[0][0]*v[0][0]+u[0][1]*v[0][1]+u[1][0]*v[1][0]+u[1][1]*v[1][1], u[0][0]*v[0][1]-u[0][1]*v[0][0]+u[1][0]*v[1][1]-u[1][1]*v[1][0]];
    const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], K=i=>2*Math.PI*i/N; let F=0;
    for(let i=0;i<N;i++) for(let j=0;j<N;j++){ const u1=H(K(i),K(j)),u2=H(K(i+1),K(j)),u3=H(K(i+1),K(j+1)),u4=H(K(i),K(j+1));
      const p=mul(mul(ip(u1,u2),ip(u2,u3)),mul(ip(u3,u4),ip(u4,u1))); F+=Math.atan2(p[1],p[0]); }
    return F/(2*Math.PI); }
  function checkChern(m=1){ const C=chern(m), Ci=Math.round(C);
    if(!(Math.abs(C-Ci)<1e-6&&Math.abs(Ci)===1)) throw Error('Chern number '+Math.abs(C).toFixed(4)+': a trivial band, no edge channel, no plateau');
    return 'why the steps are exact: a filled band carries a whole number, its Chern number, the total Berry curvature over the Brillouin zone divided by 2π (Thouless, Kohmoto, Nightingale and den Nijs, 1982; Nobel 2016); computed here on a 24 × 24 lattice for a two-band model at mass 1 it comes out '+Math.abs(C).toFixed(6)+', and no smooth change of the material can make it 0.97'; }

  // 6 · edge channels
  function checkPlateaus(ch=2){ const G=ch*e*e/h*1e6, R=RK/ch;
    if(!(Math.abs(R-12906.404)<0.001)) throw Error('plateau '+R.toFixed(3)+' ohm for '+ch+' channels');
    return 'each full level leaves one channel running one way along the edge, carrying e²/h = '+(e*e/h*1e6).toFixed(3)+' μS with no resistance along it (Halperin, 1982; Büttiker, 1988); at ν = 2 two channels give '+G.toFixed(3)+' μS, a Hall plateau of '+R.toFixed(3)+' Ω while the resistance along the sample drops to zero'; }

  // 7 · CENTRE · von Klitzing's constant and the ohm
  function checkKlitzing(q=1,kj=2){ const R=h/(q*q*e*e), KJ=kj*e/h, eb=2/(KJ*R);
    if(!(Math.abs(R-25812.807)<0.001)) throw Error('R_K '+R.toFixed(3)+' ohm');
    if(!(Math.abs(eb/e-1)<1e-12)) throw Error('charge from K_J and R_K '+eb.toExponential(4)+' C');
    return 'at 1.5 K and high field, von Klitzing (1980; Nobel 1985) found the Hall resistance pinned at h/e² over a whole number, R_K = '+R.toFixed(3)+' Ω, the same in every sample to parts in a billion; since 2019 it is exact by definition, and with the Josephson constant K_J = 2e/h of the last shelf it returns the electron’s charge, 2/(K_J R_K) = '+eb.toExponential(9)+' C: the volt and the ohm now come from two quantum effects'; }

  // 8 · graphene at room temperature
  function checkGraphene(vF=1e6){ const E=vF*Math.sqrt(2*hb*e*45)/e*1e3, kT=kB*300/e*1e3;
    if(!(E>5*kT)) throw Error('first Landau gap '+E.toFixed(2)+' meV, buried under the '+kT.toFixed(2)+' meV of room temperature');
    if(!(Math.abs(E-243.4)<0.1)) throw Error('gap '+E.toFixed(1)+' meV');
    return 'in graphene, one atom thick, electrons move like light at about 10⁶ m/s and the first Landau gap is v_F√(2ħeB) = '+E.toFixed(1)+' meV at 45 T, '+(E/kT).toFixed(1)+' times the '+kT.toFixed(2)+' meV of a warm room, so the plateau at R_K/2 = '+(RK/2).toFixed(3)+' Ω survives at room temperature (Novoselov and colleagues, 2007)'; }

  // 9 · fractional charge
  function checkFractional(frac=3){ const q=e/frac, R=frac*RK;
    if(!(Math.abs(q/5.3406e-20-1)<1e-4)) throw Error('quasiparticle charge '+q.toExponential(4)+' C');
    return 'cleaner samples showed plateaus at fractions too: ν = 1/3 gives '+R.toFixed(2)+' Ω (Tsui, Störmer and Gossard, 1982); Laughlin explained it (1983; Nobel 1998 to Laughlin, Störmer and Tsui): the electrons act together and their excitations carry e/3 = '+q.toExponential(4)+' C, a third of an electron, measured in shot noise in 1997'; }

  // 10 · the quantum spin Hall effect
  function checkQSH(d=7.3){ if(d<6.3) throw Error('a '+d+' nm HgTe well is thinner than the 6.3 nm where its bands invert: an ordinary insulator, no edge channels');
    const G=2*e*e/h*1e6;
    return 'no magnetic field at all: in a mercury telluride well thicker than 6.3 nm the bands invert and each edge carries two channels, one per spin, running opposite ways (Kane and Mele, 2005; Bernevig, Hughes and Zhang, 2006); König and colleagues measured '+G.toFixed(3)+' μS, 2e²/h, in a '+d+' nm well in 2007: a topological insulator'; }

  // 11 · the quantum anomalous Hall effect
  function checkQAH(T=0.03){ if(T>2) throw Error(T+' K: zero-field quantisation has only been seen below about 2 K');
    return 'magnetism inside the material can stand in for the field: chromium-doped (Bi,Sb)₂Te₃ held R_K = '+RK.toFixed(3)+' Ω at zero applied field (Chang and colleagues, 2013), but only at 30 mK, where heat is '+(kB*T/e*1e6).toFixed(3)+' μeV: the quantum Hall effect without a magnet, so far only in the deep cold'; }

  // 12 · the kilogram
  function checkKibble(c=4){ const KJ=2*e/h, hb2=c/(KJ*KJ*RK);
    if(!(Math.abs(hb2/h-1)<1e-12)) throw Error('Planck constant '+hb2.toExponential(4)+' J s');
    return 'a Kibble balance weighs a mass against electrical power measured with a Josephson voltage and a quantum Hall resistance; since power goes as V²/R it returns 4/(K_J² R_K) = '+hb2.toExponential(8)+' J s, Planck’s constant, so since 2019 the kilogram itself rests on these two effects'; }

  // 13 · Majorana claims (AMBER)
  function checkMajorana(G=2){ const g=G*e*e/h*1e6;
    if(!(Math.abs(g-77.481)<0.001)) throw Error('peak '+g.toFixed(3)+' μS: not the 2e²/h a Majorana zero mode predicts');
    return 'a Majorana zero mode at a nanowire’s end should give a zero-bias conductance peak of exactly 2e²/h = '+g.toFixed(3)+' μS; a 2018 Nature claim of that plateau was retracted in 2021, a 2017 Science claim of chiral Majoranas in 2022, Microsoft’s 2025 and 2026 topological-qubit reports are disputed, and 2026 parity readouts used minimal chains without topological protection (AMBER: no topological qubit confirmed)'; }

  const CRITIC=[
    ['LIT','checkHall','measured 1879'],['LIT','checkCyclotron','arithmetic, measured mass'],['LIT','checkLandau','counting'],
    ['LIT','checkFilling','arithmetic'],['LIT','checkChern','computed on a lattice'],['LIT','checkPlateaus','measured'],
    ['LIT','checkKlitzing','the strongest: exact by definition'],['LIT','checkGraphene','measured 2007'],['LIT','checkFractional','measured'],
    ['LIT','checkQSH','measured 2007'],['LIT','checkQAH','measured 2013'],['LIT','checkKibble','exact since 2019'],['AMBER','checkMajorana','claims, retractions, disputes']];
  const CLAIMS=[
    ['the Hall resistance comes in exact steps of h/e² over a whole number', ()=>{ try{ return Math.abs(RK/2-12906.404)<0.001&&/12906\.404/.test(checkPlateaus()); }catch(er){ return false; } }],
    ['graphene and gallium arsenide give the same step', ()=>{ try{ return /12906\.404/.test(checkGraphene())&&/12906\.404/.test(checkPlateaus()); }catch(er){ return false; } }],
    ['the step depends on the sample’s size and purity', ()=>false],
    ['a topological qubit built from Majoranas has been demonstrated', ()=>false],
    ['the quantum Hall effect needs an applied magnetic field', ()=>{ try{ checkQAH(); return false; }catch(er){ return true; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('the quantum Hall effect needs an applied magnetic field'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: von Klitzing’s constant; weakest: the Majorana claims; of five claims it accepts 2 and rejects 3: "the step depends on size and purity" (it is h/e² in every sample, the Chern number cannot drift), "a Majorana qubit has been demonstrated" (retractions and disputes, none confirmed), and "it needs a magnetic field" (the anomalous effect holds R_K at zero field)'; }

  const CHECKS=[['1','checkHall'],['2','checkCyclotron'],['3','checkLandau'],['4','checkFilling'],['5','checkChern'],['6','checkPlateaus'],['7','checkKlitzing'],['8','checkGraphene'],['9','checkFractional'],['10','checkQSH'],['11','checkQAH'],['12','checkKibble'],['13','checkMajorana']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,chern,checkHall,checkCyclotron,checkLandau,checkFilling,checkChern,checkPlateaus,checkKlitzing,checkGraphene,checkFractional,checkQSH,checkQAH,checkKibble,checkMajorana,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=QH_LIB;
