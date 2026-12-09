// MUTINY_LIB: the real machines behind the PC revolution, 1977-1994 (the period a TV drama about it was set in; no characters, no quotes, no logos).
// 1977 HCF opcode · 1981 8088 segments · 1981 CGA memory · 1982 clean-room BIOS checksum · 1983 spreadsheet recalculation · 1984 LZW · 1984 XMODEM-CRC
// 1985 1200-baud modem · 1986 floppy geometry · 1987 dead reckoning in online games · 1988 IRC spanning tree · 1989 transistor doubling · 1994 TF-IDF search.
// The fourteenth: small-world networks (a few long links shrink a ring), against the ring itself; a blind colony rejected; the cumulative ledger.
const MUTINY_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };

  // 1977 · HCF: an undocumented 6800 opcode makes the address counter run through every address, forever
  function checkHCF(bits=16){ const M=2**bits, seen=new Uint8Array(65536); let a=0, n=0; do{ if(seen[a&65535]) break; seen[a&65535]=1; n++; a=(a+1)%M; }while(n<70000); const ms=n/1e6*1000;
    if(n!==65536) throw Error('the counter visits '+n+' addresses before repeating, not 65,536');
    return 'Halt and Catch Fire (HCF), the undocumented Motorola 6800 instruction (described in 1977): the chip stops fetching code and its address counter just counts, putting every address on the bus in turn; with a 16-bit bus that is '+n.toLocaleString('en-US')+' distinct addresses before it repeats, one per clock, so at 1 MHz the whole memory map is swept every '+ms.toFixed(1)+' ms, a ramp an engineer could watch on an oscilloscope'; }

  // 1981 · 8088 segments: physical = segment × 16 + offset, so many pairs name one byte
  function checkSegments(shift=4){ const phys=0x12345; let n=0; for(let seg=0;seg<65536;seg++){ const off=phys-seg*2**shift; if(off>=0&&off<65536) n++; } const top=0xFFFF*16+0xFFFF;
    if(n!==4096) throw Error(n+' segment:offset pairs reach 0x12345, not 4,096');
    return 'the Intel 8088 in the IBM PC (1981): a 20-bit address is made from two 16-bit registers as segment × 16 + offset, reaching 1 MB; because segments overlap every 16 bytes, '+n.toLocaleString('en-US')+' different segment:offset pairs name the same byte 0x12345, and FFFF:FFFF points to 0x'+top.toString(16).toUpperCase()+', 65,520 bytes past the 1 MB edge (on the 8088 it wraps round to the bottom of memory)'; }

  // 1981 · CGA: a 16 KB frame buffer, and what fits in it
  function checkCGA(bpp=2){ const mem=16384, lo=320*200*bpp/8, hi=640*200*1/8;
    if(!(lo<=mem&&hi<=mem)) throw Error('320×200 at '+bpp+' bits per pixel needs '+lo+' bytes, more than 16,384');
    return 'the IBM Color Graphics Adapter (1981) had 16 KB of video memory: 320×200 pixels at 2 bits each (4 colours) needs '+lo.toLocaleString('en-US')+' bytes and 640×200 at 1 bit (2 colours) '+hi.toLocaleString('en-US')+', both just under 16,384; one more bit per pixel would need 24,000 bytes, which is why the low-resolution mode stopped at four colours'; }

  // 1982 · clean-room BIOS: an expansion ROM's bytes must add up to 0 mod 256
  function rom(n,seed){ const r=lcg(seed), b=new Uint8Array(n); b[0]=0x55; b[1]=0xAA; b[2]=n/512; for(let i=3;i<n-1;i++) b[i]=Math.floor(r()*256); let s=0; for(let i=0;i<n-1;i++) s+=b[i]; b[n-1]=(256-s%256)%256; return b; }
  function checkBIOS(fix=true){ const b=rom(8192,7); if(!fix) b[8191]=(b[8191]+1)&255; const sum=b.reduce((a,v)=>a+v,0)%256; const c=b.slice(); c[4000]^=0x10; const bad=c.reduce((a,v)=>a+v,0)%256;
    if(sum!==0) throw Error('the ROM bytes sum to '+sum+' mod 256, so the PC would reject it');
    return 'the expansion-ROM rule a compatible PC must honour (and a clean-room BIOS must follow without copying IBM\'s code, as the early-1980s clones did): a ROM starts 55 AA, gives its length in 512-byte blocks, and all its bytes must sum to 0 mod 256; this 8 KB image does (last byte chosen to make it so), and changing a single bit makes the sum '+bad+', so the machine refuses it'; }

  // 1983 · spreadsheets: recalculate in dependency order, not row order
  const SHEET={A1:'B2*2', A2:'3', B1:'A1+A2', B2:'A2+4', C1:'B1*A1'};
  function evalSheet(sheet,naive){ const val={}, deps=k=>(sheet[k].match(/[A-Z]\d/g)||[]); const keys=Object.keys(sheet).sort();
    const ev=k=>Function('v','return '+sheet[k].replace(/[A-Z]\d/g,m=>'(v.'+m+'||0)'))(val);
    if(naive){ for(const k of keys) val[k]=ev(k); return val; }
    const state={}, order=[]; const visit=k=>{ if(state[k]===2) return; if(state[k]===1) throw Error('circular reference at '+k); state[k]=1; deps(k).forEach(visit); state[k]=2; order.push(k); }; keys.forEach(visit); for(const k of order) val[k]=ev(k); return val; }
  function checkSpreadsheet(naive=false){ const v=evalSheet(SHEET,naive); const want={A2:3,B2:7,A1:14,B1:17,C1:238}; const wrong=Object.keys(want).filter(k=>v[k]!==want[k]);
    let cyc=false; try{ evalSheet({A1:'B1+1',B1:'A1+1'},false); }catch(e){ cyc=true; }
    if(wrong.length) throw Error('cells '+wrong.join(', ')+' come out wrong ('+wrong.map(k=>k+'='+v[k]).join(', ')+')');
    if(!cyc) throw Error('a circular sheet was not caught');
    return 'electronic spreadsheets (VisiCalc 1979, Lotus 1-2-3 1983): A1 = B2×2, A2 = 3, B1 = A1+A2, B2 = A2+4, C1 = B1×A1; recalculated in dependency order (each cell after the cells it reads) the sheet gives A1 '+v.A1+', B1 '+v.B1+', C1 '+v.C1+'; one naive pass in row order reads B2 before it exists and gets A1, B1 and C1 wrong; and a sheet where A1 needs B1 and B1 needs A1 is caught as a circular reference'; }

  // 1984 · LZW: a dictionary that grows as it reads, and decodes exactly
  const TEXT=('MUTINY MAKES MODEMS TALK; MODEMS MAKE MUTINY TALK. ').repeat(12)+'BEEP BOOP CONNECT 1200.';
  function lzw(s){ const d=new Map(); for(let i=0;i<256;i++) d.set(String.fromCharCode(i),i); let w='', out=[], next=256; for(const c of s){ const wc=w+c; if(d.has(wc)) w=wc; else { out.push(d.get(w)); d.set(wc,next++); w=c; } } if(w) out.push(d.get(w)); return out; }
  function unlzw(codes,off=0){ const d=[]; for(let i=0;i<256;i++) d[i]=String.fromCharCode(i); let w=d[codes[0]], out=w, next=256; for(let i=1;i<codes.length;i++){ const k=codes[i]; const e=k<next?d[k]:(k===next?w+w[0]:null); if(e==null) throw Error('bad code'); out+=e; d[next++ + off]=w+e[0]; w=e; } return out; }
  function checkLZW(off=0){ const c=lzw(TEXT); let back=''; try{ back=unlzw(c,off); }catch(e){ back=''; } const bits=c.length*12, raw=TEXT.length*8;
    if(back!==TEXT) throw Error('the decoded text differs from the original ('+back.length+' vs '+TEXT.length+' characters)');
    return 'LZW compression (Welch, 1984; used in Unix compress and GIF): the dictionary grows with every new string it meets, and the decoder rebuilds the same dictionary from the codes alone; a '+TEXT.length+'-character modem banner becomes '+c.length+' codes ('+bits+' bits at 12 bits each against '+raw+' raw: '+(bits/raw*100).toFixed(0)+'%), and decodes back exactly'; }

  // 1984 · XMODEM-CRC: CRC-16 catches every burst error of 16 bits or fewer; the old 8-bit checksum misses some
  function crc16(b){ let c=0; for(const x of b){ c^=x<<8; for(let i=0;i<8;i++) c=(c&0x8000)?((c<<1)^0x1021)&0xFFFF:(c<<1)&0xFFFF; } return c; }
  const sum8=b=>b.reduce((a,v)=>(a+v)&255,0);
  function burstTrials(f,trials,seed){ const r=lcg(seed); let missed=0; for(let t=0;t<trials;t++){ const b=new Uint8Array(128); for(let i=0;i<128;i++) b[i]=Math.floor(r()*256); const h=f(b); const L=1+Math.floor(r()*16), start=Math.floor(r()*(1024-L)); const c=b.slice();
      for(let k=0;k<L;k++){ if(k===0||k===L-1||r()<0.5){ const bit=start+k; c[bit>>3]^=0x80>>(bit&7); } } if(f(c)===h) missed++; } return missed; }
  function checkCRC(useCRC=true){ const T=20000, m=burstTrials(useCRC?crc16:sum8,T,11), ms=burstTrials(sum8,T,11);
    if(m!==0) throw Error(m+' of '+T.toLocaleString('en-US')+' burst errors slipped through undetected');
    return 'XMODEM-CRC (1984): each 128-byte block carries a 16-bit CRC (polynomial x¹⁶+x¹²+x⁵+1) instead of an 8-bit sum; on '+T.toLocaleString('en-US')+' random blocks hit by a random burst of 1-16 flipped bits the CRC caught every one, as the algebra guarantees for bursts up to 16 bits, while the old checksum let '+ms+' through (when two changed bytes cancel in the sum)'; }

  // 1985 · 1200-baud modem: start bit + 8 data + stop bit = 10 bits a byte
  function checkModem(bitsPerByte=10){ const bytes=360*1024, min=bytes*bitsPerByte/1200/60, m24=bytes*bitsPerByte/2400/60;
    if(!(Math.abs(min-51.2)<0.01)) throw Error('a 360 KB floppy takes '+min.toFixed(2)+' minutes, not 51.2');
    return 'a 1200 bit/s modem (the common mid-1980s speed): each byte goes down the phone line as a start bit, 8 data bits and a stop bit (8N1), 10 bits; so one 360 KB floppy (368,640 bytes) takes '+min.toFixed(1)+' minutes of phone time, '+m24.toFixed(1)+' at 2400, if no block is ever resent'; }

  // 1986 · floppies: geometry, and why "1.44 MB" is 1,440 KiB
  function checkFloppy(unit=1000*1024){ const dd=2*40*9*512, hd=2*80*18*512, label=hd/unit;
    if(!(Math.abs(label-1.44)<1e-9)) throw Error('the high-density disk comes to '+label.toFixed(5)+' in these units, not 1.44');
    return 'floppy disks: a 5¼-inch double-density disk is 2 sides × 40 tracks × 9 sectors × 512 bytes = '+dd.toLocaleString('en-US')+' bytes (360 KiB); the 3½-inch high-density disk (1986-87) is 2 × 80 × 18 × 512 = '+hd.toLocaleString('en-US')+' bytes, which is "1.44 MB" only in a mixed unit of 1,000 × 1,024 bytes: 1,440 KiB, or 1.47 million bytes'; }

  // 1987 · online games: guess where a player is between packets
  function checkDeadReckoning(mode='linear'){ const r=10, v=5, dt=0.25, w=v/r; const p0=[r,0], vel=[0,v], p1=[r*Math.cos(w*dt),r*Math.sin(w*dt)];
    const guess=mode==='linear'?[p0[0]+vel[0]*dt,p0[1]+vel[1]*dt]:p0; const err=Math.hypot(guess[0]-p1[0],guess[1]-p1[1]), formula=v*v*dt*dt/(2*r), hold=Math.hypot(p0[0]-p1[0],p0[1]-p1[1]);
    if(!(Math.abs(err/formula-1)<0.05)) throw Error('the guess is '+err.toFixed(3)+' units off, not the '+formula.toFixed(3)+' that v²Δt²/2r predicts');
    return 'dead reckoning (worked out for networked military simulators in the 1980s, then taken up by online games): with updates only every 250 ms, a player running at 5 units/s round a curve of radius 10 is drawn by extrapolating position + velocity × time; the guess is off by '+err.toFixed(3)+' units, matching v²Δt²/2r = '+formula.toFixed(3)+', against '+hold.toFixed(2)+' units if the screen just holds the last position: '+(hold/err).toFixed(0)+' times better'; }

  // 1988 · IRC: servers joined in a tree, so every message reaches every server exactly once
  const TREE=[[0,1],[0,2],[1,3],[1,4],[2,5],[2,6],[3,7],[4,8],[5,9],[6,10],[6,11]];
  function flood(edges,n){ const adj=Array.from({length:n},()=>[]); for(const [a,b] of edges){ adj[a].push(b); adj[b].push(a); } const got=new Array(n).fill(0); let links=0; const q=[[0,-1]]; got[0]=1;
    while(q.length){ const [u,from]=q.shift(); for(const w of adj[u]) if(w!==from){ links++; got[w]++; if(got[w]<4) q.push([w,u]); } } return {got,links}; }
  function checkIRC(edges=TREE){ const n=12, f=flood(edges,n); const dup=f.got.filter(g=>g!==1).length;
    if(dup) throw Error(dup+' servers received the message more than once (a loop in the network)');
    return 'Internet Relay Chat (Oikarinen, 1988): servers are linked in a spanning tree, and each passes a message to every neighbour except the one it came from; on this 12-server network every server gets it exactly once, crossing '+f.links+' links = servers − 1; add one link that makes a loop and copies circle back, which is why IRC forbids loops'; }

  // 1989 · transistors: from the 8088 to the 486
  function checkTransistors(span=10){ const a=29000, b=1200000, T=span*Math.log(2)/Math.log(b/a);
    if(!(T>1.7&&T<2.1)) throw Error('the doubling time comes out at '+T.toFixed(2)+' years');
    return 'transistor counts: the 8088 (1979) had about 29,000 transistors and the 80486 (1989) about 1.2 million, '+(b/a).toFixed(1)+' times as many in '+span+' years, a doubling every '+T.toFixed(2)+' years, close to the two years Moore\'s 1975 forecast gave'; }

  // 1994 · web search: weight a word by how rare it is
  const DOCS=['the the the the the cat sat on the mat and the dog sat on the log','modem speeds rose from 300 to 1200 to 2400 the modem era','the stock price of the company rose','a guide to the modem and the phone line','the history of the the','chat rooms on the network'];
  function rank(q,idf){ const tok=d=>d.split(/\s+/); const N=DOCS.length, df={}; DOCS.forEach(d=>new Set(tok(d)).forEach(w=>df[w]=(df[w]||0)+1));
    return DOCS.map((d,i)=>{ const t=tok(d); let s=0; for(const w of q.split(' ')){ const tf=t.filter(x=>x===w).length/t.length; s+=tf*(idf?Math.log(N/(df[w]||1)):1); } return {i,s}; }).sort((a,b)=>b.s-a.s); }
  function checkTFIDF(idf=true){ const r=rank('the modem',idf);
    if(r[0].i!==1) throw Error('the top hit for "the modem" is document '+(r[0].i+1)+', not the one about modems');
    return 'early web search (1994 crawlers ranked pages by their words): scoring the query "the modem" by term frequency × inverse document frequency, log(6/df), makes "the" (in 5 of 6 documents) worth almost nothing and "modem" (in 2) worth a lot, so the page about modem speeds ranks first ('+r[0].s.toFixed(3)+'); counting raw frequency instead hands first place to the page that just says "the" a lot'; }

  // 14 · small worlds: a few random shortcuts collapse distances but keep the neighbourhood
  function ws(N,k,p,seed){ const r=lcg(seed), adj=Array.from({length:N},()=>new Set()); for(let i=0;i<N;i++) for(let j=1;j<=k/2;j++){ const t=(i+j)%N; adj[i].add(t); adj[t].add(i); }
    for(let i=0;i<N;i++) for(let j=1;j<=k/2;j++){ const t=(i+j)%N; if(r()<p){ let u; do{ u=Math.floor(r()*N); }while(u===i||adj[i].has(u)); adj[i].delete(t); adj[t].delete(i); adj[i].add(u); adj[u].add(i); } } return adj; }
  function pathLen(adj){ const N=adj.length; let s=0,c=0; for(let a=0;a<N;a++){ const d=new Int32Array(N).fill(-1); d[a]=0; const q=[a]; while(q.length){ const u=q.shift(); for(const w of adj[u]) if(d[w]<0){ d[w]=d[u]+1; q.push(w); } } for(let b=0;b<N;b++) if(b!==a&&d[b]>0){ s+=d[b]; c++; } } return s/c; }
  function clust(adj){ let s=0; for(const nb of adj){ const v=[...nb]; let l=0; for(let i=0;i<v.length;i++) for(let j=i+1;j<v.length;j++) if(adj[v[i]].has(v[j])) l++; const k=v.length; if(k>1) s+=2*l/(k*(k-1)); } return s/adj.length; }
  function checkSmallWorld(blind=false){ const N=200, K=6, p=blind?0:0.05; const A=ws(N,K,p,3), B=ws(N,K,0,3); const La=pathLen(A), Lb=pathLen(B), Ca=clust(A), Cb=clust(B);
    if(!(La/Lb<0.4&&Ca/Cb>0.7)) throw Error('no small world: path length ×'+(La/Lb).toFixed(2)+', clustering ×'+(Ca/Cb).toFixed(2));
    return 'small-world networks (Watts and Strogatz, 1998): 200 machines in a ring, each linked to its 3 nearest on either side, are on average '+Lb.toFixed(1)+' hops apart; rewire just 5% of the links at random and the average falls to '+La.toFixed(1)+' hops (×'+(La/Lb).toFixed(2)+') while each machine\'s neighbours stay '+(Ca/Cb*100).toFixed(0)+'% as interlinked as before (clustering '+Ca.toFixed(2)+' vs '+Cb.toFixed(2)+'); the plain ring (control) is the long way round: a few long-distance calls make a neighbourhood a world'; }

  const CHECKS=[['1','checkHCF'],['2','checkSegments'],['3','checkCGA'],['4','checkBIOS'],['5','checkSpreadsheet'],['6','checkLZW'],['7','checkCRC'],['8','checkModem'],['9','checkFloppy'],['10','checkDeadReckoning'],['11','checkIRC'],['12','checkTransistors'],['13','checkTFIDF']];
  const API={lcg,checkHCF,checkSegments,checkCGA,rom,checkBIOS,SHEET,evalSheet,checkSpreadsheet,TEXT,lzw,unlzw,checkLZW,crc16,sum8,burstTrials,checkCRC,checkModem,checkFloppy,checkDeadReckoning,TREE,flood,checkIRC,checkTransistors,DOCS,rank,checkTFIDF,ws,pathLen,clust,checkSmallWorld,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkSmallWorld();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=MUTINY_LIB;
