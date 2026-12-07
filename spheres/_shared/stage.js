/* stage.js · Mayhem shared presenter for "Fig. 1" (v0+63, 2026-12-05). ORNAMENT: presentation only, no numbers change.
   The figure draws into a hidden canvas exactly as before; this file then
   (1) keeps short fading trails, so moving points leave ribbons,
   (2) thickens every stroke by about two pixels (a min-filter for dark ink on light ground, a max-filter for light ink on dark),
   (3) shows the result as a plate tilted in 3D, swaying slowly, with a shadow and a bevel, over a deeper version of the page's own ground colour.
   The page's caption string is passed through untouched; self-checks never read these pixels. */
(function(){
  'use strict';
  const mk=(w,h)=>{ const c=document.createElement('canvas'); c.width=w; c.height=h; return c; };
  const hex=(r,g,b)=>'#'+[r,g,b].map(v=>Math.max(0,Math.min(255,Math.round(v))).toString(16).padStart(2,'0')).join('');
  function frame(ks,draw,opt){
    opt=opt||{}; const S=ks._stage||(ks._stage={}), c=ks.c, W=c.width, H=c.height; if(!W||!H) return draw(ks);
    const d=W/Math.max(1,ks.w);
    if(!S.off||S.off.width!==W||S.off.height!==H){ S.off=mk(W,H); S.og=S.off.getContext('2d'); S.op=mk(W,H); S.pg=S.op.getContext('2d',{willReadFrequently:true}); S.tr=mk(W,H); S.tg=S.tr.getContext('2d'); S.dl=mk(W,H); S.dg=S.dl.getContext('2d'); S.k={c:S.off,g:S.og,w:ks.w,h:ks.h}; S.fresh=true; S.dark=null; }
    S.k.w=ks.w; S.k.h=ks.h; S.og.setTransform(d,0,0,d,0,0); S.og.globalAlpha=1; S.og.globalCompositeOperation='source-over';
    const cap=draw(S.k);
    if(!S.under){ let cb=''; try{ const bi=getComputedStyle(c).backgroundImage||''; const m=/gradient/.test(bi)&&bi.match(/rgba?\([^)]+\)/); cb=m?m[0]:getComputedStyle(c).backgroundColor; }catch(e){} if(!cb||/rgba\(0, 0, 0, 0\)|transparent/.test(cb)){ try{ let el=c.parentElement; while(el){ const v=getComputedStyle(el).backgroundColor; if(v&&!/rgba\(0, 0, 0, 0\)|transparent/.test(v)){ cb=v; break; } el=el.parentElement; } }catch(e){} } S.under=cb||'#f3ead8'; }
    const pg=S.pg; pg.setTransform(1,0,0,1,0,0); pg.globalCompositeOperation='source-over'; pg.globalAlpha=1; pg.fillStyle=S.under; pg.fillRect(0,0,W,H); pg.drawImage(S.off,0,0);
    if(S.dark==null){ try{ const Ls=[], Cs=[]; for(let i=1;i<=5;i++) for(let j=1;j<=5;j++){ const q=pg.getImageData(Math.floor(W*i/6),Math.floor(H*j/6),1,1).data; Ls.push(q[0]*.3+q[1]*.59+q[2]*.11); Cs.push([q[0],q[1],q[2]]); }
        const o=Ls.map((v,i)=>[v,i]).sort((a,b)=>a[0]-b[0]); const m=o[12]; S.dark=m[0]<120; S.bg=Cs[m[1]]; }catch(e){ S.dark=false; S.bg=[230,220,200]; } }
    const tg=S.tg; tg.setTransform(1,0,0,1,0,0);
    if(S.fresh){ tg.globalCompositeOperation='source-over'; tg.globalAlpha=1; tg.drawImage(S.op,0,0); S.fresh=false; }
    else { tg.globalCompositeOperation='source-over'; tg.globalAlpha=opt.fade||0.12; tg.fillStyle=S.dark?'#000':'#fff'; tg.fillRect(0,0,W,H); tg.globalAlpha=1; tg.globalCompositeOperation=S.dark?'lighten':'darken'; tg.drawImage(S.op,0,0); }
    const dg=S.dg; dg.setTransform(1,0,0,1,0,0); dg.globalCompositeOperation='source-over'; dg.globalAlpha=1; dg.drawImage(S.tr,0,0); dg.globalCompositeOperation=S.dark?'lighten':'darken';
    const sh=Math.max(1,1.2*d); for(const [x,y] of [[sh,0],[-sh,0],[0,sh],[0,-sh]]) dg.drawImage(S.tr,x,y);
    const g=ks.g, t=performance.now()/1000, b=S.bg; g.save(); g.setTransform(1,0,0,1,0,0); g.globalAlpha=1; g.globalCompositeOperation='source-over';
    const deep=S.dark?[b[0]*0.55,b[1]*0.55,b[2]*0.55]:[b[0]*0.78,b[1]*0.74,b[2]*0.72], lite=S.dark?[b[0]*1.4+20,b[1]*1.4+20,b[2]*1.4+30]:[Math.min(255,b[0]*1.05+8),Math.min(255,b[1]*1.05+8),Math.min(255,b[2]*1.03+6)];
    const gr=g.createRadialGradient(W*0.5,H*0.38,10,W*0.5,H*0.5,W*0.75); gr.addColorStop(0,hex(...lite)); gr.addColorStop(1,hex(...deep)); g.fillStyle=gr; g.fillRect(0,0,W,H);
    g.globalAlpha=0.16; g.strokeStyle=S.dark?'#ffffff':'#3a2a1a'; g.lineWidth=d;
    const hz=H*0.86; for(let i=-12;i<=12;i++){ g.beginPath(); g.moveTo(W/2+i*W*0.02,hz-H*0.05); g.lineTo(W/2+i*W*0.12,H); g.stroke(); } for(let j=0;j<6;j++){ const y=hz-H*0.05+Math.pow(j/6,1.8)*(H-hz+H*0.05); g.beginPath(); g.moveTo(0,y); g.lineTo(W,y); g.stroke(); }
    g.globalAlpha=1;
    const yaw=(opt.sway==null?0.12:opt.sway)*Math.sin(t*0.23), pitch=0.05*Math.sin(t*0.17), PW=W*0.95, PH=H*0.9, cx=W/2, cy=H*0.48, D=PW*2.2, N=48;
    const col=[]; for(let i=0;i<=N;i++){ const u=i/N-0.5, x=u*PW*Math.cos(yaw), z=u*PW*Math.sin(yaw), f=D/(D+z); col.push({x:cx+x*f, f}); }
    g.globalAlpha=0.35; g.fillStyle='#000'; g.beginPath(); g.moveTo(col[0].x+W*0.012,cy+PH*col[0].f/2+H*0.03); g.lineTo(col[N].x+W*0.012,cy+PH*col[N].f/2+H*0.03); g.lineTo(col[N].x+W*0.03,cy+PH*col[N].f/2+H*0.05); g.lineTo(col[0].x+W*0.03,cy+PH*col[0].f/2+H*0.05); g.closePath(); g.fill(); g.globalAlpha=1;
    for(let i=0;i<N;i++){ const a=col[i], bb=col[i+1], f=(a.f+bb.f)/2, h=PH*f*(1+pitch*(i/N-0.5)); g.drawImage(S.dl, i*W/N, 0, W/N+1, H, a.x, cy-h/2, bb.x-a.x+0.6, h); }
    const tl=[col[0].x,cy-PH*col[0].f/2], tr=[col[N].x,cy-PH*col[N].f/2], br=[col[N].x,cy+PH*col[N].f/2], bl=[col[0].x,cy+PH*col[0].f/2];
    g.lineWidth=3*d; g.strokeStyle=S.dark?'rgba(255,255,255,.55)':'rgba(255,255,255,.75)'; g.beginPath(); g.moveTo(...bl); g.lineTo(...tl); g.lineTo(...tr); g.stroke();
    g.strokeStyle='rgba(0,0,0,.45)'; g.beginPath(); g.moveTo(...tr); g.lineTo(...br); g.lineTo(...bl); g.stroke();
    g.restore(); return cap; }
  window.STAGE={frame,version:'v0+63'};
})();
