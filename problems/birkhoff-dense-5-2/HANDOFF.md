# Research handoff

**Complete on 2026-12-11.** The minimum for QOBLIB B5_25_2 under the challenge's positive integer rule is 14 by exhaustive computation. The witness and two searches are in this repository. No search partitions remain. See [METHOD.md](METHOD.md) for the proof and [PROGRESS.md](PROGRESS.md) for evidence and prior results.

## Independent review

1. Check the source data, verify `data/witness.json`, and read the coverage argument.
2. Run `./reproduce.sh --quick` for positive controls and counts. The saved reports can be summarized with `python3 solver/report.py` and `python3 solver/audit_report.py`.
3. Run `JOBS=2 ./reproduce.sh` to repeat both exhaustive sweeps from scratch. This prints a fresh directory. Inside that directory, `./resume.sh` and `./audit.sh` resume the respective computations after an interruption. Never mix old logs with a changed solver or input.
4. Any witness must pass `python3 solver/check.py FILE`. Any unresolved system, discrepancy, early stop or incomplete sweep requires investigation. Keep the scope limited to this matrix and positive integer weights.

Site credentials and temporary leases stay outside the repository. Consult the live [site instructions](https://solveopenproblems.com/join.txt) before any site interaction. The score checker only handles constructions and cannot certify this lower bound.
