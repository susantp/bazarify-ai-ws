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
- Before launch, the user plans to provision `support@bazarify.com`, `privacy@bazarify.com`, and a dedicated WhatsApp Business number; none is verified provisioned. The user is personally accountable, Bazarify is operationally responsible for privacy and retention, and vendors handle their own accounting.
- The user approved an operational retention schedule: necessary transaction/order, invoice/financial, refund and COD reconciliation records for six years from the relevant fiscal-year end; anonymize deleted-account personal information within 30 days; delete saved addresses on deletion; abandoned carts 30 days; app/access logs 90 days; support conversations 12 months; rolling backups 30 days. Preserve scoped records for disputes, investigations or legal holds. These are internal operating decisions subject to legal obligations, not a finding of legal sufficiency. The official Nepal Privacy Act requires consent and purpose-limited use in its data provisions; the Income Tax Act §81 provides a five-year minimum for specified tax records from the end of the relevant income year, unless otherwise specified. Applicability to Bazarify's exact records, fiscal-year alignment and any other sector/accounting duties require a documented legal/accounting review before launch.
- Google Play Console, signing and releases are managed by the user. The user reports a personal Play account created after November 13, 2023, identity verification complete, and no Bazarify app entry. This was not independently verified. CB-04/CB-08 and Play-specific release work are deferred for now; Mobile product functionality and privacy remain in scope. EAS state is unverified.
- Beta product scope includes Bazarify marketplace branding and vendor-customizable store branding. The latest Brain checkpoint describes configurable-branding Slice C as planned, so this scope is not evidence that store branding is already delivered to all four current release refs.
- Public registration, online payments, iOS distribution, commissions, coupons/promotions, loyalty/rewards, advanced analytics, multi-store participation, automated returns/refunds and in-app support chat are deferred.

CB-01 is complete as a planning/operating-decision record. It does not close downstream evidence or release gates. Follow-up evidence is assigned to CB-02 (retention/legal review, deletion lifecycle, support contact provisioning), CB-05 (hosted deployment SHAs and configuration), CB-06/CB-07 (`ne`/`NP`, Kathmandu rejection and vendor authority), CB-10 (vendor/buyer invite enforcement), and deferred CB-04/CB-08 (Play account/EAS/build/track evidence). No assigned capability is represented as verified.

## Root cause analysis

The main readiness gap is evidence and release control rather than absence of all core product flows. The repository has substantial historical verification for tenant boundaries, delivery, COD checkout, and tracking, but current deployment configuration and real operational data are unknown. Source also shows concrete privacy/deletion and Android submission-profile gaps, while a development verification route needs explicit proof of production isolation.

## Affected modules

- Backend: onboarding/bootstrap, authentication/OTP, privacy/deletion, imports/jobs, tenant/store/product/order/fulfillment APIs.
- Vendor: authentication/verification route, onboarding/readiness, product/catalogue operations, order fulfillment and COD handling.
- Consumer: mobile BFF auth, catalogue/cart/quote/checkout/order proxies, deletion request web resource and response schemas.
- Mobile: account settings/privacy/deletion, buyer journey, location permissions, app configuration, EAS build/submit and Play preparation.
- Brain: this analysis, the master plan, and the top-level active-context checkpoint only.

## Solution strategy

Use the independently deliverable stories in `TASK-closed-beta-readiness-plan.md`. CB-01 now records the approved invite-only production beta scope, retention schedule and ownership. Implement and evidence the policy through CB-02, verify hosted services, location/coverage and invite enforcement in their assigned stories, deliver vendor-customizable store branding, then run the integrated journey. CB-04/CB-08 and Play-specific release work are deferred pending a later user decision; Mobile functionality/privacy work continues. The approved source refs and policies are not evidence of current enforcement. The backup catalogue may be supported and assessed without loading its data; import remains blocked pending separate authorization. Eventual production access is separate from closed testing.

## Side effects

This analysis changes no sibling, deployment, database, credentials, Play Console state, or test data. Persistent planning documentation is authorized separately and recorded in the paired plan.

## Verification steps

- Confirm repository roles and current release refs from `CORE/SOURCE_OF_TRUTH.md` and the configured repositories.
- Review the cited Brain reports, invariant/behavior authorities, onboarding roadmap, and targeted current source files.
- Verify current Google Play and Expo requirements using their official documentation linked below.
- Treat every deployment/runtime/Play claim not backed by direct permitted evidence as unknown.

## Official guidance consulted (2026-12-17)

- [Nepal Privacy Act, 2075](https://lawcommission.gov.np/content/12261/the-privacy-act-2075/) — the Act's data provisions include consent, purpose limitation and collection/processing safeguards.
- [Nepal Income Tax Act, 2058 (official Inland Revenue Department PDF)](https://ird.gov.np/public/pdf/255574382.pdf#page=116) — Section 81 specifies retention of certain tax records for at least five years from the end of the relevant income year, unless otherwise specified. Applicability to Bazarify record categories requires legal/accounting review.

- [Google Play user data and account deletion](https://support.google.com/googleplay/android-developer/answer/10144311?rd=1)
- [Google Play Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en-en)
- [Google Play testing requirements for new personal accounts](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en-CA-3)
- [Google Play target API requirements](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-US-u-mu-fahrenhe)
- [Google Play test tracks](https://support.google.com/googleplay/android-developer/answer/9845334?hl=en-US-u-mu-fahrenhe)
- [Expo SDK versions](https://docs.expo.dev/versions/latest/)
- [Expo Android submission](https://docs.expo.dev/submit/android/)
- [Expo EAS submission configuration](https://docs.expo.dev/eas/json/)
