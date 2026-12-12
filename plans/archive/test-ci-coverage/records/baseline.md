---
gist: "Read me when: you compare the test gate with the measured baseline."
---

# Baseline

Candidate: `0cc7baef731164d83def5a75d6912cbac8deb28a`. Tests ran from the repository root on Linux WSL2 x86_64. System Python 3.12.3 has no pytest. Native tests used an existing separate Python 3.12.13 environment with pytest 9.2.0 and Click 8.5.1; no dependencies were installed. Plugin autoload was disabled. This environment is not the stock Docker environment, so compare like with like. There is no cold native environment setup measurement. No live service, credentials or production inputs were used.

## Native inventory and repeat

Command: `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 <existing-python> -m pytest tests/ -v --basetemp=<scratch> -o cache_dir=<scratch>`. Each run used a fresh scratch directory. Wall times were 5.08, 5.04 and 5.40 seconds; pytest reported 4.97, 4.93 and 5.28 seconds. Each run passed 122 collected items and 80 subtests, with no skips or failures. `--collect-only -q` reported 122 items: 89 in `test_common.py`, 12 in `test_plan_preflight.py`, and 21 in `test_secret_guard.py`. The 89 comprise 73 parameter cases and 16 grouped tests. Subtests are additional outcomes, not collected test items. The inventory gives the collected pytest IDs. For `test_secret_guard.py`, join the file, class and method columns with `::` to reproduce the exact ID. Duplicate-value suffixes come from pytest.

