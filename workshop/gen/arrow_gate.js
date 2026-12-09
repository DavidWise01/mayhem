// fix 30.1: ARROW(g,cam,p,v,...) takes a DIRECTION v. Flag a call whose direction is written as an end point:
// a component that starts with the start point's own component plus something (p[0]+..., or x+... when p is [x,...]),
// or a direction identical to the start point.
const fs=require('fs'); const pages=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const args=(s,i)=>{ const out=[]; let d=0,cur=''; for(;i<s.length;i++){ const ch=s[i]; if('([{'.includes(ch)){ d++; cur+=ch; } else if(')]}'.includes(ch)){ if(d===0){ out.push(cur.trim()); return out; } d--; cur+=ch; } else if(ch===','&&d===0){ out.push(cur.trim()); cur=''; } else cur+=ch; } return out; };
const comps=a=>a.startsWith('[')&&a.endsWith(']')?args(a.slice(1),0):null;
let bad=0,n=0;
for(const pg of pages){ const s=pg.draw||''; let k=-1; while((k=s.indexOf('ARROW(g,cam,',k+1))>=0){ n++; const a=args(s,k+12); const P=a[0], V=a[1]; if(!V) continue; const pc=comps(P), vc=comps(V); let why=null;
    if(vc){ vc.forEach((c,i)=>{ const pi=pc?pc[i]:P+'['+i+']'; if(!why&&pi&&pi!=='0'&&(c.replace(/\s/g,'').startsWith(pi.replace(/\s/g,'')+'+')||c.replace(/\s/g,'').startsWith(pi.replace(/\s/g,'')+'-'))) why='direction component '+i+' starts with the start point ('+pi+'±…)'; });
      if(!why&&pc&&vc.join()===pc.join()) why='direction equals the start point';
      if(!why&&pc) vc.forEach((c,i)=>{ const pi=(pc[i]||'').replace(/\s/g,''); if(!why&&pi&&!/^[-+]?0*\.?0*$/.test(pi)&&/[A-Za-z_]/.test(pi)&&c.replace(/\s/g,'')===pi) why='direction component '+i+' repeats the start point ('+pi+')'; }); if(!why&&/^p\[0\]\+/.test(vc[0]||'')) why='direction starts p[0]+'; }
    if(why){ bad++; console.log('  ARROW '+pg.slug+': '+why+' · '+s.slice(k,k+110)); } } }
console.log('ARROW GATE: '+(bad?'FAIL':'PASS')+' · '+n+' calls, '+bad+' written as end points'); process.exit(bad?1:0);
