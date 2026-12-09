// numguard.js — v0+81 pipeline gate: "make stated numbers come from code".
// A. every number typed inside a lib's printed text (string literals of a check's return) must be declared in that lib's INPUTS[check]
//    (a measured input like 1.596 ns); years 1500–2100 and small counts ≤ 12 pass. Anything else is a hand-typed result: FAIL.
// B. every number in a page's ELI5 and long text must lie within 15% of a number the code printed (its check, the critic, or a planted
//    fault's error), or of a declared input; years and small counts pass. Anything else: FAIL. (Catches "10⁻⁵" where the code says 5×10⁻¹⁵.)
// C. writes the blurbs: each page's blurb is the check's own printed sentence, so the blurb cannot disagree with the computation.
// Usage: node numguard.js lib.js pages.json tests.js out_blurbs.json [--report]
const fs=require('fs'), path=require('path');
const [libp,pagesp,testp,outp,flag]=process.argv.slice(2), report=flag==='--report';
const L=require(path.resolve(libp)), src=fs.readFileSync(libp,'utf8'), INPUTS=L.INPUTS||{};
const SUP={'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁻':'-'};
function nums(t){ const out=[]; t=t.replace(/−/g,'-'); const rx=/(\d+(?:,\d{3})*(?:\.\d+)?)(?:\s*[×x]\s*10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)|e([+-]?\d+))?|10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)/g; let m;
  while((m=rx.exec(t))){ let v, raw=m[0]; if(m[4]){ v=Math.pow(10,+m[4].split('').map(c=>SUP[c]).join('')); } else { v=parseFloat(m[1].replace(/,/g,'')); const ex=m[2]?+m[2].split('').map(c=>SUP[c]).join(''):(m[3]?+m[3]:0); v*=Math.pow(10,ex); }
    const pre=t[m.index-1]||''; if(/[A-Za-z_]/.test(pre)&&!m[2]&&!m[4]) continue; if(pre==='-'&&/[A-Za-zΩ*⁺⁻]/.test(t[m.index-2]||'')&&!m[2]&&!m[4]) continue; /* isotope and particle names: iron-56, U-235, carbon-14 */ out.push([raw.trim(),v]); } return out; }
