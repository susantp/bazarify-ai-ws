# Git Branch Promotion

Use this runbook for phase branches, story branches, and `release-next` in any
Bazarify sibling. Resolve the repository root from `CORE/SOURCE_OF_TRUTH.md`.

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

## Story branch into `release-next`

Promotion requires its own explicit approval after presenting the story merge
gate. Then perform the merge from the local release branch:

```sh
git switch release-next
git status --short --branch
git merge --no-ff <story-branch>
```

Verify the resulting release commit and run the required post-merge checks,
then push the local release branch:

```sh
git push origin release-next
```

Never substitute `git push origin <story-branch>:release-next` or
`git push origin HEAD:release-next` for the local merge.

## Ref reconciliation before reporting completion

For each destination branch, compare all three values after pushing:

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
destination pushed, live remote SHA verified, and worktree clean. A successful
push alone does not prove that a local merge was performed.
