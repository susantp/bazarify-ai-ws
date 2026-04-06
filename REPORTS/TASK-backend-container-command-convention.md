# Backend Container Command Convention

## Objective
Persist a brain-owned operating rule so future agents use the correct command entrypoint for the real core backend container instead of improvising between the backend repo, the consumer proxy repo, or host-shell PHP.

## Decision
- Real backend command execution means the `frankenphp` service in `bazzarify-docker`.
- The preferred command form is:
  - `docker compose -f "$BAZZARIFY_DEV_PATH/docker-compose-dev.yaml" exec frankenphp ...`
- This convention is preferred because it works from any current working directory when the shell has `BAZZARIFY_DEV_PATH` exported.
- If that environment variable is unavailable in the current shell, agents should fall back to:
  - `docker compose -f "/Users/apache/techbizz/bazzarify-docker/docker-compose-dev.yaml" exec frankenphp ...`

## Brain Update
- Updated `/Users/apache/techbizz/bazarify-ai-ws/AGENTS.md` with an always-on operating rule covering:
  - backend means `bazzarify-docker` / `frankenphp`
  - do not confuse backend command execution with the `bazzarify-consumer` proxy repository
  - prefer the environment-variable compose path, with an absolute-path fallback

## Verification
- Verified the convention matches the user-provided command shape.
- Verified the absolute-path fallback works in this shell environment where `BAZZARIFY_DEV_PATH` was not available to the agent shell.