```text
tests/test_common.py::TestParseStringToTyped::test_parse[{"key": "value"}-expected0]
tests/test_common.py::TestParseStringToTyped::test_parse[{"a": 1, "b": 2}-expected1]
tests/test_common.py::TestParseStringToTyped::test_parse[{}-expected2]
tests/test_common.py::TestParseStringToTyped::test_parse[[1, 2, 3]-expected3]
tests/test_common.py::TestParseStringToTyped::test_parse[[]-expected4]
tests/test_common.py::TestParseStringToTyped::test_parse[["a", "b", "c"]-expected5]
tests/test_common.py::TestParseStringToTyped::test_parse[true-True]
tests/test_common.py::TestParseStringToTyped::test_parse[false-False]
tests/test_common.py::TestParseStringToTyped::test_parse[null-None]
tests/test_common.py::TestParseStringToTyped::test_parse[42-42_0]
tests/test_common.py::TestParseStringToTyped::test_parse[3.14-3.14_0]
tests/test_common.py::TestParseStringToTyped::test_parse[-10--10]
tests/test_common.py::TestParseStringToTyped::test_parse[-0.5--0.5]
tests/test_common.py::TestParseStringToTyped::test_parse[1e10-10000000000.0_0]
tests/test_common.py::TestParseStringToTyped::test_parse[1.5e-3-0.0015]
tests/test_common.py::TestParseStringToTyped::test_parse[True-True0]
tests/test_common.py::TestParseStringToTyped::test_parse[False-False]
tests/test_common.py::TestParseStringToTyped::test_parse[None-None0]
tests/test_common.py::TestParseStringToTyped::test_parse[(1, 2, 3)-expected18]
tests/test_common.py::TestParseStringToTyped::test_parse[()-expected19]
tests/test_common.py::TestParseStringToTyped::test_parse[("a", "b")-expected20]
tests/test_common.py::TestParseStringToTyped::test_parse[{1, 2, 3}-expected21]
tests/test_common.py::TestParseStringToTyped::test_parse[{42}-expected22]
tests/test_common.py::TestParseStringToTyped::test_parse[[1, 2, 3]-expected23]
tests/test_common.py::TestParseStringToTyped::test_parse[/hello/-hello]
tests/test_common.py::TestParseStringToTyped::test_parse[/[a-z]+/-[a-z]+]
tests/test_common.py::TestParseStringToTyped::test_parse[/^test$/-^test$]
tests/test_common.py::TestParseStringToTyped::test_parse[[a-z]+-[a-z]+]
tests/test_common.py::TestParseStringToTyped::test_parse[\\d{3}-\\d{3}]
tests/test_common.py::TestParseStringToTyped::test_parse[^start-^start]
tests/test_common.py::TestParseStringToTyped::test_parse[end$-end$]
tests/test_common.py::TestParseStringToTyped::test_parse[(group)-(group)]
tests/test_common.py::TestParseStringToTyped::test_parse[a|b-a|b]
tests/test_common.py::TestParseStringToTyped::test_parse[.*-.*]
tests/test_common.py::TestParseStringToTyped::test_parse[3.14-3.14_1]
tests/test_common.py::TestParseStringToTyped::test_parse[.5-0.5]
tests/test_common.py::TestParseStringToTyped::test_parse[1e10-10000000000.0_1]
tests/test_common.py::TestParseStringToTyped::test_parse[1E10-10000000000.0]
tests/test_common.py::TestParseStringToTyped::test_parse[1e-10-1e-10]
tests/test_common.py::TestParseStringToTyped::test_parse[-3.14--3.14]
tests/test_common.py::TestParseStringToTyped::test_parse[+2.5-2.5]
tests/test_common.py::TestParseStringToTyped::test_parse[0.0-0.0]
tests/test_common.py::TestParseStringToTyped::test_parse[0-0]
tests/test_common.py::TestParseStringToTyped::test_parse[42-42_1]
tests/test_common.py::TestParseStringToTyped::test_parse[-7--7]
tests/test_common.py::TestParseStringToTyped::test_parse[+10-10]
tests/test_common.py::TestParseStringToTyped::test_parse[0xFF-255]
tests/test_common.py::TestParseStringToTyped::test_parse[0xff-255]
tests/test_common.py::TestParseStringToTyped::test_parse[0x10-16]
tests/test_common.py::TestParseStringToTyped::test_parse[0o10-8]
tests/test_common.py::TestParseStringToTyped::test_parse[0O77-63]
tests/test_common.py::TestParseStringToTyped::test_parse[0b101-5]
tests/test_common.py::TestParseStringToTyped::test_parse[0B1010-10]
tests/test_common.py::TestParseStringToTyped::test_parse[  hello  -  hello  ]
tests/test_common.py::TestParseStringToTyped::test_parse[  42  -42]
tests/test_common.py::TestParseStringToTyped::test_parse[\t3.14\n-3.14]
tests/test_common.py::TestParseStringToTyped::test_parse[-]
tests/test_common.py::TestParseStringToTyped::test_parse[   -   ]
tests/test_common.py::TestParseStringToTyped::test_parse[not a number-not a number]
tests/test_common.py::TestParseStringToTyped::test_parse[{invalid}-{invalid}]
tests/test_common.py::TestParseStringToTyped::test_parse[[unclosed-[unclosed]
tests/test_common.py::TestParseStringToTyped::test_parse[{"bad": invalid}-{"bad": invalid}]
tests/test_common.py::TestParseStringToTyped::test_parse[hello-hello]
tests/test_common.py::TestParseStringToTyped::test_parse[world-world]
tests/test_common.py::TestParseStringToTyped::test_parse[foo-foo]
tests/test_common.py::TestParseStringToTyped::test_parse[abc-abc]
tests/test_common.py::TestParseStringToTyped::test_parse[123-123]
tests/test_common.py::TestParseStringToTyped::test_parse[42-42_2]
tests/test_common.py::TestParseStringToTyped::test_parse[3.14-3.14_2]
tests/test_common.py::TestParseStringToTyped::test_parse[True-True1]
tests/test_common.py::TestParseStringToTyped::test_parse[None-None1]
tests/test_common.py::TestParseStringToTyped::test_parse[input_val71-expected71]
tests/test_common.py::TestParseStringToTyped::test_parse[input_val72-expected72]
tests/test_common.py::TestJsonParsing::test_json_object
tests/test_common.py::TestJsonParsing::test_json_array
tests/test_common.py::TestJsonParsing::test_json_primitives
tests/test_common.py::TestRegexParsing::test_slash_delimited_regex
tests/test_common.py::TestRegexParsing::test_metacharacter_regex
tests/test_common.py::TestRegexParsing::test_plain_word_not_regex
tests/test_common.py::TestNumberParsing::test_float_parsing
tests/test_common.py::TestNumberParsing::test_integer_parsing
tests/test_common.py::TestNumberParsing::test_negative_numbers
tests/test_common.py::TestEdgeCases::test_empty_string
tests/test_common.py::TestEdgeCases::test_whitespace_only
tests/test_common.py::TestEdgeCases::test_invalid_json_fallback
tests/test_common.py::TestEdgeCases::test_passthrough_non_strings
tests/test_common.py::TestPythonLiterals::test_python_booleans_and_none
tests/test_common.py::TestPythonLiterals::test_python_tuples
tests/test_common.py::TestPythonLiterals::test_python_sets
tests/test_plan_preflight.py::PreflightCliTests::test_all_checks_only_active_folders_with_steps
tests/test_plan_preflight.py::PreflightCliTests::test_bad_input_exits_two
tests/test_plan_preflight.py::PreflightCliTests::test_clean_and_done_fixtures_pass
tests/test_plan_preflight.py::PreflightCliTests::test_lane_fails_with_gate_of_independent_step
tests/test_plan_preflight.py::PreflightCliTests::test_note_is_counted_but_visible_only_on_request
tests/test_plan_preflight.py::PreflightCliTests::test_overlap_fails_with_gate_of_one_member
tests/test_plan_preflight.py::GraphTests::test_ancestor_of_only_one_member_cannot_witness_a_conflict
tests/test_plan_preflight.py::GraphTests::test_block_inline_and_quoted_values_parse_the_same
tests/test_plan_preflight.py::GraphTests::test_dependency_cycle_gets_a_diagnostic
tests/test_plan_preflight.py::GraphTests::test_done_or_unknown_dependencies_do_not_connect_live_steps
tests/test_plan_preflight.py::GraphTests::test_segment_overlap
tests/test_plan_preflight.py::GraphTests::test_transitively_ordered_pairs_are_ignored
tests/test_secret_guard.py  TestRules  test_each_rule
tests/test_secret_guard.py  TestRules  test_generic_formats
tests/test_secret_guard.py  TestRules  test_generic_needs_length_and_entropy
tests/test_secret_guard.py  TestRules  test_placeholders
tests/test_secret_guard.py  TestRules  test_private_key_kinds
tests/test_secret_guard.py  TestExceptions  test_allow_entry_needs_reason
tests/test_secret_guard.py  TestExceptions  test_fingerprint_allow
tests/test_secret_guard.py  TestExceptions  test_inline_allow_needs_reason
tests/test_secret_guard.py  TestFiles  test_binary_file
tests/test_secret_guard.py  TestFiles  test_forbidden_names
tests/test_secret_guard.py  TestFiles  test_large_file
tests/test_secret_guard.py  TestFiles  test_npmrc_with_token
tests/test_secret_guard.py  TestFiles  test_unreadable_file
tests/test_secret_guard.py  TestModes  test_bad_range_and_not_a_repo
tests/test_secret_guard.py  TestModes  test_history
tests/test_secret_guard.py  TestModes  test_new_ref
tests/test_secret_guard.py  TestModes  test_range_added_and_removed
tests/test_secret_guard.py  TestModes  test_range_forbidden_file_and_spaces
tests/test_secret_guard.py  TestModes  test_staged
tests/test_secret_guard.py  TestModes  test_tracked
tests/test_secret_guard.py  TestRedaction  test_secret_never_printed
```

