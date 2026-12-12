#!/bin/bash
# Verify all saved results, including the imported tree and the new witnesses.
set -euo pipefail
cd "$(dirname "$0")/.."
old=problems/birkhoff-dense-5-2
if [[ -d .git ]]; then
    test "$(git rev-parse HEAD:$old)" = 7802de4b731e4eefc744c88b923462db343ba932
    git diff --exit-code HEAD -- "$old"
fi
python3 solver/check.py "$old"
python3 "$old/solver/report.py"
python3 "$old/solver/audit_report.py"

verify_case() {
    local name="$1" width="$2" seed="$3"
    local folder="problems/$name"
    python3 solver/check.py "$folder"
    python3 solver/construct.py "$folder" --width "$width" --seed "$seed"
    cmp "build/$name.json" "$folder/data/witness.json"
    python3 solver/run.py "$folder" report
}
verify_case birkhoff-dense-5-5 500 0
verify_case birkhoff-dense-5-6 1500 0
python3 solver/run.py problems/birkhoff-dense-5-6 report --terms 12
verify_case birkhoff-dense-5-10 1500 8
python3 benchmarks/dashboard.py --check
python3 benchmarks/verify_dense5.py
