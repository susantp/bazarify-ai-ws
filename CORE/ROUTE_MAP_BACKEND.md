# Route Map — Backend

Sibling key / root: see `CORE/SOURCE_OF_TRUTH.md` (authored absolute path: `/Users/apache/techbizz/bazzarify/src/backend`)
Remote: `git@github.com:susantp/ecommerce.git`  
See `CORE/SOURCE_OF_TRUTH.md`. Git ops target this root, not `bazzarify-docker`.

## Load When

Laravel/PHP API work, Modules, DTOs, Octane/FrankenPHP app code, backend tests, envelope producers.

## Mandatory Context

- `KNOWLEDGE/INVARIANTS.md` → Contract And Envelope, Auth, API Contract Parity, Edge-Layer Envelope Parity, Binary-*, Persistent-Worker Reload Parity, User-Visible Atomicity
- `MAP/behavior-map.md` → Response Envelope And DTO Contract; Vendor/Admin API Surface; Consumer Domain API Surface; Route Namespace Contracts
- `SKILLS/laravel-simplifier/SKILL.md` (every PHP edit)
- `SKILLS/api-envelope-contract/SKILL.md` when touching response shape
- `RUNBOOKS/octane-reload.md`, `RUNBOOKS/backend-tests-runbook.md`, `RUNBOOKS/binary-downloads.md`, `RUNBOOKS/envelope-schema-debugging.md`, `RUNBOOKS/tenant-host-resolution.md` as relevant
- `MEMORY/DO_NOT_REPEAT.md` (backend≠docker, path guessing)

## Code Anchors

- Bootstrap: `/Users/apache/techbizz/bazzarify/src/backend/bootstrap/app.php`
- Modules: `/Users/apache/techbizz/bazzarify/src/backend/Modules/*`
- DTOs: `/Users/apache/techbizz/bazzarify/src/backend/app/DTOs/*`
- Envelope traits: `/Users/apache/techbizz/bazzarify/src/backend/Modules/Core/app/Traits/JsonResponseHandler.php`
- Auth module: `/Users/apache/techbizz/bazzarify/src/backend/Modules/AuthManagement/**`
- Route providers: `/Users/apache/techbizz/bazzarify/src/backend/Modules/*/app/Providers/RouteServiceProvider.php`

## Runtime (not git)

Compose + FrankenPHP live under infra sibling — see `CORE/ROUTE_MAP_INFRA.md`.  
Pint closeout (from infra root; replace the path list with the changed PHP files): `docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp vendor/bin/pint Modules/.../ChangedFile.php --format agent`. The FrankenPHP image has no Git binary, so `pint --dirty` cannot discover changed files there.

## Distilled

- `KNOWLEDGE/distilled/api-contracts-and-canonicalization.md`
- `KNOWLEDGE/distilled/auth-and-session-lifecycle.md`
- `KNOWLEDGE/distilled/verification-and-runtime-stability.md`
- `KNOWLEDGE/distilled/backend-laravel-model-conventions.md`
- `KNOWLEDGE/distilled/vendor-onboarding-state-machine-roadmap.md`

## Subroutes

| Subroute | Focus |
|---|---|
| `modules-http` | Module HTTP controllers/routes |
| `dto-envelope` | ResponseDTO / DataDTO / MetaDataDTO |
| `auth-sanctum` | AuthManagement |
| `octane-runtime` | Reload parity (pair with infra map) |
| `backend-tests` | PHPUnit / containerized test runs |
