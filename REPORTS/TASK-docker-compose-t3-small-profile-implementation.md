# Implementation

- Updated `/Users/apache/techbizz/bazzarify-docker/docker-compose.yaml` to a modest `t3.small` resource profile:
  - increased `redis`, `nginx`, `consumer`, and `vendor` caps moderately
  - increased `frankenphp` container and PHP memory limit substantially
  - increased `queue-worker` container limit, PHP memory limit, and worker restart threshold
  - increased `postgres` and `pgbouncer` limits modestly
- Updated `/Users/apache/techbizz/bazzarify-docker/README.md`:
  - replaced the old `t2.micro` survival note with `t3.small` low-cost breathing-room guidance
  - kept expectations conservative and pointed larger workloads toward `t3.medium`
