# Task: Diagnostic Logging Rule

## Summary
- recurrent issue: runtime logs often stopped at generic messages like `schema validation failed`
- this was enough to know that something broke, but not enough to know exactly where or why
- the brain now carries a global rule for developer-friendly, boundary-local diagnostics

## Decision
- keep user-facing errors generic and safe
- require developer-facing diagnostics to log:
  - surface marker
  - contract/schema name when relevant
  - failing field path
  - expected vs received type/shape
  - compact request or payload context

## Scope
- applies globally across backend, vendor, consumer, app, and any other sibling repo
- especially important for:
  - schema validation
  - proxy/transport failures
  - route bootstrap failures
  - hidden fallback UI errors

## Production Note
- `console.log` is acceptable in development when structured and local to the failure boundary
- a free open-source production logging stack is explicitly deferred as backlog, not solved in this rule

## Related Files
- `/Users/apache/techbizz/bazarify-ai-ws/GOVERNANCE.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/engineering-principles.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/vendor-runtime-verification.md`
- `/Users/apache/techbizz/bazarify-ai-ws/MEMORY/runbooks/diagnostic-logging.md`
