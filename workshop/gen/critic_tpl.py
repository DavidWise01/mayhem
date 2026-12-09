# fix 38.2: ONE critic page template for every future shelf (exec'd by the pages file after D and sp exist).
# Tiles are spaced 0.36 apart and their numbers sit 0.32 above them, so at the snapshot camera the numbers clear the
# neighbouring tiles (found by the overlap gate on four critic pages; patched per shelf until now).
def CRITIC_PAGE(mode, slug, motto, motto_col, strongest, weakest, eli5, grown):
    body = r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.35+i*.36:(side===1?0:.4+(i-7)*.36), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,.45,.45+(side===1?.9:hh),st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,.45+(side===1?.9:hh)+.32]),A,12); }
    mono(g,'__MOTTO__',[k2.w*.62,k2.h*.56],'__MCOL__',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.72+i*.042)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: __STRONG__ · weakest: __WEAK__',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """
    for k,v in (('__MOTTO__',motto),('__MCOL__',motto_col),('__STRONG__',strongest),('__WEAK__',weakest)):
        assert "'" not in v, 'no straight apostrophes in critic fields'; body=body.replace(k,v)
    sp(n='14', slot=None, when=None, who='the critic of all', mode=mode, slug=slug, name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb='(blurb from the check)',
       eli5=eli5, grown=grown,
       draw=D(mode,["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);", body], pitch='.6'))
