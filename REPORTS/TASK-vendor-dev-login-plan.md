# Vendor Dev Login Plan

Date: 2026-03-13

## Summary
- Finalize the vendor development-login shortcut as a small client-only UI improvement.
- Keep the normal sign-in path unchanged.
- Commit only the login-form feature slice and leave unrelated generated/config changes out.

## Planned Changes
1. Refactor `LoginForm.tsx` to use one shared login helper for both normal sign-in and dev login.
2. Make the dev-only login button `type="button"` so it bypasses form validation and does not trigger the standard submit path.
3. Keep the feature gated by the existing development environment check.
4. Verify with vendor TypeScript and commit the feature slice without `tsconfig.json`.

## Constraints
- No backend or auth contract changes.
- No fake session/token logic.
- No commit of unrelated local changes in `tsconfig.json`.
