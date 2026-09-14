# Route Map — Consumer

Sibling key / root: see `CORE/SOURCE_OF_TRUTH.md` (authored absolute path: `/Users/apache/techbizz/bazzarify/src/consumer`  )
See `CORE/SOURCE_OF_TRUTH.md`. This sibling is a **proxy/BFF**, not the backend.

## Load When

Next.js consumer proxy/BFF, App Router API routes under `/api/v1`, consumer
Zod schemas, and transport helpers. The native buyer UI is owned by
`bazzarify-app`; do not use the consumer root as a buyer-screen verification
target.

## Mandatory Context

- `KNOWLEDGE/INVARIANTS.md` → Allowed Communication, Forbidden Patterns, Contract And Envelope, Auth, Edge-Layer Envelope Parity, SSR Render Determinism
- `MAP/behavior-map.md` → Consumer Domain API Surface; Auth Boundary Behavior; Response Envelope And DTO Contract
- `SKILLS/nextjs-best-practices/SKILL.md`
- `SKILLS/api-envelope-contract/SKILL.md`
- `RUNBOOKS/local-sibling-runtime.md`
- `RUNBOOKS/envelope-schema-debugging.md`, `RUNBOOKS/ssr-determinism.md`, `RUNBOOKS/diagnostic-logging.md` as relevant
- `MEMORY/DO_NOT_REPEAT.md` (consumer≠backend)

## Code Anchors

- Auth API: `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/auth/**`
- Consumer API: `/Users/apache/techbizz/bazzarify/src/consumer/src/app/api/v1/consumers/**`
- Axios util: `/Users/apache/techbizz/bazzarify/src/consumer/src/modules/core/utils/axios.util.ts`
- Schemas: `/Users/apache/techbizz/bazzarify/src/consumer/src/modules/core/schemas/**`
- Envelope helpers: `/Users/apache/techbizz/bazzarify/src/consumer/src/modules/core/utils/jsonResponse.utils.ts`
- ApiResponseSchema: `/Users/apache/techbizz/bazzarify/src/consumer/src/modules/core/schemas/ApiResponseSchema.ts`

## Communication Graph

`mobile → consumer → api` for consumer flows. Forbidden: treating consumer as the Laravel backend.

## Distilled

- `KNOWLEDGE/distilled/api-contracts-and-canonicalization.md`
- `KNOWLEDGE/distilled/auth-and-session-lifecycle.md`
- `KNOWLEDGE/distilled/frontend-state-and-routing.md`

## Subroutes

| Subroute | Focus |
|---|---|
| `bff-routes` | `src/app/api/v1/**` |
| `envelope-schemas` | Zod envelope parity |
| `auth-proxy` | Token propagation (`x-api-token` ↔ Bearer) |
| `proxy-routes` | Consumer API proxy routes |
