# Install sample_parse from the checkout

## Ralph loop prompt

> Read AGENTS.md and this plan’s goal, plan and spec. Check the approval state before execution.
> In the assigned worktree, read the step and its resume notes. Check Git status and history.
> Limit changes to the declared paths. Run the full gate. Fix in-scope failures without weakening a check.
> Record evidence for completed work. If interrupted, save progress and the next action. If blocked, record the decision needed.
> Commit the step on its branch. Keep logs and sensitive data outside the repository.

## Goal

Install the library and the `sample` command from the same package metadata on the host and in Docker.

## Done when

Both installation modes pass the library and CLI probes. The Docker image installs without patching project files and all existing checks pass.

## Out of scope

Keep the conversion order, output format, dependencies, project URLs and release metadata unchanged. Do not upload a distribution.
