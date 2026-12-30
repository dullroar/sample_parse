---
id: 01-install
status: pending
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
evidence: ""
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

Record the failing baseline, the candidate revision and the final gate result with the date. Keep the step pending until execution begins. If interrupted, record the remaining work here.

## Resume notes

None.
