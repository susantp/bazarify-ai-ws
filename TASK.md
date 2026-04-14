# Active Task

## Title
Sparrow SMS response handling + DDD alignment + condition-ordering brain rule

## Status
Completed

## Scope
- Fix `SparrowSmsVerificationService::startVerification` to inspect HTTP status and `response_code` body field; log Sparrow business detail at the failure boundary; return generic `error:true` signal to callers
- Constructor-inject `DynamicConfigManager` replacing `app()` service locator
- Extract and deduplicate `normalizePhone()` across `startVerification` and `checkVerification`
- Order boolean condition cheapest-first in Sparrow service (`response_code !== 200` before `->successful()` method call)
- Remove all dead Twilio imports and properties from `SparrowSmsVerificationService` and `PlaceholderVerificationService`
- DDD-align `VendorRegistrationController`: remove phone normalization from controller, fix response guard, delegate OTP approval check to `PasswordResetService::isVerificationApproved`, replace `$request->get()` with `$request->input()`
- Update `AuthManagementServiceProvider` binding to inject `DynamicConfigManager` into Sparrow service
- Add feature test for SMS provider failure path
- Persist condition-ordering rule in `GOVERNANCE.md` and `AGENTS.md`

## Reports
- `REPORTS/TASK-sparrow-ddd-response-fix.md`
