# CI workflow maintenance implementation

**Date:** 2026-12-22
**Mode:** APPLY
**Scope:** Backend PHPStan workflow and Consumer release-next workflow only.

## Problem statement

Make Backend PHPStan use PHP 8.5 and allow workflow-only changes to run the workflow. Replace Consumer's release-next Docker Hub image publishing workflow with application validation while preserving release-next build validation and leaving the main image workflow unchanged.

## Confirmed facts

- Backend base was release-next 925ef5f6bd77cb9c8f2ebb1600f85c49db658dad. The branch codex/ci-phpstan-php85 is now 940b690bbe51011ae967157d9a8d8ad4654f4685 at origin.
- Consumer base was release-next a89c79dd1138d6353a82efaaa1672c4de32f73c6. The branch codex/consumer-actions-release-next is 45c5b812e7017090bbe50bef1203a85a9902797b at origin.
- Consumer draft PR #7 targets release-next and remains open.
- Neither repository's release-next branch was changed.

## Assumptions

The existing workflow trigger boundaries are intentional and should remain: PHPStan runs on pushes matching its paths; Consumer CI runs on release-next pushes and pull requests targeting release-next.

## Root cause analysis

Backend's existing push paths omitted its own workflow file, so a PHPStan YAML-only commit did not run the job. Consumer's development workflow published an image rather than validating the application; its push trigger intentionally did not run on arbitrary feature branches.

## Affected modules

- Backend .github/workflows/phpstan.yml.
- Consumer .github/workflows/docker_image_dev.yml.
- Consumer .github/workflows/docker_image.yml was verified unchanged.

## Solution strategy

Backend pins setup-php to the PHP 8.5 series and adds the PHPStan workflow file to its existing path filter. Consumer replaces the Docker publishing job with frozen Bun install, test, lint, TypeScript and Next build steps. Consumer CI triggers for pushes and pull requests targeting release-next and has read-only repository permissions. No Docker credentials, Docker login or image push remain in the development workflow.

## Side effects

- Backend runs PHPStan when its workflow definition changes, in addition to its existing PHP and PHPStan configuration file matches.
- Consumer no longer publishes the next Docker tag from its release-next workflow.
- The Consumer main image workflow remains in place.
- No source code, dependency manifest, lockfile, secret, GitHub setting or production resource changed.

## Verification steps

Both workflows parsed and passed git diff --check. Hosted validation, local results, run links, local Google Fonts network limitation, and residue audit are recorded in the paired [verification report](TASK-ci-workflow-maintenance-verification.md).
