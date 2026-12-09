// HALFH_LIB: the thin end, half-step slots −2565 … −1485. Most slots belong to a king's works, an official or an object; each page says which.
// −2565 Sneferu (Bent Pyramid, c. 2590) · −2475 the Stonehenge builders (c. 2500) · −2385 the Ebla scribes (c. 2350) · −2295 Weni (c. 2300) · −2205 Pepi II (c. 2200) · −2115 the Harappan weigh-masters (mature phase c. 2600–1900) · −2025 the Asyut star-clock coffins (c. 2050) · −1935 Hekanakht (c. 1960) · −1845 the Susa scribe (c. 1800) · −1755 the Plimpton 322 scribe (c. 1760) · −1665 Ammisaduqa (c. 1646) · −1575 the Leather Roll scribe (c. 1600) · −1485 Thutmose III's shadow clock (c. 1450).
// The fourteenth: random Boolean networks, order from two inputs each and chaos from four; a blind colony rejected; the cumulative ledger.
const HALFH_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const D2R=Math.PI/180, R2D=180/Math.PI;
  const gB=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; };

  // −2565 · Sneferu: the Bent Pyramid changes slope partway up; the two angles and the bend height predict its summit
  function bent(lower=Math.atan(7/5)*R2D,upper=43.36,bendH=49.07,halfBase=94.715){ const wb=halfBase-bendH/Math.tan(lower*D2R), top=bendH+wb*Math.tan(upper*D2R), full=halfBase*Math.tan(lower*D2R); const vol=(h,a,b)=>h/3*(a*a+a*b+b*b); const Vb=vol(bendH,2*halfBase,2*wb)+(2*wb)**2*(top-bendH)/3, Vf=(2*halfBase)**2*full/3; return {top,full,Vb,Vf}; }
  function checkSneferu(upper=43.36){ const b=bent(Math.atan(7/5)*R2D,upper);
    if(!(Math.abs(b.top/104.71-1)<0.01)) throw Error('the summit comes out at '+b.top.toFixed(1)+' m, not the 104.7 m surveyed');
    return 'Sneferu (the Bent Pyramid at Dahshur, c. 2590 BCE; a king, his builders’ work): the lower faces rise at seked 5 palms (atan 7/5 = 54.46°) to 49.07 m, then bend to 43.36°; from a half-base of 94.72 m that predicts a summit at '+b.top.toFixed(1)+' m (surveyed 104.71 m), where continuing at 54.46° would have reached '+b.full.toFixed(1)+' m; the bend saves '+((1-b.Vb/b.Vf)*100).toFixed(0)+'% of the stone (Moscow’s frustum rule for the lower part)'; }

  // −2475 · the Stonehenge builders: the axis faces midsummer sunrise; with the tilt of 2500 BCE and latitude 51.18°, sunrise is at azimuth 49.7°
  function sunriseAz(lat,eps){ return Math.acos(Math.sin(eps*D2R)/Math.cos(lat*D2R))*R2D; }
  function checkStonehenge(lat=51.18){ const eps=23.93, A=sunriseAz(lat,eps), now=sunriseAz(51.18,23.44);
    if(!(Math.abs(A-49.7)<0.5)) throw Error('midsummer sunrise comes out at azimuth '+A.toFixed(1)+'°');
    return 'the Stonehenge builders (sarsen circle c. 2500 BCE; nobody’s name survives, and they were builders, not mathematicians): at latitude 51.18° with the Earth’s tilt then 23.93°, the midsummer sun rises (centre on a level horizon, no refraction) at azimuth arccos(sin ε / cos φ) = '+A.toFixed(2)+'° east of north, close to the axis of the monument and its avenue (about 50°); today’s smaller tilt moves it to '+now.toFixed(2)+'°'; }

  // −2385 · the Ebla scribes: numbers written by repeating signs for 1, 10, 100, 1,000, 10,000: how many marks a number costs, against place value
  function checkEbla(mode='additive'){ let add=0, pos=0; for(let n=1;n<=9999;n++){ const s=String(n); pos+=s.length; add+=mode==='additive'?[...s].reduce((a,c)=>a+ +c,0):s.length; } const A=add/9999, P=pos/9999;
    if(!(A>4*P)) throw Error('additive numbers cost '+A.toFixed(2)+' marks on average, no more than place value’s '+P.toFixed(2));
    return 'the Ebla scribes (Tell Mardikh archive, c. 2350 BCE, with signs reaching 10,000): numbers built by repeating a sign for each power of ten need, for 1 … 9,999, '+A.toFixed(2)+' marks on average, against '+P.toFixed(2)+' digits in place value: four and a half times the clay, the price of having no zero'; }

  // −2295 · Weni: a cedar barge 60 cubits by 30, built in 17 days: what each cubit of draft carries (a model)
  function checkWeni(cubit=0.5236){ const L=60*cubit, B=30*cubit, perCubit=L*B*cubit*1000/1000, per10cm=L*B*0.1;
    if(!(perCubit>250&&perCubit<265)) throw Error('a cubit of draft carries '+perCubit.toFixed(0)+' tonnes with a '+cubit+' m cubit');
    return 'Weni (an official of Pepi I and Merenre, c. 2300 BCE; his tomb autobiography is the source, and he was no mathematician): he records a barge of acacia 60 cubits long and 30 wide built in 17 days to bring an altar of alabaster from Hatnub; treating the hull as a box (a model, AMBER), each cubit it sinks displaces '+perCubit.toFixed(0)+' tonnes of water, '+per10cm.toFixed(1)+' tonnes per 10 cm: Archimedes’ principle, two thousand years before Archimedes'; }

  // −2205 · Pepi II: years counted by cattle counts, taken every second year at first; the highest count, read two ways
  function checkPepi(every=2){ const highestCount=31, after=true, year=every===2?2*highestCount+(after?0:-1):highestCount+(after?1:0), manetho=94;
    if(!(year>=60&&year<=64)) throw Error('counted every '+every+' year(s), the 31st count gives about year '+year);
    return 'Pepi II (reigned from c. 2278 BCE; a king): Old Kingdom years were named “year of the nth count” of cattle, a census held every second year (later more often); his highest securely attested date is about “the year after the 31st count”, i.e. year '+(year)+' if counts were biennial, against the '+manetho+' years Manetho gives him: the same record read with a 2 or a 1 changes a reign by thirty years'; }

  // −2115 · the Harappan weigh-masters: cubes of chert doubling 1, 2, 4 … 64 units, then decimal multiples; every whole load up to 127 balances with one of each
  function checkHarappa(set=[1,2,4,8,16,32,64]){ let ok=true; const used=[]; for(let n=1;n<=127;n++){ let rest=n, k=[]; for(let i=set.length-1;i>=0;i--) if(set[i]<=rest){ rest-=set[i]; k.push(set[i]); } if(rest) ok=false; used.push(k.length); } const unit=0.871;
    if(!ok) throw Error('weights '+set.join(', ')+' cannot balance every load from 1 to 127');
    return 'the Harappan weigh-masters (Indus cities, mature phase c. 2600–1900 BCE; the slot is a convenience, and no name or text survives): cube weights of chert in a series 1, 2, 4, 8, 16, 32, 64 units (about '+unit+' g each, the series then going on 160, 200, 320, 640 …) weigh every whole load from 1 to 127 with each weight used at most once, '+Math.max(...used)+' weights at most: binary in stone; the inputs are approximate (AMBER), the arithmetic exact'; }

  // −2025 · the Asyut star-clock coffins: 36 decans, a new one rising every 10 days, each hour of the night about 40 minutes
  function checkAsyut(sidereal=86164.0905){ const perDay=(86400-sidereal)/60, decade=perDay*10, decanHour=24*60/36;
    if(!(Math.abs(decade-decanHour)<1.5)) throw Error('in ten days a star rises '+decade.toFixed(1)+' minutes earlier, not one decan-hour');
    return 'the Asyut coffin makers (diagonal star clocks painted inside coffin lids, c. 2100–2000 BCE): 36 star groups (decans), each column of the table valid for 10 days; a star rises '+perDay.toFixed(2)+' minutes earlier each night, '+decade.toFixed(1)+' minutes in ten days, almost exactly one 36th of a day ('+decanHour.toFixed(1)+' minutes): so each decan steps up one place per column, the diagonal that gives the tables their name, and 12 decans span a summer night’s darkness'; }

  // −1935 · Hekanakht: grain in hekat, with fractions ½, ¼ … 1/64 and the remainder in ro (1/320 hekat)
  function hekat(ro,ROPER=320){ const H=Math.floor(ro/ROPER); let rest=ro-H*ROPER; const fr=[]; for(let k=1;k<=6;k++){ const u=ROPER/2**k; if(Number.isInteger(u)&&rest>=u){ fr.push(k); rest-=u; } } return {H,fr,rest}; }
  function checkHekanakht(ROPER=320){ const r=lcg(3); let bad=0; for(let i=0;i<3000;i++){ const ro=Math.floor(r()*32000), h=hekat(ro,ROPER); const back=h.H*ROPER+h.fr.reduce((a,k)=>a+ROPER/2**k,0)+h.rest; if(back!==ro||h.rest>=ROPER/64) bad++; }
    if(bad) throw Error(bad+' of 3,000 grain amounts do not write as hekat, fractions and fewer than one 64th left in ro');
    return 'Hekanakht (a landowning priest whose letters and accounts, c. 1960 BCE, were found at Deir el-Bahari): grain is reckoned in hekat (about 4.8 litres), with fractions ½, ¼, ⅛, 1/16, 1/32, 1/64 and the rest in ro, 1/320 hekat; since 320 = 5 × 64, every amount writes as whole hekat, a binary fraction, and fewer than 5 ro: 3,000 random amounts round-trip exactly (½ + ¼ + … + 1/64 = 63/64; the link of these signs to the Eye of Horus is a modern story)'; }

  // −1845 · the Susa scribe: a hexagon's perimeter is 0;57,36 of its circle, so π = 3;7,30 = 3⅛
  function checkSusa(c=[0,57,36]){ const v=c[0]+c[1]/60+c[2]/3600, pi=3/v, sx=[Math.floor(pi),Math.floor((pi%1)*60),Math.round(((pi%1)*60%1)*60)];
    if(!(sx.join(',')==='3,7,30')) throw Error('a constant of '+v.toFixed(5)+' makes π '+pi.toFixed(5)+', not 3;7,30');
    return 'the Susa scribe (Old Babylonian tablet from Susa, c. 1800 BCE): the perimeter of a regular hexagon, 6 radii, is 0;57,36 = '+v+' of the circumference of its circle, so the circumference is 6r/0.96 and π = 3/0.96 = 3;7,30 = 3⅛ = '+pi+', '+((pi/Math.PI-1)*100).toFixed(2)+'% low, better than the everyday 3'; }

  // −1755 · the Plimpton 322 scribe: fifteen right triangles with whole sides, all from regular numbers
  const P322=[[119,169],[3367,4825],[4601,6649],[12709,18541],[65,97],[319,481],[2291,3541],[799,1249],[481,769],[4961,8161],[45,75],[1679,2929],[161,289],[1771,3229],[56,106]];
  const smooth=n=>{ for(const p of [2,3,5]) while(n%p===0) n/=p; return n===1; };
  function checkPlimpton(rows=P322){ const out=rows.map(([s,d])=>{ const l2=d*d-s*s, l=Math.round(Math.sqrt(l2)); return {s,d,l,ok:l*l===l2,reg:smooth(l)}; }); const angles=out.map(o=>Math.atan(o.s/o.l)*R2D);
    if(!out.every(o=>o.ok&&o.reg)) throw Error('rows '+out.map((o,i)=>o.ok&&o.reg?null:i+1).filter(Boolean).join(', ')+' are not whole right triangles with a regular side');
    return 'the Plimpton 322 scribe (Larsa, c. 1760 BCE): fifteen rows of short side and diagonal, '+rows.slice(0,3).map(([s,d])=>s+' and '+d).join(', ')+' …; with the four slips usually corrected (rows 2, 9, 13, 15), every row is a right triangle with whole sides, the missing long sides '+out.slice(0,4).map(o=>o.l).join(', ')+' … all regular numbers (only 2, 3 and 5 as factors), so every ratio ends cleanly in base 60, and the angles fall steadily from '+angles[0].toFixed(1)+'° to '+angles[14].toFixed(1)+'°: a trigonometric table, or a teacher’s list of problems, a thousand years before Pythagoras'; }

  // −1665 · Ammisaduqa: the Venus tablet: five appearances of Venus take eight years
  function checkAmmisaduqa(syn=583.924){ const five=5*syn, eight=8*365.2422;
    if(!(Math.abs(five-eight)<5)) throw Error('five Venus cycles of '+syn+' days make '+five.toFixed(1)+' days, not eight years');
    return 'Ammisaduqa (king of Babylon c. 1646–1626 BCE; the omen tablet of Venus is dated by his reign; a king, his astronomers’ record): Venus returns to the same place relative to the sun every '+syn+' days; five returns take '+five.toFixed(2)+' days, eight years take '+eight.toFixed(2)+', so Venus repeats its dance almost exactly every 8 years (short by '+(eight-five).toFixed(2)+' days): the cycle behind the 21 years of observations on the tablet, still used to date the Old Babylonian period'; }

  // −1575 · the Leather Roll scribe: a table of sums of unit fractions (Egyptian Mathematical Leather Roll, c. 1600)
  const EMLR=[[[10,40],[1,8]],[[5,20],[1,4]],[[4,12],[1,3]],[[10,10],[1,5]],[[6,6],[1,3]],[[3,3],[2,3]],[[25,15,75,200],[1,8]],[[50,30,150,400],[1,16]]];
  function sumQ(den){ let N=0n, D=1n; for(const d of den){ const b=BigInt(d); N=N*b+D; D=D*b; const g=gB(N,D); N/=g; D/=g; } return [N,D]; }
  function checkLeatherRoll(rows=EMLR){ const bad=rows.filter(([den,[p,q]])=>{ const [N,D]=sumQ(den); return !(N*BigInt(q)===D*BigInt(p)); });
    if(bad.length) throw Error(bad.length+' of the sums are wrong: '+bad.map(([d,[p,q]])=>d.map(x=>'1/'+x).join(' + ')+' ≠ '+p+'/'+q).join('; '));
    return 'the Leather Roll scribe (Egyptian Mathematical Leather Roll, bought with the Rhind papyrus, c. 1600 BCE): a table of 26 sums of unit fractions; eight of its lines checked in exact rational arithmetic, 1/10 + 1/40 = 1/8, 1/5 + 1/20 = 1/4, 1/4 + 1/12 = 1/3 … 1/25 + 1/15 + 1/75 + 1/200 = 1/8 and its half, 1/50 + 1/30 + 1/150 + 1/400 = 1/16: all exact; a ready reckoner, so scribes need not work these out each time'; }

  // −1485 · Thutmose III's shadow clock: an L-shaped bar; the shadow of the crossbar marks the hours, but equal hours make unequal marks
  function shadow(lat,hourAng,h=1){ const alt=Math.asin(Math.cos(lat*D2R)*Math.cos(hourAng*D2R)); return h/Math.tan(alt); }
  function checkThutmose(mode='sun'){ const lat=25.7, marks=mode==='sun'?[1,2,3,4,5].map(k=>shadow(lat,90-k*15)):[5,4,3,2,1].map(k=>k), noon=shadow(lat,0), gaps=marks.slice(1).map((v,i)=>marks[i]-v), uneven=gaps[0]/gaps[gaps.length-1];
    if(!(uneven>3)) throw Error('the hour marks come out nearly even (ratio '+uneven.toFixed(2)+')');
    return 'Thutmose III’s shadow clock (an L-shaped clock inscribed with his name, c. 1450 BCE; the king’s instrument, not a mathematician): at Thebes (25.7°) at the equinox, the shadow of a crossbar of height 1 falls '+marks.map(v=>v.toFixed(2)).join(', ')+' long at 1 to 5 hours after sunrise and '+noon.toFixed(2)+' at noon; the gaps shrink from '+gaps[0].toFixed(2)+' to '+gaps[gaps.length-1].toFixed(2)+', '+uneven.toFixed(1)+' times uneven, so the marks must crowd toward noon (and the clock is turned round at midday)'; }

  // 14 · random Boolean networks (Kauffman, 1969): with two inputs each, order: short cycles and contained damage; with four, chaos
  function rbn(N,K,seed){ const r=lcg(seed), inp=[], fn=[]; for(let i=0;i<N;i++){ const a=[]; while(a.length<K){ const j=Math.floor(r()*N); if(!a.includes(j)) a.push(j); } inp.push(a); const t=new Uint8Array(1<<K); for(let k=0;k<t.length;k++) t[k]=r()<.5?1:0; fn.push(t); } const step=s=>{ const o=new Uint8Array(N); for(let i=0;i<N;i++){ let idx=0; for(let k=0;k<K;k++) idx=idx*2+s[inp[i][k]]; o[i]=fn[i][idx]; } return o; }; return {step,r}; }
  function attractor(N,K,seed,cap=2000){ const {step,r}=rbn(N,K,seed); let s=new Uint8Array(N).map(()=>r()<.5?1:0); const seen=new Map(); for(let t=0;t<cap;t++){ const key=s.join(''); if(seen.has(key)) return t-seen.get(key); seen.set(key,t); s=step(s); } return -1; }
  function damage(N,K,seed,T=60){ const {step,r}=rbn(N,K,seed); let a=new Uint8Array(N).map(()=>r()<.5?1:0), b=a.slice(); b[0]^=1; for(let t=0;t<T;t++){ a=step(a); b=step(b); } let d=0; for(let i=0;i<N;i++) if(a[i]!==b[i]) d++; return d/N; }
  function checkRBN(blind=false){ const N=60, K=blind?4:2, seeds=[...Array(30).keys()].map(i=>i+1); const L=seeds.map(s=>attractor(N,K,s)), found=L.filter(v=>v>0), med=found.sort((a,b)=>a-b)[Math.floor(found.length/2)]||Infinity, dmg=seeds.map(s=>damage(N,K,s)).reduce((a,b)=>a+b)/seeds.length;
    const C=seeds.map(s=>attractor(N,4,s)), cf=C.filter(v=>v>0).length, cd=seeds.map(s=>damage(N,4,s)).reduce((a,b)=>a+b)/seeds.length;
    if(!(found.length>=27&&med<50&&dmg<0.1)) throw Error('no order: '+found.length+' of 30 networks settle within 2,000 steps, damage spreads to '+(dmg*100).toFixed(0)+'%'); if(!(cd>0.2)) throw Error('control');
    return 'random Boolean networks (Kauffman, 1969): 60 switches, each turned on or off by a random rule of K others; with K = 2, '+found.length+' of 30 random networks fall into a repeating cycle within 2,000 steps (median length '+med+'), and flipping one switch disturbs on average '+(dmg*100).toFixed(1)+'% of them: order for free; with K = 4 (control) only '+cf+' of 30 settle within 2,000 steps and one flip spreads to '+(cd*100).toFixed(0)+'%: chaos, from the same kind of parts'; }

  const CHECKS=[['1','checkSneferu'],['2','checkStonehenge'],['3','checkEbla'],['4','checkWeni'],['5','checkPepi'],['6','checkHarappa'],['7','checkAsyut'],['8','checkHekanakht'],['9','checkSusa'],['10','checkPlimpton'],['11','checkAmmisaduqa'],['12','checkLeatherRoll'],['13','checkThutmose']];
  const API={lcg,bent,checkSneferu,sunriseAz,checkStonehenge,checkEbla,checkWeni,checkPepi,checkHarappa,checkAsyut,hekat,checkHekanakht,checkSusa,P322,smooth,checkPlimpton,checkAmmisaduqa,EMLR,sumQ,checkLeatherRoll,shadow,checkThutmose,rbn,attractor,damage,checkRBN,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkRBN();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HALFH_LIB;
