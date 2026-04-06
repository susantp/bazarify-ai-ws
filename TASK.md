# Active Task

## Title
Tune production Docker Compose for `t2.micro` survival

## Status
Completed

## Scope
- re-budget the production `docker-compose.yaml` service limits so the full stack can survive on a `t2.micro`
- reduce production backend, queue, Redis, Postgres, PgBouncer, and nginx memory pressure without removing services
- preserve Redis-backed queue processing while accepting lower throughput
- document the micro-instance tradeoffs and required host-side swap assumption
- verify the production compose file still renders correctly after the tuning changes

## Reports
- `REPORTS/TASK-docker-compose-t2-micro-survival-implementation.md`
- `REPORTS/TASK-docker-compose-t2-micro-survival-verification.md`
