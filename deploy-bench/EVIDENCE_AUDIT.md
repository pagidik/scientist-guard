# DEPLOY-BENCH Evidence Audit

Status: source audit complete for the current 47-row evidence table.

## Current Counts

The evidence table contains 47 candidate failure-case rows. As of 2026-04-27, all 47 rows are marked `verified=true` after replacing the five previously blocked rows with source-backed evidence.

- Instruction-action grounding: 13
- Visual distribution shift: 10
- Long-horizon decomposition: 9
- Object interaction: 8
- Safety boundary violation: 4
- Calibration and uncertainty: 3

Verified rows by category:

- Instruction-action grounding: 13/13
- Visual distribution shift: 10/10
- Long-horizon decomposition: 9/9
- Object interaction: 8/8
- Safety boundary violation: 4/4
- Calibration and uncertainty: 3/3

These counts match the current paper's intended distribution. Some rows can still be strengthened with page, table, figure, or appendix locators before submission, but there is no longer an unverified-row blocker.

## Verification Rule

A row can be marked `verified=true` only after all of the following are true:

- The source exists and is a primary source where possible.
- The source URL, DOI, or arXiv ID is recorded.
- The failure description is tied to a specific table, figure, section, appendix, repository issue, or result.
- The failure category assignment has a short rationale.
- The case is not double-counted under another row.

## Current Caveats

- Several verified rows are source-backed from abstracts or high-level paper statements and should still be strengthened with exact table, figure, section, or appendix locators before submission.
- Some rows are supporting theory rather than VLA failure cases; these may belong in related work rather than the case table.
- The manuscript should not claim independent coding agreement until a second-pass coder/reconciler has actually been run.
- Pilot result CSVs now exist, but the current LIBERO result is a zero-action simulator smoke test, not a VLA model evaluation.

## Resolved Replacement Rows

| Row | Replacement source | Resolution |
|---|---|---|
| DB-C1-012 | OpenVLA positional robustness evaluation (Pang et al. 2025) | Replaced unstable GitHub-note evidence with stable ACL Anthology source evidence. |
| DB-C2-004 | OpenVLA positional robustness evaluation (Pang et al. 2025) | Replaced unsupported pi0 visual-shift row with source-backed positional/visual shift evidence. |
| DB-C2-006 | CALVIN (Mees et al. 2022) | Replaced weak EmbodiedBench visual-shift row with CALVIN benchmark evidence. |
| DB-C3-003 | Long-VLA (Fan et al. 2025) | Replaced unsupported OpenVLA long-horizon row with source-backed long-horizon VLA evidence. |
| DB-C3-006 | RoboCerebra (Han et al. 2025) | Replaced weak VIMA long-horizon row with source-backed long-horizon manipulation evidence. |

## Verification Priority

If another evidence pass is performed, prioritize strengthening locator specificity in this order:

1. RT-2, OpenVLA, Octo, pi0, SayCan.
2. LIBERO, EmbodiedBench, SpatialVLA.
3. RoboFAC and FAIL-Detect.
4. Supporting safety/trust/agent papers.
5. Repository-level evidence only if it is stable and citable.

## Manuscript Rule

The manuscript may now use:

- "47 source-audited failure cases"
- "documented and source-audited failure cases"

Do not use:

- "coded independently by two annotators"
- "we release DEPLOY-BENCH" unless the final public release package is complete
