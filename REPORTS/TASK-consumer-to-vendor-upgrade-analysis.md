# Task Report

## Title
Consumer to vendor additive upgrade roadmap chunk 1 analysis

## Phase
Analysis

## Problem Statement
Bazarify should allow one identity to hold both `consumer` and `vendor` roles, but the current vendor registration flow appears to treat existing identity data as a hard conflict instead of an additive capability upgrade.

## Confirmed Facts
- [VendorSignup.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Requests/VendorSignup.php) requires `phone` to be unique in `users`.
- [VendorVerifySignup.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Requests/VendorVerifySignup.php) also requires `phone` to be unique in `users`.
- [VendorRegistrationController.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/Vendor/VendorRegistrationController.php) explicitly returns `userAlreadyExists` if `User::findByPhone(...)` finds a record before any additive role logic runs.
- Consumer credential registration is email-based and now assigns `consumer`.
- Vendor signup is phone-based and currently assumes a new identity instead of an upgrade path.

## Conclusion
- The current codebase does not support additive consumer-to-vendor upgrade cleanly.
- The current blocker is structural, not just UI:
  - request validation rejects existing phone numbers
  - controller logic rejects existing users by phone before role expansion is considered

## Recommended Direction
- treat this as a chunked identity-linking task
- separate:
  1. policy and entry-path design
  2. backend additive-linking flow
  3. runtime verification
