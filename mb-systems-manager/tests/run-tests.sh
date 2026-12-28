#!/usr/bin/env bash
# All tests of the Systems Manager and the lock, in parallel. Outside the sandbox. Ends with: OK
cd "$(dirname "$0")" && T=$(mktemp -d) && trap 'rm -rf "$T"' EXIT
grep -oE "def test_[a-z0-9_]+" test_lock.py | sed 's/def /Lock./' > "$T/names"
for k in 0 1 2; do python3 -W ignore test_lock.py $(awk -v k=$k 'NR%3==k' "$T/names") > "$T/$k" 2>&1 & done
python3 -W ignore test_tools.py > "$T/3" 2>&1 & wait
grep -hE "^(FAIL|ERROR|Ran)|Error:" "$T"/[0-3]
[ "$(grep -hcx OK "$T"/[0-3] | paste -sd+ | bc)" = 4 ] && echo OK || { cat "$T"/[0-3]; exit 1; }
