// v0+5 on a fake canvas: 2,000 frames, v0's petals still drawn every frame, no NaN, populations bounded, pairs appear.
const fs=require('fs'),vm=require('vm');const src=fs.readFileSync('/home/claude/build/chk/p8.js','utf8');
let nan=0,calls=0;const grad={addColorStop(){}};
const fxg=new Proxy({},{get(t,k){if(k in t)return t[k];if(/^create/.test(k))return()=>grad;return(...a)=>{calls++;if(a.some(x=>typeof x==='number'&&!Number.isFinite(x)))nan++;};},set(t,k,v){t[k]=v;return true;}});
let now=0,petals=0,maxF=0,pairsSeen=0;const ctx={fxg,Math,innerWidth:1400,innerHeight:900,performance:{now:()=>now},document:{querySelector:()=>null},window:{},
 L:{roomW:1040,RH:900,s:1.2,floorY:620},drawPetals(){petals++;}};
vm.createContext(ctx);vm.runInContext('var L=this.L;'+src.replace("'use strict';",''),ctx);
for(let i=0;i<2000;i++){now+=16;ctx.drawPetals(now,.016);const B=ctx.window.ARCADE_BUBBLES;maxF=Math.max(maxF,B.foam.length);if(B.foam.length)pairsSeen++;}
const B=ctx.window.ARCADE_BUBBLES;console.log('frames 2000 | v0 petals drawn',petals,'| drifters',B.drift.length,'| max foam pairs',maxF,'| frames with pairs',pairsSeen,'| NaN',nan,'| calls',calls);
