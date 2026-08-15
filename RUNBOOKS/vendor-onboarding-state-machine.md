# Vendor Onboarding State-Machine Operations

## Scope

This runbook covers the explicit vendor onboarding state machine, its legacy-data backfill, persistent-worker reload requirements, and safe replay expectations.

## Backfill authority

The backend command is the only authority for reconciling legacy vendor/store/category facts.

    docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec frankenphp php artisan vendor:backfill-onboarding --dry-run --report=/var/www/html/storage/app/reports/vendor-onboarding-backfill-dry-run.json

Review the JSON report before applying. Confirm:

- status is ok;
- transaction is rolled_back for dry-run;
- anomalies is empty or each anomaly has an explicit owner and resolution;
- state counts match the expected vendor/store/category population.

Apply only after the dry-run is clean.

    docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec frankenphp php artisan vendor:backfill-onboarding --report=/var/www/html/storage/app/reports/vendor-onboarding-backfill-apply.json

Run the command again after applying. A clean replay should report zero created, zero updated, and all reconciled rows unchanged.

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

## Compatibility fields

The canonical lifecycle projection is store.onboarding with state, next_action, and product_authoring_ready.

Do not remove legacy fields yet:

- category_count remains displayed in remediation and admin detail surfaces;
- product_authoring_ready remains part of the separate product-import target-store contract;
- store guards retain a fallback for stores created before onboarding rows existed.

Remove each compatibility field only after its consumers and fallback tests are migrated in a separate slice.

## Octane reload

After any backend controller, model, serializer, command, or schema change, reload workers before runtime verification:

    docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml exec frankenphp php artisan octane:reload

Then run the focused onboarding tests and the relevant vendor runtime/browser check.
