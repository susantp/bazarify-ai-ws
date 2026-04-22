# Task Lifecycle

All non-trivial work follows this seven-phase lifecycle.

## 1. Issue Intake
- Capture the active task in `TASK.md`.
- Identify which repositories, modules, and memory records are in scope.
- Check `MEMORY/.memory-baseline` and `last_commit.txt` for drift context.

## 2. Analysis
- Read relevant entries from `INDEX/`, `MEMORY/`, and `MAP/` before proposing changes.
- Confirm facts from the sibling application repositories when the task touches runtime behavior, contracts, or architecture.
- Record confirmed facts and open assumptions in `REPORTS/` when persisted reporting is required.

## 3. Planning
- Create plan artifacts in `REPORTS/`.
- Plans must identify affected modules, side effects, verification strategy, and documentation impact.
- Structural or architectural work requires explicit architecture validation before implementation.
- If the work is too broad to verify or commit cleanly as one slice, split it into chunks during planning and give each chunk its own governed lifecycle.

## 4. Implementation
- Apply the smallest change set that satisfies the plan.
- Preserve existing authorities and avoid creating parallel systems.
- Keep implementation aligned with `MEMORY/invariants.md` and mapped ownership boundaries.

## 5. Verification
- Run the relevant checks for the affected repositories.
- Verify behavior, contracts, and side effects, not just file diffs.
- Persist verification findings in `REPORTS/` when the task is non-trivial.
- Present the verification outcome to the user (touched files, test/type-check results, any smoke result, any residual risk) and wait for explicit go-ahead before any Cleanup, Commit, or Documentation Update work happens. The lifecycle pauses here by default; the agent does not self-advance.

## 6. Cleanup
- Only enter this phase after the user has explicitly signed off on Verification. Do not pre-stage cleanup or commit work in parallel while waiting.
- Remove obsolete temporary artifacts created during the task.
- Ensure no tool-specific scratch directories or orphaned planning files remain outside `REPORTS/`.
- Confirm the workspace is left in an operable state for the next agent.
- Prepare coherent commits for the completed task slice when repository state allows it.
- Commit messages should describe the real behavioral or architectural change, not just the file activity.
- For chunked work, cleanup and commit should happen per chunk when possible rather than waiting for the whole larger program of work to finish.
- Once the user has signed off on the slice, commit is the expected closeout action — do not leave a signed-off slice uncommitted.

## 7. Documentation Update
- Update documentation whenever architecture, workflow, or operational expectations changed.
- Prefer appending to the established memory model instead of rewriting historical files.
- Architecture validation is required before structural changes and must be reflected in the final task documentation.
- When the task changes governed code or memory and the repository state is cleanly sliceable, close the lifecycle with a meaningful commit so git history reflects system evolution.
