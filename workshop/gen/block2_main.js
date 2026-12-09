// ---- THE ATLAS: families, search, surprise, new spheres. Runs after the first block.
(function(){
  'use strict';
  if(/[?&]thumb=1/.test(location.search)) return;
  const NEW=__NEW_SPHERES__;                                   // filled at build time from new_spheres.json
  const FAM=[
    {id:'stewards', name:"ERIS's own", c:'#ffd66a', cats:['Stewards+','Spheres','Mayhem classics','Classics','Primers','Osmosis','Dave’s corpus']},
    {id:'sciences', name:'Sciences & games', c:'#9dff3a', cats:['Mathematics','Physics','Astronomy','Chemistry','Biology','Algorithms','Games','Cryptography','History of computing','Music','Architecture & myth']},
    {id:'threed', name:'3D series', c:'#00f0ff', cats:null},                                  // every category ending in "3D"
    {id:'art', name:'Art series', c:'#ff2bd6', cats:['Noir','Band','Powder','Random','Qubit','Hidef','Atelier','Hundred','Civ','Cast','Diatom']},
    {id:'courts', name:'Small courts', c:'#b48cff', cats:['Switch','Wade','Rounds','Globes','Pins','Yards','Salon','Stacks','Heralds','Notaries','Tellers','Clerks','Gods','Orbs','Measures','Elsewhere']},
    {id:'other', name:'Everything else', c:'#ffb300', cats:[]}];
  const label={'Stewards+':"Stewards' new spheres",'Hidef':'Hi-Def'};
  const famOf=cat=>{ for(const f of FAM){ if(f.cats===null){ if(/3D$/.test(cat)) return f; } else if(f.cats.includes(cat)) return f; } return FAM[FAM.length-1]; };
  const ul=document.querySelector('ul.grid'); if(!ul) return;

  // ---- the new spheres become cards (same markup as v0's), marked NEW
  const ORIGINAL=1897;
  for(const s of NEW){ const li=document.createElement('li'); li.className='card new'; li.dataset.cat='Stewards+'; li.dataset.added='1';
    li.innerHTML='<a href="'+s.path+'"><div class="th"><iframe data-src="'+s.path+'?thumb=1" loading="lazy" tabindex="-1" title="'+s.name.replace(/"/g,'')+' live preview"></iframe></div><b></b></a><br><small><span class="t LIT">LIT</span> steward '+s.n+' · '+s.steward.replace(/[<&]/g,'')+'<br></small>';
    li.querySelector('b').textContent=s.name; li.querySelector('small').append(s.blurb); ul.prepend(li); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const f=e.target; if(e.isIntersecting){ if(!f.getAttribute('src')||f.getAttribute('src')==='about:blank') f.src=f.dataset.src; } else if(f.getAttribute('src')&&f.getAttribute('src')!=='about:blank') f.src='about:blank'; }),{rootMargin:'100px'});
  ul.querySelectorAll('li.card.new iframe[data-src]').forEach(f=>io.observe(f));
  // v0's count stays honest: originals must still be 1,897 and the added cards must be exactly the list above
  if(typeof check==='function'){ const v0check=check; window.check=check=function(){ const all=document.querySelectorAll('li.card').length, added=document.querySelectorAll('li.card[data-added]').length;
      if(all-added!==ORIGINAL) throw Error('original spheres '+(all-added)); if(added!==NEW.length) throw Error('new spheres '+added+' of '+NEW.length);
      return '1 keeper, 8 stewards, '+ORIGINAL+' original sphere previews + '+added+' new ones counted'; }; void v0check; }

  // ---- group the cards: family order, then v0's category order, under a heading per family
  const cards=[...ul.querySelectorAll('li.card')], catOrder=[...new Set(['Stewards+',...[...document.querySelectorAll('#chips button')].map(b=>b.dataset.c)])];
  const byFam=new Map(FAM.map(f=>[f,[]]));
  for(const li of cards){ const cat=li.dataset.cat.replace(/&amp;/g,'&'); const f=famOf(cat); li.style.setProperty('--fc',f.c); byFam.get(f).push(li); }
  const heads=new Map();
  for(const f of FAM){ const list=byFam.get(f); if(!list.length) continue; list.sort((a,b)=>catOrder.indexOf(a.dataset.cat)-catOrder.indexOf(b.dataset.cat));
    const h=document.createElement('li'); h.className='famhead'; h.style.setProperty('--fc',f.c); h.innerHTML=f.name+' <small></small>'; h.querySelector('small').textContent='· '+list.length+' spheres'; heads.set(f,h);
    ul.appendChild(h); for(const li of list) ul.appendChild(li); }

  // ---- the atlas panel: search, surprise, all, and one row per family
  const at=document.createElement('section'); at.id='atlas'; at.setAttribute('aria-label','Browse Mayhem by family');
  at.innerHTML='<div class="bar"><input type="search" placeholder="search '+(cards.length)+' spheres by name…" aria-label="search spheres"><button data-act="all" class="on">All ('+cards.length+')</button><button data-act="surprise" style="--fc:#ffd66a">✦ surprise me</button></div>';
  for(const f of FAM){ const list=byFam.get(f); if(!list.length) continue; const cats=[...new Set(list.map(li=>li.dataset.cat))];
    const row=document.createElement('div'); row.className='fam'; row.style.setProperty('--fc',f.c);
    row.innerHTML='<b><button data-fam="'+f.id+'" style="--fc:'+f.c+'">'+f.name+' · '+list.length+'</button></b>';
    for(const c of cats){ const n=list.filter(li=>li.dataset.cat===c).length, b=document.createElement('button'); b.dataset.cat=c; b.style.setProperty('--fc',f.c); b.textContent=(label[c]||c.replace(/&amp;/g,'&'))+' ('+n+')'; row.appendChild(b); }
    at.appendChild(row); }
  const chipsV0=document.getElementById('chips'); (chipsV0||ul).insertAdjacentElement(chipsV0?'afterend':'beforebegin',at);
  const q=at.querySelector('input');
  let mode={k:'all'};
  function apply(){ const term=q.value.trim().toLowerCase(), vis=new Map();
    for(const li of cards){ const f=famOf(li.dataset.cat.replace(/&amp;/g,'&')); let ok=mode.k==='all'||(mode.k==='fam'&&f.id===mode.v)||(mode.k==='cat'&&li.dataset.cat===mode.v);
      if(ok&&term) ok=(li.textContent||'').toLowerCase().includes(term); li.style.display=ok?'':'none'; if(ok) vis.set(f,(vis.get(f)||0)+1); }
    for(const [f,h] of heads){ const n=vis.get(f)||0; h.style.display=n?'':'none'; h.querySelector('small').textContent='· '+n+(n===byFam.get(f).length?'':' of '+byFam.get(f).length)+' spheres'; } }
  at.addEventListener('click',e=>{ const b=e.target.closest('button'); if(!b) return;
    if(b.dataset.act==='surprise'){ const pool=cards.filter(li=>li.style.display!=='none'), li=pool[Math.random()*pool.length|0]; const a=li&&li.querySelector('a'); if(a){ li.scrollIntoView({behavior:'smooth',block:'center'}); li.animate([{boxShadow:'0 0 0 0 #ffd66a'},{boxShadow:'0 0 40px 8px #ffd66a'},{boxShadow:'0 0 0 0 #ffd66a'}],{duration:1400}); } return; }
    at.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));
    mode=b.dataset.act==='all'?{k:'all'}:b.dataset.fam?{k:'fam',v:b.dataset.fam}:{k:'cat',v:b.dataset.cat}; apply(); });
  q.addEventListener('input',apply);
  window.ERIS_ATLAS={FAM,famOf,apply,count:()=>({cards:cards.length,heads:heads.size})};
})();
