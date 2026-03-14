# Task Note

## Title
Backend `users` vs UI `consumers` naming boundary

## Status
Accepted

## Decision
- Keep backend entity and admin fetch contracts under `users`.
- Use actor-specific labels such as `Consumers` in vendor/admin UI when the surface is intentionally scoped to consumer accounts.

## Reason
- On the backend, `users` is the canonical entity across:
  - super-admin
  - admin
  - vendor
  - consumer
- Role/type is the differentiation layer, not separate base entities.
- In the vendor/admin surface, the page in question is intentionally narrower than the backend model, so `Consumers` is the clearer UI label.

## Operational Rule
- Do not rename backend `users` contracts just to mirror a narrower UI label.
- Do not treat vendor/admin `Consumers` labeling as evidence that backend entity naming is wrong.
