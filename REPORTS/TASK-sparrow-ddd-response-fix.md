# Task Report: Sparrow SMS Response Handling + DDD Alignment

## Date
2026-04-14

## Status
Completed

## Problem
`SparrowSmsVerificationService::startVerification` always returned `status: success` regardless of the Sparrow API response. When Sparrow returned HTTP 403 with error `response_code` values (1000–1013: missing token, no credits, invalid receiver, etc.), the service still emitted a success payload. Controllers' `data_get($payload, 'error')` guard never fired, so SMS delivery failures were silently treated as successes — users were navigated to the OTP screen with no code ever sent.

Additionally, `VendorRegistrationController` contained domain logic (phone normalization, raw OTP status inspection via string key), used the `app()` service locator, and still called deprecated `$request->get()`.

A secondary finding: boolean conditions in the Sparrow service were ordered most-expensive-first, violating short-circuit efficiency. This pattern was not governed in the brain.

## Changes

### `Modules/Core/app/Services/SmsVerification/SparrowSmsVerificationService.php`
- Inspect `$response->successful()` AND `$body['response_code']`; only emit `status: success` when both pass
- Sparrow business error detail (`response_code`, `response` message, phone suffix) logged at `Log::error` boundary; callers receive only `payload: ['error' => true]`
- `DynamicConfigManager` constructor-injected (removed `app()` service locator from both `startVerification` and `checkVerification`)
- Private `normalizePhone()` extracted and shared by both methods
- Boolean condition reordered: `$responseCode !== 200` (cheap int comparison) checked before `!$response->successful()` (method call)
- Dead Twilio imports (`Client`, `MessageInstance`, `V2`) and dead properties removed

### `Modules/Core/app/Services/SmsVerification/PlaceholderVerificationService.php`
- Dead Twilio imports and properties removed
- `startVerification` and `startWhatsappVerification` return shapes aligned with fixed Sparrow shapes

### `Modules/AuthManagement/app/Http/Controllers/Vendor/VendorRegistrationController.php`
- Phone normalization removed from `signup` controller — service owns it
- Response guard updated: `!$verificationResponse || data_get($payload, 'error')` — catches both null and Sparrow failure signal
- `verifySignup` OTP result check delegates to `PasswordResetService::isVerificationApproved()` — no raw string key in controller
- `PasswordResetService` injected via constructor
- All `$request->get()` replaced with `$request->input()`
- `bcrypt()` call removed — model's `hashed` cast handles it

### `Modules/AuthManagement/app/Providers/AuthManagementServiceProvider.php`
- Service binding updated to pass `DynamicConfigManager` to Sparrow service constructor
- `DynamicConfigManager` import added
- `request()->get()` replaced with `request()->input()` in provider resolution

### `Modules/AuthManagement/tests/Feature/ResetPasswordFlowTest.php`
- New test: `it returns a generic error when the sms provider fails to deliver the reset code` — mocks `startVerification` returning `error: true`, asserts generic error message and `errorCode: 500` in response body

### Brain governance
- `GOVERNANCE.md`: condition-ordering rule added
- `AGENTS.md`: condition-ordering operating rule added

## Verification
- 25 tests passed, 3 skipped (pre-existing skip), 0 failed
- Pint: all 5 changed backend files passed PSR-12 with no issues

## Security note
Sparrow error codes (`response_code`, provider message) are logged at the internal boundary only. User-facing controllers receive `error: true` with no provider detail. Generic user messages are unchanged.
