# Brain Self-Update Policy

The brain is a living engineering system. It must update itself when the system meaningfully changes.

## Update Triggers
The brain must update itself when any of the following happens:
- product intent becomes clearer or changes
- architecture direction changes
- route/domain ownership changes
- auth/session lifecycle changes
- backend contract or authoritative domain rule changes
- repeated incidents reveal a new stable pattern
- a workaround becomes a preferred solution or a preferred solution becomes obsolete
- cross-repository boundaries or responsibilities change
- a new principle, guardrail, or anti-pattern is discovered
- solution standards or preferred engineering approach become clearer
- brain-owned skill inventory, canonical skill content, or tool deployment mapping changes
- documentation refresh reveals that prior assumptions or preferred patterns are stale

## Minimum Required Update
When triggered, update the smallest authoritative set that keeps the brain truthful:
- `MEMORY/ACTIVE_CONTEXT.md` for active task truth (skip on pure read-only audits — see `TEMPLATES/ANALYZE_ONLY.md`)
- `REPORTS/` for analysis, implementation, verification, cleanup when persisted reporting is required
- `MEMORY/change-log.md` when behavior, architecture, or operating assumptions changed
- `INDEXES/skills.md` and the relevant canonical file under `SKILLS/` when reusable skill authority or content changed
- relevant `RUNBOOKS/` note when tool deployment targets or setup steps changed
- relevant `KNOWLEDGE/distilled/` note when a recurring pattern has materially evolved
- relevant directional notes in `KNOWLEDGE/` when purpose or preferred direction changed
- `KNOWLEDGE/INVARIANTS.md` only when the invariant itself changed
- `CORE/DIRECTIVES.md` only when a binding obligation changed (one-liner)

## Do Not Update Blindly
- Do not rewrite historical incident files to make them look current.
- Do not duplicate the same rule across many files when one source can remain authoritative.
- Do not promote a local workaround into a general rule without evidence.

## Practical Rule
After any non-trivial task, ask:
- Did behavior change?
- Did architecture direction change?
- Did our understanding change?
- Will a future agent make a worse decision if memory is not updated?
- Has Verification Gate sign-off been obtained for brain edits / commits?

If the answer to any knowledge question is yes, the brain must update itself before task closeout — **after** Verification Gate approval when brain writes or commits are involved.

## Chunking Rule
- If a task grows beyond one cleanly verifiable change set, the brain should prefer chunked execution by default.
- Chunk boundaries should follow real behavioral, architectural, or verification boundaries rather than arbitrary file counts.
- Future agents should not wait for the user to restate chunking preference when the task is obviously too large for one safe slice.

## Commit Rule (Verification Gate)
- Commit is **not** automatic after Verification.
- Present outcomes and wait for an explicit same-session user affirmative before Cleanup, Commit, or Documentation Update (`CORE/TASK_LIFECYCLE.md` → Verification Gate; `CORE/DIRECTIVES.md`).
- Defer commit when mixed unrelated repo state or intentionally unfinished dependent work remains — and say so in the gate presentation.

## Source References
- `CORE/DIRECTIVES.md`
- `CORE/TASK_LIFECYCLE.md`
- `CORE/SOURCE_OF_TRUTH.md`
- `MEMORY/change-log.md`
- `KNOWLEDGE/INVARIANTS.md`
- `INDEXES/skills.md`
