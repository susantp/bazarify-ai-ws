# Octane / FrankenPHP Worker Reload

Set the shell variables used below from the AI checkout as described in [Local checkout paths](../CORE/SOURCE_OF_TRUTH.md#local-checkout-paths). Stop if a lookup fails.

Triage for post-edit runtime parity in persistent-worker PHP runtimes.

Related invariant: `KNOWLEDGE/INVARIANTS.md` -> `Persistent-Worker Reload Parity`.

## The Rule

Laravel Octane / FrankenPHP workers cache classes, controllers, service-container bindings, and serializer output shapes across requests. A source edit to a controller, serializer, DTO, middleware, route, or model is NOT live until workers are explicitly reloaded. Workers do not auto-reload on file change by default.

Any change that widens a backend payload (new leaf, new envelope field, new enum value in a serialized column, new optional field surfaced to the client) requires `php artisan octane:reload` inside the backend container before asserting the matching client-schema change works end-to-end.

## Canonical Reload Command

Run from the infra repository root. Load both Compose interpolation files; the
infra-specific file alone is incomplete:

```
cd "$INFRA"
docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan octane:reload
```

## Diagnostic Signature

A client schema failure at a leaf that EXISTS in the freshly edited backend source (grep the controller and confirm the field is emitted) but is missing at runtime points at worker staleness, NOT at contract drift.

Reload workers first and re-reproduce before widening the schema defensively.

## Redis Eloquent cache serialization trap

The Laravel cache configuration may intentionally set
`cache.serializable_classes` to `false`. That is a security boundary: Redis
must not restore arbitrary serialized PHP objects. It also means a query cache
must not store Eloquent models, relationships, or Laravel collection objects.
If it does, a subsequent worker can return:

```text
The script tried to call a method on an incomplete object.
Illuminate\\Database\\Eloquent\\Collection
```

The safe application pattern is to cache transport-ready arrays or scalar
values. For paginated Eloquent queries, materialize each model with
`toArray()` before `cache()->remember()`, then build the paginator from the
cached arrays. Object-returning cache helpers must bypass caching while
`serializable_classes` is `false` unless they are redesigned around a
non-object representation. Do not broadly change `serializable_classes` to
`true` as a runtime workaround; that weakens the cache deserialization
boundary.

When this signature appears in local development:

1. Confirm `config('cache.serializable_classes')` and the active Redis cache
   database inside the backend container.
2. Reload Octane workers.
3. Delete only the affected application cache keys, not the whole Redis
   database, when the key set is known.
4. Request each affected backend endpoint twice; the second request proves a
   different worker can read the newly stored representation.
5. Verify the consumer BFF route and the native buyer runtime afterward.

Never mask a real contract drift by making a new field optional on the client just because "it works after reload but not before" — that hides the reload requirement from the next agent and re-introduces the full defect class.

Correct order for any payload-widening change:

1. Edit backend source (controller / serializer / DTO).
2. Reload Octane inside the container.
3. Edit client schema to require the new field.
4. Verify end-to-end.

## Pre-Merge Check

Step 8 of the pre-merge checklist in `SKILLS/api-envelope-contract/SKILL.md` is the worker-reload audit. Run it after any edit inside the `backend` sibling (`CORE/SOURCE_OF_TRUTH.md` -> `Sibling Repository Layout`).

## Composes With

- `RUNBOOKS/envelope-schema-debugging.md` — payload-leaf parity is the source-level rule; worker-reload is the runtime rule that makes it observable.
- `RUNBOOKS/binary-downloads.md` — after switching a route from `streamDownload` to `response()->download`, reload workers before re-testing.
