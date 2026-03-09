# Incident Workflow

1. Capture the incident scope and impacted repositories.
2. Gather evidence from current code, memory, logs, and recent change context.
3. Persist analysis in `REPORTS/` and preserve long-term incident history in `MEMORY/` when appropriate.
4. Identify root cause, blast radius, and containment strategy.
5. Verify whether invariants were violated or missing.
6. Document remediation, verification, and follow-up guardrails.
7. Update runbooks, invariants, or anchors when the incident reveals a durable operating rule.
