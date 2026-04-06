# Task Implementation

## Title
Tune production Docker Compose for `t2.micro` survival

## Changes Applied
- Re-budgeted `/Users/apache/techbizz/bazzarify-docker/docker-compose.yaml` to a `708 MB` total container memory budget across the full production service set:
  - `redis` `64m`
  - `nginx` `32m`
  - `consumer` `64m`
  - `vendor` `80m`
  - `frankenphp` `160m`
  - `queue-worker` `96m`
  - `pgbouncer` `20m`
  - `postgres` `192m`
- Reduced CPU caps in the same compose file to match the low-throughput `t2.micro` target.
- Overrode production FrankenPHP startup in compose so the runtime now enforces:
  - `memory_limit=128M`
  - `--workers=1`
  - lower request body sizing through `PHP_POST_MAX_SIZE=32M`
- Tightened the dedicated queue worker so it remains present but uses lower memory and more frequent recycling:
  - `memory_limit=96M`
  - `--memory=64`
  - `--max-jobs=50`
  - `--max-time=1800`
- Reduced Redis memory pressure in `/Users/apache/techbizz/bazzarify-docker/redis/redis.conf`:
  - `maxmemory 64mb`
  - `maxmemory-policy allkeys-lru`
  - appendonly retained for durability
- Tightened Postgres low-memory tuning in `/Users/apache/techbizz/bazzarify-docker/postgres/postgresql.lowmem.conf`:
  - `shared_buffers = 32MB`
  - `work_mem = 1MB`
  - `maintenance_work_mem = 16MB`
  - `effective_cache_size = 96MB`
  - `temp_buffers = 2MB`
  - `max_connections = 15`
  - moderated temp/autovacuum logging noise
- Reduced PgBouncer pool sizes and noisy connection logging in `/Users/apache/techbizz/bazzarify-docker/pgbouncer/pgbouncer.ini`.
- Lowered nginx worker/process overhead in `/Users/apache/techbizz/bazzarify-docker/nginx/nginx.conf`:
  - `worker_processes 1`
  - lower worker connection count
  - smaller body size cap
  - disabled global access logging
- Added a production note to `/Users/apache/techbizz/bazzarify-docker/README.md` describing the micro-instance tradeoffs and required swap assumption.

## Implementation Notes
- The full service set remains intact; no service was removed from `docker-compose.yaml`.
- The tuning deliberately optimizes for low-concurrency survival, not responsiveness.
- Host-level swap and monitoring are still required operational follow-up; those controls were documented, not automated in this repo.
