---
id: 01-install
status: done
depends_on: []
touches:
  - pyproject.toml
  - Dockerfile
  - README.md
  - LEARNTHIS.md
lane: none
requirements: [R1, R2]
gate: set -eu; unset PYTHONPATH; root="$PWD"; d=$(mktemp -d); trap 'rm -rf -- "$d"' EXIT; mkdir "$d/src"; cp -R pyproject.toml README.md sample_parse "$d/src/"; cd "$d"; for kind in editable regular; do python3 -m venv "$kind"; if test "$kind" = editable; then "$kind/bin/python" -m pip install -e ./src; else "$kind/bin/python" -m pip install ./src; fi; "$kind/bin/python" -I -c 'import sample_parse as s; v=s.parse_string_to_typed("123"); assert type(v) is int and v == 123'; result=$("$kind/bin/sample" parse 123); test "$result" = "int:"' 123'; done; cd "$root"; bash scripts/test_docker.sh
claimed_by: ""
claimed_at: ""
evidence: "2026-12-30 gate passed at 1c08bdcaf859. Both installs and Docker passed. See Record."
---

# Install sample_parse from the checkout

## Change

- Reproduce the missing package error in a temporary build directory. Keep the package name and the console entry point.
- Map the existing import directory in the package list. Remove the Docker rewrite and its comment. Keep the existing build isolation and test command.
- Update the installation notes and runnable examples in both guides. Remove only the obsolete workaround.

## Do not change

Keep the conversion order, output format, dependencies, project URLs and release metadata unchanged. Do not upload a distribution. Preserve the gate and stay within the declared paths.

## Already done by earlier steps

None. This is the only step.

## Done when

Both installation modes pass the library and CLI probes. The Docker image installs without patching project files and all existing checks pass.

## Record

On 2026-12-30, the editable install at `20c3b20ebeaf` failed in a temporary
source copy. The command `python -m pip install -e ./src` reported
`error: package directory './sample' does not exist`.

The complete gate above passed on the clean candidate
`1c08bdcaf85969ed4dd524846050a726a5ee914e` on 2026-12-30.

- R1. Both installs passed in separate virtual environments outside the
  checkout with `PYTHONPATH` unset. The library returned the integer 123.
  The installed `sample parse 123` printed `int: 123` and exited with zero.
  A separate regular install also passed after the source directory moved.
- R2. `git diff 20c3b20 1c08bdc -- Dockerfile pyproject.toml` confirmed
  that Docker uses the same package list without a rewrite.
  `bash scripts/test_docker.sh` passed 94 tests and 80 subtests with no
  skips. The container context checks passed.
- `python3 scripts/secret_guard.py --tracked`, `python3 scripts/check_context.py`
  and `python3 scripts/plan_preflight.py --all` passed. The guide's
  `python -m pip install -e ".[dev]"`, `python -m pip check`, examples
  and CLI commands also passed in a temporary copy.

## Resume notes

None.
