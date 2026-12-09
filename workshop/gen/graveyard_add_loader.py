import re
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-lazy"' not in s
block="""<!-- ===================================================================================================
     v0+37 · 2026-12-05 · THE LOADER (appended; nothing above edited). Debt carried since v0+31, paid.
     Every block above builds a live thumbnail (an iframe running a whole page) for each of its cards: 300+ pages running at once.
     This script, placed last, runs after every block has made its cards; it keeps each thumbnail's address, blanks those off-screen,
     and restores each one when it scrolls within 300 px of view (IntersectionObserver), watching for cards added later (MutationObserver).
     window.ERIS_LOADER reports {total, live}. Nothing is removed: scroll and every thumbnail comes back.
     =================================================================================================== -->
<script id="eris-lazy">
(function(){ if(!('IntersectionObserver' in window)) return; const seen=new WeakSet(); const st={total:0,live:0};
  const io=new IntersectionObserver(es=>{ for(const e of es){ const f=e.target; if(e.isIntersecting){ if(f.dataset.lzsrc&&f.getAttribute('src')!==f.dataset.lzsrc) f.setAttribute('src',f.dataset.lzsrc); } else { const s=f.getAttribute('src'); if(s&&s!=='about:blank'){ f.dataset.lzsrc=s; f.setAttribute('src','about:blank'); } } } st.live=[...document.querySelectorAll('a.s iframe')].filter(f=>f.getAttribute('src')&&f.getAttribute('src')!=='about:blank').length; },{rootMargin:'300px 0px'});
  const scan=()=>{ for(const f of document.querySelectorAll('a.s iframe')){ if(seen.has(f)) continue; seen.add(f); st.total++; io.observe(f); } };
  scan(); new MutationObserver(scan).observe(document.body,{childList:true,subtree:true}); window.ERIS_LOADER=st; })();
</script>
"""
k=s.rindex('</body>'); s=s[:k]+block+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('loader appended')
