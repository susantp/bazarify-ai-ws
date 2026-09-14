# Route Map — Mobile

Sibling key / root: see `CORE/SOURCE_OF_TRUTH.md` (authored absolute path: `/Users/apache/techbizz/bazzarify/src/mobile`  )
See `CORE/SOURCE_OF_TRUTH.md`.

## Load When

Expo / React Native consumer app, Expo Router, native modules, mobile data fetching.

## Mandatory Context

- `KNOWLEDGE/INVARIANTS.md` → Allowed Communication, Forbidden Patterns, Auth
- `KNOWLEDGE/route-domain-model.md` (public/private/auth-entry semantics)
- `MAP/behavior-map.md` → Auth Boundary Behavior
- `SKILLS/react-native-best-practices/SKILL.md`
- Matching Expo skills under `SKILLS/` (building-native-ui, native-data-fetching, expo-*, use-dom) per `CORE/CONTEXT_ROUTER.md`
- `RUNBOOKS/local-sibling-runtime.md`
- `MEMORY/DO_NOT_REPEAT.md` (no direct mobile→api for consumer flows)

## Code Anchors

- Axios / token: `/Users/apache/techbizz/bazzarify/src/mobile/modules/core/utils/axios.ts`
- Prefer MAP sections for additional mobile anchors as tasks expand

## Communication Graph

`mobile → consumer → api`. Mobile uses `x-api-token` to consumer. Do not bypass consumer for governed consumer flows.

## Runtime Verification Boundary

The native buyer UI lives here. Validate product, cart, checkout, order, and
fulfillment behavior with an Android or iOS native runtime/simulator. Expo web
is not the buyer verification target; use it only when a separate web adapter
is intentionally supported and its native-only dependencies are covered.

## Distilled

- `KNOWLEDGE/distilled/auth-and-session-lifecycle.md`
- `KNOWLEDGE/distilled/frontend-state-and-routing.md`

## Subroutes

| Subroute | Focus |
|---|---|
| `expo-router-ui` | Screens, tabs, presentation |
| `data-fetching` | Query/loaders/offline |
| `auth-token` | Token storage and axios headers |
| `native-modules` | Kotlin/Swift Expo modules |
| `eas-deploy` | EAS / TestFlight / Play |
