#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build audit
python3 -c "import json; print(*sum(json.load(open('data/instance.json'))['matrix'], []))" >build/rows
g++ -std=c++20 -O3 -march=native -fsanitize=signed-integer-overflow -fno-sanitize-recover=all solver/audit.cpp -o build/audit
seq 0 127 | xargs -n1 -P "${JOBS:-2}" bash -ec '
    s=$0
    [[ -s audit/$s.txt ]] && exit 0
    build/audit "$s" 128 <build/rows >build/check."$s"
    mv build/check."$s" audit/"$s".txt
'
python3 solver/audit_report.py
