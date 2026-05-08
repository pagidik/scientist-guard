# Evidence Backlog

Updated: 2026-04-27

The evidence table is now 47/47 source-verified for the current DEPLOY-BENCH draft. The five previously blocked rows were replaced with stable source-backed evidence.

## Resolved Rows

| Row | Category | Resolution |
|---|---|---|
| DB-C1-012 | instruction_action_grounding | Replaced with OpenVLA positional robustness evaluation evidence from Pang et al. (ACL Anthology, 2025). |
| DB-C2-004 | visual_distribution_shift | Replaced unsupported pi0 visual-shift row with source-backed OpenVLA positional/visual shift evidence from Pang et al. (2025). |
| DB-C2-006 | visual_distribution_shift | Replaced weak EmbodiedBench visual-shift row with CALVIN source-backed benchmark evidence. |
| DB-C3-003 | long_horizon_decomposition | Replaced unsupported OpenVLA long-horizon row with Long-VLA source-backed evidence. |
| DB-C3-006 | long_horizon_decomposition | Replaced weak VIMA long-horizon row with RoboCerebra source-backed long-horizon manipulation evidence. |

## Remaining Evidence Polish

- Add exact table, figure, section, or appendix locators for rows currently justified from abstracts or high-level result statements.
- Do not claim independent coding agreement until a second coding pass is performed.
- Keep the pilot/smoke results separate from source evidence; they are artifact validation outputs, not literature evidence rows.
