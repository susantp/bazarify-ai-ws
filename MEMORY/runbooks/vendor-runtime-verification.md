# Vendor Runtime Verification Runbook

Date: 2026-03-11

## Canonical Command
From `/Users/apache/techbizz/bazzarify-vendor` run:

```bash
bun dev --port 3001
```

## Operational Rule
- Use this command when vendor changes need runtime/browser verification.
- Do not assume `tsc`, lint, or build alone are enough for route, hydration, form-flow, or interaction-sensitive work.
- Prefer running the vendor app locally before closing tasks that involve:
  - route transitions
  - auth/store prerequisite flow
  - form behavior
  - variant/image interactions
  - hydration-sensitive rendering

## Typical Use
1. `cd /Users/apache/techbizz/bazzarify-vendor`
2. `bun dev --port 3001`
3. Open the relevant vendor flow in the browser.
4. Verify the actual runtime behavior, not just static correctness.

## Authenticated Runtime Shortcut
- The local vendor app still exposes a `Dev Login` button on `/login` when `NEXT_PUBLIC_ENVIRONMENT="development"` is active.
- Treat that as a convenience path, not the primary verification contract.
- Prefer the persona-backed CLI and browser helpers below for repeatable verification because they do not depend on whichever single account the button currently targets.

## CLI Auth Shortcut
- For authenticated HTTP and SSR verification without browser interaction, use:

```bash
bun run auth:session -- --persona vendor_no_store
bun run auth:session -- --persona vendor_with_store_no_categories
bun run auth:session -- --persona vendor_with_store_with_categories
```

- This helper lives at `/Users/apache/techbizz/bazzarify-vendor/scripts/vendor-auth-session.ts`.
- It logs in through the real vendor auth endpoint, fetches the real vendor user, and produces a signed `session` cookie/header for curl-based checks.
- It automatically sends the local-only verification throttle-bypass header for the approved seeded personas.
- Use it for:
  - protected route access checks
  - redirect verification
  - rendered HTML/SSR validation
- Do not treat it as a substitute for browser verification when the task depends on client interaction or UI behavior.

## Browser Auth Shortcut
- For authenticated browser behavior checks, use:

```bash
bun run verify:browser:auth
bun run verify:browser:auth -- --persona vendor_with_store_with_categories --visit /products/create --no-expect-path
```

- This helper lives at `/Users/apache/techbizz/bazzarify-vendor/scripts/vendor-browser-auth-check.ts`.
- It bootstraps a real authenticated browser session from the CLI auth helper and then verifies the requested vendor route in Playwright.
- Use browser auth when the task depends on:
  - click/submit interaction
  - client-side redirects
  - hydration-sensitive rendering
  - visible UI state after authentication
- Default verification path:
  - `vendor_no_store` visiting `/products/create` expects `/store-required`
- Store-backed verification can target other personas and paths explicitly.

## Verification Personas
- Prefer deterministic seeded verification personas for recurring vendor states.
- Canonical persona set:
  - `vendor_no_store`
  - `vendor_with_store_no_categories`
  - `vendor_with_store_with_categories`
- Use these personas for repeatable local verification before inventing temporary data.
- Persona seed authority lives in backend seeding, not ad hoc local records.

## Local Auth Throttle Bypass
- Vendor auth throttling remains enabled by default.
- For local verification only, the backend now allows a narrow throttle bypass when all of these are true:
  - environment is local/development
  - the request carries the explicit verification header
  - the credential belongs to one of the seeded verification personas
- The CLI helper sends this header automatically; the browser helper inherits it through the CLI session flow.
- This is verification infrastructure, not a general-purpose local auth bypass.
- If limiter state was created before this bypass existed, clear it once locally:

```bash
docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec -T frankenphp php artisan cache:clear
```

## Ephemeral Fixture Rule
- Use ephemeral test data only when a scenario is too specific for the canonical seeded personas.
- Ephemeral fixtures must be created programmatically and cleaned up after verification.
- Do not leave ad hoc fake records behind in shared local development state unless they are intentionally promoted into seeded verification personas.

## Selection Rule
- Use seeded personas for common flows:
  - store prerequisite
  - post-store onboarding
  - category-authorized product authoring
- Use ephemeral fixtures for uncommon or highly specific edge cases:
  - one-off data corruption scenarios
  - temporary migration/backfill validation
  - unusual authorization combinations not meant to persist

## Relationship To Static Checks
- Static checks remain useful:
  - `bunx tsc --noEmit`
  - `bunx eslint ...`
- But runtime-sensitive vendor tasks should not be considered fully verified until local browser behavior is checked when feasible.

## Hidden Error Reveal Rule
- If the browser only shows a generic segment-level failure (for example the product-route error boundary saying “An unexpected error occurred while loading this segment”), do not guess from the fallback text alone.
- Add narrow logging at the real runtime boundary first:
  - route page bootstrap
  - server action or fetch wrapper
  - route-local error boundary
- Prefer logs that include:
  - route identifier
  - entity uuid/slug if relevant
  - whether each bootstrap payload resolved or returned an envelope error
  - error digest/message/stack where available
- Then reload once and use the vendor dev-server terminal output as the primary signal.
- Remove or reduce those temporary diagnostics after the root cause is found.

## Related UI Guidance
- For vendor/admin UI work that benefits from `shadcn` registry discovery or canonical pattern lookup, see:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-shadcn-mcp-runbook.md`

## Generated Cache Recovery
- If stale Next-generated artifacts in `.next/` block verification, type generation, or route typing, it is safe to remove them.
- `.next/` is generated output, not source-of-truth application code.
- Prefer the smallest recovery first when practical:
  - remove the specific stale generated file if one path is clearly at fault
  - rerun `bunx next typegen .` to regenerate route metadata
- If the generated state is broadly inconsistent, deleting `.next/` and rerunning the relevant Next command is acceptable.
- Do not treat `.next/` cleanup as a product fix; treat it as verification-environment recovery.
