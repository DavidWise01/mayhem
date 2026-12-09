// retro_trace.js — v0+83: automatic number trace for a sealed shelf (no hand classification).
// For each page: every number in its blurb, ELI5 and long text is put in one bin:
//  own      printed by the page's own check, to the digits shown (rounding allowed only to fewer digits)   (counted, not listed)
// No tolerance bands: an earlier 15% version matched coincidences (1.06 GHz to 1.022 MeV) and was dropped.
//  shelf    printed, to the digits shown, by another check or a planted fault on the shelf (listed, with where)
//  none     not computed anywhere on the shelf: an input, parameter, name, or unchecked (listed for a human)
// plus every number typed into the check's own printed text (the pre-gate habit), listed as 'typed-in-check'.
// Each listed number must also appear in the deployed page's HTML, or it is dropped and counted as a source mismatch.
// Usage: node retro_trace.js lib.js pages.json tests.js sphereDir out.json
const fs=require('fs'), path=require('path');
const [libp,pagesp,testp,dir,outp]=process.argv.slice(2);
const L=require(path.resolve(libp)), src=fs.readFileSync(libp,'utf8');
const SUP={'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁻':'-'};
function nums(t){ const out=[]; t=String(t).replace(/−/g,'-'); const rx=/(\d+(?:,\d{3})*(?:\.\d+)?)(?:\s*[×x]\s*10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)|e([+-]?\d+))?|10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)/g; let m;
  while((m=rx.exec(t))){ let v; const raw=m[0].trim(); if(m[4]) v=Math.pow(10,+m[4].split('').map(c=>SUP[c]).join('')); else { v=parseFloat(m[1].replace(/,/g,'')); const ex=m[2]?+m[2].split('').map(c=>SUP[c]).join(''):(m[3]?+m[3]:0); v*=Math.pow(10,ex); }
    const pre=t[m.index-1]||''; if(/[A-Za-z_]/.test(pre)&&!m[2]&&!m[4]) continue; out.push([raw,v,m[1]||'1']); } return out; }
const free=(raw,v)=>Number.isInteger(v)&&!raw.includes('.')&&((v>=1500&&v<=2100)||Math.abs(v)<=12);
const sf=mant=>mant.includes('.')?(mant.replace('.','').replace(/^0+/,'').length||1):(mant.replace(/,/g,'').replace(/0+$/,'').length||1);
const strict=(v,mant,w)=>{ if(!isFinite(w)||w===0) return v===0&&w===0; const k=sf(mant); return Math.abs(+Math.abs(w).toPrecision(k)-Math.abs(v))<=Math.abs(v)*1e-9&&Math.sign(w)===Math.sign(v); };
const near=(v,w)=>w!==0&&v!==0&&Math.sign(w)===Math.sign(v)&&Math.abs(Math.log(Math.abs(v/w)))<Math.log(1.15);
const outputs={}; for(const [n,k] of L.CHECKS){ try{ outputs[k]=L[k](); }catch(e){ outputs[k]=''; } } let crit=''; try{ crit=L.checkCritic?L.checkCritic():''; }catch(e){}
const FP={}; if(fs.existsSync(testp)){ const ts=fs.readFileSync(testp,'utf8'); const i=ts.indexOf('const faults=['), j=ts.indexOf('\n];',i); if(i>=0&&j>0){ const N=L, U=require('/home/claude/mayhem/ukiyolib.js'); let F=[]; try{ F=eval(ts.slice(i+13,j+2)); }catch(e){} for(const [nm,f] of F){ const k=(f.toString().match(/N\.(check[A-Za-z]+)\(/)||[])[1]||'other'; try{ f(); }catch(e){ (FP[k]=FP[k]||[]).push(...nums(e.message).map(x=>[x[1],k])); } } } }
// typed literals in each check's printed text
const typedIn={}; for(const blk of src.split(/\n\s*\n/)){ const fm=blk.match(/function (check[A-Za-z]+)\(/); if(!fm) continue; const r=blk.lastIndexOf('return '); if(r<0) continue; const segs=blk.slice(r).replace(/\\'/g,'’').split("'").filter((_,i)=>i%2===1).join(' ¦ '); typedIn[fm[1]]=nums(segs).filter(([raw,v])=>!free(raw,v)).map(x=>x[0]); }
const pages=JSON.parse(fs.readFileSync(pagesp,'utf8')), meta=JSON.parse(fs.readFileSync(path.join(dir,'..','..','..',path.basename(dir)+'.json'),'utf8').replace(/^﻿/,'') || '[]');
const res={}; let tot={own:0,shelf:0,none:0,typed:0,mismatch:0};
for(const p of pages){ const k=(String(p.check||'').match(/R\.(check[A-Za-z]+)\(/)||[])[1]; const ent=meta.find(e=>e.n===p.n); if(!ent) continue; const slug=ent.slug, html=fs.readFileSync(path.join(dir,slug+'.html'),'utf8');
  const own=k==='checkAll'?nums(crit):nums(outputs[k]||''); const items=[]; const seen=new Set(); let ownN=0;
  for(const fld of ['blurb','eli5','grown']){ for(const [raw,v,mant] of nums(p[fld]||'')){ if(free(raw,v)) continue; const key=fld+raw; if(seen.has(key)) continue; seen.add(key);
      if(!html.includes(raw)){ tot.mismatch++; continue; }
      if(own.some(([,w])=>strict(v,mant,w))){ tot.own++; ownN++; continue; }
      let hit=null;
      { const m=(FP[k]||[]).find(([w])=>strict(v,mant,w)); if(m) hit=['this page\'s own planted fault',m[0]]; }
      if(!hit) for(const [kk,o] of Object.entries(outputs)){ if(kk===k) continue; const m=nums(o).find(([,w])=>strict(v,mant,w)); if(m){ hit=['check '+(L.CHECKS.find(c=>c[1]===kk)||['?'])[0],m[1]]; break; } }
      if(!hit) for(const [kk,arr] of Object.entries(FP)){ if(kk===k) continue; const m=arr.find(([w])=>strict(v,mant,w)); if(m){ hit=['a planted fault on '+kk,m[0]]; break; } }
      if(hit){ if(sf(mant)<=2) hit[0]+=' (weak: only '+sf(mant)+' figure'+(sf(mant)>1?'s':'')+')'; tot.shelf++; items.push({typed:raw,where:fld,bin:'shelf',computed:+(+hit[1]).toPrecision(5),from:hit[0]}); continue; }
      tot.none++; items.push({typed:raw,where:fld,bin:'none'}); } }
  for(const raw of (typedIn[k]||[])){ if(!html.includes(raw)) continue; tot.typed++; items.push({typed:raw,where:'check text',bin:'typed-in-check'}); }
  res[slug]={n:p.n,own:ownN,items}; }
fs.writeFileSync(outp,JSON.stringify({stamp:'v0+83 · 2026-12-08',method:'retro_trace.js (automatic)',totals:tot,pages:res},null,1));
console.log(path.basename(dir)+': '+JSON.stringify(tot));
