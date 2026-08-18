# Architecture Checklist

Use this checklist before structural or cross-repository changes.

## Required Checks
- Confirm the change respects the invariants defined in `KNOWLEDGE/INVARIANTS.md`.
- Confirm existing system contracts remain intact across mobile, consumer, vendor, and API boundaries.
- Evaluate cross-module and cross-repository side effects before implementation.
- Verify ownership boundaries remain consistent with the existing memory model.
- Confirm existing runbooks remain valid or identify which runbooks need updates.
- Check whether behavior anchors or the behavior map need references updated after the change.
- Confirm the change does not create a duplicate operational authority or parallel architecture.
- Confirm the chosen approach is proportionate to the problem and not over-engineered.
- Prefer battle-tested patterns already consistent with the ecosystem unless there is a strong reason to deviate.
- Confirm that any technology-sensitive decision is aligned with current authoritative documentation for the relevant framework/library/platform when drift risk exists.
- Confirm module boundaries remain meaningful and responsibilities are not leaking across UI, transport, domain, and persistence layers.
- Prefer framework-light core logic when possible; keep framework coupling at the boundary unless it is the real owner of the behavior.

## Cross-Repository Ownership Review

- Identify whether the behavior is domain logic, deployment orchestration, or serving-process behavior.
- Place the implementation in the repository that owns that responsibility.
- Keep infrastructure-specific invocation separate from backend business implementation.
- Verify the design remains valid if Docker is replaced by CI/CD, Kubernetes, a VM, or another deployment platform.

## Reference Rule
- Reference `KNOWLEDGE/INVARIANTS.md` directly for architecture invariants. Do not restate or fork invariant content here.
