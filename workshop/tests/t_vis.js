// v0+5 then v0+7 together: on-screen count right after load, coat drawn over every live bubble,
// v0+5 still running underneath (it keeps its own arrays), and the fence swallows a thrown decoration.
const fs=require('fs'),vm=require('vm');const v5=fs.readFileSync('/home/claude/build/chk/p8.js','utf8'),v7=fs.readFileSync('/home/claude/build/chk/p10.js','utf8');
let arcs=0,fed=[];const grad={addColorStop(){}};const fxg=new Proxy({},{get(t,k){if(k in t)return t[k];if(/^create/.test(k))return()=>grad;return(...a)=>{if(k==='arc')arcs++;};},set(t,k,v){t[k]=v;return true;}});
let now=0,walls=0,boom=false;const ctx={fxg,Math,innerWidth:1400,innerHeight:900,performance:{now:()=>now},document:{querySelector:()=>null},window:{},feed:(w,t)=>fed.push(t),
 L:{roomW:1040,RH:900,s:1.2,floorY:620},drawPetals(){},drawWall(){walls++; if(boom) throw new Error('test fault');}};
vm.createContext(ctx);vm.runInContext('var L=this.L;'+v5.replace("'use strict';",''),ctx);vm.runInContext(v7.replace("'use strict';",''),ctx);
const B=ctx.window.ARCADE_BUBBLES, on=()=>B.drift.filter(b=>b.y>0&&b.y<900&&b.pop<0).length;
now+=16; ctx.drawPetals(now,.016); console.log('first frame: on screen',on(),'of',B.drift.length,'| lifted',ctx.window.ARCADE_VISIBLE.lifted());
let a0=arcs; for(let i=0;i<60;i++){now+=16;ctx.drawPetals(now,.016);} console.log('arcs per frame (v0+5 + coat):',((arcs-a0)/60).toFixed(0),'| on screen after 1 s:',on());
boom=true; let threw=false; try{ ctx.drawWall(now); ctx.drawWall(now); }catch(e){threw=true;} console.log('decoration fault escapes the fence:',threw,'| reported once:',fed.length===1, '|', (fed[0]||'').slice(0,60));
