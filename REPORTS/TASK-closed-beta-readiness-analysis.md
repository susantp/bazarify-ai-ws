# Closed beta readiness — analysis

## Problem statement

Assess whether the current Bazarify source is ready for a small invited-vendor and buyer beta across Backend on Laravel Cloud, Vendor and Consumer BFF on Vercel, and Mobile on Android Google Play closed testing. Distinguish source and historical verification from live deployment evidence. Infra is out of scope. This is a read-only assessment; no application, deployment, database, Play Console, or service state was inspected or changed.

## Confirmed facts

### Repository baseline and roles

The configured Backend, Vendor, Consumer, and Mobile worktrees were clean on `release-next`; local `origin/release-next` refs matched their checked out tips. The live GitHub `release-next` heads checked for this assessment match these SHAs:

| Sibling | Role | `release-next` SHA |
| --- | --- | --- |
| Backend | Laravel API and business authority | `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad` |
| Vendor | Seller/operator portal | `94bb51bf1e1f68663b873d620203815cf448cf22` |
| Consumer | Buyer BFF/proxy and response-schema boundary | `a89c79dd1138d6353a82efaaa1672c4de32f73c6` |
| Mobile | Native buyer app | `1abd4d51fdf94255d12ee3f493c40076dd19d2ba` |

Backend and Vendor `release-next` include the branding/main merge; Consumer and Mobile include the configurable-delivery story promotion. Consumer is not the buyer UI. Governed buyer requests follow Mobile → Consumer → Backend.

### Product and test evidence

- Backend owns onboarding state/readiness, tenant and store authorization, product sellability, order totals, inventory, delivery quotes/snapshots, COD allocation, fulfillment and refund authority. Vendor presents seller/admin operations. The product ownership and tenant invariants are recorded in `KNOWLEDGE/INVARIANTS.md` and `MAP/behavior-map.md`.
- Historical onboarding work records persisted readiness transitions, category-gated product authoring, fail-closed policy behavior and focused automated tests in `KNOWLEDGE/distilled/vendor-onboarding-state-machine-roadmap.md` and the linked backend/vendor reports. The roadmap says onboarding notifications remain backlog, and the successful bootstrap command must complete before serving the API.
- Historical tenant promotion evidence records backend tenancy/auth tests and Vendor test/build/lint evidence. Configurable delivery reports record server-owned quote and fee behavior, saved delivery snapshots, order isolation, and native buyer checkout/tracking proof. The December 6 promotion report records Backend focused delivery tests (84 tests / 891 assertions), Vendor Bun tests (53 / 179), Consumer Bun tests (46 / 89), and Mobile Bun tests (39 / 82), with the listed client type checks. These are historical results, not tests rerun against the current refs.
- COD is the only operational collection/refund method in the persisted behavior map. Other payment method identifiers do not establish live payment-provider capability. A beta must disclose COD and the manual collection/refund operating procedure.
- Source review found Mobile's account deletion item has no screen attached and its Terms/Privacy text is placeholder content (`src/mobile/modules/account/data/settings/settingList.tsx`, `termsPolicy.ts`). Consumer's `/user/delete` action validates a phone value and returns a “process started” response without calling a deletion service (`src/consumer/src/modules/core/actions/index.ts`). No working deletion pipeline was established by this review.
- Vendor source contains a verification bootstrap route with fixed verification personas. Its environment guard checks `NEXT_PUBLIC_ENVIRONMENT` before `NODE_ENV` (`src/vendor/src/app/api/dev/vendor-auth/bootstrap/route.ts`). Backend has a verification throttle bypass guarded by app environment plus a verification header (`Modules/AuthManagement/app/Providers/RouteServiceProvider.php`). No deployed environment values or live route responses were checked; production exposure is unknown.
- Mobile source uses package `com.techbizz.bazzarify`, app version `v0.0.2`, Expo SDK 57 and a remote EAS app-version source. The production submit profile in `src/mobile/eas.json` explicitly sets Android track `production`; its staging Android build profile is APK. There is no evidence here of a built AAB, signing state, Play Console app, upload, or submission.
- Expo’s current SDK reference lists SDK 57 Android compile and target API 36. Google Play requires API 36+ for new apps and updates from August 31, 2026. The actual AAB’s manifest remains unverified.
- Play Data safety applies to apps published on closed/open/production testing tracks; internal-only apps are exempt. Apps allowing account creation must provide in-app and external account deletion request paths, a valid privacy policy, and truthful data disclosures. Personal Play developer accounts created after November 13, 2023 have the 12 opted-in testers / continuous 14-day closed-test requirement before applying for production access; that gate is conditional on account type and date.

### Deployment and operational evidence boundaries

- The Laravel Cloud report says pushing Backend `release-next` is a deployment handoff. It does not verify a live deployment. No current Laravel Cloud deployment, Vercel deployment, production environment, database, catalogue, queue, or worker state was queried.
- No live production probe, payment, Play Console inspection, or real account transaction occurred. Local simulator evidence and source tests are not production proof.
- Historical configurable-delivery report sections contain earlier “pending” snapshots. Its later December 6 coordinated promotion section supersedes them for the current release story; use the SHAs above for planning.

