# Analysis

- The brain already anchors the canonical backend formatter command in `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/behavior-anchors.md`:
  - `docker compose -f ../../docker-compose-dev.yaml exec frankenphp vendor/bin/pint --dirty --format agent`
- What is missing is lifecycle force:
  - the command exists as a remembered runbook
  - but backend closeout does not yet treat the formatter run as mandatory discipline
- The user clarified the command itself is fine; the real issue is that agents have been missing the step after main backend code changes.

## Interpretation

- This slice should not change the formatter command.
- It should make the formatter run enforceable in governance/cleanup for repo-tracked backend code changes, while explicitly excluding docs-only backend slices.
