---
gist: "Read me when: you review parser test consolidation and measurements."
---

# Parser assertion reuse

The baseline trace found 73 parameter cases and 33 grouped parser calls. The grouped tests already cover 37 parameter rows, including repeated rows with the same input. The candidate retains 36 parameter cases and all 33 grouped calls: 69 parser calls per `test_common.py` run, down from 106. These counts follow the test definitions and assume the full test passes to completion. The assertion map gives each old input, expected value and exact candidate owner. It includes surviving parameter ID shifts. No common metadata read or fixture construction was repeated in this path. The unused `sample_strings` fixture was left unchanged: it has no suite consumer, so removing it gives no measured execution saving. No cache or shared mutable state was introduced; refresh and fixture isolation tests are not applicable.

The five grouped classes and documented `TestJsonParsing` selector remain. Their identity and regex assertions remain unchanged. The matrix and grouped methods both exercise the direct library API, not CLI formatting or process invocation. The package, examples, CLI and Docker paths are unchanged. Distinct spelling, accepted inputs, fallbacks, base formats and non-string inputs remain in either the matrix or grouped methods. No new type assertion is claimed where existing tests only compare equality.

## Verification

Using the native environment and flags described in the baseline, the complete `tests/` suite passed three times: 85 collected items and 80 subtests each, no skips. Wall times were 4.89, 5.19 and 5.18 seconds; baseline was 5.08, 5.04 and 5.40 seconds. This does not show a reliable full-suite speedup. The targeted parser suite ran three times from a scratch copy of the baseline and from the candidate, with the same interpreter, disabled plugin autoload and separate scratch caches. Baseline: 89 passed, wall 0.18, 0.15 and 0.16 seconds. Candidate: 52 passed, wall 0.16, 0.14 and 0.15 seconds. Process startup dominates these short measurements; they show reduced calls and test cases, not a robust timing claim.

Four independent scratch copies changed only the parser return for a selected input. Running the corresponding retained grouped method failed as expected: `true` returned integer 1 and failed identity; `/[a-z]+/` returned a string and failed regex type; `0xFF` returned 254 and failed value; `[unclosed` returned an empty string and failed fallback value. Each produced one pytest failure and exit 1. The tracked source and tests were not changed by these probes. These samples do not prove every assertion is mutation-sensitive; the row map supplies the complete comparison.

Whole Docker gate timings and exact coverage comparison are recorded separately by the plan driver. No live service or credentials were used.
