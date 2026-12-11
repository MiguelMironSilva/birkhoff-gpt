#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
g++ -std=c++20 -O3 solver/witness.cpp -o build/witness
python3 -c "import json; print(*sum(json.load(open('data/instance.json'))['matrix'], []))" | build/witness 2000 >build/reconstructed.json
python3 solver/check.py build/reconstructed.json
cmp data/witness.json build/reconstructed.json
