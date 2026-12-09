const N=require('/home/claude/mayhem/mutinylib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkSmallWorld(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['hcf: 8-bit counter',()=>N.checkHCF(8)],
 ['segments: ×256 instead of ×16',()=>N.checkSegments(8)],
 ['cga: 3 bits per pixel',()=>N.checkCGA(3)],
 ['bios: checksum byte off by one',()=>N.checkBIOS(false)],
 ['spreadsheet: one naive pass',()=>N.checkSpreadsheet(true)],
 ['lzw: decoder dictionary off by one',()=>N.checkLZW(1)],
 ['crc: plain 8-bit checksum',()=>N.checkCRC(false)],
 ['modem: 8 bits a byte',()=>N.checkModem(8)],
 ['floppy: decimal megabytes',()=>N.checkFloppy(1e6)],
 ['dead reckoning: hold last position',()=>N.checkDeadReckoning('hold')],
 ['irc: a loop in the network',()=>N.checkIRC(N.TREE.concat([[7,8]]))],
 ['transistors: 5-year span',()=>N.checkTransistors(5)],
 ['search: raw term frequency',()=>N.checkTFIDF(false)],
 ['small world: no rewiring',()=>N.checkSmallWorld(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,130)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
