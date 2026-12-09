// lint.js — pipeline guard (v0+80). Two checks the earlier batches only got by hand:
//  1. every <script> in every page of a sphere directory must parse (catches an apostrophe ending a JS string);
//  2. every lib's return strings are scanned for hard-coded comparisons ("a 400th of", "a ten-thousandth",
//     "300 times", "eight million times") — each one is listed with its line so it can be checked against
//     the number the same check computes. Usage: node lint.js <lib.js> [sphereDir]   (exit 1 on any parse error)
const fs=require('fs'), path=require('path');
const [lib, dir]=process.argv.slice(2); let bad=0;
if(lib){ try{ require(path.resolve(lib)); console.log('lib parses: '+lib); }catch(e){ bad++; console.log('LIB PARSE ERROR '+lib+': '+e.message); }
  const src=fs.readFileSync(lib,'utf8').split('\n'), RX=/\b(a|an|about an?)\s+(\d[\d,.]*\s*)?(hundredth|thousandth|millionth|billionth|\d+(st|nd|rd|th))\b|\b(ten|hundred|thousand|million|billion|half)-(thousandth|millionth|billionth)\b|\b(\d[\d,.]*|two|three|four|five|six|seven|eight|nine|ten|twenty|thirty|forty|fifty|hundred|thousand|million|billion)( million| billion| thousand)? times\b/gi;
  let n=0; src.forEach((L,i)=>{ if(!/return |\['(LIT|AMBER)'/.test(L)) return; const m=L.match(RX); if(m) for(const x of m){ n++; console.log('  compare L'+(i+1)+': "'+x+'"'); } });
  console.log('  '+n+' hard-coded comparison(s) to check by hand'); }
if(dir){ const files=fs.readdirSync(dir).filter(f=>f.endsWith('.html')); let ok=0;
  for(const f of files){ const s=fs.readFileSync(path.join(dir,f),'utf8'); for(const m of s.matchAll(/<script>([\s\S]*?)<\/script>/g)){ try{ new Function(m[1]); ok++; }catch(e){ bad++; console.log('PAGE SCRIPT ERROR '+f+': '+e.message); } } }
  console.log('pages: '+files.length+', scripts parsed: '+ok); }
process.exit(bad?1:0);
