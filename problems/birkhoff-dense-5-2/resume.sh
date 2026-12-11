#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build results
python3 solver/input.py >build/input
g++ -std=c++20 -march=native -O3 solver/search.cpp -o build/search
export LC_ALL=C
seq 0 255 | xargs -n1 -P "${JOBS:-2}" bash -ec '
    s=$0
    [[ -s results/$s.log ]] && exit 0
    build/search "$s" 256 <build/input >build/"$s".out 2>build/"$s".log
    if [[ -s build/$s.out ]]; then cat build/"$s".out; cp build/"$s".out results/; fi
    test -s build/"$s".log
    mv build/"$s".log results/
'
