// Runs the appended neon block against a fake canvas and fake room: must draw every tube, never throw, no NaN.
const fs=require('fs'),vm=require('vm');const src=fs.readFileSync('/home/claude/build/chk/p4.js','utf8');
let calls=0,nan=0;const grad={addColorStop(){}};
const g=new Proxy({},{get(t,k){if(k in t)return t[k];if(/^create/.test(k))return()=>grad;if(k==='measureText')return()=>({width:80});return(...a)=>{calls++;if(a.some(x=>typeof x==='number'&&!Number.isFinite(x)))nan++;};},set(t,k,v){t[k]=v;return true;}});
let v0calls=0;const eli={appendChild(p){eli.p=p;}};
const ctx={g,Math,performance:{now:()=>0},document:{querySelector:()=>eli,createElement:()=>({})},
 L:{tv:{x:400,y:62,w:520,h:470},win:{x:120,y:70,w:150,h:240},s:1.2,floorY:620,roomW:1400,standTop:540,standH:60,shelf:{x0:980,x1:1300,y:110},spots:{left:{x:330,y:800},right:{x:990,y:800}}},
 drawWall(){v0calls++;}};
vm.createContext(ctx);vm.runInContext('var L=this.L,g=this.g;'+src.replace("'use strict';",''),ctx);
for(let t=0;t<20000;t+=16)ctx.drawWall(t);
console.log('frames',1250,'v0 wall still called',v0calls,'canvas calls',calls,'NaN',nan,'ELI5 paragraph added',!!eli.p);
