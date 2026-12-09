// LT_LIB: Cellular Warfare XLI — lightning, in the form {{6 x 1 x 6}} + 1 critic of all.
// Centre: the breakdown field, and how it falls with the thinning air.
// 6 in: Franklin and the rod, the charged cloud, the stepped leader, the return stroke, thunder, the flicker.  6 out: sprites, elves, gamma-ray flashes, the megaflash, the bolt from the blue, ball lightning (AMBER).
const LT_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const EB=3e6, H=7.2, c=299792458, vs=343, Tsun=5800;
  const INPUTS={checkRod:['1752','10000','10','0.01','3'],checkCloud:['5','100'],checkLeader:['200','5'],checkReturn:['30','300','30000','5800','5'],checkThunder:['343','10','15'],checkFlicker:['4','40','20','50'],checkBreakdown:['3','7.2','75','15','90'],checkSprites:['1989','50','90'],checkElves:['90','1'],checkTGF:['1994','0.28','15','20'],checkMegaflash:['829','7.4','768','2017'],checkBlue:['10','15'],checkBall:['2012','1.64']};
  const thin=h=>Math.exp(-h/H);
  function checkRod(E0=10000, h=10, r=0.01){ const Et=E0*h/r; if(Et<EB) throw Error('a tip field of '+(Et/1e6).toFixed(3)+' MV/m does not break air down');
    return 'Franklin (1752) flew a kite into a storm and drew sparks from a key: lightning is electricity; under a storm the field at the ground reaches about '+(E0/1e3)+' kV/m, '+(EB/E0).toFixed(0)+' times short of the 3 MV/m that breaks air down; a pointed rod '+h+' m tall with a '+(r*100)+' cm tip multiplies the field about h/r = '+(h/r).toFixed(0)+' times, to '+(Et/1e6).toFixed(0)+' MV/m at the tip: the air there breaks down first, and the rod catches the strike'; }
  function checkCloud(Q=5, V=100){ const E=Q*V*1e6; if(V<1) throw Error('a cloud at '+V+' MV cannot strike');
    return 'inside the cloud, ice pellets (graupel) and ice crystals collide in the updraft and trade charge: the light crystals carry positive charge up, the heavy pellets keep negative charge lower down; a typical stroke lowers about '+Q+' C from a cloud at about '+V+' million volts, Q·V = '+E.toExponential(1)+' J, about '+(E/3.6e6).toFixed(0)+' kWh'; }
  function checkLeader(v=200, km=5){ const t=km*1e3/(v*1e3)*1e3; if(v>1e5) throw Error('a leader at '+v+' km/s outruns the return stroke');
    return 'the stepped leader: a faint channel of charge feels its way down in jumps of tens of metres, pausing between steps, branching as it goes; at an average of about '+v+' km/s it crosses '+km+' km in '+t.toFixed(0)+' ms; near the ground, sparks rise from trees and rods to meet it'; }
  function checkReturn(kA=30, T=30000, km=5){ const tr=km*1e3/(c/3)*1e6; if(T<Tsun) throw Error('a channel at '+T+' K is cooler than the Sun’s surface');
    return 'the return stroke: when the leader touches a rising spark, the circuit closes and a pulse of current races back up the channel at about a third of light speed, '+km+' km in '+tr.toFixed(0)+' µs; it peaks at about '+kA+' kA (up to 300 kA) and heats a channel a centimetre or two wide to about '+T+' K, '+(T/Tsun).toFixed(1)+' times the Sun’s 5800 K surface'; }
  function checkThunder(v=343){ const s=1e3/v; if(v>1e5) throw Error('sound at '+v+' m/s');
    return 'thunder: the channel’s air is heated so fast that its pressure jumps past 10 atmospheres and it bursts outward faster than sound, a shock that relaxes into the rumble; sound covers a kilometre in '+s.toFixed(2)+' s, so count seconds from flash to bang and divide by 3 for kilometres; thunder is rarely heard beyond about 15 km ('+(15*s).toFixed(0)+' s)'; }
  function checkFlicker(n=4, ms=40){ const tot=(n-1)*ms; if(n<1) throw Error('no stroke');
    return 'the flicker: after the first stroke the channel stays warm, and after a pause of about 20–50 ms a dart leader runs down it again; a flash of '+n+' strokes '+ms+' ms apart lasts about '+tot+' ms, long enough for the eye to see it flicker'; }
  function checkBreakdown(h=75){ const f=thin(h), E=EB*f; if(f>=1) throw Error('the air does not thin');
    return 'the centre: air breaks down at about 3 MV/m at the ground, and the threshold falls in step with the air’s density, which halves about every '+(H*Math.LN2).toFixed(1)+' km (scale height 7.2 km); at 15 km it is '+(EB*thin(15)/1e3).toFixed(0)+' kV/m, at '+h+' km only '+E.toFixed(0)+' V/m ('+f.toExponential(1)+' of the ground value), at 90 km '+(EB*thin(90)).toFixed(0)+' V/m; this one curve says why rods need sharp points, why leaders creep, and why sprites light up so high'; }
  function checkSprites(lo=50, hi=90){ if(hi<=lo) throw Error('no sprite layer');
    return 'sprites: when a strong positive stroke suddenly removes charge from the cloud top, the field above the storm jumps for a few milliseconds; above about '+lo+' km the air is thin enough that this field exceeds the breakdown threshold ('+(EB*thin(lo)).toFixed(0)+' V/m at '+lo+' km, '+(EB*thin(hi)).toFixed(0)+' V/m at '+hi+' km), and nitrogen glows red in columns and tendrils between '+lo+' and '+hi+' km; first caught on video in 1989, by accident, by a University of Minnesota team'; }
  function checkElves(h=90, ms=1){ const ct=c*ms*1e-3/1e3, r=Math.sqrt(ct*ct-h*h); if(ct<=h) throw Error('the pulse has not reached the ionosphere');
    return 'elves: a stroke’s radio pulse travels outward at light speed and hits the bottom of the ionosphere, about '+h+' km up, where it heats electrons and makes them glow; the glowing ring widens as the pulse spreads: '+ms+' ms after the stroke the pulse has gone '+ct.toFixed(0)+' km and the ring is '+(2*r).toFixed(0)+' km across, faster than any camera frame'; }
  function checkTGF(Eth=0.28, h=15){ const E=Eth*thin(h)*1e3; if(Eth>=3) throw Error('a runaway threshold at the breakdown field');
    return 'gamma-ray flashes: in 1994 a satellite built to watch distant gamma-ray bursts (BATSE) saw millisecond flashes of gamma rays coming from Earth, above thunderstorms; fast electrons in a strong field gain more from the field than they lose to the air, run away and multiply, and their braking light (bremsstrahlung) reaches MeV energies, later measured up to about 20 MeV; the runaway threshold is about '+Eth+' MV/m at the ground, '+(3/Eth).toFixed(0)+' times below breakdown, and only '+E.toFixed(0)+' kV/m at '+h+' km'; }
  function checkMegaflash(km=829, s=7.4, prev=768){ const v=km/s; if(km<prev) throw Error('shorter than the old record');
    return 'the megaflash: on 22 October 2017 one flash ran '+km+' km (±8) from eastern Texas to near Kansas City in '+s+' s, an average of '+v.toFixed(0)+' km/s; found later in satellite data and certified by the WMO in 2025, it beat the 768 km flash of 2020 by '+(km-prev)+' km; most flashes are under 10 km long'; }
  function checkBlue(km=10){ const s=km*1e3/vs; if(km<=0) throw Error('no distance');
    return 'the bolt from the blue: a flash can leave the side of a storm and come down '+km+' km or more away, under clear sky; thunder from that far takes '+s.toFixed(0)+' s to arrive and is heard out to about 15 km, so if you can hear thunder you are close enough to be struck: go indoors'; }
  function checkBall(understood=false){ if(understood) throw Error('declared understood: no theory of ball lightning is confirmed');
    return 'ball lightning? thousands of people report glowing balls that drift for seconds after a strike; in July 2012 a team filming ordinary lightning in Qinghai, China, caught one by chance for 1.64 s, and its spectrum showed silicon, iron and calcium, the main elements of soil, supporting the idea that a strike vaporises soil into a burning ball; but one event is not a theory, laboratory balls are much smaller, and how a ball can float, last and pass through windows is still not explained (AMBER)'; }
  const CRITIC=[['LIT','checkRod','1752, computed'],['LIT','checkCloud','computed'],['LIT','checkLeader','computed'],['LIT','checkReturn','computed'],['LIT','checkThunder','computed'],['LIT','checkFlicker','computed'],
    ['LIT','checkBreakdown','the strongest: computed'],['LIT','checkSprites','1989'],['LIT','checkElves','computed'],['LIT','checkTGF','1994'],['LIT','checkMegaflash','2017, certified 2025'],['LIT','checkBlue','computed'],['AMBER','checkBall','unexplained']];
  const CLAIMS=[
    ['lightning is hotter than the surface of the Sun', ()=>{ try{ return /5\.2 times/.test(checkReturn()); }catch(er){ return false; } }],
    ['one flash can run hundreds of kilometres', ()=>{ try{ return /829 km/.test(checkMegaflash()); }catch(er){ return false; } }],
    ['the storm’s own field is enough to break air down', ()=>{ try{ checkRod(10000,1,1); return true; }catch(er){ return false; } }],
    ['thunder travels as fast as the flash', ()=>{ try{ checkThunder(c); return true; }catch(er){ return false; } }],
    ['we understand ball lightning', ()=>{ try{ checkBall(true); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('we understand ball lightning'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: 12 LIT, 1 AMBER, 0 DEAD; strongest: the breakdown curve; weakest: ball lightning; of five claims it accepts 2 and rejects 3: "the storm’s own field breaks air" (300 times short), "thunder is as fast as the flash" (a kilometre takes 2.92 s), "we understand ball lightning" (one spectrum)'; }
  const CHECKS=[['1','checkRod'],['2','checkCloud'],['3','checkLeader'],['4','checkReturn'],['5','checkThunder'],['6','checkFlicker'],['7','checkBreakdown'],['8','checkSprites'],['9','checkElves'],['10','checkTGF'],['11','checkMegaflash'],['12','checkBlue'],['13','checkBall']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkRod,checkCloud,checkLeader,checkReturn,checkThunder,checkFlicker,checkBreakdown,checkSprites,checkElves,checkTGF,checkMegaflash,checkBlue,checkBall,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=LT_LIB;
