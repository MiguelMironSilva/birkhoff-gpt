# Dense order five complete

As of 12 December 2026, [all ten dense 5 × 5 cases](documentation/dense5.md) have matching bounds. The last case, [B5_25_6](problems/birkhoff-dense-5-6/PROOF.md), requires 14 terms with positive integer weights. Its two exhaustive programs each finished all parts at both 12 and 13 terms. The [experiment log](problems/birkhoff-dense-5-6/PROGRESS.md) records the site verdict and the search counts.

The v1.2.0 release concludes this series. No search or lease remains active. No larger case has been started. Keep credentials and local lease files outside Git.

For verification, run `tests/release.sh` and `tests/run.sh` from the root under Linux. The first checks the constructions, dashboard and saved counts. The second exercises the solvers on controls. Use the replay commands in each case study to repeat the exhaustive work.

The [dashboard](DASHBOARD.md) and [roadmap](ROADMAP.md) describe separate work that could follow if requested. Refresh the sources before selecting any future target.
