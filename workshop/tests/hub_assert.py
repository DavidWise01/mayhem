# fix 35.2: the hub test must ASSERT, not print. Runs tests/hub_KEY.py and fails unless:
# 14 links, no page errors, the section is present, and the section right before it is PREV (the declared previous shelf).
# usage: python3 hub_assert.py KEY FOLDER PREV
import sys, subprocess, json
K,FOLDER,PREV=sys.argv[1:4]
subprocess.run(['/home/claude/tests/ensure_server.sh'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,stdin=subprocess.DEVNULL)
out=subprocess.run(['timeout','200','python3','/home/claude/tests/hub_'+K+'.py'],capture_output=True,text=True).stdout.strip().splitlines()
arr=next((l for l in out if l.startswith('[{')),None); err=next((l for l in out if l.startswith('errors')),'errors ?')
if not arr: print('HUB ASSERT: FAIL · no hub report'); sys.exit(5)
a=json.loads(arr); prev=a[1]; ok=a[0] and a[0].get('count')==14 and a[2]==14 and err=='errors []' and prev==PREV
print(('HUB ASSERT: PASS' if ok else 'HUB ASSERT: FAIL')+' · section '+FOLDER+' · links '+str(a[2])+' · before it: '+str(prev)+' (declared '+PREV+') · '+err)
sys.exit(0 if ok else 5)
