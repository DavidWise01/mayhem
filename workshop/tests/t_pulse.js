// v0+6 on a fake canvas: silence -> no reactive light; a bass beat -> orange up and a BEAT; high notes -> purple;
// journal events classified; muted -> fades out; v0's jot and v0+1's wall still called every time.
const fs=require('fs'),vm=require('vm');const src=fs.readFileSync('/home/claude/build/chk/p9.js','utf8');
let strokes=0,nan=0;const grad={addColorStop(){}};
const g=new Proxy({},{get(t,k){if(k in t)return t[k];if(/^create/.test(k))return()=>grad;return(...a)=>{if(k==='stroke')strokes++;if(a.some(x=>typeof x==='number'&&!Number.isFinite(x)))nan++;};},set(t,k,v){t[k]=v;return true;}});
let now=0,walls=0,jots=0;const css={};const spec=new Float32Array(28);
const ctx={g,spec,Math,performance:{now:()=>now},VOL:{muted:false,v:70},G:{nes:{},paused:false,rms:.1},
 document:{getElementById:()=>({style:{setProperty:(k,v)=>css[k]=v}}),querySelector:()=>null},window:{},
 L:{tv:{x:400,y:62,w:520,h:470},win:{x:120,y:70,w:150,h:240},s:1.2,floorY:620,roomW:1400,RH:900,cx:660,standTop:540,standH:60,shelf:{x0:980,x1:1300,y:110},spots:{left:{x:330,y:800},right:{x:990,y:800}}},
 drawWall(){walls++;},jot(){jots++;}};
vm.createContext(ctx);vm.runInContext('var L=this.L,g=this.g,spec=this.spec,VOL=this.VOL,G=this.G;'+src.replace("'use strict';",''),ctx);
const run=(n)=>{let s0=strokes;for(let i=0;i<n;i++){now+=16;ctx.drawWall(now);}return strokes-s0;};
spec.fill(0); ctx.G.rms=0; const quiet=run(60);
console.log('silence: reactive strokes',quiet,'| --nb',css['--nb'],'--nt',css['--nt']);
ctx.G.rms=.2; spec.fill(.05); run(60); for(let i=0;i<7;i++) spec[i]=.8; run(3); const S=ctx.window.ARCADE_PULSE.st;
console.log('bass jump: bass',S.bass.toFixed(2),'beat',S.beat.toFixed(2),'| --nb',css['--nb']);
for(let i=0;i<7;i++) spec[i]=.05; for(let i=12;i<28;i++) spec[i]=.6; run(20); console.log('high notes: treb',S.treb.toFixed(2),'| --nt',css['--nt']);
const kinds=['Osmo took a hit.','Sprite: Down he goes!','Osmo: Lost a life.','Sprite: New screen!','Osmo learned: when $00E0=7...','Round 2 to Sprite, 30 to 12. Sprite\'s run carries on.','Rewound to the starting line'].map(t=>ctx.window.ARCADE_PULSE.hit(t));
console.log('events ->',JSON.stringify(kinds));
ctx.jot('saw','Sprite: Down he goes!'); console.log('after knockdown: white burst',S.flash.w.toFixed(2),'| v0 jot still called',jots);
ctx.VOL.muted=true; spec.fill(0); run(120); console.log('muted: bass',S.bass.toFixed(3),'treb',S.treb.toFixed(3),'flash',S.flash.w.toFixed(2),'| v0+1 wall called every frame',walls===now/16,'| NaN',nan);
// headroom: typical steady music must not pin the lights; a beat must lift them clearly above steady
{ ctx.VOL.muted=false; ctx.G.rms=.2; const lvl=()=>+css['--nb'];
  spec.fill(.35); for(let i=12;i<28;i++) spec[i]=.3; run(120); const steady=lvl(), steadyT=+css['--nt'];
  for(let i=0;i<7;i++) spec[i]=.85; run(2); const kick=lvl();
  console.log('steady music --nb',steady.toFixed(2),'--nt',steadyT.toFixed(2),'| on a beat --nb',kick.toFixed(2),'| headroom ok',steady<.6&&kick-steady>.3); }
