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
- `MEMORY/ACTIVE_CONTEXT.md` for active task truth
- `REPORTS/` for analysis, implementation, verification, cleanup
- `MEMORY/change-log.md` when behavior, architecture, or operating assumptions changed
- `MEMORY/agent-skills-registry.md` and the relevant canonical file under `SKILLS/` when reusable skill authority or content changed
- relevant `RUNBOOKS/` note when tool deployment targets or setup steps changed
- relevant `KNOWLEDGE/distilled/` note when a recurring pattern has materially evolved
- relevant directional notes in `MEMORY/` when purpose or preferred direction changed
- `KNOWLEDGE/INVARIANTS.md` only when the invariant itself changed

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
- Is the completed work slice committed with a message that preserves evolution history, or is there a documented reason it is not yet committed?

If the answer to any is yes, the brain must update itself before task closeout.

## Chunking Rule
- If a task grows beyond one cleanly verifiable change set, the brain should prefer chunked execution by default.
- Chunk boundaries should follow real behavioral, architectural, or verification boundaries rather than arbitrary file counts.
- Future agents should not wait for the user to restate chunking preference when the task is obviously too large for one safe slice.

## Commit Default Rule
- If a slice has completed analysis, planning, implementation, verification, cleanup, and documentation update, and no slice-local regression remains, commit should happen by default.
- Only defer commit when there is a clear reason such as mixed unrelated repo state or intentionally unfinished dependent work.

## Source References
- `CORE/DIRECTIVES.md`
- `CORE/LIFECYCLE.md`
- `MEMORY/change-log.md`
- `KNOWLEDGE/INVARIANTS.md`
