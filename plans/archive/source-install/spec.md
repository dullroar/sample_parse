# Install sample_parse from the checkout

Status: complete. The maintainer authorized execution on 2026-12-30.
See the [step record](./steps/01-install.md#record) for verification.

## Goal and exclusions

Install the library and the `sample` command from the same package metadata on the host and in Docker.

Keep the conversion order, output format, dependencies, project URLs and release metadata unchanged. Do not upload a distribution.

## Requirements

### R1. Install the library and command

- **Basis** — Documented in `pyproject.toml` under `[project.scripts]`, `sample_parse/__init__.py` and the CLI examples in `README.md`.
- **Example** — The library returns the integer 123 for `"123"`. The installed `sample parse 123` prints `int: 123` and exits successfully.
- **Acceptance** — Run the step’s two installation probes from outside the checkout.

### R2. Use the same package declaration in Docker

- **Basis** — Inferred from the difference between `pyproject.toml` and the `sed` command in `Dockerfile`. The maintainer can confirm this constraint.
- **Example** — The Docker build installs the unmodified project with its existing development extra.
- **Acceptance** — Review the Dockerfile diff for metadata rewrites and run the stock Docker suite.

## Constraints and assumptions

The executor needs Bash, Python 3 with venv support, a working package source or cache, and Docker. A network failure leaves installation unverified.

## Domain challenge

**Suspicious result.** An import from the checkout can pass even if the installed package is missing. Use an isolated interpreter and a temporary copy of the build inputs. The second requirement covers the case that a narrow fix could miss.

## Delegated authority

After approval, the executor can edit the paths in [the step](./steps/01-install.md), run the checks and commit locally. Preserve the requirements, gate and existing assertions. Publication and changes to shared services are outside this plan.

## Acceptance and evidence

Protect the step gate, both acceptance checks and the existing Docker and context checks. Run the entire gate on the integrated result. Record the candidate revision, date, commands and outcomes in the step. Identify any unavailable or skipped check separately.

## Escalate when

Ask for a decision if the repair requires changing dependencies, the public API or release metadata, if a protected check cannot pass as written or if the work needs a wider scope.

## Exceptions and retirements

None. Retain all existing checks. Update the current guides when the behavior changes.
