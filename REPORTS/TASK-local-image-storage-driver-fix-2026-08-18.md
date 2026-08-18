# Local Image Storage Driver Fix — 2026-08-18

## Problem

Local product creation attempted an S3 `PutObject` operation and failed with `InvalidAccessKeyId`. Docker injects `src/backend/.env.local`, which had `IMAGE_DRIVER=s3`. Product creation uses the named `product-images` disk, so `FILESYSTEM_DISK=local` did not control the upload.

## Contract

- The active deployment environment selects the image driver through `IMAGE_DRIVER`.
- Local Docker uses `.env.local` with `IMAGE_DRIVER=local`.
- Production uses `.env` with `IMAGE_DRIVER=s3`.
- Local image disks resolve to absolute storage roots under `storage/app/public` and local `/storage/...` URLs.
- Remote image disks retain their configured S3 prefix roots and `AWS_URL`.
- Optional `*_LOCAL` root and URL variables allow a deployment to override local defaults without changing production S3 values.
- Product imports remain separately controlled by `PRODUCT_IMPORT_DRIVER`.

## Implementation

- `config/filesystems.php` now resolves image roots and URLs from the selected driver instead of treating S3-style root/URL values as universal.
- Local `.env.local` now selects `IMAGE_DRIVER=local`; production `.env` remains `IMAGE_DRIVER=s3`.
- `.env.example` documents the optional local root and URL overrides.

## Verification

- Recreated local FrankenPHP with the updated `.env.local`.
- Local runtime reports driver `local`, root `/app/storage/app/public/product-images`, and local storage URL.
- Local write/delete smoke test passed.
- S3-mode runtime check reports driver `s3`, root `product-images`, and the configured AWS URL.
- FrankenPHP health endpoint passed.
- Focused product tests passed: 4 tests, 20 assertions.
- Pint passed for `config/filesystems.php`.

## Prevention

`FILESYSTEM_DISK` is the Laravel default disk only. Any code using a named disk must be traced to that disk's own driver configuration before diagnosing local storage behavior.
