# Next Steps

## Continue On A New Laptop

```powershell
git clone https://github.com/pagidik/scientist-guard.git
cd scientist-guard
python .\experiments\toy_scientist_guard.py
python .\deploy-bench\tools\validate_artifact.py
```

The repo is intentionally self-contained for the current phase. It does not require the original `clawd` workspace.

## Immediate Work Queue

1. Build the CAD mini-benchmark.
2. Add 50 prompt/candidate CAD cases.
3. Implement local CadQuery execution checks.
4. Add Scientist-Guard decisions over CAD candidates.
5. Produce accepted-invalid and rejected-valid metrics.
6. Only then spend cloud GPU money on OpenVLA/LIBERO.

## First CAD Benchmark Shape

Suggested file layout:

```text
cad-bench/
  prompts/
    seed_prompts.csv
  candidates/
    hand_seeded/
  tools/
    run_cad_checks.py
    scientist_guard_cad.py
    summarize_cad_results.py
  results/
```

Minimum labels:

- syntax_valid;
- executable;
- valid_solid;
- dimension_match;
- constraint_match;
- manufacturable_warning;
- accepted_by_guard;
- guard_decision;
- guard_rationale.

## Paper Decision Rule

If CAD results are strong first, target a CAD/manufacturing venue.

If robotics results become strong later, make CAD the supporting domain and push toward a robotics venue.

Do not submit with only symbolic DEPLOY-BENCH evidence.
