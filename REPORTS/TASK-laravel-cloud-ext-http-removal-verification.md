# Laravel Cloud ext-http removal — verification

## Problem statement

Laravel Cloud could not install backend dependencies because Composer required
the unavailable `ext-http` extension.

## Confirmed facts

- `composer.json` and `composer.lock` no longer contain `ext-http`.
- The Composer lock content hash was regenerated from the updated manifest.
- The running FrankenPHP service validated the resulting dependency contract.

## Assumptions

- Laravel Cloud runs the same Composer install contract represented by the
  committed manifest and lockfile.

## Root cause analysis

The failure was caused by a direct Composer platform requirement for a PECL
extension absent from Laravel Cloud's PHP 8.5 image.

## Affected modules

- Root Composer dependency metadata only.

## Solution strategy

Keep Guzzle as the existing HTTP client and remove only the unavailable
platform extension requirement.

## Side effects

No PHP source, routes, persistence, or response contracts changed.

## Verification steps

- `composer validate --no-check-publish --strict` passed.
- `composer install --no-dev --dry-run --no-scripts` passed.
- `composer check-platform-reqs --no-dev` passed without `ext-http`.
- JSON parsing and `git diff --check` passed.

## Deployment

The backend `release-next` push is the deployment handoff for Laravel Cloud.
