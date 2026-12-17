# Vendor Onboarding State-Machine Operations

Set the shell variables used below from the AI checkout as described in [Local checkout paths](../CORE/SOURCE_OF_TRUTH.md#local-checkout-paths). Stop if a lookup fails.

The backend repository also carries the operator-facing copy at `backend/runbook/vendor-onboarding-state-machine.md` (relative to the backend sibling root). Keep both copies aligned when command behavior or runtime procedure changes.

## Scope

This runbook covers the explicit vendor onboarding state machine, its legacy-data backfill, persistent-worker reload requirements, and safe replay expectations.

## Backfill authority

The backend command is the only authority for reconciling legacy vendor/store/category facts.

    cd "$INFRA" && docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan vendor:backfill-onboarding --dry-run --report=/var/www/html/storage/app/reports/vendor-onboarding-backfill-dry-run.json

Review the JSON report before applying. Confirm:

- status is ok;
- transaction is rolled_back for dry-run;
- anomalies is empty or each anomaly has an explicit owner and resolution;
- state counts match the expected vendor/store/category population.

Apply only after the dry-run is clean.

    cd "$INFRA" && docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan vendor:backfill-onboarding --report=/var/www/html/storage/app/reports/vendor-onboarding-backfill-apply.json

Run the command again after applying. A clean replay should report zero created, zero updated, and all reconciled rows unchanged.

## Abandoned pending-attempt retention

The backend command `vendor:purge-abandoned-onboarding` is the only authority for deleting abandoned, unverified attempts. It targets only rows that are:

- older than the retention cutoff;
- still in `identity_verification_pending`;
- not attached to a user; and
- not attached to a store.

Preview candidates before a manual purge:

    cd "$INFRA" && docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan vendor:purge-abandoned-onboarding --days=30 --dry-run

Purge only after reviewing the candidate count and deployment/change-window context:

    cd "$INFRA" && docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan vendor:purge-abandoned-onboarding --days=30

The default retention window is 30 days and can be overridden with `--days`. The command permanently removes eligible rows because the onboarding table has a unique phone constraint; soft deletion would continue to block a later registration using the same phone. Verified, associated, newer, and non-pending rows are never eligible. The Vendor service provider schedules the command daily at 03:15 with `withoutOverlapping()` and `onOneServer()`.

## State and replay rules

- Registration and verification replay the same onboarding UUID; do not create a second attempt for the same phone or user.
- Invalid or expired OTP attempts must not advance onboarding or identity state.
- Store creation and category-authority synchronization are transactional and idempotent.
- A state-machine transition error is a domain failure; do not repair it by directly writing a different status.
- Keep reports for the deployment/change window and record anomaly disposition in the task verification report.

## Constraints and data review

Before adding non-null or additional unique constraints:

1. run the dry-run;
2. resolve all anomalies;
3. inspect PostgreSQL constraints and migration status;
4. verify a committed rerun reports only unchanged rows;
5. take the normal database backup/snapshot for the deployment.

The current onboarding table already enforces primary-key, unique-phone, unique-user, and user/store foreign-key constraints. The nullable user/store links are intentional for pre-association onboarding states and must not be tightened without a product/data decision.

## Compatibility contract boundaries

The canonical lifecycle projection is store.onboarding with state, next_action, and product_authoring_ready.

The vendor session and admin user-detail payloads no longer emit the legacy category_count or top-level product_authoring_ready fields. Their consumers and fallback logic were removed after onboarding backfill verification.

The product-import target-store contract still intentionally emits sellable_category_count and product_authoring_ready because it is a separate store-selection/readiness contract, not the vendor session lifecycle projection.

If that product-import contract is migrated later, treat it as a separate API change with its own consumer migration and tests.

## Octane reload

After any backend controller, model, serializer, command, or schema change, reload workers before runtime verification:

    cd "$INFRA" && docker compose --env-file .env --env-file env/.infra/.env -f docker-compose-dev.yaml exec frankenphp php artisan octane:reload

Then run the focused onboarding tests and the relevant vendor runtime/browser check.
