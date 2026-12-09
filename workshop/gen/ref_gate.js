// fix 35.1: REFERENCE GATE. Run every drawing for three frames against a stub canvas before the generator writes anything.
// The syntax gate only parses; a name used but never defined (last turn: PK, TQ) parses fine and throws on the first frame.
// usage: node ref_gate.js draws.json LIB.js
const fs=require('fs'), path=require('path');
const pages=JSON.parse(fs.readFileSync(process.argv[2],'utf8')), R=require(path.resolve(process.argv[3])), U=require('/home/claude/mayhem/ukiyolib.js');
const grad={addColorStop(){}};
const METHODS=new Set('beginPath closePath moveTo lineTo arc arcTo ellipse rect fill stroke fillRect strokeRect clearRect fillText strokeText save restore translate rotate scale setTransform resetTransform transform drawImage clip quadraticCurveTo bezierCurveTo setLineDash putImageData roundRect'.split(' '));
const ctx=new Proxy({},{ get(o,k){ if(k in o) return o[k]; if(k==='measureText') return s=>({width:String(s).length*8});
  if(/^create(Radial|Linear|Conic)Gradient$/.test(k)) return ()=>grad; if(k==='createPattern') return ()=>({}); if(k==='getImageData') return (x,y,w,h)=>({data:new Uint8ClampedArray(4*Math.max(1,w*h))});
  if(k==='canvas') return {width:984,height:659}; if(k==='getLineDash') return ()=>[]; return METHODS.has(k)?()=>{}:undefined; },
  set(o,k,v){ o[k]=v; return true; } });
const win={ERIS_TLW:0}, doc={hidden:false,createElement:()=>({getContext:()=>ctx,width:0,height:0})};
// fix 36.1: take the page helpers from the TEMPLATE every run (op_page.tmpl), not from a copy of one built page
const TPL=process.env.REF_TEMPLATE||'/home/claude/mayhem/op_page.tmpl', T=fs.readFileSync(TPL,'utf8'), a=T.indexOf('const V3=');
if(a<0){ console.log('REFERENCE GATE: FAIL · the template '+TPL+' no longer defines V3; the drawings cannot be run'); process.exit(1); }
const b=T.indexOf('\n',T.indexOf('return v=>',a)); const PRE=T.slice(a,b+1);
let bad=0;
for(const p of pages){ try{
    const mk=new Function('R','U','window','document','rnd','thumb','performance',PRE+'\nreturn (function(){ '+p.draw+' }).call({f:0});');
    const frame=mk(R,U,win,doc,Math.random,false,{now:()=>0}); if(typeof frame!=='function') throw Error('drawing did not return a frame function');
    const ks={g:ctx,w:984,h:659,c:{width:984,height:659}}; for(let i=0;i<3;i++) frame(ks);
  }catch(e){ bad++; console.log('  REF '+p.slug+': '+e.constructor.name+': '+e.message.slice(0,90)); } }
console.log('REFERENCE GATE: '+(bad?'FAIL':'PASS')+' · '+pages.length+' drawings run for 3 frames, '+bad+' threw'); process.exit(bad?1:0);