## Inputs, ownership and boundaries

`tests/conftest.py` declares `sample_strings`, but no test requests it; it is constructed zero times in this suite. The 73-entry `PARSE_TEST_CASES` list is constructed at import. The parameter test calls the parser 73 times. The 16 grouped tests call it 33 more times, for 106 direct parser calls in the complete `test_common.py` run. Those are in-memory arguments: the parser does not read input files, hash input, start subprocesses or validate an external input artifact. JSON, AST, regex compilation and numeric parsing are internal ordered attempts, not separately measured reads. The other test modules exercise plan preflight and secret guard, including subprocess and file operations; the total subprocess count and per-stage parser timings were not instrumented.

Within the parameter matrix, identical input and expected pairs repeat for `[1, 2, 3]`, `3.14`, `1e10` and `42` (all strings). Each grouped-test parser input also occurs in the matrix: JSON object, array, true/false/null; slash and unwrapped `[a-z]+`; `hello`, `world`; `3.14`, `.5`, `1e10`, `42`, `0xFF`, `0o10`, `0b101`, `-7`, `-3.14`; empty and whitespace strings, `not a number`, `[unclosed`; non-string 42, 3.14, list and dict; Python True/False/None, tuples `(1, 2, 3)` and `()`, and sets `{1, 2, 3}` and `{42}`. These compare the same direct API and values in the same native or Docker suite. However, the grouped boolean and None assertions use identity, whereas the matrix uses equality. Its regex checks explicitly assert compiled type and pattern; the matrix helper checks pattern when both values are patterns. Preserve those stronger contracts when mapping assertions. Equality of numeric values alone does not establish exact type. Preserve distinct spelling, literal syntax, base, invalid/fallback and regex boundaries, not just equal resulting values. README documents the `TestJsonParsing` class as a filtered command and names all five grouped classes; keep these entry points. The grouped methods are candidates to own equivalent matrix assertions when their checks cover the same contract. Map every removed case to its exact retained owner and retain stronger identity and regex assertions. README test counts will need a separate update if the collected count changes.

