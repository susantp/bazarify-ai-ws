# CB-02 account deletion and privacy — analysis

## Problem statement

The closed beta has an approved account-deletion and retention policy, but the checked-in app surfaces do not provide a verified deletion lifecycle. The work must honor the user's schedule, keep only necessary transaction records, provide an in-app and external web request path, verify identity, revoke access, and accurately tell users what happens. The analysis is based on the verified local `release-next` checkouts only; no hosted state or user records were inspected.

## Confirmed facts

### Scope and policy decisions

- CB-01 is complete as a planning/operating-decision record. The user approved six years from the end of the relevant fiscal year for necessary transaction/order, invoice/financial, refund and COD reconciliation records; account personal-data anonymization within 30 days; saved-address deletion upon account deletion; abandoned-cart retention of 30 days; app/access logs of 90 days; support conversations of 12 months; and rolling backups of 30 days. Disputes, investigations, legal holds and applicable legal duties may require scoped exceptions.
- The user is personally accountable; Bazarify owns privacy and retention operations; vendors are responsible for their own accounting. `support@bazarify.com`, `privacy@bazarify.com`, and a dedicated WhatsApp Business number are planned but not provisioned.
- Play Console access is not needed to understand the privacy gap. The user reports a verified personal account created after 2023-11-13 with no Bazarify app entry. Play-specific release work remains deferred. Mobile account functionality and deletion/privacy stay in scope.
- The [Nepal Privacy Act, 2075](https://lawcommission.gov.np/content/12261/the-privacy-act-2075/) includes consent, purpose-limitation and personal-information protection provisions. Section 81 of the [Income Tax Act, 2058 (official IRD PDF)](https://ird.gov.np/public/pdf/255574382.pdf#page=116) requires at least five years for specified tax records from the end of the relevant income year unless otherwise specified. Applicability to each Bazarify record category and fiscal-year alignment still require legal/accounting review. This report does not assert legal compliance.
- Google Play's current [User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311) requires account deletion to be available in-app and on an external web resource, and requires a valid privacy policy. Its [Data safety guidance](https://support.google.com/googleplay/android-developer/answer/10787469) requires accurate data collection/sharing and security disclosures. These remain later release gates even though Play work is deferred.

### User-approved CB-02 requirements (2026-12-17)

1. **Account coverage:** include buyer self-service; vendor-owner deletion only after store closure or ownership transfer; staff membership cleanup; and a controlled platform-administrator process. Do not cascade away vendor business, orders or accounting records.
2. **Request, confirmation and grace:** provide authenticated in-app and external web paths. Every account, including a currently signed-in user, must complete a fresh OTP sent to its registered phone and explicitly confirm. Throttle attempts. Send SMS at confirmation, cancellation and completion. At final confirmation, suspend account access and revoke sessions/tokens. The user can cancel during a reversible seven-day grace using a fresh OTP. Irreversible processing begins after grace. Anonymize account personal data no later than 30 days after final confirmation.
3. **Eligibility blockers:** active orders must complete or be cancelled; refunds and disputes must be resolved; vendor owners must close or transfer ownership; and the last tenant administrator must be replaced or the tenant closed. Bazarify support may use controlled, audited exceptions. The seven-day grace starts only after blockers are resolved and final confirmation succeeds.
4. **Data outcomes:** anonymize name and email; remove phone after the approved informational-SMS retry attempts and no later than day 30 even if delivery fails; remove photos and stored derivatives, saved addresses/GPS, credentials, carts, searches, device tokens and memberships. Anonymize order recipient details unless retention is required. Preserve only necessary vendor business/financial records, order items and quantities, taxes, amounts, invoices, refunds, delivery fees and payment status under CB-01's six-year schedule and approved exceptions. Use generic labels such as “Deleted customer.” Release the phone for a new account only after completion; beta invite requirements still apply. Never reconnect a new account to the deleted account's history.
5. **Retention during grace and normal lifecycle:** keep the current seven-day cart expiry within the 30-day maximum; search history is retained 30 days and users can clear it manually; saved items remain until user removal or account deletion; remove device tokens on device logout/invalidation. During grace, data is inaccessible but normal expiry continues. Cancellation restores only data that has not expired. Purge all remaining personal data after grace as processing proceeds.
6. **Exceptions, operations and audit:** the user/platform owner personally approves narrow, justified legal holds with review dates. Retain minimal non-identifying deletion audit evidence for six years and audit every administrator exception. Retry processing automatically and alert on failures; an authorized administrator can retry/resume. Alert the owner before the 30-day anonymization deadline. Do not log PII. Permanent deletion must not be undone by backup restoration; reapply deletion after restore. The owner reviews the policy quarterly; this is a policy requirement, not a scheduled reminder. Legal review remains required before launch.

### Additional user-approved CB-02A decisions

The user approved seven operational refinements: owner-approved manual beta phone recovery with replacement-phone OTP and no automated bypass; informational SMS retries at 5m/30m/2h/24h that do not block confirmed deletion/cancellation or extend day 30; exact minimal retained transaction/vendor fields and severed account links; a restricted six-year append-only admin audit with immutable actor IDs and no direct personal details; platform-owner-approved two-party OTP transfers with one store/vendor and last-admin replacement/closure; hourly checks with 14/21/27-day escalation, day-30 incident review, admin email/critical WhatsApp and restricted status/retry dashboard; and isolated 30-day-backup restore with a separate protected replay register plus quarterly restore/replay policy. Full wording and source mapping are in the [CB-02A lifecycle contract](TASK-closed-beta-cb-02a-data-inventory-lifecycle-contract.md).

These are approved operating requirements, not proof of implementation or provider setup.

### Repositories inspected

All four roots were resolved with `python3 scripts/workspace.py <key>` from Brain. Each was clean on local `release-next` at review time:

| Key | Local HEAD | Evidence boundary |
| --- | --- | --- |
| `backend` | `925ef5f6bd77cb9c8f2ebb1600f85c49db658dad` | Laravel auth, user/address/order data, Redis cart/search data |
| `vendor` | `94bb51bf1e1f68663b873d620203815cf448cf22` | Vendor web surfaces and privacy links |
| `consumer` | `a89c79dd1138d6353a82efaaa1672c4de32f73c6` | Public web deletion resource and BFF boundary |
| `mobile` | `1abd4d51fdf94255d12ee3f493c40076dd19d2ba` | Native settings, privacy copy, auth session |

These are local source refs, not confirmed hosted deployment SHAs. No remote fetch, live probe, database query, test, mutation or Play Console access occurred.

### Existing behavior and gaps

- Backend AuthManagement exposes registration/login, password reset and authenticated user reads, but no account-deletion request or processing route in [`routes/api.php`](../../src/backend/Modules/AuthManagement/routes/api.php#L18). `User` stores name, email, phone, verification fields and has Sanctum tokens, soft deletes, buyer orders, saved addresses, vendor store/onboarding and tenant memberships ([`User.php`](../../src/backend/Modules/AuthManagement/app/Models/User.php#L45)). Soft delete alone is not the approved anonymization or address-removal behavior.
- Saved addresses are soft-deletable records with name, phone, address, city, coordinates, place ID, label and note ([`UserAddress.php`](../../src/backend/Modules/AuthManagement/app/Models/UserAddress.php#L10)). The retention requirement says delete these on account deletion; a soft-deleted row that remains recoverable indefinitely would not establish that outcome.
- Orders are buyer-linked and retain a separate delivery destination record with recipient name, phone, full address, city, location, place ID, label and note ([`Order.php`](../../src/backend/Modules/OrderManagement/app/Models/Order.php#L44), [`OrderAddress.php`](../../src/backend/Modules/OrderManagement/app/Models/OrderAddress.php#L17)). Financial/fulfillment history can therefore retain direct personal data unless a field-level minimization/anonymization design is agreed. The exact fields legally necessary to preserve remain unknown.
- Buyer carts are Redis records keyed by user UUID with a seven-day write-refreshed TTL and an explicit `clear` operation ([`RedisCart.php`](../../src/backend/Modules/OrderManagement/app/Services/Cart/RedisCart.php#L15)). This is within the newly approved 30-day maximum; normal expiry continues during grace and cancellation restores only still-live cart data.
- Search history is stored in Redis under a user-specific key and currently has a 180-day TTL ([`SearchHistoryStore.php`](../../src/backend/Modules/Consumer/app/Services/SearchHistoryStore.php#L11)). The new approved 30-day limit therefore requires a code/configuration change in a future implementation; manual clearing must remain available.
- The Consumer route [`/user/delete`](../../src/consumer/src/app/%28auth%29/user/delete/page.tsx#L1) renders a phone-number form. Its server action validates only presence and length, then returns a success-like “process started” message without calling Backend or proving control of the account ([`actions/index.ts`](../../src/consumer/src/modules/core/actions/index.ts#L3), [`deleteUser.tsx`](../../src/consumer/src/modules/core/components/deleteUser.tsx#L6)). This is not a working deletion request path or identity verification. Hosted public reachability has not been tested.
- Mobile lists “Request Account Deletion” without a screen component ([`settingList.tsx`](../../src/mobile/modules/account/data/settings/settingList.tsx#L54)); the generic settings route consequently has no deletion UI. Its privacy tab contains placeholder prose ([`termsPolicy.ts`](../../src/mobile/modules/account/data/settings/termsPolicy.ts#L15)). No native deletion submission/status flow was found in the reviewed paths.
- Vendor has a Privacy Policies footer entry targeting `#` ([`data.ts`](../../src/vendor/src/modules/core/data.ts#L37)); no vendor deletion lifecycle was found in the inspected routes/components. Vendor-owner deletion is now in scope only after store closure/transfer; staff membership cleanup and last-administrator replacement/tenant closure are required.
- Current source logs full headers in the buyer and vendor user controllers ([`UserController.php`](../../src/backend/Modules/AuthManagement/app/Http/Controllers/UserController.php#L21), [`ShowVendorUserController.php`](../../src/backend/Modules/AuthManagement/app/Http/Controllers/Vendor/ShowVendorUserController.php#L27)). OAuth code logs the generated access token ([`OAuthAuthentication.php`](../../src/backend/Modules/AuthManagement/app/Services/Authentications/OAuthAuthentication.php#L68)). This is a concrete privacy/security finding in source; actual deployed log contents or exposure were not inspected. It needs a separately verified redaction/remediation gate before real user data is processed.

## Remaining evidence and design review

- Source and hosted behavior remain distinct: all cited code is local `release-next` source; remote/deployed SHAs, provider configuration, delivery receipts, storage retention and restore controls are not verified.
- Legal/accounting review must approve the exact retained order/invoice/vendor fields and any restricted identifier exception; no full recipient address or PII retention is assumed.
- The approved six-year admin audit includes restricted internal actor IDs, while request refs exclude deleted-subject identifiers. Review actor-ID linkability and access with legal/security; six-year retention is approved policy but still needs operational proof. Keep the protected deletion register separate and expiring only after pre-deletion backups age out and replay is proven.
- Provider owners must verify SMS, hosting/database, Redis, object/media, logs/exports/analytics, support and backup deletion/retention before beta. The 5m/30m/2h/24h SMS schedule is approved, but actual provider events and alert destinations are not evidenced.
- Define evidence artefacts for vendor transfer/closure and last-admin replacement/tenant closure. Platform-owner approval, both-party fresh OTP and one store/vendor are approved; implementation is not.
- Assign dashboard/register access and verify admin email/critical WhatsApp contacts via CB-09. Quarterly reviews/tests are policy only; no schedule or completed review is claimed.
- CB-03 source log redaction, CB-05 hosted configuration/provider evidence, CB-09 contact provisioning and CB-10 invite enforcement remain separate gates.

## Root cause analysis

Deletion exists only as a UI label and a mock-like public form response. The Backend has no request/state machine or erasure/anonymization operation to authorize, track or reconcile linked data. Data is spread across the user row, soft-deleted addresses, Redis carts/search history and immutable order destination snapshots; logs and third-party retention add further copies. A UI-only action cannot meet the policy or prove completion.

## Affected modules

- Backend AuthManagement: request lifecycle, identity/authorization, user/token state, address deletion and audit trail.
- Backend OrderManagement and Consumer: order/buyer links, immutable delivery snapshots, cart and search data, retention/exception rules.
- Consumer: external deletion resource, BFF transport and response contracts.
- Mobile: private account settings entry, request/confirmation/status states and accurate policy text.
- Vendor: public privacy link, approved vendor-owner closure/transfer and staff membership cleanup, and safe account/store lifecycle contracts.
- Brain: CB-02 analysis/plan, existing closed-beta CB-02 story, and Active Context checkpoint.

## Solution strategy

Implement the six base CB-02 requirements plus the seven approved CB-02A operating decisions as written. Keep the current findings separate from proposals: a proposed preflight phase resolves operational blockers while the account remains accessible; final fresh-phone OTP plus explicit confirmation suspends access and starts grace. After seven days, proceed with irreversible processing and complete anonymization by day 30. Use a short-lived pseudonymous restore-suppression artifact separate from the six-year append-only admin audit without direct deleted-subject personal details; this design needs security/privacy review. Use a purpose-limited notification outbox for informational SMS with the approved 5m/30m/2h/24h retries; never log PII; do not block confirmed state or deadline on notification delivery; and use the approved hourly/day-14/21/27/day-30 monitoring and admin escalation. Legal review and provider evidence remain prelaunch gates; source code changes and SMS provisioning have not occurred.

## Side effects

The design affects authentication, identifiers, role/store membership, account-linked carts and search, orders/delivery snapshots, support records, logs and backups. It must not cascade-delete order/financial/fulfillment records that the approved policy says to preserve, nor leave saved addresses recoverable after deletion. No data or source was changed in this analysis.

## Verification steps

- Verify the local source refs and clean status recorded above; no remote or deployment assertion is implied.
- Check each cited source path and the official Google Play/Nepal legal references before implementation.
- Review the finalized CB-02A inventory and obtain legal/accounting approval of the field-level schedule and restricted exceptions.
- Future contract tests cover authenticated/external requests, mandatory OTP and owner-approved replacement-phone recovery, throttle/enumeration, idempotency, state transitions, informational-SMS retries, revocation, linked records, address removal, anonymization, holds, append-only audit, dashboard retry/resume and isolated restore replay.
- Verify provider retention and restore behavior with authorized evidence; do not inspect live user data or invoke account deletion during planning.
