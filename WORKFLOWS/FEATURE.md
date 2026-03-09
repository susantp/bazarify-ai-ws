# Feature Workflow

1. Identify which repository owns the behavior and which repositories consume the contract.
2. Validate the feature against `MEMORY/invariants.md` and the behavior map.
3. Create persisted analysis and plan reports in `REPORTS/` for non-trivial work.
4. Check architecture impact before adding routes, models, contracts, or modules.
5. Implement without creating duplicate authorities.
6. Verify build, test, and contract behavior in the affected repositories.
7. Update memory and runbooks when the feature changes operational behavior.
