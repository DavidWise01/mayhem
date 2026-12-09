const fs=require('fs'), vm=require('vm'); const ctx={console,Date,Math}; vm.createContext(ctx);
vm.runInContext(fs.readFileSync('/home/claude/mayhem/ukiyolib.js','utf8').replace(/if\(typeof module[^\n]*/,''),ctx);
vm.runInContext(fs.readFileSync('/home/claude/mayhem/einsteinlib.js','utf8').replace(/if\(typeof module[^\n]*/,''),ctx);
vm.runInContext(fs.readFileSync('/home/claude/mayhem/cumul_bundle.js','utf8'),ctx);
vm.runInContext(`var out={claims:0,ok:0,faults:0,caught:0,miss:[],fail:[]}; for(const [n,g] of CUMUL_LIBS){ const L=g(); for(const k of Object.keys(L).filter(k=>/^check/.test(k)&&typeof L[k]==='function'&&!/^check(All|Emergence)$/.test(k))){ out.claims++; try{ L[k](); out.ok++; }catch(e){ out.fail.push(n+':'+k+' '+e.message.slice(0,50)); } } }
 for(const [n,g] of CUMUL_FAULTS){ let F; try{ F=g(eval(n),UKIYO_LIB); }catch(e){ out.fail.push('fault list '+n+' did not build: '+e.message); continue; } for(const [d,fn] of F){ out.faults++; try{ fn(); out.miss.push(n+': '+d); }catch(e){ out.caught++; } } }`,ctx);
const o=ctx.out; console.log('claims',o.claims,'ok',o.ok,'faults',o.faults,'caught',o.caught); console.log('MISSED:',o.miss); console.log('FAILED:',o.fail);