README library examples call the direct API six times. The documented CLI uses four single-value commands, one three-value batch, and two JSON-output commands: nine parser inputs in seven CLI invocations. `sample_parse.cli` invokes the parser once per single value or per batch element, then formats type names, regex, JSON or batch records. These CLI effects and process/entry-point behavior are distinct from a direct Python equality assertion even where input bytes match. `examples.py` calls the parser 28 times per complete run: 21 through `print_example`, two passthrough calls and five config entries. These are demonstrations, not assertions; retain pedagogically distinct examples and do not deduplicate their output against test assertions.

## Hosted jobs

At baseline, authenticated read-only inspection found ruleset 27270352 requiring strict `check` and `controls`. Workflow `context` runs both jobs on pull requests and pushes to master. In hosted master run 49005991629, `controls` began about 4 seconds after creation and ran 7 seconds; checkout took about 1 second, `check_context` with cold pinned-controls setup about 4 seconds, and preflight and tracked guard each less than 1 second. `check` began about 7 seconds after creation and ran 61 seconds; checkout took about 2 seconds, context with cold setup about 5 seconds, and Docker build and test 52 seconds. PR range guard steps were skipped under their expected PR-only condition. Docker reported Python 3.12.3, pytest 9.2.0, and 122 passed in 7.22 seconds. There were no release or artifact stages in this workflow. One historical run is not three repeat measurements.

The Docker build uses Ubuntu 24.04, unpinned project/dev dependency minimums and the pinned deterministic-controls commit `3a2e9f3d95136958c54f73c831e84b971fc9a054`. Docker applies a package-name correction only to its install copy. CI invokes `bash scripts/test_docker.sh`; its container runs pytest then `python scripts/check_context.py`. The local native repeat is not a substitute for that full path.

## Local Docker gate

`scripts/test_docker.sh` builds from the tracked tree and runs the image with networking disabled and a read-only filesystem. The first local run took 54.98 seconds. It rebuilt apt and Python dependency layers using cached Ubuntu 24.04 base digest `562111b88caa79c71391c0c4d3c2114a7d5c35915c20561fd893cb1e07929e6b`. Three subsequent warm runs took 7.69, 7.29 and 7.29 seconds, with pytest durations of 4.90, 4.85 and 4.83 seconds. All runs passed 122 collected items and the five context result groups. The Docker summary does not report the successful subtest count. The separate native comparison records the 80 subtests. Docker used Python 3.12.3, Click 8.5.1 and pytest 9.2.0.
