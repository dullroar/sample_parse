---
gist: "Read me when: you check the proof that the test levels of this repository are declared and that the full level passes on the plan head."
---

# Declaration record

runner-commit: 866c80f162ca8697a345dbeb5933a33c8434e8ce
validator: ok
full-level: passed
ids-equal-to-audit: yes
verdict: fresh
regression: none

## Evidence

- Validator: `python3 -I <runner>/lib/levels.py validate test-levels.toml` printed `levels: ok test-levels.toml`.
- Full check at commit `726629fb53ed` (tree `9033f0bb3a9f`): `python3 -I <runner>/lib/checkpoint.py check . test-levels <scratch>/rt/test-levels <head> --level full` ended with `CHECK PASSED`. The four commands took 0.2, 0.2, 0.0 and 13.8 seconds.
- IDs: `python3 -I <runner>/lib/suite_ids.py compare <audit IDs> <check IDs>` printed `equal: 94 IDs before, 94 IDs after`.
- Verdict: `python3 -I <runner>/lib/evidence.py status . test-levels <scratch>/rt/test-levels` printed `verdict fresh` at that commit.
- Regression level: none. The only host-side test command is `python3 -m pytest tests/ -v`. The host `python3` has no `pytest`, so it was not run and it has no time. A regression level also needs a command that is fast and that does not use Docker. Next verification: run it in a virtual environment with the `dev` extra and record the time.
- Report fix: the log already had test IDs after one change. `scripts/test_docker.sh` passes `--env PYTEST_ADDOPTS=-v` to `docker run`. The Dockerfile and the pytest call are not changed. The audit says `report-split: no`.
- Skipped: hosted CI on the exact head. It does not run here. Next verification: read the `context` workflow run for the PR head SHA after the PR opens.
- `secret_guard.py --range` is in `ci_only`. It needs a pull request base and head.
