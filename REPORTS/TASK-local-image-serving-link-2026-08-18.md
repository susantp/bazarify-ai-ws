# Local image serving link — 2026-08-18

## Finding

The product image for `01a0144d-be78-7388-acd8-09b341d80ed2` existed in the database and local product-image storage, but the local FrankenPHP public root had no `public/storage` link. Image requests therefore fell through to Laravel and returned a JSON 404, which the vendor preview rendered as “Image unavailable.”

## Contract

- Local Docker development runs the idempotent `php artisan storage:link` command through a one-shot `storage-link` helper.
- FrankenPHP and the queue worker depend on that helper completing successfully before they start.
- The helper is local-only because production may use S3/CDN or another asset-serving setup and must not inherit a local filesystem-link assumption.
- Serving processes remain responsible only for serving the application; they do not perform deployment-only initialization on each restart.

## Verification

- Both Docker Compose files validate.
- Local Compose ran `storage-link` successfully.
- The product file request returned `200 OK` with `Content-Type: image/png` and PNG bytes.
- Production Compose was left unchanged.
