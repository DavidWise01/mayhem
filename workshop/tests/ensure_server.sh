#!/bin/bash
# v0+91 (fix 24.1): start the local server if it is down, and wait for a 200 before any shoot
for i in 1 2 3 4 5 6 7 8 9 10; do
  c=$(curl -s -o /dev/null -w "%{http_code}" localhost:8765/)
  [ "$c" = 200 ] && { echo "SERVER: 200"; exit 0; }
  [ $i = 1 ] && (cd /home/claude/mayhem/repo && setsid nohup python3 -m http.server 8765 >>/tmp/srv.log 2>&1 &)
  sleep 1
done
echo "SERVER: DOWN"; exit 1
