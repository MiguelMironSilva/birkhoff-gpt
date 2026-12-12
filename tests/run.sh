#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
mkdir -p build
g++ -std=c++20 -O3 -march=native -fsanitize=undefined -fno-sanitize-recover=all tests/planted.cpp -o build/planted
python3 tests/planted.py
g++ -std=c++20 -O3 -march=native -fsanitize=undefined -fno-sanitize-recover=all tests/audit.cpp -o build/audit_test
python3 tests/audit.py
# Keep these binaries separate from any active sweep.
for k in 10 11 12 13; do
    g++ -std=c++20 -O3 -march=native -DTERMS="$k" solver/search.cpp -o build/control_search
    g++ -std=c++20 -O3 -march=native -DTERMS="$k" -fsanitize=signed-integer-overflow -fno-sanitize-recover=all solver/audit.cpp -o build/control_audit
    python3 tests/end_to_end.py "$k"
    python3 tests/projections.py "$k"
done
python3 benchmarks/dashboard.py --check
python3 tests/checkpoints.py
