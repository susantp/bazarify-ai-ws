# Local Next Image Private IP Note

Date: 2026-03-22

## Finding
- In local Bazarify development, backend/storage hosts such as `local-ne.larashops.local` can resolve to `127.0.0.1`.
- `next/image` rejects those upstreams by default because they resolve to a private IP.

## Effect
- Product edit/create surfaces may appear broken even when the route/bootstrap logic is healthy.
- The actual failure is image optimization policy, not product authoring state.

## Local Dev Rule
- For local development only, vendor Next config should allow private-IP upstream images.
- Keep this dev-only, not production-wide.
