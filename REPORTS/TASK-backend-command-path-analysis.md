# Backend Command Path Analysis

## Problem Statement
- Update the brain so future agents do not assume host-level `php` is available when backend verification should run through the Dockerized FrankenPHP runtime.

## Confirmed Facts
- Existing runbook already documents containerized backend test execution:
  - `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/backend-tests-runbook.md`
- Existing memory also contains containerized backend command anchors in change log and behavior anchors.
- The recent vendor product-flow verification hit an environment mismatch because `php` was not available in the host shell.
- The user clarified the preferred workspace-specific invocation pattern:
  - `dc -f $BAZZARIFY_DEV_PATH/docker-compose-dev.yaml exec frankenphp ...`

## Assumptions
- `dc` is an accepted local alias/wrapper in this environment.
- The main brain gap is not “containerized PHP unknown”, but “canonical workspace-specific command prefix not stated clearly enough”.

## Root Cause Analysis
- The brain had the container rule, but not the exact workspace-resolved command form future agents should prefer when they are not running from the backend directory.

## Affected Modules
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/backend-tests-runbook.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/change-log.md`
- `/Users/apache/techbizz/bazarify-ai-ws/TASK.md`

## Solution Strategy
- Add an explicit canonical command-prefix section using `$BAZZARIFY_DEV_PATH`.
- State that backend PHP commands should default to container execution via FrankenPHP, not host `php`.

## Side Effects
- Future agents should be less likely to under-verify backend changes because of host runtime assumptions.

## Verification Steps
- Re-read updated runbook and task state after patching.
