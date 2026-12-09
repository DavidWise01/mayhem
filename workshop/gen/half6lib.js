// HALFF_LIB: half-step slots −225 … 855 (no year 0: −45 and 45 straddle it).
// −225 Apollonius (c. 225 BCE) · −135 Hypsicles (c. 150 BCE) · −45 Sosigenes (46 BCE) · 45 Heron (fl. 62) · 135 Zhang Heng (c. 130) · 225 Diophantus (c. 250) · 315 Pappus (c. 320) · 405 Sunzi (3rd–5th c., uncertain) · 495 Zu Chongzhi (c. 480) · 585 Varahamihira (c. 575) · 675 Li Chunfeng (656) · 765 Alcuin (c. 800) · 855 al-Kindi (c. 850).
// The fourteenth: rock–paper–scissors on a grid, three species kept alive by locality, against a well-mixed pot where one takes all; a blind colony rejected; the cumulative ledger.
const HALFF_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const D2R=Math.PI/180, gcd=(a,b)=>{ a=Math.abs(a); b=Math.abs(b); while(b){ [a,b]=[b,a%b]; } return a; };

  // −225 · Apollonius: a ray from one focus of an ellipse reflects to the other focus
  function checkApollonius(mode='normal'){ const r=lcg(3); let worst=0; for(let i=0;i<3000;i++){ const a=1+r()*2, b=.3+r()*(a-.35), c=Math.sqrt(a*a-b*b), t=r()*2*Math.PI, P=[a*Math.cos(t),b*Math.sin(t)]; const N=mode==='normal'?[P[0]/(a*a),P[1]/(b*b)]:[P[0],P[1]], nn=Math.hypot(...N), n=N.map(v=>v/nn); const d=[P[0]+c,P[1]], dl=Math.hypot(...d), u=d.map(v=>v/dl), dot=u[0]*n[0]+u[1]*n[1], rf=[u[0]-2*dot*n[0],u[1]-2*dot*n[1]], toF2=[c-P[0],-P[1]], l2=Math.hypot(...toF2); const cr=Math.abs(rf[0]*toF2[1]-rf[1]*toF2[0])/l2+(rf[0]*toF2[0]+rf[1]*toF2[1]<0?1:0); worst=Math.max(worst,cr); }
    if(!(worst<1e-12)) throw Error('reflected rays miss the second focus by up to '+worst.toFixed(3));
    return 'Apollonius of Perga (Conics, c. 225 BCE; book III on the foci): light from one focus of an ellipse, reflected at any point of the curve, passes through the other focus; 3,000 random ellipses and points, the reflected ray points at the second focus to '+worst.toExponential(0)+'; his eight books named the ellipse, parabola and hyperbola and found most of their properties two thousand years before Kepler needed them'; }

  // −135 · Hypsicles: polygonal numbers: the nth s-gonal number is ((s − 2)n² − (s − 4)n)/2
  function pebbles(s,n){ let total=1, layer=1; for(let k=2;k<=n;k++){ layer+=s-2; total+=layer; } return n===0?0:total; }
  function checkHypsicles(form='right'){ let bad=0; for(let s=3;s<=12;s++) for(let n=1;n<=40;n++){ const f=form==='right'?((s-2)*n*n-(s-4)*n)/2:((s-2)*n*n-(s-2)*n)/2; if(f!==pebbles(s,n)) bad++; }
    if(bad) throw Error(bad+' of 400 polygonal numbers disagree with the pebble count');
    return 'Hypsicles of Alexandria (c. 150 BCE; quoted by Diophantus): the nth number with s sides, built by adding gnomons of pebbles that grow by s − 2 each time, is ((s − 2)n² − (s − 4)n)/2: triangles 1, 3, 6, 10, squares 1, 4, 9, 16, pentagons 1, 5, 12, 22 …; formula and pebble count agree for s = 3 … 12, n = 1 … 40 (400 cases); he is also the first Greek known to divide the circle into 360 degrees'; }

  // −45 · Sosigenes: the Julian year of 365¼ days (46 BCE) and its drift
  function checkSosigenes(year=365.25){ const trop=365.24219, drift=year-trop, every=1/drift, nic=(1582-325)*drift;
    if(!(Math.abs(nic-10)<0.6)) throw Error('a year of '+year+' days drifts '+nic.toFixed(1)+' days from 325 to 1582, not the 10 that were dropped');
    return 'Sosigenes of Alexandria (advised Julius Caesar on the calendar of 46 BCE; slot −45, beside the missing year 0): 365 days plus a leap day every fourth year gives 365.25, '+(drift*24*60).toFixed(1)+' minutes longer than the tropical year, a day every '+Math.round(every)+' years; from the Council of Nicaea (325) to 1582 that is '+nic.toFixed(2)+' days, which is why the Gregorian reform dropped exactly 10 (4 October 1582 was followed by 15 October)'; }

  // 45 · Heron: a triangle's area from its three sides: √(s(s−a)(s−b)(s−c))
  function checkHeron(form='heron'){ const r=lcg(7); let worst=0; for(let i=0;i<5000;i++){ const P=[[r(),r()],[r(),r()],[r(),r()]], d=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1]), a=d(P[0],P[1]), b=d(P[1],P[2]), c=d(P[2],P[0]), s=(a+b+c)/2; const A=form==='heron'?Math.sqrt(Math.max(0,s*(s-a)*(s-b)*(s-c))):a*b/2; const sh=Math.abs((P[1][0]-P[0][0])*(P[2][1]-P[0][1])-(P[2][0]-P[0][0])*(P[1][1]-P[0][1]))/2; if(sh>1e-6) worst=Math.max(worst,Math.abs(A-sh)/sh); } const s=21, A=Math.sqrt(s*(s-13)*(s-14)*(s-15));
    if(!(worst<1e-6&&A===84)) throw Error('the side formula misses the true area by up to '+(worst*100).toFixed(1)+'%');
    return 'Heron of Alexandria (Metrica; observed the eclipse of 62 CE): a triangle’s area from its sides alone, √(s(s − a)(s − b)(s − c)) with s half the perimeter: his worked case 13, 14, 15 gives √(21·8·7·6) = '+A+'; 5,000 random triangles agree with the coordinate area to '+worst.toExponential(0)+' (thin slivers excluded, where rounding dominates)'; }

  // 135 · Zhang Heng: π as √10, from comparing a circle and its square
  function checkZhangHeng(pi=Math.sqrt(10)){ const err=pi/Math.PI-1, other=730/232;
    if(!(Math.abs(err)<0.01&&pi>Math.PI)) throw Error('π taken as '+pi.toFixed(4)+' is '+(err*100).toFixed(2)+'% off');
    return 'Zhang Heng (78–139; astronomer, builder of the seismoscope of 132): from (circumference of a circle)² : (perimeter of its square)² = 5 : 8 he takes π² = 10, π = √10 = '+pi.toFixed(5)+', '+(err*100).toFixed(2)+'% high, the value that later spread to India; he also gives 730/232 = '+other.toFixed(4)+' ('+((other/Math.PI-1)*100).toFixed(2)+'%)'; }

  // 225 · Diophantus: divide 16 into two squares (Arithmetica II.8): every rational point on a circle from one line through (0, −4)
  function circlePoints(R,m){ const x=2*m*R/(1+m*m), y=R*(m*m-1)/(1+m*m); return [x,y]; }
  function checkDiophantus(mode='chord'){ const R=4; let bad=0; for(let p=1;p<=12;p++) for(let q=1;q<=12;q++){ if(gcd(p,q)!==1) continue; const m=p/q, [x,y]=mode==='chord'?circlePoints(R,m):[R*m/(1+m),R/(1+m)]; if(Math.abs(x*x+y*y-R*R)>1e-9) bad++; } const [x0,y0]=circlePoints(4,2);
    if(bad) throw Error(bad+' of the points miss x² + y² = 16');
    return 'Diophantus of Alexandria (Arithmetica, c. 250), problem II.8, divide 16 into two squares: a line of rational slope m through (0, −4) meets the circle x² + y² = 16 again at a rational point, (8m/(1 + m²), 4(m² − 1)/(1 + m²)); slope 2 gives ('+x0+', '+y0+') i.e. his 16/5 and 12/5 after a sign, 256/25 + 144/25 = 16; every slope p/q up to 12/12 lands exactly on the circle; beside this problem Fermat wrote his margin note (c. 1637)'; }

  // 315 · Pappus: the volume of a solid of revolution is its area times the distance its centroid travels; the torus
  function checkPappus(path='centroid'){ const r=lcg(11); let worst=0; for(let i=0;i<200;i++){ const a=.2+r()*.8, Rr=a+.1+r()*2, n=2000; let V=0; for(let k=0;k<n;k++){ const x=-a+(k+.5)/n*2*a, h=2*Math.sqrt(a*a-x*x); V+=2*Math.PI*(Rr+x)*h*(2*a/n); } const Pv=Math.PI*a*a*2*Math.PI*(path==='centroid'?Rr:Rr+a); worst=Math.max(worst,Math.abs(Pv/V-1)); }
    if(!(worst<1e-5)) throw Error('area × path misses the shell-summed volume by up to '+(worst*100).toFixed(1)+'%');
    return 'Pappus of Alexandria (Collection, book VII, c. 320): a plane figure turned about an axis sweeps a volume equal to its area times the distance its centroid travels: a disc of radius a whose centre is R from the axis makes a torus of volume πa² × 2πR = 2π²Ra²; 200 random tori summed in 2,000 cylindrical shells agree to '+worst.toExponential(0)+'; Guldin restated it in 1641'; }

  // 405 · Sunzi: a number leaving 2 by threes, 3 by fives, 2 by sevens (Sunzi Suanjing, 3rd–5th century)
  function crt(rs,ms){ let x=0, M=ms.reduce((a,b)=>a*b,1); rs.forEach((r,i)=>{ const Mi=M/ms[i]; let inv=1; while(inv<ms[i]&&(Mi*inv)%ms[i]!==1) inv++; if(inv>=ms[i]&&ms[i]>1){ x=NaN; return; } x+=r*Mi*inv; }); return [x%M,M]; }
  function checkSunzi(mods=[3,5,7]){ const [x,M]=crt([2,3,2],mods); const brute=[]; for(let n=0;n<M;n++) if(n%3===2&&n%5===3&&n%7===2) brute.push(n); const r=lcg(13); let bad=0; for(let i=0;i<500;i++){ const ms=[5,7,9,11,13].filter(()=>r()<.7); if(ms.length<2) continue; if(ms.some((a,j)=>ms.some((b,k)=>k>j&&gcd(a,b)!==1))) continue; const rs=ms.map(m=>Math.floor(r()*m)); const [y]=crt(rs,ms); if(!rs.every((v,k)=>y%ms[k]===v)) bad++; }
    if(!(x===23&&brute.length===1&&brute[0]===23&&bad===0)) throw Error(isNaN(x)?'with moduli '+mods.join(', ')+' (not coprime) the rule has no inverse to use: no answer':'the remainders 2, 3, 2 give '+x+' (mod '+M+'), but the search finds '+brute.join(','));
    return 'Sunzi (Sunzi Suanjing, 3rd–5th century, date uncertain): a number leaves 2 when counted by threes, 3 by fives and 2 by sevens; his rule, 2·70 + 3·21 + 2·15 = 233, less 105 twice, gives '+x+', the only answer below 105 (a search agrees); 500 random systems with coprime moduli all solved: the Chinese remainder theorem, now inside every RSA computation'; }

  // 495 · Zu Chongzhi: 355/113, and π between 3.1415926 and 3.1415927 (c. 480)
  function cfp(x,n){ const a=[]; for(let i=0;i<n;i++){ const k=Math.floor(x); a.push(k); x=1/(x-k); } let [p0,q0,p1,q1]=[1,0,a[0],1]; const out=[[p1,q1]]; for(let i=1;i<a.length;i++){ const p=a[i]*p1+p0, q=a[i]*q1+q0; out.push([p,q]); [p0,q0,p1,q1]=[p1,q1,p,q]; } return out; }
  function checkZu(frac=[355,113]){ const v=frac[0]/frac[1], conv=cfp(Math.PI,5).map(([p,q])=>p+'/'+q); let best=true; for(let q=1;q<16604;q++){ const p=Math.round(Math.PI*q); if(Math.abs(p/q-Math.PI)<Math.abs(v-Math.PI)&&q<frac[1]){ best=false; break; } }
    if(!(Math.abs(v-Math.PI)<3e-7&&best)) throw Error(frac[0]+'/'+frac[1]+' = '+v.toFixed(7)+' is not the close value he gave');
    return 'Zu Chongzhi (429–500; in the lost Zhui Shu, reported in the Sui shu): π between 3.1415926 and 3.1415927, and the “close ratio” 355/113 = '+v.toFixed(9)+', off by '+Math.abs(v-Math.PI).toExponential(1)+'; no fraction with a smaller denominator comes nearer, and none does until 52,163/16,604; it is a continued-fraction convergent of π ('+conv.join(', ')+'); Europe found it again only in the 16th century'; }

  // 585 · Varahamihira: perfumes from 16 ingredients taken 4 at a time: 1,820 (Brhat Samhita, c. 575)
  function checkVarahamihira(order=false){ const C=(n,k)=>{ let r=1; for(let i=1;i<=k;i++) r=r*(n-k+i)/i; return Math.round(r); }; let count=0; for(let a=0;a<16;a++) for(let b=a+1;b<16;b++) for(let c=b+1;c<16;c++) for(let d=c+1;d<16;d++) count++; const v=order?16*15*14*13:C(16,4); const row=[]; for(let k=0;k<=16;k++) row.push(C(16,k));
    if(v!==count) throw Error('the count comes out '+v+' but listing the mixtures gives '+count);
    return 'Varahamihira (Brhat Samhita, c. 575): perfumes mixed from 4 of 16 ingredients: C(16, 4) = '+v.toLocaleString('en')+', matching a full listing ('+count.toLocaleString('en')+'), built from the table of sums (the 16th row: '+row.slice(0,5).join(', ')+' …); counting orders as different would give 43,680 and is the planted fault'; }

  // 675 · Li Chunfeng: Zu Geng's sphere, preserved in Li Chunfeng's commentary (656): equal cross-sections make equal volumes
  function checkLiChunfeng(ratio=Math.PI/4){ const r=1, n=4000; let Vlid=0, Vs=0; for(let k=0;k<n;k++){ const z=-r+(k+.5)/n*2*r, w=2*Math.sqrt(r*r-z*z); Vlid+=w*w*(2*r/n); Vs+=ratio*w*w*(2*r/n); } const exact=4/3*Math.PI;
    if(!(Math.abs(Vlid-16/3)<1e-4&&Math.abs(Vs/exact-1)<1e-5)) throw Error('the sphere comes out '+Vs.toFixed(4)+', not 4π/3 = '+exact.toFixed(4));
    return 'Li Chunfeng (602–670), whose commentary on the Ten Computational Canons (656) preserves Zu Geng’s sphere: two cylinders crossing at right angles cut a “double box-lid” whose every horizontal slice is a square, while the sphere inside has a circle in that square, π/4 of it; the lid’s volume is 2/3 of the cube, 16r³/3 = '+Vlid.toFixed(5)+' (4,000 slices), so the sphere is π/4 of that, '+Vs.toFixed(5)+' = 4πr³/3: Zu Geng’s principle (equal slices, equal volumes), a thousand years before Cavalieri'; }

  // 765 · Alcuin: the wolf, the goat and the cabbages (Propositiones ad acuendos iuvenes, c. 800), and a hundred measures for a hundred people
  function riverBFS(boat=1){ const start=0, goal=15; const ok=s=>{ const f=s&1, w=(s>>1)&1, g=(s>>2)&1, c=(s>>3)&1; if(w===g&&f!==g) return false; if(g===c&&f!==g) return false; return true; }; const dist=new Map([[start,0]]), q=[start]; while(q.length){ const s=q.shift(); if(s===goal) return dist.get(s); const f=s&1; const cands=[s^1]; for(let b=1;b<=3;b++) if(((s>>b)&1)===f){ cands.push(s^1^(1<<b)); if(boat>=2) for(let b2=b+1;b2<=3;b2++) if(((s>>b2)&1)===f) cands.push(s^1^(1<<b)^(1<<b2)); } for(const t of cands) if(ok(t)&&!dist.has(t)){ dist.set(t,dist.get(s)+1); q.push(t); } } return -1; }
  function checkAlcuin(boat=1){ const n=riverBFS(boat); let sols=[]; for(let m=0;m<=33;m++) for(let w=0;w<=50;w++){ const c=100-m-w; if(c>=0&&c%2===0&&3*m+2*w+c/2===100) sols.push([m,w,c]); }
    if(!(n===7)) throw Error('the crossing takes '+n+' trips, not 7');
    return 'Alcuin of York (Propositiones ad acuendos iuvenes, c. 800; Charlemagne’s schoolmaster): a man must ferry a wolf, a goat and cabbages in a boat holding one, never leaving wolf with goat or goat with cabbages: a search of all 16 states finds the shortest plan is '+n+' crossings (the goat goes over, comes back, goes over again); and 100 measures shared by 100 people, men 3, women 2, children ½ each, has '+sols.length+' solutions in whole people ('+sols.map(s=>s.join('/')).join(', ')+'), of which he gave one'; }

  // 855 · al-Kindi: breaking a cipher by counting letters (Risala fi istikhraj al-mu'amma, c. 850)
  const TEXT='THE WAY TO FIND A HIDDEN MESSAGE IS TO COUNT ITS LETTERS AND COMPARE THE COUNT WITH THE LETTERS OF AN ORDINARY TEXT IN THE SAME LANGUAGE THE MOST FREQUENT SIGN IN THE SECRET TEXT STANDS FOR THE MOST FREQUENT LETTER IN THE LANGUAGE AND THE NEXT FOR THE NEXT AND SO ON UNTIL THE WHOLE MESSAGE CAN BE READ WITHOUT THE KEY';
  const ENG=[8.2,1.5,2.8,4.3,12.7,2.2,2.0,6.1,7.0,0.15,0.77,4.0,2.4,6.7,7.5,1.9,0.095,6.0,6.3,9.1,2.8,0.98,2.4,0.15,2.0,0.074];
  function shift(t,k){ return t.replace(/[A-Z]/g,c=>String.fromCharCode((c.charCodeAt(0)-65+k+26)%26+65)); }
  function crack(ct,use=true){ if(!use) return 0; const cnt=new Array(26).fill(0); for(const c of ct) if(c>='A'&&c<='Z') cnt[c.charCodeAt(0)-65]++; let best=0, bs=-Infinity; for(let k=0;k<26;k++){ let sc=0; for(let i=0;i<26;i++) sc+=cnt[(i+k)%26]*Math.log(ENG[i]); if(sc>bs){ bs=sc; best=k; } } return best; }
  function checkKindi(use=true){ let right=0; for(let k=1;k<26;k++){ const ct=shift(TEXT,k), g=crack(ct,use); if(shift(ct,-g)===TEXT) right++; }
    if(right!==25) throw Error('counting letters recovers '+right+' of 25 shifted messages');
    return 'al-Kindi (Risala fi istikhraj al-mu’amma, Baghdad, c. 850, the oldest known text on cryptanalysis): count the signs in a secret message and match them to how often letters occur in ordinary text; a short English message enciphered with each of the 25 Caesar shifts is broken by letter counts alone in '+right+' of 25 cases, no key needed; the same method breaks any simple substitution, and governments relied on such ciphers for another 700 years'; }

  // 14 · rock–paper–scissors on a grid: each species beats one other; with neighbours only, all three survive in rotating patches; well mixed, one takes all
  function rps({L=48,sweeps=600,seed=1,local=true}={}){ const r=lcg(seed), N=L*L, s=new Uint8Array(N); for(let i=0;i<N;i++) s[i]=Math.floor(r()*3); const hist=[];
    for(let sw=0;sw<sweeps;sw++){ for(let k=0;k<N;k++){ const i=Math.floor(r()*N); let j; if(local){ const x=i%L, y=(i/L)|0, d=Math.floor(r()*4); j=d===0?y*L+(x+1)%L:d===1?y*L+(x+L-1)%L:d===2?((y+1)%L)*L+x:((y+L-1)%L)*L+x; } else j=Math.floor(r()*N); if((s[i]+1)%3===s[j]) s[j]=s[i]; } if(sw%20===0){ const c=[0,0,0]; for(let i=0;i<N;i++) c[s[i]]++; hist.push(c.map(v=>v/N)); } }
    const c=[0,0,0]; for(let i=0;i<N;i++) c[s[i]]++; return {frac:c.map(v=>v/N),hist,s}; }
  function checkRPS(blind=false){ const loc=[1,2,3].map(sd=>rps({seed:sd,local:!blind,sweeps:blind?3000:600})), mix=[1,2,3].map(sd=>rps({seed:sd,local:false,sweeps:3000}));
    const alive=R=>R.frac.filter(v=>v>0).length; if(!loc.every(R=>alive(R)===3&&Math.min(...R.frac)>0.1)) throw Error('on the grid only '+loc.map(alive).join(', ')+' species survive');
    if(!mix.every(R=>alive(R)===1)) throw Error('control: the mixed pot still holds '+mix.map(alive).join(', ')+' species');
    return 'rock–paper–scissors on a grid (cyclic competition, as in some bacteria and lizards; Kerr and others 2002): 48 × 48 cells, each species invading the one it beats; with neighbours only, all three survive in 3 of 3 runs, shares '+loc.map(R=>R.frac.map(v=>v.toFixed(2)).join('/')).join(', ')+' after 600 sweeps, in patches that chase each other round; the same rule in a well-mixed pot (control) ends with a single species in 3 of 3 runs within 3,000 sweeps: locality alone keeps the three alive'; }

  const CHECKS=[['1','checkApollonius'],['2','checkHypsicles'],['3','checkSosigenes'],['4','checkHeron'],['5','checkZhangHeng'],['6','checkDiophantus'],['7','checkPappus'],['8','checkSunzi'],['9','checkZu'],['10','checkVarahamihira'],['11','checkLiChunfeng'],['12','checkAlcuin'],['13','checkKindi']];
  const API={lcg,checkApollonius,pebbles,checkHypsicles,checkSosigenes,checkHeron,checkZhangHeng,circlePoints,checkDiophantus,checkPappus,crt,checkSunzi,cfp,checkZu,checkVarahamihira,checkLiChunfeng,riverBFS,checkAlcuin,TEXT,shift,crack,checkKindi,rps,checkRPS,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkRPS();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HALFF_LIB;
