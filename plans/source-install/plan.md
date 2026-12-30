---
gist: "Read me when: repairing source installs and removing the Docker packaging workaround."
---

# Install sample_parse from the checkout

The package table names `sample`, but the import directory is `sample_parse`. Docker rewrites its own copy. A successful container build can hide a broken local install.

## Approach

Correct the explicit package list in `pyproject.toml`. Remove the install-time rewrite in `Dockerfile`. Check both an editable install and a regular install in separate virtual environments. Run both clients outside the source directory with `PYTHONPATH` unset.

See the [goal](./goal.md) and [specification](./spec.md) before execution.

## Steps

| Step | Goal | Depends on |
| --- | --- | --- |
| [01-install](./steps/01-install.md) | Install the library and the `sample` command from the same package metadata on the host and in Docker. | None |

## Parallelism

One step owns the fix, its verification and the related documentation. Run it in a separate worktree.

## Risks

An import from the checkout can pass even if the installed package is missing. Use an isolated interpreter and a temporary copy of the build inputs.
