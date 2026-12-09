#!/bin/bash
# fix 32.3: one command, every step, stop at the first failure.
# usage: build_shelf.sh [--pages-only [--touched 07,14]] --prev PREVFOLDER KEY FOLDER LIB LIBVAR PAGES TEST ROMAN "TITLE" "SHORT" "MATERIAL"
# needs: tests/shoot_KEY.py, tests/ledger_KEY.py, tests/hub_KEY.py, mayhem/add_KEY.py
set -o pipefail; PO=0; PREV=""; TOUCHED=""
while [ "${1:0:2}" = "--" ]; do case "$1" in --pages-only) PO=1; shift;; --prev) PREV=$2; shift 2;; --touched) TOUCHED="--touched=$2"; shift 2;; *) echo "BUILD STOP: unknown flag $1"; exit 9;; esac; done   # fix 35.2: --prev NAME is required
[ -n "$PREV" ] || { echo "BUILD STOP: --prev NAME (the shelf this one follows) is required"; exit 9; }   # fix 34.3: a drawing fix skips the ledger when no library or test file has changed
K=$1; FOLDER=$2; M=/home/claude/mayhem; T=/home/claude/tests
LH=$(cat $(ls $M/*lib.js | sort) $(ls $T/t_*.js | sort) | sha256sum | cut -c1-16); LF=$T/.ledger_$K.ok
if [ $PO = 1 ]; then [ -f $LF ] && [ "$(cat $LF)" = "$LH" ] || { echo "BUILD STOP: --pages-only refused: libraries or tests changed since the last good ledger (or none on record)"; exit 8; }; fi
for f in $T/shoot_$K.py $T/ledger_$K.py $T/hub_$K.py $M/add_$K.py; do [ -f $f ] || { echo "BUILD STOP: missing $f"; exit 9; }; done
step(){ echo "── $1"; }
# fix 39.3: a full build that stops after writing undoes only what it wrote, so the next build needs no hand cleanup
R=$M/repo; BEFORE=$(git -C $R status --porcelain --untracked-files=all | sort)
undo(){ rc=$?; [ $rc -ne 0 ] && [ $PO = 0 ] && [ -n "$STARTED" ] || return; AFTER=$(git -C $R status --porcelain --untracked-files=all | sort)
  comm -13 <(echo "$BEFORE") <(echo "$AFTER") | while read -r st path; do if [ "$st" = "??" ]; then rm -f "$R/$path"; else git -C $R checkout -q -- "$path"; fi; done
  find $R/spheres/$FOLDER -type d -empty -delete 2>/dev/null; echo "UNDO: the stopped build's own changes were reverted ($(comm -13 <(echo "$BEFORE") <(echo "$AFTER") | wc -l) paths)"; }
trap undo EXIT
STARTED=1; step "1 generate (gates run before any write)"; cd $M && python3 gen_shelf.py "$@" > /tmp/build_$K.gen 2>&1; rc=$?; grep -E "GATE|NUMGUARD|PLACEHOLDER|pages:|FAIL|LINT" /tmp/build_$K.gen | cut -c1-140
[ $rc -eq 0 ] && ! grep -q "FAIL" /tmp/build_$K.gen || { echo "BUILD STOP at generate"; exit 1; }
step "2 shoot"; cd $T && ./ensure_server.sh >/dev/null && : > /tmp/srv.log && timeout 300 python3 shoot_$K.py > /tmp/build_$K.shoot 2>&1
lit=$(grep -c '| LIT' /tmp/build_$K.shoot); de=$(grep -c DRAW-ERROR /tmp/build_$K.shoot); e404=$(grep -c ' 404 ' /tmp/srv.log); echo "LIT $lit · draw errors $de · 404s $e404"
[ "$lit" = 14 ] && [ "$de" = 0 ] && [ "$e404" = 0 ] || { echo "BUILD STOP at shoot"; exit 2; }
[ "$FAIL_AT" = snap ] && { echo "BUILD STOP at snap (forced by FAIL_AT, a test hook)"; exit 6; }
step "2b snap (fixed frame 600, seeded; overlap gate 36.2; fingerprints 36.3)"; timeout 300 python3 $T/snap.py $FOLDER 600 $TOUCHED > /tmp/build_$K.snap 2>&1; sr=$?; grep -E "text on|OVERLAP GATE|CHANGED|TOUCH|SNAP:" /tmp/build_$K.snap | cut -c1-160; echo "contact sheet: /tmp/sheet_$FOLDER.png"; [ $sr -eq 0 ] || { echo "BUILD STOP at snap"; exit 6; }
if [ $PO = 1 ]; then step "3 ledger skipped: libraries and tests unchanged since the last good ledger ($LH)"; else
step "3 ledger"; L=$(timeout 590 python3 ledger_$K.py 2>&1 | tail -1); echo "$L" | cut -c1-90
echo "$L" | grep -q '"unresolved": 0' || { echo "BUILD STOP at ledger"; exit 3; }; echo "$LH" > $LF; fi
step "4 hub"; cd $M; if grep -q "eris-$FOLDER-js" $M/repo/index.html; then echo "hub already wired for $FOLDER: not appending again"; else python3 add_$K.py >/dev/null || { echo "BUILD STOP at wiring (add)"; exit 4; }; fi; python3 wire_check.py > /tmp/build_$K.wire 2>&1; wr=$?; tail -1 /tmp/build_$K.wire; [ $wr -eq 0 ] || { echo "BUILD STOP at wiring"; exit 4; }
cd $T && python3 hub_assert.py $K $FOLDER $PREV || { echo "BUILD STOP at hub"; exit 5; }
echo "BUILD OK: $K"
