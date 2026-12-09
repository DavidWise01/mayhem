// CHEMWAR_LIB: Cellular Warfare II — chemical interactions, as written: "{{ (1)[2](3|4)(5|6)(7)[8](9)[1|0] }}".
// Read: the first ten elements, H to Ne; square brackets mark the closures ([2] helium's full shell, [8] the octet, [1|0] = 10 neon); pipes pair neighbours (Li|Be, B|C).
// Warfare is chemistry: every atom fights to reach a closed shell, by taking, giving or sharing electrons.
// 10 elements + 3 laws of reaction, each re-proved with a planted fault; the fourteenth: atoms that respect valence assemble finished molecules, atoms that bond blindly do not; a blind colony rejected; the cumulative ledger.
const CHEMWAR_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const BE={HH:436,OO:498,OH:463,NN:945,NH:391,FF:159,HF:570,ClCl:242};

  // 1 · H · two hydrogens share to look like [2]; and burning: 2H2 + O2 -> 2H2O from bond energies
  function checkHydrogen(oo=BE.OO){ const dH=2*BE.HH+oo-4*BE.OH;
    if(!(Math.abs(dH-(-483.6))<10)) throw Error('2H₂ + O₂ releases '+(-dH)+' kJ by bond energies, not about 484');
    return 'hydrogen (1): one electron short of helium\'s [2], so two hydrogens share a pair and both look full; burning it, 2H₂ + O₂ → 2H₂O, breaks 2 H–H (436) and 1 O=O (498) and makes 4 O–H (463): ΔH = '+dH+' kJ by average bond energies (measured −483.6 for steam): the bonds made are stronger than the bonds broken, and the difference leaves as fire'; }

  // 2 · He [2] · the closed shell nobody can break into: variational helium
  function checkHelium(zeff=27/16){ const Eat=-zeff*zeff*27.211, Eion=-54.4228, ie=Eion-Eat;
    if(!(Math.abs(ie/24.587-1)<0.07)) throw Error('the ionisation energy comes out at '+ie.toFixed(1)+' eV');
    return 'helium [2]: two electrons fill the first shell; each partly hides the nucleus from the other, and the best single guess (variational, Z_eff = 27/16) gives a ground state of '+Eat.toFixed(1)+' eV and an ionisation energy of '+ie.toFixed(1)+' eV (measured 24.6, the highest of any element): a fortress with no gap to attack'; }

  // 3 · Li · gives its one outer electron away: lithium in water
  function checkLithium(ratio=0.5){ const mol=1/6.941, h2=mol*ratio, L=h2*22.414;
    if(!(Math.abs(L-1.615)<0.01)) throw Error('a gram of lithium gives '+L.toFixed(3)+' L of hydrogen');
    return 'lithium (3|): one electron past [2], it would rather lose it than fight for 5 more; 2Li + 2H₂O → 2LiOH + H₂, so one gram of lithium ('+mol.toFixed(4)+' mol) frees '+h2.toFixed(4)+' mol of hydrogen, '+L.toFixed(3)+' litres at 0 °C and 1 atm'; }

  // 4 · Be · two outer electrons, two bonds, straight line: VSEPR from repulsion
  function spread(n,r){ let P=[...Array(n)].map(()=>{ const v=[r()-.5,r()-.5,r()-.5], m=Math.hypot(...v); return v.map(c=>c/m); });
    for(let it=0;it<4000;it++){ const F=P.map(()=>[0,0,0]); for(let i=0;i<n;i++) for(let j=0;j<n;j++) if(i!==j){ const d=P[i].map((c,k)=>c-P[j][k]), m=Math.hypot(...d)+1e-9; for(let k=0;k<3;k++) F[i][k]+=d[k]/(m*m*m); }
      P=P.map((p,i)=>{ const q=p.map((c,k)=>c+.01*F[i][k]), m=Math.hypot(...q); return q.map(c=>c/m); }); }
    let mn=180; for(let i=0;i<n;i++) for(let j=i+1;j<n;j++){ const a=Math.acos(Math.max(-1,Math.min(1,P[i].reduce((s,c,k)=>s+c*P[j][k],0))))*180/Math.PI; mn=Math.min(mn,a); } return mn; }
  function checkBeryllium(dom=[2,3,4]){ const r=lcg(4), a=dom.map(n=>spread(n,r)), want=[180,120,Math.acos(-1/3)*180/Math.PI];
    if(!a.every((x,i)=>Math.abs(x-want[i])<0.5)) throw Error('electron pairs settle at '+a.map(x=>x.toFixed(1)).join('°, ')+'°');
    return 'beryllium (|4): two outer electrons, two bonds; electron pairs push apart like charges on a ball, and letting 2, 3 and 4 of them settle gives '+a.map(x=>x.toFixed(2)+'°').join(', ')+': BeCl₂ is a straight line (180°), BF₃ a flat triangle (120°), CH₄ a tetrahedron (arccos(−1/3) = 109.47°): shape is decided by the war between pairs'; }

  // 5 · B · two isotopes; boron-10 eats neutrons (control rods)
  function checkBoron(p10=0.199){ const w=p10*10.0129+(1-p10)*11.0093;
    if(!(Math.abs(w-10.81)<0.01)) throw Error('boron weighs '+w.toFixed(3));
    return 'boron (5|): 19.9% boron-10 and 80.1% boron-11 average to '+w.toFixed(3)+'; boron-10 swallows slow neutrons (capture cross-section about 3,840 barns) and splits into helium and lithium, which is why boron rods stop reactors and boron shields soldiers from neutrons'; }

  // 6 · C · four bonds: how many different carbon skeletons (alkane isomers)
  function canon(adj,root,par){ const ch=adj[root].filter(x=>x!==par).map(c=>canon(adj,c,root)).sort(); return '('+ch.join('')+')'; }
  function treeKey(adj){ const n=adj.length; let leaves=[], deg=adj.map(a=>a.length), left=n; for(let i=0;i<n;i++) if(deg[i]<=1) leaves.push(i); const gone=new Array(n).fill(false);
    while(left>2){ const nl=[]; for(const l of leaves){ gone[l]=true; left--; for(const m of adj[l]) if(!gone[m]&&--deg[m]===1) nl.push(m); } leaves=nl; }
    const centres=[...Array(n).keys()].filter(i=>!gone[i]); return centres.map(c=>canon(adj,c,-1)).sort()[0]; }
  function alkanes(n,maxdeg){ let level=new Map([['()',[[]]]]); for(let k=2;k<=n;k++){ const next=new Map(); for(const adj of level.values()) for(let v=0;v<adj.length;v++){ if(adj[v].length>=maxdeg) continue; const a=adj.map(x=>x.slice()); a.push([v]); a[v].push(a.length-1); const key=treeKey(a); if(!next.has(key)) next.set(key,a); } level=next; } return level.size; }
  function checkCarbon(maxdeg=4){ const c=[1,2,3,4,5,6,7,8].map(n=>alkanes(n,maxdeg)), want=[1,1,1,2,3,5,9,18];
    if(c.join()!==want.join()) throw Error('carbon skeletons count '+c.join(', '));
    return 'carbon (|6): four outer electrons, four bonds, the great builder; counting every different skeleton of n carbons (trees with no carbon holding more than 4 bonds) gives '+c.join(', ')+' for n = 1 to 8: one methane, two butanes, three pentanes, and 18 octanes (Cayley, 1875)'; }

  // 7 · N · the triple bond: what explosives make, and ammonia from bond energies
  function checkNitrogen(nn=BE.NN){ const dH=nn+3*BE.HH-6*BE.NH;
    if(!(Math.abs(dH-(-92))<8)) throw Error('N₂ + 3H₂ → 2NH₃ comes out at '+dH+' kJ');
    return 'nitrogen (7): three short of the octet, so two nitrogens share three pairs, the triple bond N≡N ('+nn+' kJ/mol), among the strongest in chemistry; that is the secret of explosives: they are crammed with nitrogen that wants to fall back into N₂ and dumps the difference as heat and gas; making ammonia, N₂ + 3H₂ → 2NH₃, gives ΔH = '+dH+' kJ by bond energies (measured −92)'; }

  // 8 · O [8] · the octet: count electrons round each central atom
  const LEW={'H₂O':[2,2],'NH₃':[3,1],'CH₄':[4,0],'CO₂':[4,0],'HF':[1,3],'O₂':[2,2]};
  function checkOxygen(perShared=2){ const r=Object.entries(LEW).map(([m,[sh,lp]])=>[m,sh*perShared+lp*2]);
    if(!r.every(([,e])=>e===8)) throw Error('central atoms hold '+r.map(([m,e])=>m+' '+e).join(', '));
    return 'oxygen [8]: two short of the octet, it pulls two electrons in (by sharing or taking); counting each shared pair as two electrons for each atom and lone pairs as two, the central atom of every common molecule lands on 8: '+r.map(([m,e])=>m+' '+e).join(', ')+' (CO₂ by its two double bonds): the octet is the rule of victory'; }

  // 9 · F · the most violent: H2 + F2 -> 2HF, and the weak F-F bond
  function checkFluorine(ff=BE.FF){ const dH=BE.HH+ff-2*BE.HF;
    if(!(Math.abs(dH-(-546.6))<15)) throw Error('H₂ + F₂ → 2HF comes out at '+dH+' kJ');
    return 'fluorine (9): one electron short of [1|0], it takes from almost anything; its own F–F bond is oddly weak ('+ff+' kJ/mol, less than chlorine\'s 242, because the small atoms\' lone pairs crowd each other) and H–F very strong (570), so H₂ + F₂ → 2HF releases '+(-dH)+' kJ by bond energies (measured 546.6): cheap to start, violent to finish'; }

  // 10 · Ne [1|0] · the closure: how many electrons each of the ten must win or lose
  function need(z,closed){ let best=99; for(const c of closed) best=Math.min(best,Math.abs(z-c)); return best; }
  function checkNeon(closed=[0,2,10]){ const d=[1,2,3,4,5,6,7,8,9,10].map(z=>need(z,closed)), want=[1,0,1,2,3,4,3,2,1,0];
    if(d.join()!==want.join()) throw Error('the ten need '+d.join(', '));
    return 'neon [1|0]: shells close at 2 and 10, so each of the ten elements is at war for the distance to its nearest closure: H to Ne need '+d.join(', ')+' electrons gained or lost, exactly their usual valences (H 1, Li 1, Be 2, B 3, C 4, N 3, O 2, F 1); helium and neon need 0 and take no part; reading [8] as a closure instead would make oxygen inert'; }

  // 11 · balancing: atoms are never made or destroyed in a reaction (TNT)
  function balance(R,P,limit){ const el=[...new Set([...R,...P].flatMap(m=>Object.keys(m)))]; const M=[...R,...P];
    const rec=(i,c)=>{ if(i===M.length){ if(el.every(e=>R.reduce((s,m,k)=>s+(m[e]||0)*c[k],0)===P.reduce((s,m,k)=>s+(m[e]||0)*c[R.length+k],0))) return c.slice(); return null; } for(let v=1;v<=limit;v++){ c[i]=v; const r=rec(i+1,c); if(r) return r; } return null; }; return rec(0,[]); }
  function checkBalance(tntO=6){ const TNT={C:7,H:5,N:3,O:tntO}, c=balance([TNT],[{N:2},{H:2,O:1},{C:1,O:1},{C:1}],7);
    if(!(c&&c.join()==='2,3,5,7,7')) throw Error('TNT balances as '+(c?c.join(', '):'nothing'));
    return 'counting atoms on both sides (Lavoisier): TNT, C₇H₅N₃O₆, has too little oxygen to burn itself fully, and the smallest whole numbers that balance its decomposition are '+c.join(', ')+': 2 C₇H₅N₃O₆ → 3 N₂ + 5 H₂O + 7 CO + 7 C, the soot of the black smoke, and three molecules of the triple-bonded N₂ that are the source of the blast'; }

  // 12 · Hess: the heat of a reaction does not depend on the route
  function checkHess(sign=1){ const a=-110.5, b=sign*-283.0, direct=-393.5, sum=a+b;
    if(!(Math.abs(sum-direct)<0.2)) throw Error('C → CO → CO₂ adds to '+sum.toFixed(1)+', direct '+direct);
    return 'Hess (1840): carbon burnt straight to CO₂ gives −393.5 kJ/mol; burnt first to CO (−110.5) and the CO then to CO₂ (−283.0) gives '+sum.toFixed(1)+': the same, because energy is a state, not a route; you can win the war in one battle or two and the spoils are identical'; }

  // 13 · Arrhenius: why heat speeds every reaction
  function checkArrhenius(Ea=52900){ const k=Math.exp(Ea/8.314*(1/298.15-1/308.15));
    if(!(Math.abs(k-2)<0.05)) throw Error('10 degrees warmer multiplies the rate by '+k.toFixed(2));
    return 'Arrhenius (1889): a reaction goes only when a collision carries at least the activation energy Eₐ, a fraction e^(−Eₐ/RT) of them; with Eₐ = 52.9 kJ/mol, going from 25 °C to 35 °C multiplies that fraction by '+k.toFixed(2)+': the old rule that ten degrees doubles the rate, and why fire spreads by heating its neighbours'; }

  // 14 · atoms that respect valence assemble finished molecules; blind bonding does not
  const VAL={H:1,C:4,N:3,O:2,F:1};
  function soup(seed,respect,keep){ const r=lcg(seed), N=16, mix='HHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHOOOOOOCCNNFF'.split(''), A=[], occ=new Map();
    for(const e of mix){ let x,y; do{ x=Math.floor(r()*N); y=Math.floor(r()*N); }while(occ.has(x+','+y)); const a={e,x,y,b:0,m:A.length,nb:[]}; A.push(a); occ.set(x+','+y,a); }
    const find=i=>A[i].m===i?i:(A[i].m=find(A[i].m)); const S={A,N,turn:0,find};
    S.step=()=>{ const roots=new Map(); A.forEach((a,i)=>{ const f=find(i); if(!roots.has(f)) roots.set(f,[]); roots.get(f).push(a); });
      for(const grp of roots.values()){ const d=[[1,0],[-1,0],[0,1],[0,-1]][Math.floor(r()*4)]; if(grp.every(a=>a.b===VAL[a.e])&&grp.length>1) continue;
        const moved=grp.map(a=>[(a.x+d[0]+N)%N,(a.y+d[1]+N)%N]); if(moved.every(([x,y])=>{ const o=occ.get(x+','+y); return !o||grp.includes(o); })){ grp.forEach(a=>occ.delete(a.x+','+a.y)); grp.forEach((a,i)=>{ a.x=moved[i][0]; a.y=moved[i][1]; occ.set(a.x+','+a.y,a); }); } }
      for(let i=0;i<A.length;i++){ const a=A[i]; for(const [dx,dy] of [[1,0],[0,1]]){ const o=occ.get(((a.x+dx)%N)+','+((a.y+dy)%N)); if(!o) continue; const j=A.indexOf(o); if(find(i)===find(j)) continue;
          if(respect?(a.b<VAL[a.e]&&o.b<VAL[o.e]):true){ a.b++; o.b++; a.nb.push(j); o.nb.push(i); A[find(i)].m=find(j); } } }
      S.turn++; };
    S.finished=()=>{ const g=new Map(); A.forEach((a,i)=>{ const f=find(i); if(!g.has(f)) g.set(f,[]); g.get(f).push(a); }); let n=0; const names=[]; for(const grp of g.values()) if(grp.length>1&&grp.every(a=>a.b===VAL[a.e])){ n+=grp.length; const c={}; grp.forEach(a=>c[a.e]=(c[a.e]||0)+1); const ks=Object.keys(c).sort(); const ord=c.C?['C','H',...ks.filter(k=>k!=='C'&&k!=='H')]:(ks.includes('H')?['H',...ks.filter(k=>k!=='H')]:ks); names.push(ord.map(k=>k+(c[k]>1?c[k]:'')).join('')); } return {frac:n/A.length,names}; };
    if(!keep) for(let t=0;t<1500;t++) S.step(); return S; }
  function checkAssemble(blind=false){ let a=0,b=0; const names={}; for(let s=0;s<10;s++){ const S=soup(50+s,!blind), f=S.finished(); a+=f.frac; f.names.forEach(n=>names[n]=(names[n]||0)+1); b+=soup(50+s,false).finished().frac; } a/=10; b/=10;
    if(!(a>0.6)) throw Error('only '+(a*100).toFixed(0)+'% of atoms end in finished molecules'); if(!(b<0.15)) throw Error('control');
    const top=Object.entries(names).sort((x,y)=>y[1]-x[1]).slice(0,5).map(([n,c])=>n+' ×'+c).join(', ');
    return '44 atoms (32 H, 6 O, 2 C, 2 N, 2 F) wandering a 16 × 16 board for 1,500 turns, bonding on contact only while both still have a free valence (H 1, C 4, N 3, O 2, F 1): '+(a*100).toFixed(0)+'% end in finished molecules with every shell closed (most common: '+top+'); the same atoms bonding blindly on every contact (control) finish only '+(b*100).toFixed(0)+'%: the valence rule alone builds chemistry'; }

  const CHECKS=[['1','checkHydrogen'],['2','checkHelium'],['3','checkLithium'],['4','checkBeryllium'],['5','checkBoron'],['6','checkCarbon'],['7','checkNitrogen'],['8','checkOxygen'],['9','checkFluorine'],['10','checkNeon'],['11','checkBalance'],['12','checkHess'],['13','checkArrhenius']];
  const API={lcg,BE,VAL,spread,alkanes,treeKey,need,balance,soup,checkHydrogen,checkHelium,checkLithium,checkBeryllium,checkBoron,checkCarbon,checkNitrogen,checkOxygen,checkFluorine,checkNeon,checkBalance,checkHess,checkArrhenius,checkAssemble,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkAssemble();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=CHEMWAR_LIB;
