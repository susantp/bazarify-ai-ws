# Git Branch Promotion

Use this runbook for phase branches, story branches, and `release-next` in any
Bazarify sibling. Resolve the repository root from `CORE/SOURCE_OF_TRUTH.md`.

## CB-03A2 security gate policy

The following policy is approved for beta but **not yet implemented or
enforced**. The Gitleaks rollout, exact-version pin, all-branch coverage,
required checks, sanitized output and Brain exception register are planned in
the [CB-03A2 plan](../REPORTS/TASK-closed-beta-cb-03a2-gitleaks-plan.md).
Do not report a control as active without implementation and verification.

- Direct feature-branch pushes are allowed. A post-push scan may report after
  that ref advanced, so a failed check must block controlled delivery into a
  story branch.
- Feature-to-story delivery retains an explicit approval and destination
  merge. Require passing scanner checks for the feature tip and relevant
  destination before the merge. Never push a source refspec to the story.
- Application `release-next` and production branches are PR-only with required
  checks and no direct pushes. GitHub protection settings need separate
  explicit owner authorization and verified private-repository capability.
  Until those protections are authorized, enabled and checked, stop app
  release/production promotion; the policy target is not technically enforced.
- Brain direct pushes to `main` remain allowed during beta, subject to the
  approved scanner gate once it is implemented. This is not permission to
  disclose raw findings.
- Every finding, version mismatch, scanner execution error or sanitization
  failure blocks promotion. No automatic bypass is allowed. The user alone
  approves narrow, unexpired exclusions during beta.

## Before a merge

1. Work from the owning repository root and confirm it with `git rev-parse
   --show-toplevel`.
2. Inspect `git status --short --branch`, `git branch --show-current`, and
   `git worktree list --porcelain`. Do not switch away from uncommitted work or
   move a branch checked out in another worktree.
3. Fetch `origin` before comparing remote state. In the managed shell, request
   elevated access before the first GitHub network command as required by
   `CORE/DIRECTIVES.md`.
4. Confirm the exact feature, story, and release branch names and their base
   commits from repository refs and the active task report. Do not infer a
   destination from the current branch name.
5. Complete verification and present the Verification Gate. Wait for explicit
   approval for each merge separately.

## Feature branch into story branch

After approval to merge the feature:

Under the approved CB-03A2 target, require green scanner results before this
controlled story delivery. The existing protected-branch merge procedure
remains subject to the separate authorization and enforcement evidence above.

```sh
git switch <story-branch>
git status --short --branch
git merge --no-ff <feature-branch>
```

Resolve and verify any merge result before pushing. Push the story branch from
its local branch:

```sh
git push origin <story-branch>
```

Never substitute `git push origin <feature-branch>:<story-branch>` or
`git push origin HEAD:<story-branch>`. Those commands move a remote destination
without performing the required local branch merge.

## Application story branch into `release-next` (PR-only)

Application `release-next` promotion is PR-only under the approved CB-03A2
target. It also requires its own explicit product/release approval after the
story verification gate and separate owner authorization plus verified branch
protection. Until the latter evidence exists, stop. Once protections are
active:

1. Open a PR from the verified story tip into `release-next`.
2. Require Gitleaks and all configured release checks to pass; no direct push,
   local merge-and-push, source refspec or bypass is allowed.
3. Complete the explicit release approval and merge through the protected PR.
4. Fetch and reconcile the live destination SHA. Update a lagging local branch
   only with `git merge --ff-only origin/release-next` and rerun required
   post-merge checks.

For repositories outside the application beta policy, use their separately
approved workflow; do not infer an exception from this section.

## Application production branch

Production branch delivery is PR-only with required checks and no direct
pushes under the approved CB-03A2 target. Require the release approval, a
verified `release-next` source, passing scanner/release checks, and separately
authorized and verified branch protection. If capability or enforcement is
unknown, stop and report the evidence gap; do not treat the policy text as
proof that GitHub rejects direct pushes.

## Ref reconciliation before reporting completion

For each destination branch, compare local, tracking and live values after a
push or protected PR merge:

```sh
git rev-parse refs/heads/<branch>
git rev-parse refs/remotes/origin/<branch>
git ls-remote origin refs/heads/<branch>
```

They must identify the same commit. Also confirm that the source commit is an
ancestor of the destination and that `git status --short --branch` is clean.
If a local branch is behind its tracking ref, verify ancestry, then update it
with a normal fast-forward merge from that branch:

```sh
git switch <branch>
git merge --ff-only origin/<branch>
```

Do not use `git branch -f`, `reset`, or a remote refspec to make refs appear
aligned. If local and remote refs diverge, stop and report the exact SHAs
before changing either.

Completion claims must distinguish verified facts: local merge performed,
protected PR merged or local merge performed as applicable, live remote SHA
verified, and worktree clean. A successful push or a green check alone does
not prove that an approved destination merge occurred.
