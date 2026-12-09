// v0+82 · number trace for the sealed Schrödinger shelf: every number the gate found typed, classified, and (if derived) recomputed here in code.
const L=require('./schrodingerlib.js'), fs=require('fs');
const Ha=L.Ha, a0=L.a0, mmu=206.7682830, mp=1836.15267343, mu=mmu*mp/(mmu+mp);
const E1s=L.roots(E=>L.numerov(r=>2*(-1/r-E),1e-6,30,6000,0,1e-6)[0],-0.7,-0.3,0.01)[0];
const D=(what,f)=>({kind:'derived',what,f}), I=(kind,what)=>({kind,what});
const T={ '02':[['200',I('parameter','time steps run')],['400',I('parameter','grid points')]],
 '04':[['13.6',D('hydrogen ground-state binding (eV) = Hartree/2',()=>Ha/2)]],
 '05':[['30',I('parameter','outer radius of the shoot, in a₀')],['0.7',I('parameter','energy bracket edge, Hartree')],['0.3',I('parameter','energy bracket edge, Hartree')],['0.499990',D('the solver\'s 1s energy, in Hartree (sign dropped)',()=>-E1s)],['2×10⁻⁵',D('the solver\'s error as a fraction of 13.605693 eV (the page does not say "relative"; read as an absolute error in eV it would be '+Math.abs(E1s*Ha+13.605693).toExponential(1)+' eV and would not match)',()=>Math.abs(E1s*Ha+13.605693)/13.605693)]],
 '06':[['27',I('formula coefficient','of the 3s radial polynomial 27 − 18r + 2r²')],['18',I('formula coefficient','of the 3s radial polynomial')]],
 '07':[['52.92',D('Bohr radius a₀ in pm',()=>a0)],['2,400',I('parameter','points sampled for the cloud')]],
 '08':[['5×10⁻¹⁵',D('chance the 1s electron is inside the proton, (4/3)(r_p/a₀)³',()=>4/3*Math.pow(0.8414e-15/(a0*1e-12),3))],['21',I('name','the 21 cm line')],['32.3',D('per cent of the 1s cloud inside a₀, 100(1 − 5e⁻²)',()=>100*(1-5*Math.exp(-2)))]],
 '09':[['1.74',I('measured input','CdSe band gap, eV')],['10.6',I('measured input','CdSe dielectric constant')],['0.45',I('measured input','CdSe hole effective mass')],['2.1',I('measured input','observed emission of 4 nm dots, eV (low end)')],['2.2',I('measured input','observed emission of 4 nm dots, eV (high end)')]],
 '10':[['207',D('muon mass / electron mass',()=>mmu)],['340',D('muonic radius / proton radius (0.8414 fm)',()=>a0/mu*1000/0.8414)],['13.606',D('hydrogen binding, eV',()=>Ha/2)],['0.8418',I('measured input','proton radius from muonic hydrogen, fm (2010)')],['0.8768',I('measured input','proton radius accepted before 2010, fm')],['52.9',D('Bohr radius, pm',()=>a0)],['0.285',D('muonic Bohr radius, pm',()=>a0/mu)]],
 '11':[['0.125',I('measured input','para-positronium lifetime, ns')],['142',I('measured input','ortho-positronium lifetime, ns')],['1.058',D('positronium size 2a₀, Å',()=>2*a0/100)]],
 '12':[['100',I('parameter','the chosen level n')],['13.6',D('hydrogen binding, eV',()=>Ha/2)],['1.4',D('binding at n = 100, meV',()=>Ha/2/1e4*1000)],['10,000',D('n² at n = 100',()=>1e4)],['50',I('parameter','lower end of the Rydberg range used in practice')],['5.3',D('radius at n = 10, nm',()=>100*a0/1000)]],
 '13':[['27',D('Z_eff numerator: 2 − 5/16 = 27/16',()=>(2-5/16)*16)],['16',I('formula coefficient','denominator of 27/16')],['79.00',I('measured input','helium ground-state energy, eV')],['1.9',D('per cent above the measured value',()=>(79.005-77.49)/79.005*100)]],
 '14':[['13',I('count','pages re-proved')],['1.5',D('mean radius of the 1s cloud, a₀',()=>{ let m=0,n=0; for(let r=1e-4;r<30;r+=1e-4){ const P=r*r*Math.exp(-2*r); n+=P; m+=r*P; } return m/n; })],['32',D('per cent inside a₀',()=>100*(1-5*Math.exp(-2)))]] };
const SUP={'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁻':'-'};
function parse(t){ const m=t.replace(/,/g,'').match(/^([\d.]+)(?:×10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?$/); const ex=m[2]?+m[2].split('').map(c=>SUP[c]).join(''):0; return [parseFloat(m[1])*Math.pow(10,ex), m[1]]; }
function agrees(typed,val){ const [v,mant]=parse(typed); let sf; if(mant.includes('.')) sf=mant.replace('.','').replace(/^0+/,'').length; else sf=mant.replace(/0+$/,'').length||1; return { ok: Math.abs(+val.toPrecision(sf)-v)<=Math.abs(v)*1e-9, shown: +val.toPrecision(Math.max(sf+2,4)) }; }
const out={}; let n=0, derived=0, bad=0;
for(const [pg,items] of Object.entries(T)){ out[pg]=items.map(([typed,o])=>{ n++; if(o.kind!=='derived') return {typed,kind:o.kind,what:o.what}; derived++; const val=o.f(), a=agrees(typed,val); if(!a.ok) bad++; return {typed,kind:'derived',what:o.what,computed:a.shown,ok:a.ok}; }); }
fs.writeFileSync('repo/spheres/schrodinger/numtrace.json',JSON.stringify({stamp:'v0+82 · 2026-12-08',gate:'numguard.js (per-page)',items:out},null,1));
console.log(n+' typed numbers traced: '+derived+' derived (recomputed), '+(n-derived)+' inputs, parameters, coefficients, names or counts; derived that disagree: '+bad);
for(const [pg,items] of Object.entries(out)) for(const it of items) if(it.kind==='derived') console.log(pg, it.typed.padEnd(10), '→', it.computed, it.ok?'✓':'✗', it.what);
