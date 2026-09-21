# Laravel Cloud ext-http removal — implementation

## Problem statement

Laravel Cloud's PHP 8.5 runtime does not provide PECL `ext-http`, while the
backend Composer manifest required it as a platform extension. Composer
therefore rejected dependency installation before the application could build.

## Confirmed facts

- The backend checkout is `/Users/apache/techbizz/bazzarify/src/backend` on
  `release-next`.
- `composer.json` declared `ext-http` directly under `require`.
- The lockfile repeated the requirement under its root `platform` metadata.
- No application PHP code references PECL HTTP classes or functions.

## Assumptions

- The existing Guzzle HTTP client remains the supported application HTTP
  implementation; no replacement package is needed.
- Pushing `release-next` is the deployment trigger for the configured Laravel
  Cloud integration.

## Root cause analysis

The extension was a stale Composer platform constraint, not a runtime feature
used by the application. It blocked Composer before dependency installation.

## Affected modules

- Backend dependency manifest: `composer.json`.
- Backend lock metadata: `composer.lock`.

## Solution strategy

Remove the unavailable extension from the root requirement and regenerate only
the lock metadata, preserving all package versions and application behavior.

## Side effects

Composer no longer requires `ext-http`; all other PHP and extension
requirements remain unchanged. No application source or API contract changed.

## Verification steps

- JSON parsing and `git diff --check` passed.
- FrankenPHP Composer validation passed with `--strict`.
- Production `composer install --no-dev --dry-run --no-scripts` passed.
- `composer check-platform-reqs --no-dev` passed and did not report `ext-http`.
