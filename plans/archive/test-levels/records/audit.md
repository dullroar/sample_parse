# Audit record

base-commit: 673ac863bcacced22611d6932068bf2617e1cf95
python-version: 3.12.3
suite-command: bash scripts/test_docker.sh
id-format: pytest-verbose
runs: 3
ci-command: context.yml: python3 scripts/check_context.py
ci-command: context.yml: python3 scripts/plan_preflight.py --all
ci-command: context.yml: python3 scripts/secret_guard.py --tracked
ci-command: context.yml: python3 scripts/secret_guard.py --range "$BASE_SHA..$HEAD_SHA"
ci-command: context.yml: python3 scripts/secret_guard.py --tracked
ci-command: context.yml: python3 scripts/secret_guard.py --range "$BASE_SHA..$HEAD_SHA"
ci-command: context.yml: python3 scripts/check_context.py
ci-command: context.yml: bash scripts/test_docker.sh
run-1-seconds: 14.5
run-1-exit: 0
run-1-ids: 94
run-1-id-hash: a2b95fa97f07078b
run-2-seconds: 7.9
run-2-exit: 0
run-2-ids: 94
run-2-id-hash: a2b95fa97f07078b
run-3-seconds: 8.8
run-3-exit: 0
run-3-ids: 94
run-3-id-hash: a2b95fa97f07078b
report-split: no
median-seconds: 8.8
ids-equal: yes
result: pass

## Notes

- Tests that hosted CI does not run: none. The Docker job runs `pytest tests/` and `scripts/check_context.py` through `bash scripts/test_docker.sh`.
- Change since the first audit: `scripts/test_docker.sh` passes `--env PYTEST_ADDOPTS=-v` to `docker run`. The pytest call in the image now prints test IDs. The Dockerfile is not changed. The base commit above includes this change and the parity test `tests/test_levels_parity.py` (94 IDs, 85 before the parity test).
- Commands not run on the host: `python3 -m pytest tests/ -v`. The default host `python3` has no `pytest` module. No time was measured.
- Host-side command without Docker: not confirmed. A host command needs an environment with the `dev` extra installed. Next verification: run `python3 -m pytest tests/ -v` in a virtual environment with the `dev` extra, and record the time.
