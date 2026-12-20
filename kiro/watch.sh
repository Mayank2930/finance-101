#!/usr/bin/env bash
# Live view of a running Kiro agent for this repo.
# Usage: kiro/watch.sh <final-output-file> [log-file]
# Shows the attempt count, words written so far and the latest lines until the final file is written.
FINAL="${1:?final output file required}"
LOG="${2:-kiro/logs/planner.stderr.log}"
START=$(date +%s)
while :; do
  clear
  now=$(date +%s); el=$(( now - START ))
  printf 'Kiro live view  |  watching %s  |  %dm%02ds\n' "$FINAL" $((el/60)) $((el%60))
  printf 'Retries so far: %s\n' "$(grep -c 'failed or empty' "$LOG" 2>/dev/null || echo 0)"
  if [[ -s "$FINAL" ]]; then
    printf '\nDONE: %s words written to %s\n' "$(wc -w < "$FINAL" | tr -d ' ')" "$FINAL"
    exit 0
  fi
  pid=$(pgrep -f 'kiro-cli chat --no-interactive' | head -1)
  if [[ -z "$pid" ]]; then
    printf '\nNo agent running (between retries, or finished).\n'
  else
    out=$(lsof -p "$pid" -a -d 1 2>/dev/null | awk 'NR>1{print $NF}')
    words=$( [[ -f "$out" ]] && wc -w < "$out" | tr -d ' ' || echo 0)
    printf 'Agent pid %s  |  words so far: %s\n' "$pid" "$words"
    printf -- '----- latest output -----\n'
    [[ -f "$out" ]] && tail -n 30 "$out" | cut -c1-160
  fi
  printf -- '----- log -----\n'
  tail -n 3 "$LOG" 2>/dev/null | cut -c1-160
  sleep 5
done
