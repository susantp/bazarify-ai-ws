# Implementation Report

## Title
Capability-based access ownership migration (public always mounted, private authenticated-only, guest auth-only).

## Date
2026-02-18

## Scope
- Mobile only: `/Users/apache/techbizz/bazzarify-app`

## What Was Implemented

1. Capability domain model added:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/domain/AuthCapability.ts`
- Defines `public | identity | private` as domain ownership vocabulary.

2. Route-group capability split applied:
- Existing app tree moved from `app/(app)` to `app/(public)`.
- Sensitive routes moved to `app/(private)`:
  - account flows under `app/(private)/(tabs)/account/**`
  - checkout/payment flows under `app/(private)/(tabs)/cart/**`
- Guest auth flows remain in `app/(guest)/**`.

3. Core provider structural mount ownership changed:
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`
- Public capability tree is mounted in both guest and authenticated roots.
- Private tree mounts only in authenticated root.
- Guest auth tree mounts only in guest root.
- No new auth-status replace watcher added in provider.

4. Resolver guest default landing semantics updated:
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
- Guest landing target updated to public home capability.
- Authenticated landing target updated to private profile capability.
- Resolver remains sole auth-transition navigation authority.

5. Private-entry CTA intent alignment:
- `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
- Guest private attempts now store redirect intent and route to guest login entry.

## Verification
- Typecheck command run:
  - `bunx tsc --noEmit`
- Result:
  - Repo still has pre-existing TS errors.
  - Additional route-type errors remain because generated typed-route unions still reflect historical `(app)` route group names; runtime structure now uses `(public)/(private)`.
  - No new non-route typed error class introduced by capability ownership edits.

## Notes
- This migration removes auth-tree coupling that previously forced unauthenticated users into guest account entry and restores structural public-domain mounting.
- Resolver and route-hold invariants were preserved; no non-resolver auth transition watcher was introduced.
