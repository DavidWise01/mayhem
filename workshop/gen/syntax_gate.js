// fix 31.1: parse every page's drawing code BEFORE the generator writes anything.
const pages=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8')); let bad=0;
for(const p of pages){ try{ new Function(p.draw); }catch(e){ bad++; console.log('  SYNTAX '+p.slug+': '+e.message); } }
console.log('SYNTAX GATE: '+(bad?'FAIL':'PASS')+' · '+pages.length+' drawings parsed, '+bad+' broken'); process.exit(bad?1:0);
