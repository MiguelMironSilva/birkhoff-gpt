# Birkhoff decomposition research

How few weighted one-to-one assignments reproduce a given table **exactly**? We study the QOBLIB instances with positive integer weights. We track published bounds for the entire benchmark and run one research problem at a time.

[All 375 cases](DASHBOARD.md) · [Remaining gaps](DASHBOARD.md#remaining-gaps) · [Challenge list](benchmarks/challenges.md) · [Method](documentation/method.md) · [Roadmap](ROADMAP.md) · [Session handoff](HANDOFF.md)

| Instance | Published interval | Project result | Evidence |
|---|---:|---|---|
| B5_25_2 | 13–14 | 14 by exhaustive search | [Imported study](problems/birkhoff-dense-5-2/README.md) |
| B5_25_5 | 13–14 | 14 by exhaustive search | [Proof and replay](problems/birkhoff-dense-5-5/PROOF.md) |
| B5_25_6 | 12–14 | 14 by exhaustive search | [Proof and replay](problems/birkhoff-dense-5-6/PROOF.md) |
| B5_25_10 | 13–14 | 14 by exhaustive search | [Proof and replay](problems/birkhoff-dense-5-10/PROOF.md) |

**[All ten dense 5 × 5 cases](documentation/dense5.md)** now have matching bounds. Nine require 14 terms. Case 4 requires 13. We checked all 250 entries, using the four project constructions above and six published by Maximilian Schicker. For those six we rely on published lower bounds.

The original [B5_25_2 repository](https://github.com/MiguelMironSilva/birkhoff-dense-5-2/tree/89706c22d9af8c0096cc68141e6c53198ff7df0c) remains separate. Its tracked tree is preserved at `problems/birkhoff-dense-5-2`, including the original programs, tests and logs.

## Reproduce the work

Use Linux, GCC with C++20 support, Python 3.10+ and Bash. No third-party libraries are required. Run commands at the repository root.

```bash
python3 benchmarks/verify_dense5.py
python3 solver/check.py problems/birkhoff-dense-5-2
python3 solver/check.py problems/birkhoff-dense-5-5
python3 solver/construct.py problems/birkhoff-dense-5-5
python3 solver/check.py problems/birkhoff-dense-5-6
python3 solver/construct.py problems/birkhoff-dense-5-6 --width 1500 --seed 0
python3 solver/check.py problems/birkhoff-dense-5-10
python3 solver/construct.py problems/birkhoff-dense-5-10 --width 1500 --seed 8
tests/run.sh
tests/release.sh
python3 solver/run.py problems/birkhoff-dense-5-6 report --terms 12
python3 solver/run.py problems/birkhoff-dense-5-6 report
python3 solver/run.py problems/birkhoff-dense-5-6 replay --jobs 2
```

The checker compares every entry of the reconstructed matrix. The report reads existing checkpoints and independently counts the expected cases. A replay starts both exact searches again in a fresh build directory. Resume an interrupted replay with the same problem and the arguments `resume --output PATH_PRINTED_AT_START`. Use `resume` in place of `replay` to complete the tracked run. For the original case run `problems/birkhoff-dense-5-2/reproduce.sh`.

## Scope

The checker handles square integer matrices. The two shared exhaustive solvers currently handle **positive 5 × 5** matrices with equal line sums at most 10,000, 10–13 candidate terms and suitable projection lines. The dashboard includes larger and sparse cases for planning. A valid construction establishes an upper bound. Exclusion of shorter constructions requires a separate argument. The site checker scores the former. The latter is computer-assisted research subject to independent review.
