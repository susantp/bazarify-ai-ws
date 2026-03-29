# Product CSV Bulk Import Production Queue Follow-up

## Problem
- the CSV bulk import rollout already had Redis-backed async processing in dev
- production compose still lacked:
  - explicit `QUEUE_CONNECTION` wiring on the backend container
  - a dedicated long-lived queue worker process
- that meant production could silently fall back to the baked backend `.env` default of `sync`, which would keep imports functional but not truly background-processed

## Decision
- keep Redis as the queue broker
- wire production compose explicitly instead of depending on image-baked defaults
- run a dedicated `queue-worker` service alongside `frankenphp`

## Changes
- `docker-compose.yaml`
  - `frankenphp` now receives `QUEUE_CONNECTION: ${QUEUE_CONNECTION:-redis}`
  - new `queue-worker` service runs `php artisan queue:work redis --queue=default --sleep=1 --tries=1 --timeout=3600`
- `README.md`
  - documents the production queue runtime expectation for async import processing

## Why This Is The Right Shape
- async import processing belongs to infrastructure/runtime, not to a user-triggered worker lifecycle
- Redis is already part of the deployment stack, so this completes the production path instead of introducing a second queue model
- keeping queue connection explicit at compose level prevents drift against the baked backend `.env`
