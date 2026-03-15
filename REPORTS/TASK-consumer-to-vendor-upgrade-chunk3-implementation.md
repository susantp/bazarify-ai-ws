# Task Report

## Title
Consumer to vendor additive upgrade roadmap chunk 3 backend flow

## Phase
Implementation

## Backend Changes
- [VendorSignup.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Requests/VendorSignup.php) no longer hard-rejects duplicate phone numbers at validation time.
- [VendorVerifySignup.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Requests/VendorVerifySignup.php) no longer hard-rejects duplicate phone numbers at validation time.
- [VendorRegistrationController.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/Vendor/VendorRegistrationController.php) now:
  - upgrades an existing `consumer` to `consumer + vendor`
  - still creates a new vendor user when the phone is new
  - rejects existing vendor owners explicitly
  - rejects other existing identities explicitly for now
  - returns upgrade-specific success copy
- [errors.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/lang/en/errors.php) now carries explicit vendor-upgrade conflict messages.
- [VendorRegistrationUpgradeTest.php](/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/tests/Feature/VendorRegistrationUpgradeTest.php) covers:
  - existing consumer upgrade
  - existing vendor rejection
  - new vendor creation

## Vendor UX Support
- [register.ts](/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/actions/register.ts) now returns the backend success payload after session creation.
- [useVendorRegistration.tsx](/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/hooks/useVendorRegistration.tsx) now surfaces the backend success message to the user, so upgrade flows can say the account is being upgraded instead of implying a new user was created.

## Not Included
- authenticated in-app "become a vendor" entry surface
- password-policy redesign for existing-account guest upgrades beyond the current sign-in-after-upgrade path
