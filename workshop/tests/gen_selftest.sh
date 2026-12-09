#!/bin/bash
# fix 33.1: dry-run the generator on an imaginary shelf with awkward names, and exercise build_cumul, before trusting a changed gen_shelf.py.
# awkward on purpose: a digit in the library name (Z9_LIB), a numeral containing an older numeral (LXXIII contains XXIII), straight and curly apostrophes.
M=/home/claude/mayhem; T=/home/claude/tests
cleanup(){ rm -f $T/t_z9dud.js $M/z9_blurbs.json $M/z9selftestlib.js $T/t_z9selftest.js $M/z9selftest_pages.py $M/z9selftest_blurbs.json /tmp/z9_pages.json; }
trap cleanup EXIT
sed 's/G2_LIB/Z9_LIB/g' $M/g2lib.js > $M/z9selftestlib.js
sed "s#/home/claude/mayhem/g2lib.js#/home/claude/mayhem/z9selftestlib.js#; s/blindTopShare:0.10/blindTopShare:0.10/" $T/t_g2.js > $T/t_z9selftest.js
python3 - <<'PY'
p='/home/claude/tests/t_z9selftest.js'; s=open(p).read()
s=s.replace("const MEAS={","const MEAS={chanceTop:0.10, ",1)
s=s.replace("return c.stats().onTop<0.15; }]]","return c.stats().onTop<1.5*MEAS.chanceTop; }]]")
open(p,'w').write(s)
PY
printf "exec(open('/home/claude/mayhem/g2_pages.py',encoding='utf-8').read())\nfor s in S: s['slug']='zz-selftest-'+s['slug']\n" > $M/z9selftest_pages.py
H0=$(cd $M/repo && git status --porcelain | md5sum)
cd $M && OUT=$(GEN_DRYRUN=1 python3 gen_shelf.py z9 zzselftest9 z9selftestlib.js Z9_LIB z9selftest_pages.py t_z9selftest.js LXXIII "the atom’s self-test, it's fine" "The Self-Test’s Shelf" "it's a test, nothing’s real" 2>&1)
echo "$OUT" | grep -E "GATE|DRYRUN|STALE|DRIFT|Error|rror" | cut -c1-120
echo "$OUT" | grep -q "DRYRUN: gates and placeholders passed" || { echo "SELFTEST FAIL: dry run did not complete"; exit 1; }
python3 -c "
import sys; sys.path.insert(0,'$M'); import build_cumul
js,names,fl=build_cumul.build('Z9_LIB','z9selftestlib.js')
assert 'G2_LIB' in names and 'Z9_LIB' not in names, names
assert 'Z9_LIB' in fl, 'fault list for the digit-named library not found'
print('CUMUL: ok ·',len(names),'earlier libraries, digit-named library found among',len(fl),'fault lists')" || { echo "SELFTEST FAIL: build_cumul"; exit 2; }
# fix 37.4: a planted fault that does not fire must stop the generator (the fault gate added in v0+103)
python3 - <<'PY'
s=open('/home/claude/tests/t_z9selftest.js').read(); i=s.index("',()=>N."); s=s[:i]+"',()=>0&&N."+s[i+len("',()=>N."):]
open('/home/claude/tests/t_z9dud.js','w').write(s)
PY
OUT2=$(cd $M && GEN_DRYRUN=1 python3 gen_shelf.py z9 zzselftest9 z9selftestlib.js Z9_LIB z9selftest_pages.py t_z9dud.js LXXIII "x" "x" "x" 2>&1)
echo "$OUT2" | grep -q "FAULT GATE FAILED" || { echo "SELFTEST FAIL: a dud planted fault was not refused"; exit 4; }
echo "FAULT GATE SELFTEST: a dud fault was refused"
H1=$(cd $M/repo && git status --porcelain | md5sum); [ "$H0" = "$H1" ] || { echo "SELFTEST FAIL: the dry run wrote to the repo"; exit 3; }
echo "SELFTEST OK: awkward names pass every gate; nothing written"
