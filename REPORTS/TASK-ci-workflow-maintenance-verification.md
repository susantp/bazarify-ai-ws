# CI workflow maintenance verification

**Date:** 2026-12-22
**Mode:** APPLY / verification
**Scope:** Backend PHPStan workflow and Consumer release-next application CI only.

## Problem statement

The Backend PHPStan workflow pinned PHP to latest and its push path filter excluded workflow-only changes. Consumer's release-next workflow published a Docker image instead of providing application CI, and its branch-scoped trigger did not run for the feature-branch push. Replace the Consumer publishing workflow with validation, then verify both workflows through hosted CI while preserving release branches and the main Docker workflow.

## Confirmed facts

- Backend feature branch codex/ci-phpstan-php85 is at 940b690bbe51011ae967157d9a8d8ad4654f4685, verified against its live origin ref. Its base remains Backend release-next 925ef5f6bd77cb9c8f2ebb1600f85c49db658dad.
- Backend .github/workflows/phpstan.yml pins setup-php to '8.5' and includes that workflow file in the existing push path filter. Existing PHP and PHPStan configuration paths remain intact.
- Backend Actions run [#439](https://github.com/susantp/ecommerce/actions/runs/51030147657), queried for commit 940b690bbe51011ae967157d9a8d8ad4654f4685, completed successfully. Sanitized log inspection confirmed PHP 8.5.14. Setup PHP, Composer dependency installation and PHPStan all passed.
- Local PHPStan also passed on PHP 8.5.14 with --debug --memory-limit=512M. Debug mode avoided the sandbox's prohibited local socket; the explicit memory limit exceeded local PHP's default 128 MB.
- Consumer feature branch codex/consumer-actions-release-next is at 45c5b812e7017090bbe50bef1203a85a9902797b, verified against origin. Base Consumer release-next remains a89c79dd1138d6353a82efaaa1672c4de32f73c6.
- Consumer draft [PR #7](https://github.com/susantp/bazzarify-consumer/pull/7) targets release-next. Its hosted Actions [run #19](https://github.com/susantp/bazzarify-consumer/actions/runs/51029428548) completed successfully. Dependency installation, tests, lint, TypeScript and Next build passed.
- Consumer local validation: frozen install passed with Bun 1.4.5; tests passed (46 tests, 89 expectations); lint passed with 0 errors and 29 warnings; bunx tsc --noEmit passed. The local Next build could not fetch Poppins from Google Fonts in the sandbox. Hosted build succeeded, so that local network restriction did not block CI.
- The Consumer dev workflow now validates pushes and pull requests targeting release-next and no longer authenticates to Docker Hub or publishes techbizz/consumer:next. The main Docker workflow is unchanged.
- Initial feature pushes produced no CI run: Backend's prior path filter omitted its workflow file; Consumer only triggers on release-next pushes or PRs targeting that branch. The narrow Backend path addition caused run #439. Opening Consumer PR #7 caused run #19.
- Both application branches remain feature branches; no merge, release push, manual workflow dispatch, Gitleaks scan, production action, secret change or setting change occurred. The Consumer PR remains draft. Temporary worktrees and generated dependency/build artifacts were removed. Brain documentation is local and uncommitted.

## Assumptions

- The GitHub Actions run returned for the exact queried commit represents hosted verification of the workflow change; no manual rerun was issued.
- GitHub-hosted CI can reach Google Fonts, confirmed by the successful Consumer build in run #19.

## Root cause analysis

Backend's push filter limited runs to PHP files and phpstan.neon.dist, so changing only phpstan.yml did not launch PHPStan. Consumer's workflow trigger intentionally targeted release-next; feature-branch pushes alone were outside that trigger. A pull request to the configured target is the existing safe way to verify the Consumer workflow without broadening its trigger.

## Affected modules

- Backend: .github/workflows/phpstan.yml.
- Consumer: .github/workflows/docker_image_dev.yml.
- Consumer .github/workflows/docker_image.yml was checked and left unchanged.

## Solution strategy

Pin Backend setup-php to the supported PHP 8.5 line and include the PHPStan workflow path in the existing push filter. Replace the Consumer development image publishing job with locked Bun install, tests, lint, TypeScript and production build checks on release-next pushes and pull requests. Keep the Consumer PR draft for review.

## Side effects

- Backend workflow runs when its own workflow file changes, in addition to its existing PHP/config path matches.
- Consumer no longer publishes the :next image from this workflow. Docker Hub credentials are no longer used by this CI workflow.
- Consumer lint currently reports 29 warnings but zero errors. This workflow does not fail solely on those warnings.
- Local and hosted evidence differ for the Consumer build: local sandbox font retrieval failed, while hosted run #19 passed the build.

## Verification steps and outcomes

1. Parse both workflow YAML files and run git diff --check: passed.
2. Backend PHPStan with PHP 8.5.14 and 512 MB: passed; hosted run #439 passed all steps.
3. Consumer frozen install, bun run test, bun run lint, bunx tsc --noEmit: passed locally with results above.
4. Consumer bun run build: local sandbox blocked at Google Fonts retrieval; hosted run #19 passed all steps including build.
5. Verify live feature refs: Backend 940b690bbe51011ae967157d9a8d8ad4654f4685; Consumer 45c5b812e7017090bbe50bef1203a85a9902797b.
6. Verify Backend release-next remained 925ef5f6bd77cb9c8f2ebb1600f85c49db658dad and Consumer release-next remained a89c79dd1138d6353a82efaaa1672c4de32f73c6.
7. Check the Consumer PR remains open and draft. No merge was performed.

## Follow-up

Review the local Brain report and checkpoint. The Backend feature branch has no PR. Consumer PR #7 awaits review in draft state. Do not merge or promote either feature branch without separate approval.

## Session residue audit

No application source symbols, aliases, routes, TODO/FIXME markers or placeholder stubs were introduced. The touched paths are workflow YAML only. The implementation and verification report pair is complete.
