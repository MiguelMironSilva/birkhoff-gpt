# Research roadmap

## Milestones

- B5_25_2 is preserved as a self-contained import. The reusable tools live separately.
- B5_25_5, B5_25_10 and B5_25_6 each have a 14-term construction and two complete exclusions at 13. We also excluded 12 directly for B5_25_6.
- The [dense order-five set](documentation/dense5.md) is complete. All ten constructions have been checked entry by entry. No larger problem is active.

## Possible future work

- For larger matrices, develop a separate scalability study. A connected two-line projection leaves k − (2n − 1) free weights. With n = 6 and k = 18 that means seven variables and 30 potential edge types. Benchmark the search cost and expand the controls before attempting a full exclusion.
- For publication, seek independent replication, compare other authors' bounds and preserve source revisions, computational costs and counterexamples.

## Release checklist

1. Recheck the published bounds, the original matrix and the site's integer-weight rule.
2. Verify any witness exactly and inspect raw counts from both completed searches. Stop for unresolved systems or discrepancies.
3. Run the positive controls and regenerate the dashboard. Include the method, replay instructions and limitations with the result.
4. Commit and push the evidence. Tag the reviewed commit with the case identifier and release version. Verify the tag on GitHub and record the construction score separately from the lower-bound claim.
5. Leave no active lease or outstanding computation. Report to the owner and wait for a new instruction.
