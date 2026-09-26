# Route Map — Vendor

Sibling key / root: see `CORE/SOURCE_OF_TRUTH.md` (authored absolute path: `/Users/apache/techbizz/bazzarify/src/vendor`  )
See `CORE/SOURCE_OF_TRUTH.md`.

## Load When

Next.js vendor portal UI, server actions, routes, dashboard, product/store authoring, shadcn work.

## Mandatory Context

- `KNOWLEDGE/INVARIANTS.md` → Navigation IA, SSR Render Determinism, Variant Editor / Sparse-Variant, Tenant-Scoped Summary Envelope, Validation Rule Affordance, Store Ownership*
- `KNOWLEDGE/route-domain-model.md` when navigation/auth-entry semantics matter
- `MAP/behavior-map.md` → Vendor / Admin API Surface; Auth Boundary Behavior
- `SKILLS/nextjs-best-practices/SKILL.md` (every `.tsx` edit)
- `SKILLS/shadcn-ui/SKILL.md` for `@/components/ui/*`
- `SKILLS/api-envelope-contract/SKILL.md` when parsing backend envelopes
- `RUNBOOKS/local-sibling-runtime.md`, `RUNBOOKS/ssr-determinism.md`, `RUNBOOKS/dashboard-envelope.md`, `RUNBOOKS/variant-editor-contracts.md`, `RUNBOOKS/vendor-runtime-verification.md`, `RUNBOOKS/vendor-shadcn-mcp-runbook.md`, `RUNBOOKS/validation-affordance.md`, `RUNBOOKS/tenant-host-resolution.md` as relevant

## Code Anchors

- Modules: `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/**`
- Session utils: `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/core/lib/utils.session.ts`
- Axios utils: `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/core/lib/utils.axios.ts`
- Routes/actions patterns: `/Users/apache/techbizz/bazzarify/src/vendor/src/modules/**/routes/**`, `**/actions/**`

## Distilled

- `KNOWLEDGE/distilled/vendor-store-and-product-ownership.md`
- `KNOWLEDGE/distilled/frontend-state-and-routing.md`
- `KNOWLEDGE/product-sku/product-sku-architecture-current.md` for SKU authoring

## Subroutes

| Subroute | Focus |
|---|---|
| `dashboard` | Tenant summaries / period toggles |
| `product-authoring` | Products, variants, SKU |
| `store-ownership` | Store onboarding / ownership guards |
| `shadcn-ui` | Primitive install/compose |
| `session-auth` | Encrypted session cookie authority |
