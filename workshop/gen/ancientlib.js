// ANCIENT_LIB: from 2700 BCE, one slot every 90 years, thirteen slots down to 1620 BCE. In each slot, the nearest person the record names; where nobody is named, the scribe of a named tablet or papyrus, and the page says so.
// 2700 Imhotep (c. 2650) · 2610 Hemiunu (c. 2580) · 2520 the Shuruppak scribe (c. 2500) · 2430 the Lagash surveyor (c. 2400) · 2340 Enheduanna (c. 2285) · 2250 Sargon's scribes (c. 2250) · 2160 Gudea (c. 2140) · 2070 Shulgi (c. 2070) · 1980 the Reisner scribe (c. 1950) · 1890 the Moscow scribe (c. 1850) · 1800 Hammurabi (c. 1790) · 1710 the YBC 7289 scribe (c. 1700) · 1620 Ahmes (copied c. 1550).
// The fourteenth: the naming game, a shared standard emerging from pairwise talk with nobody in charge, against listeners who never adopt; a blind colony rejected; the cumulative ledger.
const ANCIENT_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const fit=(X,Y)=>{ const n=X.length; let sx=0,sy=0,sxx=0,sxy=0,syy=0; for(let i=0;i<n;i++){ sx+=X[i]; sy+=Y[i]; sxx+=X[i]*X[i]; sxy+=X[i]*Y[i]; syy+=Y[i]*Y[i]; } const b=(n*sxy-sx*sy)/(n*sxx-sx*sx); return {b,a:(sy-b*sx)/n,r2:Math.pow(n*sxy-sx*sy,2)/((n*sxx-sx*sx)*(n*syy-sy*sy))}; };
  const gcd=(a,b)=>{ a=Math.abs(a); b=Math.abs(b); while(b){ [a,b]=[b,a%b]; } return a; }, lcm=(a,b)=>a/gcd(a,b)*b;
  const sexa=(x,places=4)=>{ const d=[Math.floor(x)]; let f=x-d[0]; for(let i=0;i<places;i++){ f*=60; const k=Math.floor(f+1e-9); d.push(k); f-=k; } return d; };
  const fromSexa=d=>d.reduce((s,v,i)=>s+v/Math.pow(60,i),0);
  const shoelace=P=>{ let s=0; for(let i=0;i<P.length;i++){ const [x1,y1]=P[i], [x2,y2]=P[(i+1)%P.length]; s+=x1*y2-x2*y1; } return Math.abs(s)/2; };

  // 2700 · Imhotep: a stepped pyramid is a stack of square slabs; the more steps, the closer it holds a third of its box
  function stepVol(n,prism=false){ let s=0; for(let k=0;k<n;k++){ const side=prism?1:1-k/n; s+=side*side/n; } return s; }
  function checkImhotep(prism=false){ const N=[6,60,600,6000], V=N.map(n=>stepVol(n,prism)), E=N.map((n,i)=>V[i]-1/3), F=N.map(n=>(3*n+1)/(6*n*n));
    if(!(E.every((e,i)=>Math.abs(e-F[i])<1e-12)&&Math.abs(V[3]-1/3)<1e-3)) throw Error('the stack holds '+V[3].toFixed(4)+' of its box with 6,000 steps, not the third a smooth pyramid holds');
    return 'Imhotep’s steps: Djoser’s pyramid (c. 2650 BCE) is six slabs, each a square narrower than the one below; a stack of n such slabs on a unit base holds (n+1)(2n+1)/6n² of its box, '+V.map(v=>v.toFixed(5)).join(', ')+' for 6, 60, 600, 6,000 steps, exceeding a third by exactly (3n+1)/6n² every time: six steps hold '+(V[0]*3*100-100).toFixed(1)+'% more stone than the smooth pyramid of the same base and height, and the steps vanish into the smooth shape as they multiply. The cubit that laid them was 7 palms of 4 digits (28 digits; gcd(7, 4) = '+gcd(7,4)+')'; }

  // 2610 · Hemiunu: the Great Pyramid's slope is a seked of 5½ palms per cubit; that one choice makes its perimeter over its height 44/7, about 2π
  function checkHemiunu(inverted=false){ const seked=5.5, base=440, h=inverted?base/2*seked/7:base/2*7/seked, ratio=4*base/h, ang=Math.atan2(7,seked)*180/Math.PI;
    if(!(Math.abs(ratio/(2*Math.PI)-1)<0.001&&Math.abs(h-280)<1e-9)) throw Error('the height comes out '+h.toFixed(1)+' cubits and perimeter ÷ height '+ratio.toFixed(3)+', not 280 and about 2π');
    return 'Hemiunu’s slope: a seked of 5½ palms (the run for each cubit of 7 palms of rise) on a base of 440 cubits gives a height of exactly '+h+' cubits and a face slope of '+ang.toFixed(3)+'°; perimeter ÷ height = 1,760/280 = 44/7 = '+ratio.toFixed(6)+', within '+(Math.abs(ratio/(2*Math.PI)-1)*100).toFixed(3)+'% of 2π, because 5½ over 7 is 11/14 and 22/7 is π’s best small fraction: the “π in the pyramid” falls out of the 7-palm cubit, it was not put there; the base, 230.33 m, makes the cubit '+(230.33/440).toFixed(4)+' m'; }

  // 2520 · the Shuruppak scribe: a granary of 1,152,000 sila shared out at 7 sila a man, done in base 60 where 7 has no reciprocal
  const toSexaInt=n=>{ const d=[]; while(n>0){ d.unshift(n%60); n=Math.floor(n/60); } return d.length?d:[0]; };
  function longDiv60(digits,d){ const q=[]; let r=0; for(const x of digits){ const cur=r*60+x; q.push(Math.floor(cur/d)); r=cur%d; } while(q.length>1&&q[0]===0) q.shift(); return {q,r}; }
  function checkShuruppak(recip=false){ const N=1152000, D=toSexaInt(N); let q, r;
    if(recip){ const rec=fromSexa([0,8,34,17]); const qq=Math.floor(N*rec); q=toSexaInt(qq); r=N-7*qq; } else ({q,r}=longDiv60(D,7));
    const qv=q.reduce((s,v)=>s*60+v,0); if(!(qv*7+r===N&&r>=0&&r<7)) throw Error('the share comes out '+qv+' men with '+r+' sila over: '+qv+' × 7 + '+r+' ≠ '+N+' or the remainder is not less than 7');
    return 'the Shuruppak scribe (a tablet from Fara, c. 2500 BCE, among the oldest worked problems): a granary of 1,152,000 sila, written '+D.join(',')+' in base 60, shared at 7 sila a man; digit-by-digit long division in base 60 gives '+q.join(',')+' = '+qv.toLocaleString('en')+' men with '+r+' sila over ('+qv+' × 7 + '+r+' = '+N+'), the answer on the tablet; 7 has no finite reciprocal in base 60, so the usual multiply-by-the-reciprocal shortcut (1/7 cut to 0;8,34,17) would give 164,570 with 10 over, more than a ration'; }

  // 2430 · the Lagash surveyor: a field's area as the average of opposite sides times the average of the other two; always too big, unless the field is a rectangle
  function quad(r,j=0.15){ const a=1+r()*3, b=1+r()*3; return [[0,0],[a,0],[a,b],[0,b]].map(([x,y])=>[x+(r()-.5)*2*j*a,y+(r()-.5)*2*j*b]); }
  function surveyor(P,adjacent=false){ const s=P.map((p,i)=>Math.hypot(P[(i+1)%4][0]-p[0],P[(i+1)%4][1]-p[1])); return adjacent?(s[0]+s[1])/2*(s[2]+s[3])/2:(s[0]+s[2])/2*(s[1]+s[3])/2; }
  function checkSurveyor(adjacent=false){ const r=lcg(11); let mn=Infinity, sum=0; const n=20000; for(let i=0;i<n;i++){ const P=quad(r), q=surveyor(P,adjacent)/shoelace(P); mn=Math.min(mn,q); sum+=q; }
    let rect=0; for(let i=0;i<200;i++){ const a=0.2+r()*3, b=0.2+r()*3; rect=Math.max(rect,Math.abs(surveyor([[0,0],[a,0],[a,b],[0,b]],adjacent)/(a*b)-1)); }
    if(!(mn>=1-1e-12&&rect<1e-12)) throw Error('the rule gives '+mn.toFixed(3)+' of the true area at its lowest and misses rectangles by '+(rect*100).toFixed(1)+'%');
    return 'the Lagash surveyor’s rule (Sumerian field texts, c. 2400 BCE): area ≈ ½(a + c) × ½(b + d) for sides a, b, c, d in order; on 20,000 random near-rectangular fields (each corner of a rectangle moved up to 15% of its sides; shoelace area as truth) it is never below the true area (lowest ratio '+mn.toFixed(6)+'), on average '+((sum/n-1)*100).toFixed(1)+'% too big, and exact for every rectangle (worst error '+rect.toExponential(0)+'): a rule that always favours whoever is owed the field’s yield'; }

  // 2340 · Enheduanna: a priestess of the Moon at Ur; the schematic year of twelve 30-day months, the lunar year, and why 360 and 60 were chosen
  const ndiv=n=>{ let c=0; for(let k=1;k*k<=n;k++) if(n%k===0) c+=(k*k===n)?1:2; return c; };
  const highly=n=>{ const d=ndiv(n); for(let m=1;m<n;m++) if(ndiv(m)>=d) return false; return true; };
  function checkEnheduanna(month=29.530589){ const solar=365.2422, lunar=12*month, gap=solar-lunar, every=month/gap, drift=30-month, HC=[];
    for(let n=1;n<=720;n++) if(highly(n)) HC.push(n);
    if(!(HC.includes(60)&&HC.includes(360)&&ndiv(360)===24&&gap>10&&gap<12)) throw Error('the lunar year falls '+gap.toFixed(1)+' days short of the sun’s, not the eleven days that force a leap month every few years');
    return 'Enheduanna (c. 2285 BCE), daughter of Sargon and en-priestess of the Moon god at Ur, the first author known by name; her office kept the moon’s calendar. Twelve months of '+month+' days make '+lunar.toFixed(3)+' days, '+gap.toFixed(3)+' short of the sun’s year, so a 13th month is needed about every '+every.toFixed(3)+' years; the officials’ schematic year of 12 × 30 = 360 days runs '+drift.toFixed(3)+' days a month ahead of the moon. 360 has '+ndiv(360)+' divisors and 60 has '+ndiv(60)+', each more than any smaller number has (highly composite: '+HC.filter(n=>n<=360).join(', ')+'), so every common share comes out whole. (Flag: she is a priestess and poet, not a mathematician; she is in this slot as the nearest named person whose office ran on counting.)'; }

  // 2250 · Sargon's scribes: one set of measures for an empire; every conversion factor a regular number, so every conversion ends cleanly in base 60
  function terminates(n,base=60){ let r=1; const seen=new Set(); for(let i=0;i<40;i++){ r=(r*base)%n; if(r===0) return true; if(seen.has(r)) return false; seen.add(r); } return false; }
  const smooth=n=>{ for(const p of [2,3,5]) while(n%p===0) n/=p; return n===1; };
  const AKKAD=[['fingers per cubit',30],['cubits per rod (ninda)',12],['square rods per iku',100],['sila per gur of Akkad',300],['shekels per mina',60]];
  function checkSargonic(base=60){ const R=[]; for(let n=2;n<=81;n++){ if(terminates(n,base)!==smooth(n)) R.push(n); } const reg=[]; for(let n=2;n<=81;n++) if(smooth(n)) reg.push(n); const units=AKKAD.map(([k,v])=>[k,v,terminates(v,base)]);
    if(R.length||!units.every(u=>u[2])||terminates(7,base)) throw Error('in base '+base+' the reciprocal test disagrees with “only 2, 3 and 5 as factors” for '+R.slice(0,8).join(', ')+(units.every(u=>u[2])?'':' and some Akkadian conversions never end'));
    return 'Sargon’s scribes (c. 2250 BCE, the first empire’s standard measures): 1/n written in base 60 ends after finitely many places exactly when n has no prime factor but 2, 3 and 5 (tested by long division for n = 2 … 81: no exception); there are '+reg.length+' such regular numbers in that range, the list a later school reciprocal table runs through; every Akkadian conversion factor, '+units.map(u=>u[1]+' '+u[0]).join(', ')+', is regular, so every conversion ends cleanly, while 7, the palms in an Egyptian cubit, gives 1/7 = 0;8,34,17,8,34,17 … repeating forever'; }

  // 2160 · Gudea of Lagash: a statue holding a temple plan and a graduated rule; subdivisions into 2, 3, 4, 5 and 6 need 60ths, and a plan drawn to scale keeps every angle and scales areas by the square
  function checkGudea(product=false){ const subs=[2,3,4,5,6], L=product?subs.reduce((a,b)=>a*b,1):subs.reduce(lcm,1); const plan=[[0,0],[8,0],[8,3],[11,3],[11,9],[8,9],[8,12],[0,12],[0,8],[-2,8],[-2,4],[0,4]], A0=shoelace(plan);
    const r=lcg(5); let worst=0; for(let i=0;i<100;i++){ const s=0.01+r()*3; worst=Math.max(worst,Math.abs(shoelace(plan.map(([x,y])=>[x*s,y*s]))/(A0*s*s)-1)); }
    if(!(L===60&&worst<1e-12)) throw Error('a common sub-unit for halves to sixths comes out 1/'+L+', not 1/60');
    return 'Gudea of Lagash (c. 2140 BCE): one of his statues sits with a temple plan on its lap and a rule of 16 divisions, some cut (as usually described) into 2, 3, 4, 5 and 6 parts; the smallest unit that measures all of them is 1/lcm(2 … 6) = 1/'+L+' of a division, a sixtieth again; the plan here (12 walls, area '+A0+' squares) scaled by 100 random factors keeps every angle and scales its area by exactly the square of the factor (worst '+worst.toExponential(0)+'): why a scale drawing on a statue’s lap can stand for a temple'; }

  // 2070 · Shulgi of Ur: reforms of weights and measures, and the place-value numerals of base 60, written without a zero at the end or a point, so 1 and 60 and 1/60 look alike
  const norm=d=>{ d=d.slice(); while(d.length>1&&d[0]===0) d.shift(); while(d.length>1&&d[d.length-1]===0) d.pop(); return d; };
  function mulDigits(a,b,carry=60){ const out=new Array(a.length+b.length).fill(0); for(let i=0;i<a.length;i++) for(let j=0;j<b.length;j++) out[i+j+1]+=a[i]*b[j]; for(let k=out.length-1;k>0;k--){ out[k-1]+=Math.floor(out[k]/carry); out[k]%=carry; } return norm(out); }
  function digitsOf(x){ let e=0; while(x>=60){ x/=60; e++; } while(x<1){ x*=60; e--; } const d=[]; for(let i=0;i<10;i++){ const k=Math.floor(x+1e-9); d.push(k); x=(x-k)*60; if(Math.abs(x)<1e-6) break; } return norm(d); }
  function regular(r){ const p=[2,3,5]; let n=1; const k=1+Math.floor(r()*5); for(let i=0;i<k;i++) n*=p[Math.floor(r()*3)]; return n; }
  function checkShulgi(carry=60){ const r=lcg(17); let bad=0; for(let i=0;i<300;i++){ const a=regular(r)*(1+Math.floor(r()*3)), b=regular(r); const got=mulDigits(digitsOf(a),digitsOf(b),carry), want=digitsOf(a*b); if(got.join()!==want.join()) bad++; const q=mulDigits(digitsOf(a),digitsOf(1/b),carry), wq=digitsOf(a/b); if(q.join()!==wq.join()) bad++; }
    if(bad) throw Error(bad+' of 600 floating products and quotients come out wrong when carrying at '+carry);
    return 'Shulgi of Ur (reigned c. 2094–2047 BCE): his reforms standardised weights and measures, and the place-value numerals of base 60 come from his administration; a number is a row of digits 0–59 with no end-zero and no point, so “1” is 1, 60 or 1/60 alike and the reader supplies the size; multiplying the rows digit by digit (carry at 60) gives the right row for 300 random products, and dividing by multiplying by the reciprocal row gives the right row for 300 quotients (0 of 600 wrong): floating-point arithmetic, four thousand years before the computer'; }

  // 1980 · the Reisner scribe: Egyptian multiplication by doubling, which is binary
  function doublingMul(a,b,factor=2){ const rows=[]; for(let p=1,v=a;p<=b;p*=factor,v*=factor) rows.push([p,v]); let left=b, s=0, used=0; for(let i=rows.length-1;i>=0;i--) if(rows[i][0]<=left){ left-=rows[i][0]; s+=rows[i][1]; used++; } return {s,used,rows:rows.length,left}; }
  const popcount=n=>{ let c=0; while(n){ c+=n&1; n>>>=1; } return c; };
  function checkReisner(factor=2){ const r=lcg(23); let bad=0, rowsT=0; for(let i=0;i<2000;i++){ const a=1+Math.floor(r()*999), b=1+Math.floor(r()*999), m=doublingMul(a,b,factor); if(m.s!==a*b||m.used!==popcount(b)) bad++; rowsT+=m.rows; } const ex=doublingMul(13,37);
    if(bad) throw Error(bad+' of 2,000 products come out wrong when the table '+(factor===2?'doubles':'multiplies by '+factor));
    return 'the Reisner scribe (building-account papyri of Senusret I’s reign, c. 1950 BCE, volumes of earth and stone worked out as products): Egyptian multiplication writes a column 1, 2, 4, 8 … beside a, 2a, 4a …, ticks the rows that add up to b and adds their partners; 13 × 37 ticks rows 1, 4, 32 (37 in binary is 100101) and gives '+ex.s+'; over 2,000 random products every answer is right and the rows ticked are exactly the 1-bits of b: the scribes were writing b in binary, doubling being the only multiplication needed'; }

  // 1890 · the Moscow scribe: the volume of a truncated pyramid, exactly
  function frustum(a,b,h,rule='exact'){ return rule==='exact'?h/3*(a*a+a*b+b*b):h*(a*a+b*b)/2; }
  function slices(a,b,h){ const n=1000, dz=h/n; let s=0; for(let i=0;i<n;i++){ const z=(i+.5)*dz, w=a+(b-a)*z/h; s+=w*w*dz; } return s; }
  function checkMoscow(rule='exact'){ const v14=frustum(4,2,6,rule); const r=lcg(31); let worst=0; for(let i=0;i<200;i++){ const a=r()*10, b=r()*10, h=r()*10; worst=Math.max(worst,Math.abs(frustum(a,b,h,rule)/slices(a,b,h)-1)); }
    if(!(v14===56&&worst<1e-6)) throw Error('problem 14 comes out '+v14+', not 56, and the rule misses sliced volumes by '+(worst*100).toFixed(1)+'%');
    return 'the Moscow scribe (Moscow Mathematical Papyrus, c. 1850 BCE), problem 14: a truncated square pyramid 6 high, 4 at the base and 2 at the top; square the 4, multiply 4 by 2, square the 2, add (28), take a third of 6 and multiply: '+v14+'; the rule V = h(a² + ab + b²)/3 is exact, matching 1,000-slice sums for 200 random frusta to '+worst.toExponential(0)+'; averaging the two end areas instead would give 60; nobody is known to have this formula again for over a thousand years'; }

  // 1800 · Hammurabi: interest by law, a fifth on silver; how long does silver take to double at a fifth a year, compounding?
  function checkHammurabi(compound=true){ const t=compound?3+(2-Math.pow(1.2,3))/(Math.pow(1.2,4)-Math.pow(1.2,3)):(2-1)/0.2, d=sexa(t,3), exact=Math.log(2)/Math.log(1.2), grain=Math.log(2)/Math.log(4/3);
    if(!(d.join(',')==='3,47,13,20')) throw Error('the doubling time comes out '+d.join(',')+' (years in base 60), not the tablet’s 3;47,13,20');
    return 'Hammurabi (reigned c. 1792–1750 BCE): his laws set interest at 1/5 a year on silver and 1/3 on grain. A problem tablet of his era asks how long silver takes to double at 1/5 compounding: between 3 years (1.728) and 4 (2.0736), interpolating in a straight line gives 3 + 0.272/0.3456 = 3;47,13,20 years (decimal '+t.toFixed(6)+'), exactly the tablet’s figure; the true answer, which needs logarithms, is '+exact.toFixed(4)+' years, so the interpolation is short by '+((exact-t)*365.25).toFixed(1)+' days; simple interest would take 5 years; grain at a third doubles in '+grain.toFixed(3)+' years'; }

  // 1710 · the YBC 7289 scribe: the square root of 2 to six decimal places, on a school tablet
  function heron(x0,steps,two=true){ const xs=[x0]; let x=x0; for(let i=0;i<steps;i++){ x=(x+(two?2:1)/x)/2; xs.push(x); } return xs; }
  function checkYBC(two=true){ const xs=heron(1.5,2,two), x=xs[2], d=sexa(x,3), tab=fromSexa([1,24,51,10]), diag=sexa(30*tab,2);
    if(!(d.join(',')==='1,24,51,10'&&diag.join(',')==='42,25,35')) throw Error('the side-to-diagonal number comes out '+d.join(',')+', not the 1;24,51,10 on the tablet');
    return 'the YBC 7289 scribe (a round school tablet at Yale, c. 1800–1600 BCE): a square of side 30 with its diagonals and two numbers, 1;24,51,10 and 42;25,35; averaging x and 2/x from 3/2 gives 17/12 and then 577/408 = '+x.toFixed(8)+', which written in base 60 and cut to three places is '+d[0]+';'+d.slice(1).join(',')+', the tablet’s √2 = '+tab.toFixed(8)+', wrong by '+Math.abs(tab-Math.SQRT2).toExponential(2)+'; and 30 × 1;24,51,10 = '+diag[0]+';'+diag.slice(1).join(',')+', the diagonal written beneath'; }

  // 1620 · Ahmes: the Rhind papyrus, copied c. 1550 BCE from an original of about 1850: twice a fraction as distinct unit fractions, a circle squared, and seven houses
  const TWO_N={5:[3,15],7:[4,28],9:[6,18],11:[6,66],13:[8,52,104],15:[10,30],17:[12,51,68],19:[12,76,114],21:[14,42],23:[12,276],25:[15,75],27:[18,54],29:[24,58,174,232],31:[20,124,155]};
  const gB=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; };
  function sumUnit(den){ let N=0n, D=1n; for(const d of den){ const dd=BigInt(d); N=N*dd+D; D=D*dd; const g=gB(N,D); N/=g; D/=g; } return [N,D]; }
  function greedy(p,q){ const out=[]; let P=BigInt(p), Q=BigInt(q); while(P>0n){ const d=(Q+P-1n)/P; out.push(Number(d)); P=P*d-Q; Q=Q*d; const g=gB(P,Q)||1n; P/=g; Q/=g; } return out; }
  function checkAhmes(distinct=true){ const bad=[]; let shorter=0; for(const k of Object.keys(TWO_N)){ const n=+k, den=distinct?TWO_N[n]:[n,n], [N,D]=sumUnit(den), g=gB(2n,BigInt(n)); if(!(N===2n/g&&D===BigInt(n)/g)||new Set(den).size!==den.length) bad.push(n); if(Math.max(...TWO_N[n])<Math.max(...greedy(2,n))) shorter++; }
    const pi=256/81, houses=[7,49,343,2401,16807];
    if(bad.length) throw Error('2/n for n = '+bad.join(', ')+' is not a sum of different unit fractions');
    return 'Ahmes (the Rhind papyrus, copied c. 1550 BCE from an original of about 1850): his table writes 2/n as different unit fractions; for n = 5 … 31 every entry sums exactly to 2/n in rational arithmetic (2/13 = 1/8 + 1/52 + 1/104; 2/29 = 1/24 + 1/58 + 1/174 + 1/232), and in '+shorter+' of the 14 his largest denominator is smaller than the one the greedy method would give (2/19: his 114 against greedy’s 190); a circle of diameter 9 has the area of a square of side 8, π = 256/81 = '+pi.toFixed(4)+' ('+((pi/Math.PI-1)*100).toFixed(2)+'% high); and seven houses, 49 cats, 343 mice, 2,401 ears of spelt, 16,807 hekat make '+houses.reduce((a,b)=>a+b,0).toLocaleString('en')+', a geometric series (problem 79)'; }

  // 14 · the naming game: a shared word, a standard, emerging from pairs of people talking, with nobody in charge
  function namingGame({N=100,seed=1,learn=true,maxT=4e6}={}){ const r=lcg(seed), inv=Array.from({length:N},()=>[]); let fresh=0, t=0; const distinct=()=>{ const s=new Set(); inv.forEach(v=>v.forEach(w=>s.add(w))); return s.size; };
    for(;t<maxT;t++){ const s=Math.floor(r()*N); let h=Math.floor(r()*(N-1)); if(h>=s) h++; if(!inv[s].length) inv[s].push(fresh++); const w=inv[s][Math.floor(r()*inv[s].length)];
      if(learn){ if(inv[h].includes(w)){ inv[s]=[w]; inv[h]=[w]; } else inv[h].push(w); }
      if(learn&&t%N===0&&inv.every(v=>v.length===1&&v[0]===inv[0][0])) return {t,words:1,invented:fresh}; }
    return {t:maxT,words:distinct(),invented:fresh}; }
  function checkNaming(blind=false){ const Ns=[500,1000,2000,4000], T=Ns.map(N=>[1,2,3,4,5,6].map(s=>namingGame({N,seed:s,learn:!blind,maxT:5e7}).t)), mean=T.map(a=>a.reduce((x,y)=>x+y,0)/a.length), f=fit(Ns.map(Math.log),mean.map(Math.log)), loc=mean.slice(1).map((v,i)=>Math.log(v/mean[i])/Math.LN2); const ctrl=namingGame({N:500,seed:9,learn:false,maxT:5e5});
    const ok=!blind&&T.every(a=>a.every(t=>t<5e7))&&f.b>1.15&&f.b<1.8&&loc[loc.length-1]>1.35; if(!ok) throw Error('no shared word: the population still holds '+namingGame({N:500,seed:1,learn:!blind,maxT:5e5}).words+' words'); if(!(ctrl.words>400)) throw Error('control');
    return 'the naming game (Baronchelli and others, 2006): each person keeps a list of words for one thing; a random speaker says one; if the listener knows it, both drop every other word, if not the listener adds it; nobody is in charge, yet all 24 runs end with one word for everyone, after '+mean.map(v=>Math.round(v).toLocaleString('en')).join(', ')+' conversations on average for 500, 1,000, 2,000, 4,000 people; each doubling of the population multiplies the time by 2^'+loc.map(v=>v.toFixed(2)).join(', 2^')+': the largest step reaches the accepted large-population exponent 1.5, approached from below as finite-size effects fade (overall fit '+f.b.toFixed(2)+'); listeners who never adopt (control) leave '+ctrl.words+' words for 500 people after 500,000 conversations: a cubit for an empire, from talk alone'; }

  const CHECKS=[['1','checkImhotep'],['2','checkHemiunu'],['3','checkShuruppak'],['4','checkSurveyor'],['5','checkEnheduanna'],['6','checkSargonic'],['7','checkGudea'],['8','checkShulgi'],['9','checkReisner'],['10','checkMoscow'],['11','checkHammurabi'],['12','checkYBC'],['13','checkAhmes']];
  const API={lcg,fit,gcd,lcm,sexa,fromSexa,shoelace,stepVol,checkImhotep,checkHemiunu,toSexaInt,longDiv60,checkShuruppak,quad,surveyor,checkSurveyor,ndiv,highly,checkEnheduanna,terminates,smooth,AKKAD,checkSargonic,checkGudea,mulDigits,digitsOf,checkShulgi,doublingMul,popcount,checkReisner,frustum,slices,checkMoscow,checkHammurabi,heron,checkYBC,TWO_N,sumUnit,greedy,checkAhmes,namingGame,checkNaming,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkNaming();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=ANCIENT_LIB;
