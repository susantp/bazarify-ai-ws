# Product Authoring Abstraction — Phase 0 Bootstrap and Contract Lock

Date: 2026-08-18
Status: complete

## Locked decisions

- The first implementation preserves the existing retail product family only.
- Each authorized leaf category resolves to one deterministic authoring profile.
- `store_categories` remains the authorization authority.
- Product SKU remains required and globally unique for every product family.
- Variant SKU and variant-related validation are capability-driven, while the existing retail contract remains compatible.
- Unsupported product types are rejected at the backend resolver boundary.
- The vendor capability profile is delivered after the backend profile contract and reuses that same contract.

## Runtime bootstrap evidence

- Backend runtime: Dockerized FrankenPHP image using PHP 8.5.
- Installed packages include Laravel 13.24.0, Laravel Boost 2.5.3, Pest 4.7.8, PHPUnit 12.5.33, and Larastan 3.10.0.
- Boost installation completed with guidelines, skills, and MCP enabled for Codex.
- Generated backend guidance was refreshed from stale Laravel 12/Pest 3 metadata to the installed Laravel 13/Pest 4 stack.
- Project-local MCP configuration invokes `artisan boost:mcp` through the Dockerized backend runtime because PHP and Composer are not installed on the host.
- Running local services: backend API, Postgres, PgBouncer, and Redis.
- Queue worker is reserved for queued bulk-import verification and is not required for the basic API/Boost bootstrap.
- Backend `.env.local` is ignored and local-only; tracked `.env` and `/etc/hosts` were not modified.
- Existing unrelated `modules_statuses.json` change remains untouched.
- The manual change is intentional: the irrelevant `Enum` entry was removed from `modules_statuses.json` and is included in the implementation scope.

## Verification

- `boost:install --help` confirmed the supported `--guidelines`, `--skills`, `--mcp`, and `--no-interaction` options.
- `boost:install --guidelines --skills --mcp --no-interaction` completed successfully.
- `artisan list` exposes `boost:mcp` and the MCP startup command.
- FrankenPHP health checks pass inside the API container.
- No Composer dependency change is retained from the Boost bootstrap; the unrelated Composer merge-hook update to `twilio/sdk` was reverted.

## Next phase

Implement the category-owned retail authoring profile and expose it through the existing authorized-category and product-authoring-context contracts.
