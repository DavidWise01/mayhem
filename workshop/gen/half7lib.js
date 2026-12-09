// HALFG_LIB: half-step slots −1395 … −315 (ascending). Thin before c. 900 BCE: slots there go to an official, a king's works or a named artifact, and say so.
// −1395 Amenhotep son of Hapu (c. 1390) · −1305 Ramesses II at Abu Simbel (c. 1264) · −1215 the Pylos scribes (Linear B, c. 1200) · −1125 Ramesses VI's star clocks (c. 1140) · −1035 King Wen (legend, c. 1050) · −945 the Byblos scribe (Ahiram, c. 1000) · −855 Yājñavalkya (date uncertain) · −765 Hesiod (c. 700) · −675 Nabû-zuqup-kēnu (686) · −585 Eupalinos (c. 550) · −495 Hippasus (c. 500) · −405 Theodorus (c. 400) · −315 Menaechmus (c. 350).
// The fourteenth: phantom traffic jams from random braking, against drivers who never brake at random; a blind colony rejected; the cumulative ledger.
const HALFG_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const D2R=Math.PI/180, R2D=180/Math.PI;

  // −1395 · Amenhotep son of Hapu: hauling a 720-tonne colossus on a sledge: water on the sand halves the crew
  function crew(mass,mu,pull=300){ return Math.ceil(mu*mass*9.81/pull); }
  function checkHapu(muWet=0.3){ const m=720e3, dry=crew(m,0.55), wet=crew(m,muWet), ratio=dry/wet;
    if(!(ratio>1.6&&ratio<2.2)) throw Error('wetting the sand changes the crew from '+dry.toLocaleString('en')+' to '+wet.toLocaleString('en')+': no saving');
    return 'Amenhotep son of Hapu (architect and scribe of Amenhotep III, c. 1390 BCE; an official, not a mathematician), who raised the Colossi of Memnon, about 720 tonnes each: a sledge on dry sand needs a pull of about μmg with μ ≈ 0.55, on sand wetted just enough about 0.3 (laboratory values; a model, AMBER); at a sustained 300 N a hauler, that is '+dry.toLocaleString('en')+' haulers dry against '+wet.toLocaleString('en')+' wet, '+ratio.toFixed(2)+' times fewer: the arithmetic behind the man pouring water before a statue in an older tomb painting'; }

  // −1305 · Ramesses II at Abu Simbel (c. 1264): the axis catches the rising sun on two days symmetric about the winter solstice
  const decl=d=>-23.44*Math.cos(2*Math.PI*(d+10)/365.2422);
  function checkAbuSimbel(mode='right'){ const lat=22.34, az=101.7, cosA=Math.cos(az*D2R), dec=Math.asin(mode==='right'?cosA*Math.cos(lat*D2R):cosA/Math.cos(lat*D2R))*R2D; const days=[]; for(let d=0;d<365;d+=0.01){ const a=decl(d), b=decl(d+0.01); if((a-dec)*(b-dec)<=0) days.push(d); } const sol=-10+365.2422/2+365.2422/2, mid=(days[0]+days[1])/2;
    if(!(days.length===2&&Math.abs(((mid+10)%365.2422+365.2422)%365.2422-365.2422/2)<1&&Math.abs(dec+10.75)<1.5)) throw Error('a sunrise azimuth of '+az+'° at latitude '+lat+'° needs declination '+dec.toFixed(2)+'°, which the sun reaches on days '+days.map(v=>v.toFixed(0)).join(', '));
    const fmt=d=>{ const D=new Date(Date.UTC(2023,0,1)+Math.round(d)*864e5); return D.toUTCString().slice(5,11); };
    return 'Ramesses II (Abu Simbel, built c. 1264 BCE; a king, not a mathematician): the temple axis points about '+az+'° east of north, so at latitude '+lat+'° the rising sun shines down it when its declination is '+dec.toFixed(2)+'° (sunrise azimuth A with cos A = sin δ / cos φ); the sun passes that declination on '+fmt(days[0])+' and '+fmt(days[1])+', '+Math.round(365.2422-(days[1]-days[0]))+' days apart across the winter solstice and symmetric about it, near the 22 February and 22 October usually given as the two days the statues in the sanctuary are lit'; }

  // −1215 · the Pylos scribes: Linear B dry measures: 1 unit = 10 T, T = 6 V, V = 4 Z, so the smallest is 1/240
  const toLB=(x,rad=[10,6,4])=>{ const tot=rad.reduce((a,b)=>a*b,1); let q=Math.round(x*tot); const out=[]; for(let i=rad.length-1;i>=0;i--){ out.unshift(q%rad[i]); q=Math.floor(q/rad[i]); } out.unshift(q); return out; };
  const fromLB=(d,rad=[10,6,4])=>{ let v=d[0], s=1; for(let i=0;i<rad.length;i++){ s*=rad[i]; v+=d[i+1]/s; } return v; };
  function checkPylos(rad=[10,6,4]){ const r=lcg(5); let bad=0; for(let i=0;i<2000;i++){ const q=Math.floor(r()*240000)/240, d=toLB(q,rad); if(Math.abs(fromLB(d,rad)-q)>1e-9) bad++; } const x=toLB(13+7/40);
    if(bad) throw Error(bad+' of 2,000 measures fail to round-trip through units '+rad.join(', '));
    return 'the Pylos scribes (Linear B tablets, c. 1200 BCE, the Mycenaean palace archive burnt and so baked): numbers in decimal strokes and dots, and dry measure in a unit of 10 T, each T of 6 V, each V of 4 Z, so the smallest is 1/240; 2,000 random quantities in 240ths write and read back exactly (13 7/40 units is '+x.join(' · ')+'); 240 = 2⁴·3·5, whole shares for halves, thirds, quarters, fifths, sixths'; }

  // −1125 · Ramesses VI's star clocks: a star crosses the meridian about 4 minutes earlier each day, so a new table every 15 days
  function checkRamessesVI(sidereal=86164.0905){ const shift=(86400-sidereal)/60, fifteen=shift*15/60, tables=Math.round(365.2422/15);
    if(!(Math.abs(fifteen-1)<0.03)) throw Error('stars drift '+fifteen.toFixed(3)+' hours in 15 days, not about one hour');
    return 'Ramesses VI (tombs of Ramesses VI, VII and IX, c. 1140 BCE; a king, his priests’ tables): star clocks give, for each half-month, the star crossing a seated priest’s head, ear or shoulder at each night hour; a star returns to the meridian every 23 h 56 m 4 s, '+shift.toFixed(2)+' minutes sooner each day, '+fifteen.toFixed(3)+' hours in 15 days: why every star slides one hour per table and '+tables+' tables cover the year'; }

  // −1035 · King Wen (legend): 64 hexagrams of six lines; 8 read the same upside down, and the received order pairs each with its inversion or, for those 8, its complement
  function hexClasses(lines=6){ const N=1<<lines, rev=x=>{ let y=0; for(let i=0;i<lines;i++) if(x&(1<<i)) y|=1<<(lines-1-i); return y; }; let sym=0; const seen=new Set(); let classes=0; for(let x=0;x<N;x++){ if(rev(x)===x) sym++; if(!seen.has(x)){ seen.add(x); seen.add(rev(x)); classes++; } } const comp=N-1; let symCompSym=0; for(let x=0;x<N;x++) if(rev(x)===x&&rev(x^comp)===(x^comp)) symCompSym++; return {N,sym,classes,symCompSym}; }
  function checkKingWen(lines=6){ const h=hexClasses(lines);
    if(!(h.N===64&&h.sym===8&&h.classes===36&&h.symCompSym===8)) throw Error(lines+' lines give '+h.N+' figures, '+h.sym+' symmetric');
    return 'King Wen of Zhou (c. 1050 BCE; the arrangement of the Yijing hexagrams is traditionally his, so this slot is legend): six lines, each broken or whole, give 2⁶ = '+h.N+' hexagrams; exactly '+h.sym+' read the same upside down, so turning them over sorts the 64 into '+h.classes+' kinds (28 pairs and 8 singles), and the 8 that cannot be paired by turning are paired by swapping every line (each one’s complement is also symmetric: '+h.symCompSym+' of 8): the rule the received sequence follows, pair by pair'; }

  // −945 · the Byblos scribe (Ahiram inscription, c. 1000): 22 letters; the Greeks later used 27 letters as numerals, writing 1–999 in at most three
  function alphaNum(n,signs=27){ const per=Math.floor(signs/3); if(per<9) return null; const h=Math.floor(n/100), t=Math.floor(n/10)%10, u=n%10; return [h?'h'+h:null,t?'t'+t:null,u?'u'+u:null].filter(Boolean); }
  function checkByblos(signs=27){ const seen=new Set(); let ok=true, maxLen=0; for(let n=1;n<=999;n++){ const w=alphaNum(n,signs); if(!w){ ok=false; break; } const k=w.join(); if(seen.has(k)) ok=false; seen.add(k); maxLen=Math.max(maxLen,w.length); }
    if(!(ok&&seen.size===999)) throw Error('with '+signs+' signs the numbers 1–999 cannot each get their own spelling');
    return 'the Byblos scribe (Ahiram sarcophagus inscription, c. 1000 BCE; the scribe unnamed): 22 letters write a whole language, against hundreds of signs in cuneiform or hieroglyphs; the Greeks borrowed it, added vowels, and later used 27 letters as numbers (9 for units, 9 for tens, 9 for hundreds): every number from 1 to 999 gets its own spelling in at most '+maxLen+' letters, 999 different spellings, no zero needed'; }

  // −855 · Yājñavalkya (Śatapatha Brāhmaṇa, date uncertain): 10,800 bricks for the fire altar, and enlarging the altar without changing its shape
  function checkYajnavalkya(rule='sqrt'){ const bricks=360*30; const A0=7.5, A1=8.5, k=rule==='sqrt'?Math.sqrt(A1/A0):A1/A0; const falcon=[[0,0],[2,0],[2,1],[3,1.5],[2,2],[2,3],[1,3.5],[0,3],[0,2],[-1,1.5],[0,1]]; const ar=P=>{ let s=0; for(let i=0;i<P.length;i++){ const [a,b]=P[i],[c,d]=P[(i+1)%P.length]; s+=a*d-c*b; } return Math.abs(s)/2; }; const a0=ar(falcon), a1=ar(falcon.map(([x,y])=>[x*k,y*k]));
    if(!(bricks===10800&&Math.abs(a1/a0-A1/A0)<1e-12)) throw Error('scaling every length by '+k.toFixed(4)+' makes the area '+(a1/a0).toFixed(4)+' times larger, not '+(A1/A0).toFixed(4));
    return 'Yājñavalkya (to whom the Śatapatha Brāhmaṇa is traditionally credited; dated anywhere from about 900 to 700 BCE): the great fire altar has 10,800 bricks, as many as the muhūrtas in a year (360 days × 30); each time it is rebuilt one square puruṣa larger (7½, then 8½ …) its falcon shape must stay the same, so every length grows by √(8½ / 7½) = '+k.toFixed(6)+' (area ×'+(a1/a0).toFixed(6)+'), the need for square roots that the Śulba-sūtras later meet with cords'; }

  // −765 · Hesiod (Works and Days, c. 700): begin the harvest when the Pleiades rise at dawn; precession has since moved that dawn about five weeks later
  function checkHesiod(prec=50.29){ const years=2700, deg=prec/3600*years, days=deg*365.2422/360;
    if(!(days>30&&days<45)) throw Error('the Pleiades’ rising shifts '+days.toFixed(1)+' days in 2,700 years');
    return 'Hesiod (Works and Days, c. 700 BCE): “when the Pleiades rise, begin the harvest; when they set, the ploughing”; the stars’ positions slide along the sun’s path by '+prec+'″ a year (precession), '+deg.toFixed(1)+'° in 2,700 years, so the morning rising of the Pleiades now comes about '+days.toFixed(0)+' days later in the season than in Hesiod’s fields (and their dawn rising in Greece is now in early June, not mid-May)'; }

  // −675 · Nabû-zuqup-kēnu (copied MUL.APIN at Kalhu in 686 BCE): longest day to shortest day 2 : 1, which fits latitude 49°, not Babylon's 32.5°
  function daylen(phi,dec){ const c=-Math.tan(phi*D2R)*Math.tan(dec*D2R); return 2*Math.acos(Math.max(-1,Math.min(1,c)))*R2D/15; }
  function checkMulApin(eps=23.44){ const ratio=phi=>daylen(phi,eps)/daylen(phi,-eps); let lo=0, hi=65; for(let i=0;i<80;i++){ const m=(lo+hi)/2; if(ratio(m)<2) lo=m; else hi=m; } const phi2=(lo+hi)/2, bab=ratio(32.5);
    if(!(phi2>45&&phi2<52&&bab>1.3&&bab<1.6)) throw Error('a 2 : 1 day ratio comes out at latitude '+phi2.toFixed(1)+'°');
    return 'Nabû-zuqup-kēnu (scribe at Kalhu, whose copy of the star compendium MUL.APIN is dated 686 BCE; the text is older): it gives the longest day as twice the shortest, 2 : 1; with the sun reaching ±23.44°, day length 2·arccos(−tan φ tan δ)/15 hours gives that ratio only at latitude '+phi2.toFixed(1)+'°, while at Babylon (32.5°) the true ratio is '+bab.toFixed(2)+' ('+daylen(32.5,eps).toFixed(2)+' h against '+daylen(32.5,-eps).toFixed(2)+' h): a schematic number, good for arithmetic, not for the sky'; }

  // −585 · Eupalinos (Samos, c. 550): a tunnel dug from both ends that met under the mountain; a surveyed traverse fixes both headings
  function checkEupalinos(sign=1){ const r=lcg(17); let worst=0; for(let i=0;i<500;i++){ let x=0,y=0, legs=[]; const n=3+Math.floor(r()*5); for(let k=0;k<n;k++){ const dx=(r()-.5)*400, dy=r()*200; legs.push([dx,dy]); x+=dx; y+=dy; } const L=Math.hypot(x,y), A=Math.atan2(y,x), half=L/2; const fromA=[half*Math.cos(A),half*Math.sin(A)], fromB=[x-half*Math.cos(A),y-sign*half*Math.sin(A)]; worst=Math.max(worst,Math.hypot(fromA[0]-fromB[0],fromA[1]-fromB[1])); }
    if(!(worst<1e-9)) throw Error('the two crews miss each other by up to '+worst.toFixed(1)+' m');
    return 'Eupalinos of Megara (the tunnel of Samos, c. 550 BCE, 1,036 m through Mount Kastro, dug from both ends at once): walk a chain of measured right-angled legs round the hill, add up the north and east totals, and the straight line between the portals has heading atan2(north, east) from one end and the reverse from the other; 500 random traverses: crews digging half the distance on those headings meet to '+worst.toExponential(0)+' m (the real crews were off by a few metres and turned to find each other); Heron later wrote the method down'; }

  // −495 · Hippasus: the diagonal of a square is not a ratio of whole numbers; side and diagonal numbers creep up on it forever
  function checkHippasus(start=[1,1]){ let [s,d]=start; const pairs=[]; for(let i=0;i<12;i++){ pairs.push([s,d,d*d-2*s*s]); [s,d]=[s+d,2*s+d]; } let exact=0; for(let q=1;q<=200000;q++){ const p=Math.round(q*Math.SQRT2); if(p*p===2*q*q) exact++; }
    if(!(exact===0&&pairs.every(([s,d,e])=>Math.abs(e)===1))) throw Error('side/diagonal pairs from '+start.join(', ')+' do not stay within one of d² = 2s²');
    return 'Hippasus of Metapontum (c. 500 BCE; tradition says the Pythagoreans drowned him for it): if d/s = √2 in lowest terms then d² = 2s², d is even, so s is even too: impossible, so no fraction works (a search of every q up to 200,000 finds '+exact+'); the side and diagonal numbers s′ = s + d, d′ = 2s + d from (1, 1) give '+pairs.slice(0,6).map(([s,d])=>d+'/'+s).join(', ')+' …, each with d² − 2s² = ±1, closing on √2 but never landing'; }

  // −405 · Theodorus of Cyrene (c. 400): √3, √5 … √17 irrational; the spiral of right triangles stops just short of overlapping at √17
  function checkTheodorus(step='atan'){ let sum=0, at17=0; for(let k=1;k<=16;k++){ sum+=(step==='atan'?Math.atan(1/Math.sqrt(k)):Math.atan(1/k))*R2D; } at17=sum+(step==='atan'?Math.atan(1/Math.sqrt(17)):Math.atan(1/17))*R2D; const irr=[]; for(let n=3;n<=17;n++){ const r=Math.round(Math.sqrt(n)); if(r*r!==n) irr.push(n); }
    if(!(sum<360&&at17>360)) throw Error('the triangles up to √17 turn '+sum.toFixed(1)+'° in all');
    return 'Theodorus of Cyrene (c. 400 BCE; Plato’s Theaetetus says he proved √3, √5 … √17 irrational, one at a time, and stopped at 17): stack right triangles with legs √n and 1, each hypotenuse the next one’s leg: the sixteen triangles up to √17 turn '+sum.toFixed(2)+'° in all, and the next would pass 360° ('+at17.toFixed(2)+'°) and overlap the first: one reading of why he stopped there; of 3 … 17 the non-squares ('+irr.length+' of them) are all irrational'; }

  // −315 · Menaechmus (c. 350): doubling the cube with two parabolas: x² = ay and y² = 2ax meet at x = a∛2
  function checkMenaechmus(k=2){ const r=lcg(23); let worst=0; for(let i=0;i<500;i++){ const a=.5+r()*3; let x=a; for(let it=0;it<100;it++){ const f=Math.pow(x*x/a,2)-k*a*x, df=4*Math.pow(x,3)/(a*a)-k*a; x-=f/df; } worst=Math.max(worst,Math.abs(x/a-Math.cbrt(2))); }
    if(!(worst<1e-12)) throw Error('the parabolas meet at x/a = '+(Math.cbrt(2)+worst).toFixed(4)+', not ∛2');
    return 'Menaechmus (c. 350 BCE; tutor to Alexander by tradition, and the discoverer of the conic sections): to double a cube of side a, find x with x³ = 2a³; the parabolas x² = ay and y² = 2ax meet where x⁴/a² = 2ax, i.e. x = a∛2 = '+(Math.cbrt(2)).toFixed(9)+'a; 500 random a, intersection found by Newton’s method, x/a = ∛2 to '+worst.toExponential(0)+'; no ruler and compass can do it (Wantzel, 1837), two curves can'; }

  // 14 · phantom traffic jams (Nagel and Schreckenberg, 1992): cars on a ring road, each speeding up to a limit, slowing for the car ahead, and now and then braking at random; jams appear with no cause
  function nasch({L=1000,dens=.15,vmax=5,p=.3,steps=1500,seed=1}={}){ const r=lcg(seed), N=Math.round(L*dens), pos=[], vel=new Int32Array(N); const idx=[...Array(L).keys()]; for(let i=L-1;i>0;i--){ const j=Math.floor(r()*(i+1)); [idx[i],idx[j]]=[idx[j],idx[i]]; } idx.slice(0,N).sort((a,b)=>a-b).forEach(v=>pos.push(v)); let stopped=0, flow=0, cnt=0; const space=[];
    for(let t=0;t<steps;t++){ for(let i=0;i<N;i++){ const gap=(pos[(i+1)%N]-pos[i]-1+L)%L; let v=Math.min(vel[i]+1,vmax,gap); if(v>0&&r()<p) v--; vel[i]=v; } for(let i=0;i<N;i++) pos[i]=(pos[i]+vel[i])%L; if(t>=steps/2){ let st=0, fl=0; for(let i=0;i<N;i++){ if(vel[i]===0) st++; fl+=vel[i]; } stopped+=st/N; flow+=fl/L; cnt++; if(t%10===0){ const row=new Int8Array(L).fill(-1); for(let i=0;i<N;i++) row[pos[i]]=vel[i]; space.push(row); } } } return {stopped:stopped/cnt,flow:flow/cnt,space}; }
  function checkTraffic(blind=false){ const runs=[1,2,3].map(sd=>nasch({seed:sd,p:blind?0:.3})), ctrl=[1,2,3].map(sd=>nasch({seed:sd,p:0})), ideal=.15*5;
    if(!runs.every(R=>R.stopped>0.05)) throw Error('no jams: '+runs.map(R=>(R.stopped*100).toFixed(1)+'%').join(', ')+' of cars stopped'); if(!ctrl.every(R=>R.stopped===0)) throw Error('control');
    return 'phantom traffic jams (Nagel and Schreckenberg, 1992): 150 cars on a ring road of 1,000 cells, each speeding up by one up to 5, never closer than the gap ahead, and with chance 0.3 braking by one for no reason; with no accident and no bottleneck, stop-and-go jams form and drift backward against the traffic: '+runs.map(R=>(R.stopped*100).toFixed(1)).join(', ')+'% of cars standing still at any moment and flow '+runs.map(R=>R.flow.toFixed(3)).join(', ')+' cars per cell per step; with no random braking (control) the same density flows freely, 0 cars stopped, flow '+ctrl[0].flow.toFixed(3)+' (the ideal '+ideal.toFixed(2)+')'; }

  const CHECKS=[['1','checkHapu'],['2','checkAbuSimbel'],['3','checkPylos'],['4','checkRamessesVI'],['5','checkKingWen'],['6','checkByblos'],['7','checkYajnavalkya'],['8','checkHesiod'],['9','checkMulApin'],['10','checkEupalinos'],['11','checkHippasus'],['12','checkTheodorus'],['13','checkMenaechmus']];
  const API={lcg,crew,checkHapu,decl,checkAbuSimbel,toLB,fromLB,checkPylos,checkRamessesVI,hexClasses,checkKingWen,alphaNum,checkByblos,checkYajnavalkya,checkHesiod,daylen,checkMulApin,checkEupalinos,checkHippasus,checkTheodorus,checkMenaechmus,nasch,checkTraffic,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkTraffic();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HALFG_LIB;
