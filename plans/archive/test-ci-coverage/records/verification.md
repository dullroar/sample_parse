# Verification

Compared baseline `0cc7baef731164d83def5a75d6912cbac8deb28a` and guidance candidate `f115336aebfa63072543deabcc40715c99f37fd7` in separate clean detached clones. Each timed run used the existing `bash scripts/test_docker.sh` gate with the same warm build dependencies. The runner used an uncounted warmup on each side and reversed the order in pair 2. The stock Docker command builds the tracked tree and runs pytest and the context shim in a read-only, network-disabled container.

| Pair | Baseline | Candidate |
| --- | ---: | ---: |
| 1 | 7.92 s | 7.93 s |
| 2 | 8.06 s | 8.23 s |
| 3 | 8.01 s | 7.86 s |
| Median | 8.01 s | 7.93 s |

The baseline ranged from 7.92 to 8.06 seconds and the candidate from 7.86 to 8.23 seconds. The sample does not show a consistent faster complete gate. The uncounted candidate warmup took 39.81 seconds because the new tree rebuilt the development and controls layers. Measured pairs used the warmed layers for both revisions.

The complete pytest count moved from 122 to 85. The candidate retained 36 parameter cases, all 16 grouped methods and all 33 infrastructure tests. Both native revisions passed 80 subtests. The [assertion map](assertions.md) reconciles all 73 baseline parameter IDs against the exact collected IDs. Every non-parameter ID matched. A separate instrumented parser run recorded a reduction from 106 to 69 direct calls, with identical sets of 69 typed input and output records. The [negative probes](reuse.md) verified that the retained grouped tests still detect the selected identity, regex, integer and fallback failures.

Supplemental coverage.py 7.18.0 runs inside the existing Docker image recipe compared exact executable line and branch sets for all three source modules. The sets matched. `common.py` executed 44 of 46 statements and all eight branches. `__init__.py` executed all five statements. The automated suite has no direct CLI coverage. Another isolated Docker comparison executed 11 installed `sample` invocations for the readme examples, version, JSON serialization and invalid arguments. Exit codes, standard output and standard error matched byte-for-byte, including both usage errors and the existing serialization diagnostic. These smoke probes are separate from the timed gate and the coverage measurement.

The local tracked guard, context shim and active plan preflight also passed. The two stock hosted workflow jobs remain `check` and `controls` for PRs and pushes to `master`. The Docker path, environment, workflow steps, triggers and check names are unchanged. Branch rules require these two jobs in strict mode. There are no artifacts or deploy stages in this workflow.

## Hosted implementation candidate

[PR #10](https://github.com/dullroar/sample_parse/pull/10) had base `0cc7baef731164d83def5a75d6912cbac8deb28a`, implementation head `33ae346acad9437f46c8663ca70a4ef699ff71d2` and synthetic candidate `cc61ce44f25a13b217dd17757f75cdc88f1b2ddb`. The candidate had the recorded base and head parents and its tree matched the head tree.

- `.github/workflows/context.yml` attempt 1 completed with `check` (success), `controls` (success). The job log confirms checkout `cc61ce44f25a13b217dd17757f75cdc88f1b2ddb`. [Actions run](https://github.com/dullroar/sample_parse/actions/runs/49042012695)

The archive update requires an independent exact-head run before merge. The PR keeps that final hosted result and merge record.
