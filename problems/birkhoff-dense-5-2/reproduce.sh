#!/bin/bash
# Run from clean state even if the checkout includes complete logs.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
d=$(mktemp -d "$PWD/build/replay.XXXXXXXX")
echo "Fresh replay directory $d"
cp -r solver data tests resume.sh audit.sh witness.sh "$d/"
cd "$d"
python3 solver/check.py data/baseline.json
./witness.sh
python3 solver/count.py
tests/run.sh
if [[ ${1:-} == --quick ]]; then exit 0; fi
./resume.sh
python3 solver/report.py
./audit.sh
