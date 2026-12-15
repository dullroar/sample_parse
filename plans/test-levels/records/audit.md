# Audit record

base-commit: d350d67a19361652998b8b1a16154f925e8940d1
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
run-1-seconds: 15.2
run-1-exit: 0
run-1-ids: none
run-1-id-hash: none
run-2-seconds: 8.1
run-2-exit: 0
run-2-ids: none
run-2-id-hash: none
run-3-seconds: 7.9
run-3-exit: 0
run-3-ids: none
run-3-id-hash: none
report-split: no
collect-refused: error: <scratch>/run1.log: no test
collect-refused: error: <scratch>/run2.log: no test
collect-refused: error: <scratch>/run3.log: no test
median-seconds: 8.1
ids-equal: unknown
result: fail (ids not read)

## Notes

- Tests that hosted CI does not run: none. The Docker job runs `pytest tests/` and `scripts/check_context.py` through `bash scripts/test_docker.sh`.
- Why the IDs were not read: the Dockerfile runs `python -m pytest tests/` without `-v`. The log has no test IDs. `f02-declare` adds `-v` to that command and runs the audit again.
- Commands not run on the host: `python3 -m pytest tests/ -v`. The default host `python3` has no `pytest` module, so it exited with an import error. No time was measured.
- Host-side command without Docker: not confirmed. A host command needs an environment with the `dev` extra installed. Its time is not known. Next verification: run `python3 -m pytest tests/ -v` in a virtual environment with the `dev` extra, and record the time.
- Audit run order: the first two attempts reported `scratch directory is not empty`. The cause is not known. The record comes from the third attempt, with a new scratch path.
