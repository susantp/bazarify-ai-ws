# Index

Use this index during TASK MODE read order:
1. Drift check against `MEMORY/.memory-baseline`
2. Relevant files in `MEMORY/`
3. Relevant files in `INDEX/`
4. Relevant files in `MAP/`
5. Minimal mapped code files only

Primary references:
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/invariants.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MAP/behavior-map.md` (merged authority; absorbed former `MEMORY/behavior-anchors.md`)
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/.memory-baseline`

Documentation policy:
- Reports in `MEMORY/behavioral-inconsistencies/` are immutable history. Update by new versioned file or `Addendum`, never overwrite/delete prior report content.

Product/SKU architecture references:
- PRIMARY CURRENT ARCHITECTURE: `docs/product-sku-architecture-current.md`
- HISTORICAL BASELINE ONLY: `REPORTS/TASK-product-sku-architecture-refactor-analysis.md`

Operational commands worth remembering:
- Legacy order-total drift check:
  - run `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml run --rm --entrypoint sh frankenphp -lc 'cd /app && php artisan order:backfill-grand-totals --dry-run'`
  - use this first to detect mismatched historical orders where persisted `grand_total` does not match stored monetary components
  - remediation details are recorded in `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/TASK-order-grand-total-legacy-remediation-verification.md`