## Assumptions

- The user has approved the seven beta scope decisions recorded in `REPORTS/TASK-closed-beta-readiness-plan.md` → “Agreed beta scope”. Those are product decisions, not verification that current code or deployments enforce them.
- The selected environment is production with invite controls for both vendors and buyers. The intended source refs are `release-next` in all four app repositories; actual deployed SHAs remain unverified.
- Country, city, currency and delivery timezone are selected as Nepal (`ne` dynamic selector), Kathmandu, NPR, and `Asia/Kathmandu`. The `ne` versus `NP` delivery-rule representation and effective city restriction still require technical verification.
- Cohort scope is 2–3 invited vendors, one store each, and 20–30 invited buyers. The catalogue scope includes the existing 1,193-product backup catalogue and vendor-created products. No data import is authorized by this decision record.
- Vendor-managed delivery, COD collection and refunds are the approved operating model. Cancellation is allowed until dispatch; return eligibility is limited to damaged, incorrect or defective items; platform commission is zero during beta.
- The user will handle support/feedback through email and WhatsApp. Bazarify owns privacy/account deletion. Account deletion should anonymize personal data while retaining necessary transaction records. Contact details, retention periods, and any unassigned retention owner remain unresolved.
- Google Play Console, signing and releases are managed by the user. Closed testing is for the invited buyer cohort (20–30); direct APK distribution is excluded. Play account type/date and actual EAS configuration remain unverified.
- Beta product scope includes Bazarify marketplace branding and vendor-customizable store branding. The latest Brain checkpoint describes configurable-branding Slice C as planned, so this scope is not evidence that store branding is already delivered to all four current release refs.
- Public registration, online payments, iOS distribution, commissions, coupons/promotions, loyalty/rewards, advanced analytics, multi-store participation, automated returns/refunds and in-app support chat are deferred.

These decisions do not close CB-01 by themselves. Open blockers include support email/WhatsApp details, retention periods and accountable retention owner, the `ne`/`NP` and Kathmandu enforcement proof, vendor role authority for store coverage, invite-gate behavior, Play account type/date and EAS settings, and deployed SHAs.

## Root cause analysis

The main readiness gap is evidence and release control rather than absence of all core product flows. The repository has substantial historical verification for tenant boundaries, delivery, COD checkout, and tracking, but current deployment configuration and real operational data are unknown. Source also shows concrete privacy/deletion and Android submission-profile gaps, while a development verification route needs explicit proof of production isolation.

## Affected modules

- Backend: onboarding/bootstrap, authentication/OTP, privacy/deletion, imports/jobs, tenant/store/product/order/fulfillment APIs.
- Vendor: authentication/verification route, onboarding/readiness, product/catalogue operations, order fulfillment and COD handling.
- Consumer: mobile BFF auth, catalogue/cart/quote/checkout/order proxies, deletion request web resource and response schemas.
- Mobile: account settings/privacy/deletion, buyer journey, location permissions, app configuration, EAS build/submit and Play preparation.
- Brain: this analysis, the master plan, and the top-level active-context checkpoint only.

## Solution strategy

Use the independently deliverable stories in `TASK-closed-beta-readiness-plan.md`. The approved scope is an invite-only production beta in Nepal, limited to Kathmandu, NPR and `Asia/Kathmandu`, with 2–3 vendors (one store each) and 20–30 buyers. Close remaining policy and evidence decisions first; harden auth and enforce separate vendor/buyer invites; verify hosted services, one-store vendor operations, city coverage and catalogue paths; deliver vendor-customizable store branding; then run the native release-candidate journey and prepare the user-managed Play closed track. These are approved product choices, not evidence that current code or deployments enforce them. The backup catalogue may be supported and assessed without loading its data; any import remains blocked pending separate authorization. Treat eventual production access as a separate decision after closed testing.

## Side effects

This analysis changes no sibling, deployment, database, credentials, Play Console state, or test data. Persistent planning documentation is authorized separately and recorded in the paired plan.

## Verification steps

- Confirm repository roles and current release refs from `CORE/SOURCE_OF_TRUTH.md` and the configured repositories.
- Review the cited Brain reports, invariant/behavior authorities, onboarding roadmap, and targeted current source files.
- Verify current Google Play and Expo requirements using their official documentation linked below.
- Treat every deployment/runtime/Play claim not backed by direct permitted evidence as unknown.

## Official guidance consulted (2026-12-17)

- [Google Play user data and account deletion](https://support.google.com/googleplay/android-developer/answer/10144311?rd=1)
- [Google Play Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en-en)
- [Google Play testing requirements for new personal accounts](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en-CA-3)
- [Google Play target API requirements](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe)
- [Google Play test tracks](https://support.google.com/googleplay/android-developer/answer/9845334?hl=en-US-u-mu-fahrenhe)
- [Expo SDK versions](https://docs.expo.dev/versions/latest/)
- [Expo Android submission](https://docs.expo.dev/submit/android/)
- [Expo EAS submission configuration](https://docs.expo.dev/eas/json/)
