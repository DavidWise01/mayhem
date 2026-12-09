// probe_gate.js · v0+95 (fix 28.1): no planted truths. A test that opts in with "// probes: required" must give every
// fault a third element ['what is wrong', ()=>independent computation returning true when the physics is really broken].
// A probe that returns false means the "fault" is a true statement planted as a fault (shelves XXVII and XXVIII each did this).
const fs=require('fs'), path=process.argv[2];
const ts=fs.readFileSync(path,'utf8'); if(!/\/\/ probes: required/.test(ts)){  // fix 29.1/29.3: probes are REQUIRED; only the 104 pre-gate files are exempt, and only while unchanged
  const h=require('crypto').createHash('sha256').update(fs.readFileSync(path)).digest('hex').slice(0,16), nm=require('path').basename(path);
  const G=fs.readFileSync('/home/claude/mayhem/probe_grandfather.txt','utf8').split('\n').filter(Boolean).map(l=>l.split(' '));
  const g=G.find(([,n])=>n===nm); if(g&&g[0]===h){ console.log('PROBE GATE: exempt (pre-gate file, unchanged: '+h+')'); process.exit(0); }
  console.log('PROBE GATE: FAIL · '+nm+(g?' was exempt but has changed since the freeze (hash '+h+' vs '+g[0]+')':' has no probes; new test files must carry "// probes: required" and a probe on every fault')); process.exit(1); }
const i=ts.indexOf('const faults=['), j=ts.indexOf('\n];',i)+2; const faults=(new Function('require',ts.slice(0,j)+'\n;return faults;'))(require);  // the preamble (requires, helpers) and the list, nothing after
let bad=0; for(const f of faults){ const [label,,pr]=f; if(!pr){ bad++; console.log('  PROBE MISSING: '+label); continue; } let ok=false, err=''; try{ ok=pr[1]()===true; }catch(e){ err=e.message; } if(!ok){ bad++; console.log('  PLANTED TRUTH: "'+label+'" — its probe says the physics is NOT broken ('+pr[0]+')'+(err?' error: '+err:'')); } }
// fix 33.3: each probe must READ a measurement (MEAS) and its verdict must DEPEND on it: re-run every probe with all measured numbers scaled by −1, 0, 1000 and 1/1000.
let mbad=0, adv=0;
if(/\/\/ probes: required/.test(ts)){
  const k=ts.indexOf('const MEAS=');
  if(k<0||k>i){ console.log('  NO MEAS: probes must read a declared table of measured values (const MEAS={…}) before the faults'); mbad=faults.length; }
  else { let a=ts.indexOf('{',k), d=0, b=a; for(;b<ts.length;b++){ if(ts[b]==='{') d++; else if(ts[b]==='}'){ d--; if(d===0) break; } }
    const src=ts.slice(0,a)+'__M('+ts.slice(a,b+1)+')'+ts.slice(b+1,j);
    let LOG=new Set(), FAC=1; const M=o=>new Proxy(o,{get:(t,key)=>{ LOG.add(key); const v=t[key]; if(FAC===1) return v; if(typeof v==='number') return v*FAC; if(Array.isArray(v)) return v.map(x=>typeof x==='number'?x*FAC:x); return v; }});
    const fl=(new Function('require','__M',src+'\n;return faults;'))(require,M);
    const verdict=f=>{ try{ return String(f()); }catch(e){ return 'threw'; } };
    const facs=[]; for(let q=-6;q<=6;q+=0.06){ facs.push(Math.pow(10,q)); facs.push(-Math.pow(10,q)); } facs.push(0); for(let k=1;k<=15;k++){ facs.push(1+Math.pow(10,-k)); facs.push(1-Math.pow(10,-k)); }   // 401 scale factors, both signs, plus 30 within 10⁻¹…10⁻¹⁵ of the true value (fix 34.1)
    fl.forEach((f,n)=>{ LOG=new Set(); FAC=1; const v=verdict(f[2][1]); const keys=[...LOG];
      if(!keys.length){ mbad++; console.log('  PROBE BLIND: "'+f[0]+'" reads no measurement'); return; }
      let flips=null; for(const x of facs){ FAC=x; if(verdict(f[2][1])!==v){ flips=x; break; } } FAC=1;
      if(flips===null){ adv++; console.log('  advisory, PROBE INSENSITIVE: "'+f[0]+'" reads MEAS.'+keys.join(', MEAS.')+' but no measured value from 10⁻⁶× to 10⁶× (either sign) changes its verdict'); } });
    console.log('MEASUREMENT CHECK: '+(faults.length-mbad)+'/'+faults.length+' probes read a measurement'+(adv?' · '+adv+' advisory (no flip found in the scan; a narrow window or no real dependence)':'')+(mbad?' · FAIL':'')); } }
console.log('PROBE GATE: '+(faults.length-bad)+'/'+faults.length+' faults confirmed as real breaks'+((bad||mbad)?' · FAIL':'')); process.exit((bad||mbad)?1:0);
