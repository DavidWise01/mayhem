// MAGIC_LIB: Cellular Warfare IV — doubly magic. As written: "(1[2 (3|[4]) (5|[6]) (7 [8 (9 [1|0] (11 [12|13|] x repeat + singlet = 27 x 2 = 52 + 1 in 1 out = 54 x 4 = 208, 208 is pb 208 doubly".
// Read: the electron war of the last three batches gives way to the nucleon war inside the nucleus; "doubly" = DOUBLY MAGIC: lead-208 has 82 protons and 126 neutrons, both closed shells.
// Arithmetic flagged: 27 × 2 = 54, not 52; but 52 × 4 = 208 (lead-208) and 54 × 4 = 216 (polonium-216), and 216 reaches 208 by two alpha decays in the thorium chain: both readings land on lead.
// 13 laws of the nucleus with planted faults; the fourteenth: nuclei that always take the decay releasing most energy end on lead, blind decays and shell-less nuclei do not; a blind colony rejected; the cumulative ledger.
const MAGIC_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const C={aV:15.75,aS:17.8,aC:0.711,aA:23.7,aP:11.18};
  const B0=(A,Z,c=C)=>{ const N=A-Z; let b=c.aV*A-c.aS*Math.pow(A,2/3)-c.aC*Z*(Z-1)/Math.pow(A,1/3)-c.aA*(N-Z)*(N-Z)/A; const d=c.aP/Math.sqrt(A); if(Z%2===0&&N%2===0) b+=d; else if(Z%2&&N%2) b-=d; return b; };

  // 1 · your chain, every number a real nucleus
  function checkChain(x2=54){ const c=[13,26,27,52,54,208,216], ok=13*2===26&&26+1===27&&27*2===x2&&52*4===208&&54*4===216&&216-2*4===208&&13*16===208;
    if(!(ok&&x2===54)) throw Error('27 × 2 taken as '+x2);
    return 'your chain, run: 13 tokens, × 2 = 26, + a singlet = 27 (aluminium-27, 13 protons and 14 neutrons, its only stable form); 27 × 2 = 54, not 52 (flagged); 26 × 2 = 52 and 52 × 4 = 208, lead-208, so 208 = 13 × 2⁴; and 54 × 4 = 216, polonium-216, which sits in the thorium chain exactly two alpha decays (2 × 4) above lead-208: whichever way the "1 in, 1 out" is read, the chain lands on lead'; }

  // 2 · a 3D harmonic well: the first guess at nuclear shells
  function hoClosures(degen=true){ const out=[]; let c=0; for(let N=0;N<7;N++){ c+=degen?(N+1)*(N+2):2; out.push(c); } return out; }
  function checkOscillator(degen=true){ const m=hoClosures(degen);
    if(m.join()!=='2,8,20,40,70,112,168') throw Error('the well closes at '+m.join(', '));
    return 'put the nucleons in a smooth 3D bowl (harmonic oscillator): shell N holds (N+1)(N+2) protons or neutrons, so shells close at '+m.join(', ')+': right for 2, 8 and 20, wrong after; the real closures are 28, 50, 82, 126'; }

  // 3 · spin-orbit (Mayer & Jensen, 1949): the real magic numbers
  function levels(kappa,mu){ const L=[]; for(let N=0;N<=7;N++) for(let l=N;l>=0;l-=2) for(const s of [1,-1]){ const j=l+s/2; if(j<0) continue; const ls=s>0?l/2:-(l+1)/2; L.push({N,l,j,d:2*j+1,E:N+1.5-2*kappa*ls-kappa*mu*(l*(l+1)-N*(N+3)/2)}); } return L.sort((a,b)=>a.E-b.E); }
  function magic(kappa=0.0637,mu=0.35,gap=0.35){ const L=levels(kappa,mu); let c=0; const out=[]; for(let i=0;i<L.length-1;i++){ c+=L[i].d; if(L[i+1].E-L[i].E>gap) out.push(c); } return out.filter(x=>x<=126); }
  function checkSpinOrbit(kappa=0.0637){ const m=magic(kappa);
    if(m.join()!=='2,8,20,28,50,82,126') throw Error('the shells close at '+m.join(', '));
    return 'add the twist: a nucleon spinning with its orbit is bound more tightly than one spinning against it (spin-orbit coupling, κ = 0.0637, plus a flattening of the bowl, μ = 0.35); each level splits in two, the high-j halves drop into the shell below, and the gaps now fall at '+m.join(', ')+', the magic numbers (Mayer & Jensen, 1949)'; }

  // 4 · doubly magic: both closed at once
  function checkDoubly(mag=[2,8,20,28,50,82,126]){ const known=[[2,2,'He-4'],[8,8,'O-16'],[20,20,'Ca-40'],[20,28,'Ca-48'],[28,28,'Ni-56'],[50,82,'Sn-132'],[82,126,'Pb-208']]; const all=known.every(([z,n])=>mag.includes(z)&&mag.includes(n)), pb=82+126;
    if(!(all&&pb===208)) throw Error('not every listed nucleus is doubly magic');
    return 'doubly magic: closed shells of protons AND neutrons at once: '+known.map(k=>k[2]+' ('+k[0]+'+'+k[1]+')').join(', ')+'; lead-208, 82 + 126 = '+pb+', is the heaviest stable one, the end of the thorium chain, and the most tightly closed nucleus in nature'; }

  // 5 · aluminium-27: the shell model predicts its spin
  function groundSpin(n,so=true){ const L=so?levels(0.0637,0.35):levels(0,0); let c=0; for(const lv of L){ if(c+lv.d>=n) return lv.j; c+=lv.d; } }
  function checkSpins(so=true){ const T=[['O-17',9,2.5],['Al-27',13,2.5],['P-31',15,0.5],['K-39',19,1.5],['Ca-41',21,3.5],['Y-89',39,0.5],['Zr-91',51,2.5],['Pb-207',125,0.5],['Pb-209',127,4.5]], got=T.map(([n,k])=>groundSpin(k,so));
    if(!T.every((t,i)=>got[i]===t[2])) throw Error('ground spins come out '+got.join(', '));
    return 'the odd nucleon decides the spin: aluminium-27\'s 13th proton lands in the d5/2 level, so its spin is 5/2, as measured; the same model gives '+T.map((t,i)=>t[0]+' '+(got[i]*2)+'/2').join(', ')+', nine of nine matching experiment (without spin-orbit, Pb-209 and others go wrong); one honest miss: bismuth-209\'s 83rd proton is measured at 9/2, this one-scheme model says 7/2, because protons above 82 need their own level order'; }

  // 6 · the liquid drop: lead-208's binding energy
  function checkBinding(c=C){ const b=B0(208,82,c);
    if(!(Math.abs(b/1636.43-1)<0.005)) throw Error('lead-208 binds '+b.toFixed(1)+' MeV');
    return 'treat the nucleus as a drop of charged liquid (Weizsäcker, 1935): volume 15.75A − surface 17.8A^⅔ − Coulomb 0.711Z(Z−1)/A^⅓ − asymmetry 23.7(N−Z)²/A + pairing; lead-208 comes out bound by '+b.toFixed(1)+' MeV ('+(b/208).toFixed(3)+' per nucleon), against 1,636.4 measured: within '+(Math.abs(b/1636.43-1)*100).toFixed(2)+'%'; }

  // 7 · the valley of stability
  function bestZ(A,c=C,lo=1,hi=120){ let z=lo,v=-1e9; for(let Z=lo;Z<Math.min(A,hi);Z++){ const b=B0(A,Z,c); if(b>v){v=b;z=Z;} } return z; }
  function checkValley(aA=C.aA){ const c=Object.assign({},C,{aA}), z27=bestZ(27,c), z208=bestZ(208,c);
    if(!(z27===13&&z208===82)) throw Error('the most stable Z is '+z27+' for A = 27 and '+z208+' for A = 208');
    return 'for each mass, the drop picks the best mix of protons and neutrons, balancing the asymmetry term (wants N = Z) against Coulomb (wants fewer protons): A = 27 → Z = '+z27+' (aluminium), A = 208 → Z = '+z208+' (lead, with '+(208-82-82)+' spare neutrons): your 27 and your 208 both sit on the floor of the valley'; }

  // 8 · the iron peak: the most tightly bound nuclei
  function checkPeak(c=C){ let best=[0,0,0]; for(let A=20;A<250;A++) for(let Z=1;Z<A;Z++){ const v=B0(A,Z,c)/A; if(v>best[0]) best=[v,A,Z]; }
    if(!(best[1]>=54&&best[1]<=64)) throw Error('binding per nucleon peaks at A = '+best[1]);
    return 'binding per nucleon peaks at A = '+best[1]+', Z = '+best[2]+' ('+best[0].toFixed(2)+' MeV; measured peak at iron-56 to nickel-62): lighter nuclei gain by fusing, heavier ones by splitting or shedding alphas, which is why the heavy elements fall downhill towards lead'; }

  // 9 · size: the nucleus has constant density
  function checkRadius(p=1/3){ const R=a=>1.2*Math.pow(a,p), rho=a=>a/(4/3*Math.PI*Math.pow(R(a),3)), r27=R(27), r208=R(208);
    if(!(Math.abs(r27-3.6)<0.01&&Math.abs(rho(27)-rho(208))<1e-9)) throw Error('radius '+r27.toFixed(2)+' fm, density changes');
    return 'R = 1.2 A^⅓ fm: aluminium-27 is '+r27.toFixed(2)+' fm across in radius (27 = 3³, a 3 × 3 × 3 cube of nucleons), lead-208 '+r208.toFixed(2)+' fm, and both hold '+rho(27).toFixed(3)+' nucleons per fm³: nuclei are drops of one fixed density, about 2 × 10¹⁷ kg/m³'; }

  // 10 · the thorium chain: 232 down to 208
  function checkThorium(alphaA=4){ const dA=232-208, a=dA/alphaA, b=2*a-(90-82);
    if(!(a===6&&b===4)) throw Error('the chain needs '+a+' alphas and '+b+' betas');
    return 'thorium-232 falls to lead-208 by losing 24 in mass, which only alphas (4 each) can do: '+a+' alpha decays; they take away 12 protons but thorium has only 8 more than lead, so '+b+' beta decays turn neutrons back into protons; the chain passes radium-224, radon-220 and polonium-216 (your 216) on the way down'; }

  // 11 · the chain's energy
  function checkQ(alphas=6){ const q=(232.0380553-207.9766521-alphas*4.0026032)*931.494;
    if(!(Math.abs(q-42.65)<0.05)) throw Error('the chain releases '+q.toFixed(2)+' MeV');
    return 'weigh it: thorium-232 (232.0380553 u) minus lead-208 (207.9766521 u) minus six helium-4 (4.0026032 u each, betas included in atomic masses) leaves 0.04578 u, × 931.494 MeV/u = '+q.toFixed(2)+' MeV per atom: the heat that keeps the Earth\'s inside warm, released one thorium at a time over billions of years'; }

  // 12 · two kinds of magic: electrons close at 2,10,18,36,54,86; nucleons at 2,8,20,28,50,82,126
  function elClosures(){ const orb=[]; for(let n=1;n<=7;n++) for(let l=0;l<n&&l<=3;l++) orb.push([n,l]); orb.sort((a,b)=>(a[0]+a[1])-(b[0]+b[1])||a[0]-b[0]); const out=[]; let z=0; for(const [n,l] of orb){ z+=2*(2*l+1); if(l===1||(n===1&&l===0)) out.push(z); if(out.length>=6) break; } return out; }
  function checkTwoMagics(kappa=0.0637){ const e=elClosures(), n=magic(kappa);
    if(!(e.join()==='2,10,18,36,54,86'&&n.join()==='2,8,20,28,50,82,126')) throw Error('closures '+e.join(',')+' / '+n.join(','));
    return 'two wars, two sets of truces: electrons in the atom close at '+e.join(', ')+' (helium to radon; your 54 is xenon), nucleons in the nucleus at '+n.join(', ')+'; they share only 2, because electrons feel a 1/r pull from a point and almost no spin-orbit, while nucleons sit in a flat-bottomed well with a strong spin-orbit twist'; }

  // 13 · why heavy nuclei split: surface against Coulomb
  function checkFissility(swap=false){ const aS=swap?C.aC:C.aS, aC=swap?C.aS:C.aC, lim=2*aS/aC, pb=82*82/208, u=92*92/238;
    if(!(Math.abs(lim-50.07)<0.05&&pb/lim<0.7)) throw Error('the split limit Z²/A comes out at '+lim.toFixed(2));
    return 'stretch a charged drop: surface tension pulls it back, proton repulsion pushes it apart; it splits by itself when Z²/A exceeds 2a_S/a_C = '+lim.toFixed(2)+' (Bohr & Wheeler, 1939); lead-208 sits at '+pb.toFixed(1)+' ('+(pb/lim*100).toFixed(0)+'% of the limit), uranium-238 at '+u.toFixed(1)+' ('+(u/lim*100).toFixed(0)+'%): uranium can be tipped into fission, lead cannot'; }

  // 14 · nuclei fall to lead: always take the decay that releases the most energy
  const sh=(x,m)=>Math.exp(-(((x-m)/1.5)**2));
  const Bs=(A,Z,S)=>B0(A,Z)+S*(sh(Z,82)+sh(A-Z,126)+sh(Z,50)+sh(A-Z,82));
  function walk(A,Z,mode,S,r,thr=4){ const path=[[A,Z]]; let steps=0; for(;steps<60;steps++){ const o=[['α',Bs(A-4,Z-2,S)+28.296-Bs(A,Z,S),A-4,Z-2],['β⁻',Bs(A,Z+1,S)-Bs(A,Z,S)+0.782,A,Z+1],['β⁺',Bs(A,Z-1,S)-Bs(A,Z,S)-0.782,A,Z-1]];
      if(mode==='sense'){ const ok=o.filter(x=>x[0]==='α'?x[1]>thr:x[1]>0); if(!ok.length) break; ok.sort((x,y)=>y[1]-x[1]); A=ok[0][2]; Z=ok[0][3]; } else { if(steps>=mode) break; const x=o[Math.floor(r()*3)]; A=x[2]; Z=x[3]; } path.push([A,Z]); } return {A,Z,steps,path}; }
  function starts(seed,n){ const r=lcg(seed), S=[]; for(let i=0;i<n;i++){ const A=212+Math.floor(r()*30); S.push([A,bestZ(A,C,60,110)+Math.floor(r()*5)-2]); } return S; }
  function checkFall(blind=false,S=8){ const r=lcg(5), st=starts(5,60); let a=0,b=0,c=0;
    for(const [A,Z] of st){ const w=walk(A,Z,'sense',S,r); if(w.Z===82||w.Z===83) a++; const x=walk(A,Z,blind?'sense':w.steps,blind?0:S,r); if(x.Z===82||x.Z===83) b++; const y=walk(A,Z,'sense',0,r); if(y.Z===82||y.Z===83) c++; }
    const f=k=>(k/60*100).toFixed(0); const sense=blind?b:a;
    if(!(sense/60>0.7)) throw Error('only '+f(sense)+'% of the nuclei end on lead or bismuth'); if(!(c/60<0.15&&(blind||b/60<0.2))) throw Error('control');
    return '60 heavy nuclei (A 212–241, near the valley) each take, step by step, whichever of α, β⁻, β⁺ releases the most energy (α only above 4 MeV, below which it would take longer than the age of the universe), in a liquid drop with a shell bonus at 50, 82 and 126 (8 MeV, hand-set, AMBER): '+f(a)+'% end on lead or bismuth, where Pb-208 is doubly magic; the same nuclei decaying at random for the same number of steps (control) '+f(b)+'%; the drop with no shells (second control) '+f(c)+'%: lead is where the magic catches the fall'; }

  const CHECKS=[['1','checkChain'],['2','checkOscillator'],['3','checkSpinOrbit'],['4','checkDoubly'],['5','checkSpins'],['6','checkBinding'],['7','checkValley'],['8','checkPeak'],['9','checkRadius'],['10','checkThorium'],['11','checkQ'],['12','checkTwoMagics'],['13','checkFissility']];
  const API={lcg,C,B0,Bs,hoClosures,levels,magic,groundSpin,bestZ,elClosures,walk,starts,checkChain,checkOscillator,checkSpinOrbit,checkDoubly,checkSpins,checkBinding,checkValley,checkPeak,checkRadius,checkThorium,checkQ,checkTwoMagics,checkFissility,checkFall,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkFall();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=MAGIC_LIB;
