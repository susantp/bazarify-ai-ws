# Vendor Runtime Verification Runbook

Date: 2026-03-11

## Canonical Command
From `/Users/apache/techbizz/bazzarify-vendor` run:

```bash
bun dev --port 3001
```

## Operational Rule
- Use this command when vendor changes need runtime/browser verification.
- Do not assume `tsc`, lint, or build alone are enough for route, hydration, form-flow, or interaction-sensitive work.
- Prefer running the vendor app locally before closing tasks that involve:
  - route transitions
  - auth/store prerequisite flow
  - form behavior
  - variant/image interactions
  - hydration-sensitive rendering

## Typical Use
1. `cd /Users/apache/techbizz/bazzarify-vendor`
2. `bun dev --port 3001`
3. Open the relevant vendor flow in the browser.
4. Verify the actual runtime behavior, not just static correctness.

## Relationship To Static Checks
- Static checks remain useful:
  - `bunx tsc --noEmit`
  - `bunx eslint ...`
- But runtime-sensitive vendor tasks should not be considered fully verified until local browser behavior is checked when feasible.

## Generated Cache Recovery
- If stale Next-generated artifacts in `.next/` block verification, type generation, or route typing, it is safe to remove them.
- `.next/` is generated output, not source-of-truth application code.
- Prefer the smallest recovery first when practical:
  - remove the specific stale generated file if one path is clearly at fault
  - rerun `bunx next typegen .` to regenerate route metadata
- If the generated state is broadly inconsistent, deleting `.next/` and rerunning the relevant Next command is acceptable.
- Do not treat `.next/` cleanup as a product fix; treat it as verification-environment recovery.
