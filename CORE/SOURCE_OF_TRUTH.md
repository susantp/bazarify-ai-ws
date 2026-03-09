# Source Of Truth

Use the following order when documents disagree:

1. `GOVERNANCE.md`
2. Active task reports in `REPORTS/`
3. `MEMORY/invariants.md`
4. `MEMORY/change-log.md`
5. `MEMORY/distilled/`
6. `MAP/behavior-map.md`
7. `MEMORY/runbooks/`
8. Other notes in `MEMORY/`
9. Code comments
10. Session memory

## Interpretation Rules
- Prefer the most specific higher-priority source that directly governs the current task.
- If lower-priority material conflicts with higher-priority material, update the lower-priority material rather than inventing an intermediate rule.
- Immutable incident history remains historical evidence, not a replacement for current invariants.
- Distilled knowledge is a summarized bridge into recurring domains; when precision matters, follow its source references back to raw reports.
