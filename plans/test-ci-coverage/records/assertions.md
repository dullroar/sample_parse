---
gist: "Read me when: you audit consolidated parser assertions and IDs."
---

# Assertion ownership

Each row gives the baseline parameter ID suffix, input and expected value, and the candidate owner. Expand a bracketed suffix with `tests/test_common.py::TestParseStringToTyped::test_parse`. Expand a grouped owner with `tests/test_common.py::`. The baseline record contains the complete old IDs. All rows exercise the direct library API with in-memory inputs under native pytest and the Docker `check` gate. The requirement is R2 and the invariant is the listed expected value; regex values also require a compiled pattern and its pattern text. Grouped singleton checks use `is`; regex grouped checks use `isinstance` and pattern equality. The matrix helper uses equality except for paired regex patterns. No CLI format, entry point, or example assertion is claimed by this map. All 16 grouped method IDs and assertions remain unchanged.

| Old suffix | Input | Expected | Candidate owner |
| --- | --- | --- | --- |
| `[{"key": "value"}-expected0]` | `'{"key": "value"}'` | `{'key': 'value'}` | `TestJsonParsing::test_json_object` |
| `[{"a": 1, "b": 2}-expected1]` | `'{"a": 1, "b": 2}'` | `{'a': 1, 'b': 2}` | `[{"a": 1, "b": 2}-expected0]` |
| `[{}-expected2]` | `'{}'` | `{}` | `[{}-expected1]` |
| `[[1, 2, 3]-expected3]` | `'[1, 2, 3]'` | `[1, 2, 3]` | `TestJsonParsing::test_json_array` |
| `[[]-expected4]` | `'[]'` | `[]` | `[[]-expected2]` |
| `[["a", "b", "c"]-expected5]` | `'["a", "b", "c"]'` | `['a', 'b', 'c']` | `[["a", "b", "c"]-expected3]` |
| `[true-True]` | `'true'` | `True` | `TestJsonParsing::test_json_primitives` |
| `[false-False]` | `'false'` | `False` | `TestJsonParsing::test_json_primitives` |
| `[null-None]` | `'null'` | `None` | `TestJsonParsing::test_json_primitives` |
| `[42-42_0]` | `'42'` | `42` | `TestNumberParsing::test_integer_parsing` |
| `[3.14-3.14_0]` | `'3.14'` | `3.14` | `TestNumberParsing::test_float_parsing` |
| `[-10--10]` | `'-10'` | `-10` | `[-10--10]` |
| `[-0.5--0.5]` | `'-0.5'` | `-0.5` | `[-0.5--0.5]` |
| `[1e10-10000000000.0_0]` | `'1e10'` | `10000000000.0` | `TestNumberParsing::test_float_parsing` |
| `[1.5e-3-0.0015]` | `'1.5e-3'` | `0.0015` | `[1.5e-3-0.0015]` |
| `[True-True0]` | `'True'` | `True` | `TestPythonLiterals::test_python_booleans_and_none` |
| `[False-False]` | `'False'` | `False` | `TestPythonLiterals::test_python_booleans_and_none` |
| `[None-None0]` | `'None'` | `None` | `TestPythonLiterals::test_python_booleans_and_none` |
| `[(1, 2, 3)-expected18]` | `'(1, 2, 3)'` | `(1, 2, 3)` | `TestPythonLiterals::test_python_tuples` |
| `[()-expected19]` | `'()'` | `()` | `TestPythonLiterals::test_python_tuples` |
| `[("a", "b")-expected20]` | `'("a", "b")'` | `('a', 'b')` | `[("a", "b")-expected7]` |
| `[{1, 2, 3}-expected21]` | `'{1, 2, 3}'` | `{1, 2, 3}` | `TestPythonLiterals::test_python_sets` |
| `[{42}-expected22]` | `'{42}'` | `{42}` | `TestPythonLiterals::test_python_sets` |
| `[[1, 2, 3]-expected23]` | `'[1, 2, 3]'` | `[1, 2, 3]` | `TestJsonParsing::test_json_array` |
| `[/hello/-hello]` | `'/hello/'` | `re.compile('hello')` | `[/hello/-hello]` |
| `[/[a-z]+/-[a-z]+]` | `'/[a-z]+/'` | `re.compile('[a-z]+')` | `TestRegexParsing::test_slash_delimited_regex` |
| `[/^test$/-^test$]` | `'/^test$/'` | `re.compile('^test$')` | `[/^test$/-^test$]` |
| `[[a-z]+-[a-z]+]` | `'[a-z]+'` | `re.compile('[a-z]+')` | `TestRegexParsing::test_metacharacter_regex` |
| `[\\d{3}-\\d{3}]` | `'\\d{3}'` | `re.compile('\\d{3}')` | `[\\d{3}-\\d{3}]` |
| `[^start-^start]` | `'^start'` | `re.compile('^start')` | `[^start-^start]` |
| `[end$-end$]` | `'end$'` | `re.compile('end$')` | `[end$-end$]` |
| `[(group)-(group)]` | `'(group)'` | `re.compile('(group)')` | `[(group)-(group)]` |
| `[a\|b-a\|b]` | `'a\|b'` | `re.compile('a\|b')` | `[a\|b-a\|b]` |
| `[.*-.*]` | `'.*'` | `re.compile('.*')` | `[.*-.*]` |
| `[3.14-3.14_1]` | `'3.14'` | `3.14` | `TestNumberParsing::test_float_parsing` |
| `[.5-0.5]` | `'.5'` | `0.5` | `TestNumberParsing::test_float_parsing` |
| `[1e10-10000000000.0_1]` | `'1e10'` | `10000000000.0` | `TestNumberParsing::test_float_parsing` |
| `[1E10-10000000000.0]` | `'1E10'` | `10000000000.0` | `[1E10-10000000000.0]` |
| `[1e-10-1e-10]` | `'1e-10'` | `1e-10` | `[1e-10-1e-10]` |
| `[-3.14--3.14]` | `'-3.14'` | `-3.14` | `TestNumberParsing::test_negative_numbers` |
| `[+2.5-2.5]` | `'+2.5'` | `2.5` | `[+2.5-2.5]` |
| `[0.0-0.0]` | `'0.0'` | `0.0` | `[0.0-0.0]` |
| `[0-0]` | `'0'` | `0` | `[0-0]` |
| `[42-42_1]` | `'42'` | `42` | `TestNumberParsing::test_integer_parsing` |
| `[-7--7]` | `'-7'` | `-7` | `TestNumberParsing::test_negative_numbers` |
| `[+10-10]` | `'+10'` | `10` | `[+10-10]` |
| `[0xFF-255]` | `'0xFF'` | `255` | `TestNumberParsing::test_integer_parsing` |
| `[0xff-255]` | `'0xff'` | `255` | `[0xff-255]` |
| `[0x10-16]` | `'0x10'` | `16` | `[0x10-16]` |
| `[0o10-8]` | `'0o10'` | `8` | `TestNumberParsing::test_integer_parsing` |
| `[0O77-63]` | `'0O77'` | `63` | `[0O77-63]` |
| `[0b101-5]` | `'0b101'` | `5` | `TestNumberParsing::test_integer_parsing` |
| `[0B1010-10]` | `'0B1010'` | `10` | `[0B1010-10]` |
| `[  hello  -  hello  ]` | `'  hello  '` | `'  hello  '` | `[  hello  -  hello  ]` |
| `[  42  -42]` | `'  42  '` | `42` | `[  42  -42]` |
| `[\t3.14\n-3.14]` | `'\t3.14\n'` | `3.14` | `[\t3.14\n-3.14]` |
| `[-]` | `''` | `''` | `TestEdgeCases::test_empty_string` |
| `[   -   ]` | `'   '` | `'   '` | `TestEdgeCases::test_whitespace_only` |
| `[not a number-not a number]` | `'not a number'` | `'not a number'` | `TestEdgeCases::test_invalid_json_fallback` |
| `[{invalid}-{invalid}]` | `'{invalid}'` | `re.compile('{invalid}')` | `[{invalid}-{invalid}]` |
| `[[unclosed-[unclosed]` | `'[unclosed'` | `'[unclosed'` | `TestEdgeCases::test_invalid_json_fallback` |
| `[{"bad": invalid}-{"bad": invalid}]` | `'{"bad": invalid}'` | `re.compile('{"bad": invalid}')` | `[{"bad": invalid}-{"bad": invalid}]` |
| `[hello-hello]` | `'hello'` | `'hello'` | `TestRegexParsing::test_plain_word_not_regex` |
| `[world-world]` | `'world'` | `'world'` | `TestRegexParsing::test_plain_word_not_regex` |
| `[foo-foo]` | `'foo'` | `'foo'` | `[foo-foo]` |
| `[abc-abc]` | `'abc'` | `'abc'` | `[abc-abc]` |
| `[123-123]` | `'123'` | `123` | `[123-123]` |
| `[42-42_2]` | `42` | `42` | `TestEdgeCases::test_passthrough_non_strings` |
| `[3.14-3.14_2]` | `3.14` | `3.14` | `TestEdgeCases::test_passthrough_non_strings` |
| `[True-True1]` | `True` | `True` | `[True-True]` |
| `[None-None1]` | `None` | `None` | `[None-None]` |
| `[input_val71-expected71]` | `[1, 2, 3]` | `[1, 2, 3]` | `TestEdgeCases::test_passthrough_non_strings` |
| `[input_val72-expected72]` | `{'key': 'value'}` | `{'key': 'value'}` | `TestEdgeCases::test_passthrough_non_strings` |

Every retained matrix row appears above, including IDs that changed due to row removal or duplicate suffix removal. Every removed row maps to a grouped method, including repeated inputs. The retained input and expected expressions match the old rows in order. The grouped assertions were compared to the listed input and expected output; no distinct positive, fallback, format, type or value case is intentionally removed. `True`, `False` and `None` identity and both regex type and pattern assertions remain in the unchanged grouped methods. Non-string passthrough equality remains unchanged. See reuse.md for test runs and mutation probes.
