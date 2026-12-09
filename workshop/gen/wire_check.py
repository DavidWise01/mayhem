# wire_check.py · v0+94 (fix 27.1): parse every inline <script> in the index with `new Function` before commit.
# One broken block (an apostrophe in a quoted JS string) takes the whole hub down; this catches it at the source.
import re, sys, json, subprocess
p=sys.argv[1] if len(sys.argv)>1 else '/home/claude/mayhem/repo/index.html'
html=open(p,encoding='utf-8').read()
blocks=[(m.group(1) or '', m.group(2)) for m in re.finditer(r'<script(?: id="([^"]*)")?[^>]*>(.*?)</script>', html, re.S) if 'src=' not in m.group(0)[:80]]
js="let d='';process.stdin.on('data',c=>d+=c);process.stdin.on('end',()=>{ const B=JSON.parse(d); let bad=0; for(const [id,src] of B){ try{ new Function(src); }catch(e){ bad++; console.log('WIRE SCRIPT ERROR '+(id||'(no id)')+': '+e.message); } } console.log('WIRE CHECK: '+(B.length-bad)+'/'+B.length+' script blocks parse'); process.exit(bad?1:0); });"
r=subprocess.run(['node','-e',js],input=json.dumps(blocks),capture_output=True,text=True); print(r.stdout.strip()); sys.exit(r.returncode)
