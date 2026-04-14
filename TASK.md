# Active Task

## Title
Password reset follow-up: deprecated code cleanup + OTP page UX

## Status
Completed

## Scope
- replace all `$request->get()` calls with `$request->input()` in `ResetPasswordController` (deprecated Symfony ParameterBag method)
- fix and clean up `xdebug.ini` for PhpStorm step-debugging readiness; rebuild dev container
- improve OTP verification page UX (Gap 3): masked phone display, "Check your phone" copy, expectation-setting subtitle, clearer back-link copy
- remove deprecated `AppRouterInstance` private Next.js import from vendor reset password hooks

## Reports
- `REPORTS/TASK-brain-deprecated-code-avoidance-rule.md`
