# Verification

- Rendered the updated production compose successfully:
  - `cd /Users/apache/techbizz/bazzarify-docker && docker compose -f docker-compose.yaml config`
- Verified the resulting profile remains intentionally conservative:
  - still single-node
  - still low-concurrency oriented
  - materially more headroom for `frankenphp`, `queue-worker`, and `postgres` than the old micro profile