const free=(raw,v)=>(Number.isInteger(v)&&v>=1500&&v<=2100&&!raw.includes('.'))||(Number.isInteger(v)&&Math.abs(v)<=12&&!raw.includes('.'));
let fails=0; const say=s=>console.log(s);
// A
let litBad=0;
for(const blk of src.split(/\n\s*\n/)){ const fm=blk.match(/function (check[A-Za-z0-9]+)\(/); if(!fm) continue; const fn=fm[1], body=blk; const r=body.lastIndexOf('return '); if(r<0) continue; const ret=body.slice(r).replace(/\\'/g,'’'); const segs=ret.split("'").filter((_,i)=>i%2===1).join(' ¦ ');
  for(const [raw,v] of nums(segs)){ if(free(raw,v)) continue; const ok=(INPUTS[fn]||[]).some(x=>String(x)===raw||Math.abs(+x-v)<=1e-12*Math.abs(v)); if(!ok){ litBad++; say('  A '+fn+': typed number "'+raw+'" in printed text is not a declared input'); } } }
say('A · typed numbers in printed text: '+litBad+' undeclared'); fails+=litBad;
// pools of printed numbers
let pool=[]; const outputs={}; for(const [n,k] of L.CHECKS){ try{ outputs[k]=L[k](); pool.push(...nums(outputs[k])); }catch(e){ say('  check '+k+' FAILED: '+e.message); fails++; } }
try{ pool.push(...nums(L.checkCritic())); }catch(e){}
for(const v of Object.values(INPUTS)) for(const x of v) pool.push(...nums(String(x)));
function faultPool(){ if(!testp||!fs.existsSync(testp)) return []; const ts=fs.readFileSync(testp,'utf8'); const i=ts.indexOf('const faults=['), j=ts.indexOf('\n];',i); const N=L, U=require('/home/claude/mayhem/ukiyolib.js'); const F=eval(ts.slice(i+13,j+2)); const out=[]; for(const [nm,f] of F){ try{ f(); }catch(e){ out.push(...nums(e.message)); } } return out; }
(function(){ if(!testp||!fs.existsSync(testp)) return; const ts=fs.readFileSync(testp,'utf8'); const i=ts.indexOf('const faults=['), j=ts.indexOf('\n];',i); const body=ts.slice(i,j); const lines=body.split('\n').filter(l=>/^\s*\['/.test(l)); let bad=0; for(const l of lines){ if(!/N\.check[A-Za-z0-9]+\(|U\.checkEmergence\(/.test(l)){ bad++; say('  F planted fault calls no check: '+l.trim().slice(0,70)); } if(/throw Error\(/.test(l)){ bad++; say('  F planted fault throws by itself (a placeholder): '+l.trim().slice(0,70)); } } say('F · placeholder faults: '+bad); fails+=bad; })();
const FP=(function(){ if(!testp||!fs.existsSync(testp)) return {}; const ts=fs.readFileSync(testp,'utf8'); const i=ts.indexOf('const faults=['), j=ts.indexOf('\n];',i); const N=L, U=require('/home/claude/mayhem/ukiyolib.js'); const F=eval(ts.slice(i+13,j+2)); const src2=ts.slice(i,j); const out={}; for(const [nm,f] of F){ const m=(f.toString().match(/N\.(check[A-Za-z0-9]+)\(/)||[])[1]||'other'; try{ f(); }catch(e){ (out[m]=out[m]||[]).push(...nums(e.message)); } } return out; })();
const pagePool=k=>{ const P=[]; if(outputs[k]) P.push(...nums(outputs[k])); for(const x of (INPUTS[k]||[])) P.push(...nums(String(x))); P.push(...(FP[k]||[])); if(k==='checkAll'){ try{ P.push(...nums(L.checkCritic())); }catch(e){} for(const v of Object.values(FP)) P.push(...v); for(const kk of Object.keys(outputs)) P.push(...nums(outputs[kk])); } return P; };
// B
const pages=JSON.parse(fs.readFileSync(pagesp,'utf8')); let proseBad=0;
for(const p of pages){ for(const fld of (/checkAll/.test(p.check||'')?['eli5','grown','blurb']:['eli5','grown'])){ for(const [raw,v] of nums(p[fld]||'')){ if(free(raw,v)) continue; const kk=(p.check.match(/R\.(check[A-Za-z0-9]+)\(/)||[])[1], PL=pagePool(kk); const ok=PL.some(([,w])=>w!==0&&v!==0&&Math.sign(w)===Math.sign(v)&&Math.abs(Math.log(Math.abs(v/w)))<Math.log(1.15))||(v===0&&PL.some(([,w])=>w===0)); if(!ok){ proseBad++; say('  B page '+p.n+' '+fld+': "'+raw+'" matches no computed number'); } } } }
say('B · prose numbers with no computed match: '+proseBad); fails+=proseBad;
// C
if(outp&&!report){ const bl={}; for(const p of pages){ const k=(p.check.match(/R\.(check[A-Za-z0-9]+)\(/)||[])[1]; if(k&&k!=='checkAll'&&outputs[k]){ const s=outputs[k]; bl[p.n]=s[0].toUpperCase()+s.slice(1)+'.'; } else if(k==='checkAll'&&L.checkCritic){ const s=L.checkCritic(); bl[p.n]=s[0].toUpperCase()+s.slice(1)+'; then a blind colony is rejected, and the ledger of every shelf runs below.'; } } fs.writeFileSync(outp,JSON.stringify(bl,null,1)); say('C · '+Object.keys(bl).length+' blurbs written from the checks\' own printed text'); }
say(fails?'NUMGUARD: FAIL ('+fails+')':'NUMGUARD: PASS'); process.exit(report?0:(fails?1:0));
