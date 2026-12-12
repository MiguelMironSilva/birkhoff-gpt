# Active case B5_25_6

12 December 2026. The owner requested completion of the final dense 5 × 5 case and a wrap-up of that set. Do not start a larger case.

The 12-term test is complete and negative. Verify it with `python3 solver/run.py problems/birkhoff-dense-5-6 report --terms 12`. The 13-term run uses the default plan. If interrupted, first read the [log](problems/birkhoff-dense-5-6/PROGRESS.md), then run `python3 solver/run.py problems/birkhoff-dense-5-6 resume` with no other checkpoint writers. Inspect any stop files, verify the shortest witness and check the lower bound before releasing the result. Keep lease files and credentials out of Git.
