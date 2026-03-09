# Architecture Checklist

Use this checklist before structural or cross-repository changes.

## Required Checks
- Confirm the change respects the invariants defined in `MEMORY/invariants.md`.
- Confirm existing system contracts remain intact across mobile, consumer, vendor, and API boundaries.
- Evaluate cross-module and cross-repository side effects before implementation.
- Verify ownership boundaries remain consistent with the existing memory model.
- Confirm existing runbooks remain valid or identify which runbooks need updates.
- Check whether behavior anchors or the behavior map need references updated after the change.
- Confirm the change does not create a duplicate operational authority or parallel architecture.

## Reference Rule
- Reference `MEMORY/invariants.md` directly for architecture invariants. Do not restate or fork invariant content here.
