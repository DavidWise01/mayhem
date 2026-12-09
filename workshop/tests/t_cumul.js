const fs=require('fs'), U=require('/home/claude/mayhem/ukiyolib.js');
const libs=fs.readdirSync('/home/claude/mayhem').filter(f=>/lib\.js$/.test(f));
let tot=0, ok=0, bad=[], T0=Date.now(), per={};
for(const f of libs){ let L; try{ L=require('/home/claude/mayhem/'+f); }catch(e){ console.log('LOAD FAIL',f,e.message); continue; } if(!L||typeof L!=='object'){ console.log('no export',f); continue; }
  const ks=Object.keys(L).filter(k=>/^check/.test(k)&&typeof L[k]==='function'&&!/^check(All|Emergence)$/.test(k)); let t=Date.now(), o=0;
  for(const k of ks){ tot++; try{ const r=L[k](); if(r&&typeof r.then==='function'){ bad.push(f+':'+k+' async'); continue; } ok++; o++; }catch(e){ bad.push(f+':'+k+' → '+String(e.message).slice(0,60)); } }
  per[f]=[ks.length,o,Date.now()-t]; }
console.log(JSON.stringify(per)); console.log('total',tot,'ok',ok,'ms',Date.now()-T0); console.log(bad.join('\n'));
const tf=fs.readdirSync('/home/claude/tests').filter(f=>/^t_.*\.js$/.test(f)); for(const f of tf){ const s=fs.readFileSync('/home/claude/tests/'+f,'utf8'); if(s.includes('const faults=[')){ const lib=(s.match(/require\('\/home\/claude\/mayhem\/(\w+lib)\.js'\)/)||[])[1]; console.log('faults:',f,lib); } }
