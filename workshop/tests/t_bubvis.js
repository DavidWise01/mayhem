// How many v0+5 drifters are actually ON SCREEN in the first seconds after the page loads?
const fs=require('fs'),vm=require('vm');const src=fs.readFileSync('/home/claude/build/chk/p8.js','utf8');
const grad={addColorStop(){}};const fxg=new Proxy({},{get(t,k){if(k in t)return t[k];if(/^create/.test(k))return()=>grad;return()=>{};},set(t,k,v){t[k]=v;return true;}});
let now=0;const ctx={fxg,Math,innerWidth:1400,innerHeight:900,performance:{now:()=>now},document:{querySelector:()=>null},window:{},L:{roomW:1040,RH:900,s:1.2,floorY:620},drawPetals(){}};
vm.createContext(ctx);vm.runInContext('var L=this.L;'+src.replace("'use strict';",''),ctx);
const B=()=>ctx.window.ARCADE_BUBBLES.drift, on=()=>B().filter(b=>b.y>0&&b.y<900&&b.pop<0).length;
for(const sec of [0.1,1,5,10,20,30]){ while(now<sec*1000){now+=16;ctx.drawPetals(now,.016);} console.log(`t=${sec}s  on screen: ${on()} of ${B().length}`); }
console.log('rim stroke width for a typical r=8px bubble:',Math.max(.6,8*.06).toFixed(2),'px; body alpha .10 white on a bone-white room');
