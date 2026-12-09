---
gist: "Read me when: you check a plan with the plan preflight, or you debug its CI job."
---

# Plan preflight

`scripts/plan_preflight.py` is an exact copy of the pinned checker. Do not edit it. Its tests are in `tests/test_plan_preflight.py`.

## Check one plan

```bash
python3 scripts/plan_preflight.py plans/<plan>
```

Replace `<plan>` with the plan directory name. Run this command before you start the steps of a plan.

## Check all plans

```bash
python3 scripts/plan_preflight.py --all
```

The `controls` job in `.github/workflows/context.yml` runs this command on each pull request and each push to `master`.

## Linters

The linter settings in `pyproject.toml` exclude the checker and its tests. They are copies of upstream files, so the linters must not change them.
