#!/bin/bash
# fix 30.3: wait for the GitHub Pages deploy of master's head, then check every path returns 200. Usage: live_check.sh path [path ...]
R=DavidWise01/mayhem; B=https://davidwise01.github.io/mayhem
sha=$(gh api repos/$R/commits/master --jq '.sha[0:7]') || { echo "LIVE CHECK: cannot read master"; exit 2; }
for i in $(seq 1 30); do st=$(gh api "repos/$R/actions/runs?per_page=5" --jq "[.workflow_runs[]|select(.head_sha[0:7]==\"$sha\")][0]|(.status//\"none\")+\" \"+(.conclusion//\"-\")"); case "$st" in "completed success") break;; "completed "*) echo "LIVE CHECK: deploy of $sha ended $st"; exit 3;; esac; sleep 20; done
[ "$st" = "completed success" ] || { echo "LIVE CHECK: deploy of $sha not finished after 10 min ($st)"; exit 4; }
sleep 10; bad=0; for p in "" "$@"; do c=$(curl -s -o /dev/null -w '%{http_code}' "$B/$p"); echo "$c /$p"; [ "$c" = 200 ] || bad=$((bad+1)); done
echo "LIVE CHECK: deploy $sha ok · $(( $# + 1 - bad ))/$(( $# + 1 )) paths 200"; exit $bad
