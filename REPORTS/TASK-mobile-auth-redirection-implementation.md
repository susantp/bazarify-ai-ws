# Problem Statement
Implement the first bounded cleanup pass for mobile auth redirection so public browsing remains stable, protected entrypoints are centralized, and session exit behavior aligns with resolver-owned auth transitions.

## Confirmed Facts
- The current public account tab still depends on a public redirect route.
- Protected CTA escalation is duplicated across cart, product detail, and address-create flows.
- Logout manually resets auth atoms instead of delegating to the canonical session-clear path.
- A private profile screen still compensates with a hardware-back redirect to the public tree.

## Assumptions
- This implementation should improve ownership boundaries without restructuring the entire route tree in one pass.
- Legacy public account route compatibility can remain temporarily as a fallback, but it should stop being the primary tab-navigation mechanism.

## Root Cause Analysis
The remaining auth UX issues are driven by fragmented navigation ownership:
- protected-route intent is stored ad hoc in multiple feature modules
- public tab navigation still reaches a redirect adapter instead of a real capability target
- logout and unauthorized handling are not fully normalized through one session-clear authority

## Affected Modules
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/authRedirect.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/utils/protectedNavigation.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(public)/(tabs)/_layout.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/cart/hooks/useCartHook.ts`
- `/Users/apache/techbizz/bazzarify-app/modules/core/components/ProductPageBottomView.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/user/components/DeliveryAddressPicker.tsx`
- `/Users/apache/techbizz/bazzarify-app/modules/account/hooks/settings/useSettingScreen.tsx`
- `/Users/apache/techbizz/bazzarify-app/app/(private)/(tabs)/account/profile.tsx`

## Solution Strategy
1. Tighten auth redirect storage/consumption so only protected destinations are preserved.
2. Introduce one shared helper for guest-to-login escalation from protected CTAs.
3. Make the account tab navigate directly to the correct domain target instead of relying on the public account route as its primary ownership path.
4. Route logout through `clearAuthSession()` and remove the profile hardware-back redirect hack.

## Side Effects
- Legacy `/account` route remains as compatibility fallback but should no longer be the main tab path.
- Protected CTA flows will share one login handoff policy, which may slightly change navigation history behavior.
- Unauthorized redirects from public capabilities will be less likely to stash invalid intent.

## Verification Steps
- Targeted TypeScript check for changed mobile files or baseline-filtered repo check.
- Manual route ownership review for public/account/private boundaries.
- Confirm protected CTA callers all use the shared auth handoff helper.
