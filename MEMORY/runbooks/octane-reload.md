# Octane / FrankenPHP Worker Reload

Triage for post-edit runtime parity in persistent-worker PHP runtimes.

Related invariant: `MEMORY/invariants.md` -> `Persistent-Worker Reload Parity`.

## The Rule

Laravel Octane / FrankenPHP workers cache classes, controllers, service-container bindings, and serializer output shapes across requests. A source edit to a controller, serializer, DTO, middleware, route, or model is NOT live until workers are explicitly reloaded. Workers do not auto-reload on file change by default.

Any change that widens a backend payload (new leaf, new envelope field, new enum value in a serialized column, new optional field surfaced to the client) requires `php artisan octane:reload` inside the backend container before asserting the matching client-schema change works end-to-end.

## Canonical Reload Command

Works from any cwd:

```
docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp php artisan octane:reload
```

Fallback when `BAZZARIFY_DEV_PATH` is not set:

```
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec frankenphp php artisan octane:reload
```

## Diagnostic Signature

A client schema failure at a leaf that EXISTS in the freshly edited backend source (grep the controller and confirm the field is emitted) but is missing at runtime points at worker staleness, NOT at contract drift.

Reload workers first and re-reproduce before widening the schema defensively.

Never mask a real contract drift by making a new field optional on the client just because "it works after reload but not before" — that hides the reload requirement from the next agent and re-introduces the full defect class.

Correct order for any payload-widening change:

1. Edit backend source (controller / serializer / DTO).
2. Reload Octane inside the container.
3. Edit client schema to require the new field.
4. Verify end-to-end.

## Pre-Merge Check

Step 8 of the pre-merge checklist in `MEMORY/skills/api-envelope-contract/SKILL.md` is the worker-reload audit. Run it after any edit inside the `backend` sibling (`GOVERNANCE.md` -> `Sibling Repository Layout`).

## Composes With

- `MEMORY/runbooks/envelope-schema-debugging.md` — payload-leaf parity is the source-level rule; worker-reload is the runtime rule that makes it observable.
- `MEMORY/runbooks/binary-downloads.md` — after switching a route from `streamDownload` to `response()->download`, reload workers before re-testing.
