# Task Verification

## Title
Tune production Docker Compose for `t2.micro` survival

## Verification Performed
- Confirmed the production compose file still renders successfully after the memory/CPU/runtime changes.
- Confirmed the new total container memory budget is `708 MB`, leaving headroom for Docker, kernel memory, and swap spill on a `t2.micro`.
- Confirmed the production backend runtime is now explicitly memory-capped in compose instead of relying only on the baked image defaults.
- Confirmed the queue worker remains present and Redis-backed, but now has tighter memory and recycle controls.
- Confirmed Redis, Postgres, PgBouncer, and nginx all have lower steady-state memory/concurrency expectations than before.

## Checks Run
- `docker compose -f /Users/apache/techbizz/bazzarify-docker/docker-compose.yaml config`
  - passed
- `ruby -e 'limits=%w[64 32 64 80 160 96 20 192].map(&:to_i); puts limits.sum'`
  - returned `708`
- Manual config review of:
  - `/Users/apache/techbizz/bazzarify-docker/docker-compose.yaml`
  - `/Users/apache/techbizz/bazzarify-docker/redis/redis.conf`
  - `/Users/apache/techbizz/bazzarify-docker/postgres/postgresql.lowmem.conf`
  - `/Users/apache/techbizz/bazzarify-docker/pgbouncer/pgbouncer.ini`
  - `/Users/apache/techbizz/bazzarify-docker/nginx/nginx.conf`

## Verification Result
- The repository-level tuning changes for `t2.micro` survival were applied and the production compose file remains valid.
- No live remote EC2 boot, swap provisioning, or runtime smoke test was executed in this turn, so final confidence on real-world stability still depends on host-side deployment with swap enabled and post-deploy observation.
