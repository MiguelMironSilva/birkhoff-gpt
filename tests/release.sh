#!/bin/bash
# Verify the evidence that accompanies the first shared release.
set -euo pipefail
cd "$(dirname "$0")/.."
old=problems/birkhoff-dense-5-2
new=problems/birkhoff-dense-5-5
if [[ -d .git ]]; then
    test "$(git rev-parse HEAD:$old)" = 7802de4b731e4eefc744c88b923462db343ba932
    git diff --exit-code HEAD -- "$old"
fi
python3 solver/check.py "$old"
python3 "$old/solver/report.py"
python3 "$old/solver/audit_report.py"
python3 solver/check.py "$new"
python3 solver/construct.py "$new"
cmp build/birkhoff-dense-5-5.json "$new/data/witness.json"
python3 solver/run.py "$new" report
python3 benchmarks/dashboard.py --check
