#!/usr/bin/env bash
# Read-only checks for the HTTP 304 lab. Run from the lab folder with the server running.
url=http://127.0.0.1:8000/notes.txt
pass=0; total=0

check() {  # check <name> <step to revisit> <expected> <found>
  total=$((total + 1))
  if [ "$3" = "$4" ]; then pass=$((pass + 1)); echo "PASS  $1: $4"
  else echo "FAIL  $1: expected $3, found ${4:-nothing} (revisit $2)"; fi
}

ask() { curl -s -o /dev/null -w '%{http_code}' "$@" "$url"; }

check "Server answers" "Step 0" 200 "$(ask)"
check "copy.txt matches notes.txt" "Step 4" same "$(cmp -s notes.txt copy.txt && echo same || echo different)"
if [ -f copy.txt ]; then code=$(ask -z copy.txt); else code=""; fi
check "Asking again costs nothing" "Step 4" 304 "$code"

echo "$pass of $total passed"
[ "$pass" = "$total" ]
