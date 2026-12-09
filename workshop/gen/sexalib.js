// SEXA_LIB: thirteen pages on base 60 around Enheduanna's 42 Temple Hymns, and the fourteenth (the silver of Ur: fair random trades making an unequal, exponential spread of wealth; all thirteen; the cumulative ledger).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const SEXA_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gcd=(a,b)=>{ a=a<0n?-a:a; while(b){ [a,b]=[b,a%b]; } return a; };
  // exact rationals as [num, den] BigInt
  const Q=(n,d=1n)=>{ n=BigInt(n); d=BigInt(d); if(d<0n){ n=-n; d=-d; } const g=gcd(n,d)||1n; return [n/g,d/g]; };
  const toSexa=(n,places=0)=>{ // integer part digits and fractional digits of a positive rational
    let [a,b]=Array.isArray(n)?n:Q(n); const ip=[]; let I=a/b, r=a%b; if(I===0n) ip.push(0); while(I>0n){ ip.unshift(Number(I%60n)); I/=60n; } const fp=[]; for(let i=0;i<places&&r;i++){ r*=60n; fp.push(Number(r/b)); r%=b; } return {ip,fp,exact:r===0n}; };
  const fromSexa=(ip,fp=[])=>{ let v=0; for(const d of ip) v=v*60+d; let s=1; for(const d of fp){ s/=60; v+=d*s; } return v; };
  const show=(ip,fp=[])=>ip.join(',')+(fp.length?';'+fp.join(','):'');
  const regular=n=>{ for(const p of [2,3,5]) while(n%p===0) n/=p; return n===1; };
  // cuneiform: a digit 1–59 is up to 5 tens (Winkelhaken) and up to 9 units (vertical wedges)
  const glyphs=d=>({tens:Math.floor(d/10),units:d%10});
  // 1 place value
  function checkPlace(to=toSexa){ const R=lcg(1); for(let i=0;i<50000;i++){ const n=Math.floor(R()*1e9), s=to(n); if(s.ip.some(d=>d<0||d>59)) throw Error('digit out of range'); if(fromSexa(s.ip)!==n) throw Error('round trip fails at '+n); for(const d of s.ip){ const g=glyphs(d); if(g.tens>5||g.units>9||10*g.tens+g.units!==d) throw Error('glyph'); } }
    return 'base 60, the Sumerians’ and Babylonians’ place-value system: every number is a row of digits from 0 to 59, each worth 60 times the next; 50,000 random numbers up to a billion convert there and back exactly (2026 is '+show(to(2026).ip)+', i.e. 33 × 60 + 46), and every digit is written with at most five ten-signs and nine one-wedges'; }
  // 2 why 60
  function checkDivisors(claim=60){ const d=n=>{ let c=0; for(let k=1;k<=n;k++) if(n%k===0) c++; return c; }; let best=0, at=0; for(let n=1;n<=60;n++){ const c=d(n); if(c>best){ best=c; at=n; } else if(c===best&&n!==at) at=-1; } if(at!==claim||best!==12) throw Error('most divisors: '+at+' with '+best);
    return 'why 60? It splits evenly 12 ways (1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60), more than any smaller number, so halves, thirds, quarters, fifths and sixths are all whole; ten splits only 4 ways'; }
  // 3 the reciprocal table
  function recip(n){ return toSexa(Q(1,n),8); }
  function checkReciprocals(f=recip){ const want={2:[30],3:[20],4:[15],5:[12],6:[10],8:[7,30],9:[6,40],10:[6],12:[5],15:[4],16:[3,45],18:[3,20],20:[3],24:[2,30],25:[2,24],27:[2,13,20],30:[2],32:[1,52,30],36:[1,40],40:[1,30],45:[1,20],48:[1,15],50:[1,12],54:[1,6,40],60:[1],64:[0,56,15],72:[0,50],75:[0,48],80:[0,45],81:[0,44,26,40]};
    for(const n in want){ const r=f(+n); if(!r.exact) throw Error('1/'+n+' does not end'); if(r.fp.join()!==want[n].join()) throw Error('1/'+n+' = '+r.fp+' not '+want[n]); }
    for(const n of [7,11,13,14]) if(f(n).exact) throw Error('1/'+n+' should not end');
    return 'the Old Babylonian reciprocal table, which every scribe copied: for every “regular” number (made only of 2s, 3s and 5s) from 2 to 81, 1/n ends after a few sexagesimal places (1/8 = 0;7,30, 1/27 = 0;2,13,20, 1/81 = 0;0,44,26,40), all 30 entries exact; 7, 11, 13 and 14 have no finite reciprocal and were left out of the table'; }
  // 4 YBC 7289
  function checkYBC(v=fromSexa([1],[24,51,10])){ const err=v-Math.SQRT2; if(!(Math.abs(err)<1e-6)) throw Error('√2 off by '+err); const d=toSexa(Q(30n*BigInt(1*216000+24*3600+51*60+10),216000n),4); if(show(d.ip,d.fp)!=='42;25,35') throw Error('diagonal '+show(d.ip,d.fp));
    return 'YBC 7289 (Yale, c. 1800–1600 BCE): a school tablet showing a square with its diagonals; on the diagonal is √2 = 1;24,51,10 = '+v.toFixed(8)+', off by only '+Math.abs(err).toExponential(1)+', and the diagonal of a square of side 30 written as 42;25,35, exactly 30 × 1;24,51,10'; }
  // 5 Plimpton 322
  const PQ=[[12,5],[64,27],[75,32],[125,54],[9,4],[20,9],[54,25],[32,15],[25,12],[81,40],[2,1],[48,25],[15,8],[50,27],[9,5]];
  function plimpton(pq=PQ){ return pq.map(([p,q])=>{ const s=p*p-q*q, d=p*p+q*q, l=2*p*q; return {p,q,s,d,l,c:(d/l)**2}; }); }
  function checkPlimpton(f=plimpton){ const rows=f(); if(rows.length!==15) throw Error('rows'); for(const r of rows){ if(!regular(r.p)||!regular(r.q)) throw Error('non-regular parameter '+r.p+'/'+r.q); if(r.s*r.s+r.l*r.l!==r.d*r.d) throw Error('not a right triangle'); }
    for(let i=1;i<15;i++) if(!(rows[i].c<rows[i-1].c)) throw Error('column not decreasing at row '+(i+1)); if(rows[0].s!==119||rows[0].d!==169) throw Error('row 1'); if(rows[10].s*15!==45||rows[10].d*15!==75) throw Error('row 11');
    return 'Plimpton 322 (Columbia, c. 1800 BCE): 15 rows of right triangles; each row follows from a ratio p/q of regular numbers, short side p² − q², diagonal p² + q²; all 15 are true right triangles, both numbers regular, and the first column (d/l)² falls steadily from '+rows[0].c.toFixed(4)+' to '+rows[14].c.toFixed(4)+'; row 1 is 119 and 169 as on the tablet, row 11 is 3 and 5 scaled to 45 and 1,15 (75)'; }
  // 6 the Babylonian square-root method
  function heron(x0,n){ let x=Q(x0[0],x0[1]); const out=[]; for(let i=0;i<n;i++){ const [a,b]=x; x=Q(a*a+2n*b*b,2n*a*b); out.push(x); } return out; }
  function checkHeron(f=heron){ const it=f([3,2],2), last=it[1]; if(!(last[0]===577n&&last[1]===408n)) throw Error('second step '+last); const s=toSexa(last,3); if(s.fp.join()!=='24,51,10') throw Error('sexagesimal '+s.fp); const e1=Math.abs(Number(it[0][0])/Number(it[0][1])-Math.SQRT2), e2=Math.abs(577/408-Math.SQRT2); if(!(e2<e1*e1)) throw Error('not quadratic');
    return 'how they may have got √2: guess, then average the guess with 2 ÷ guess; from 1;30 (3/2) one step gives 17/12, the next 577/408, which in base 60 begins 1;24,51,10, exactly the tablet’s value; each step squares the error ('+e1.toExponential(1)+' → '+e2.toExponential(1)+'), the method later credited to Heron'; }
  // 7 the 42 hymns
  function repeating(n){ const seen=new Map(); let r=1, k=0; const d=[]; while(!seen.has(r)&&k<200){ seen.set(r,k); r*=60; d.push(Math.floor(r/n)); r%=n; k++; if(r===0) return {digits:d,period:0}; } return {digits:d,period:k-seen.get(r),start:seen.get(r)}; }
  function checkHymns(n=42){ if(n!==42) throw Error('Enheduanna’s collection has 42 hymns'); const s=toSexa(n).ip.join(), r=repeating(n); if(regular(n)) throw Error('42 should be irregular'); if(r.period!==3) throw Error('period '+r.period); const block=r.digits.slice(r.start,r.start+3); if(block.join()!=='25,42,51') throw Error('block '+block);
    return 'Enheduanna’s collection has 42 hymns, each addressed to a temple and its god across Sumer and Akkad; in base 60, 42 is a single digit (four tens, two units), and its reciprocal never ends: 1/42 = 0;1,25,42,51,25,42,51,… with the block 25,42,51 repeating for ever (42 itself inside it), because 42 contains a 7 and 7 divides no power of 60: the kind of number the reciprocal tables leave out'; }
  // 8 Nanna's month
  function month(digits=[29,31,50,8,20]){ return fromSexa([digits[0]],digits.slice(1)); }
  function checkMonth(f=month){ const m=f(), mod=29.530588853, sec=(m-mod)*86400; if(!(Math.abs(sec)<1)) throw Error('month off by '+sec+' s');
    return 'Enheduanna served Nanna, the moon; Babylonian astronomers (System B, last centuries BCE) put the mean month at 29;31,50,8,20 days = '+m.toFixed(7)+' days, '+sec.toFixed(2)+' seconds longer than today’s value, 29.5305889, a value Hipparchus took over and Ptolemy used'; }
  // 9 the 19-year cycle
  function checkMetonic(months=235,years=19){ const d=months*29.530588853-years*365.24219; if(!(Math.abs(d)<.1)) throw Error('cycle drifts '+d+' days'); let best=null; for(let y=1;y<=30;y++){ const m=Math.round(y*365.24219/29.530588853), e=Math.abs(m*29.530588853-y*365.24219); if(!best||e<best.e) best={y,m,e}; } if(best.y!==19) throw Error('best cycle '+best.y);
    return 'lunar months and solar years don’t fit: the Babylonian calendar added a thirteenth month 7 times in 19 years, because 235 months = '+(235*29.530588853).toFixed(2)+' days and 19 years = '+(19*365.24219).toFixed(2)+' days, only '+(d*24).toFixed(1)+' hours apart; no cycle up to 30 years fits better (fixed in Babylon by the 5th century BCE; Meton announced it in Athens in 432 BCE)'; }
  // 10 our 60s
  function checkClock(perHour=60){ if(24*perHour*60!==86400||360!==6*60||60*60!==3600) throw Error('units'); const deg=1+30/60+15/3600, d=toSexa(Q(5415,3600),2); if(show(d.ip,d.fp)!=='1;30,15'||Math.abs(deg-1.504166666)>1e-6) throw Error('degree conversion');
    return 'base 60 still runs your watch and your map: 60 seconds in a minute, 60 minutes in an hour, 360 = 6 × 60 degrees in a circle, each degree 60′ of 60″; 1°30′15″ is literally the sexagesimal number 1;30,15 = 1.50417°'; }
  // 11 no zero, no point
  function readings(digits){ const v=fromSexa(digits); return [-2,-1,0,1,2].map(k=>v*60**k); }
  function checkAmbiguity(f=readings){ const r=f([1,30]); if(r.some((v,i)=>i&&Math.abs(v/r[i-1]-60)>1e-9)) throw Error('readings not 60 apart'); if(!(r[2]===90)) throw Error('1,30 as a whole number is 90');
    return 'the cuneiform numerals had no zero (until a placeholder sign late on) and no sexagesimal point, so “1 30” could mean 90, or 1½, or 5,400, or 1/40: '+r.map(v=>Number.isInteger(v)?v:v.toFixed(6)).join(', ')+'; the scribe knew from context, which is exactly what floating point does today with an exponent stored apart from the digits'; }
  // 12 division by reciprocals
  function divide(a,b){ if(!regular(b)) return null; const [rn,rd]=Q(1,b); return Q(BigInt(a)*rn,rd); }
  function checkDivide(f=divide){ const R=lcg(12); const regs=[]; for(let n=2;n<=200;n++) if(regular(n)) regs.push(n); for(let i=0;i<20000;i++){ const a=1+((R()*1e6)|0), b=regs[(R()*regs.length)|0], q=f(a,b); if(!q||q[0]*BigInt(b)!==BigInt(a)*q[1]) throw Error(a+' ÷ '+b); if(!toSexa(q,12).exact) throw Error('quotient does not end'); }
    if(f(10,7)!==null) throw Error('7 should be refused');
    return 'scribes did not divide: they multiplied by the reciprocal from the table, a ÷ b = a × (1/b); for 20,000 random dividends and regular divisors up to 200 the result is exact and ends after a few sexagesimal places; for 7 the method simply refuses, as the tablets do'; }
  // 13 regular numbers
  function checkRegular(primes=[2,3,5]){ let s=0, t=0; for(let n=2;n<=100;n++){ let q=n; for(const p of primes) while(q%p===0) q/=p; if(q===1) s++; let m=n; for(const p of [2,5]) while(m%p===0) m/=p; if(m===1) t++; } if(s!==33||t!==14) throw Error(s+' '+t);
    return 'which fractions 1/n end? In base 60, those with n made of 2, 3 and 5: '+s+' of the numbers 2 to 100; in base 10, only those made of 2 and 5: '+t+'; so a third, a sixth, a ninth and a twelfth are clean in base 60 (0;20, 0;10, 0;6,40, 0;5) and never end in decimals'; }
  // 14 the silver of Ur
  function trade({N=500,rounds=300000,R,fair=true}){ const w=new Float64Array(N).fill(10); for(let k=0;k<rounds;k++){ const i=(R()*N)|0, j=(R()*N)|0; if(i===j) continue; const pot=w[i]+w[j]; if(fair){ const e=R()*pot; w[i]=e; w[j]=pot-e; } else { w[i]=pot/2; w[j]=pot/2; } }
    const s=[...w].sort((a,b)=>a-b); let cum=0, gini=0; const tot=s.reduce((a,b)=>a+b,0); for(let i=0;i<N;i++){ cum+=s[i]; gini+=(i+1)*s[i]; } gini=(2*gini)/(N*tot)-(N+1)/N; const below=s.filter(v=>v<10).length/N; return {gini,below,w}; }
  function checkSilver(f=trade){ const a=f({R:lcg(14)}), b=f({R:lcg(14),fair:false}); if(!(Math.abs(a.gini-.5)<.05)) throw Error('Gini '+a.gini); if(!(Math.abs(a.below-(1-Math.exp(-1)))<.05)) throw Error('share below average '+a.below); if(!(b.gini<.01)) throw Error('control: splitting evenly made inequality '+b.gini);
    return 'the silver of Ur: 500 traders each start with 10 shekels; again and again two meet, pool their silver and split it at random, and nothing is ever created or lost; no one cheats, yet the shekels end up spread like an exponential law: '+(a.below*100).toFixed(0)+'% hold less than the average (exponential: 63%) and the Gini index is '+a.gini.toFixed(2)+' (exponential: 0.50), the same shape as the energies of gas molecules; traders who always split evenly (control) stay equal, Gini '+b.gini.toFixed(3)+' (Drăgulescu and Yakovenko, 2000)'; }
  const CHECKS=[['1','checkPlace'],['2','checkDivisors'],['3','checkReciprocals'],['4','checkYBC'],['5','checkPlimpton'],['6','checkHeron'],['7','checkHymns'],['8','checkMonth'],['9','checkMetonic'],['10','checkClock'],['11','checkAmbiguity'],['12','checkDivide'],['13','checkRegular']];
  const API={lcg,Q,toSexa,fromSexa,show,regular,glyphs,checkPlace,checkDivisors,recip,checkReciprocals,checkYBC,PQ,plimpton,checkPlimpton,heron,checkHeron,repeating,checkHymns,month,checkMonth,checkMetonic,checkClock,readings,checkAmbiguity,divide,checkDivide,checkRegular,trade,checkSilver,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkSilver();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=SEXA_LIB;
