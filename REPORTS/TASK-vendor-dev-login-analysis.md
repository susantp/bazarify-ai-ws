# Vendor Dev Login Analysis

Date: 2026-03-12

## Scope
- Investigate the vendor login form in `bazzarify-vendor`
- Determine why the added development login path triggers a submit error
- Recommend the smallest safe fix that does not alter the existing login flow

## Files Reviewed
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/login/LoginForm.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/actions/login.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/ThemedButton.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.session.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.axios.ts`

## Confirmed Findings

### 1. The new `Dev Login` button is currently a submit button
- `ThemedButton` renders a native `button` and does not assign a default `type`.
- In HTML, a `button` inside a form defaults to `type="submit"`.
- As implemented, clicking `Dev Login` submits the form at `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/login/LoginForm.tsx` instead of running an isolated dev-only action.

### 2. The `Dev Login` click handler does not perform login
- `handleDevLogin()` only builds a credential object and logs it to the console.
- It does not call `actionLogin()`, does not set form values, and does not bypass validation.
- Result: the button triggers the standard form submit path while doing nothing useful for the dev shortcut.

### 3. The visible error is likely form validation, not auth/session failure
- The login form uses `react-hook-form` + `zodResolver(LoginFormSchema)`.
- `credential` and `password` are required.
- If the form fields are blank and `Dev Login` is clicked, the default submit behavior runs validation first.
- That matches the reported symptom: a submit error appears before any dev shortcut can log in.

### 4. The existing production login path should be left untouched
- `handleSubmit()` already routes through `actionLogin()`.
- `actionLogin()` performs the backend credential request, stores the encrypted session cookie, fetches the vendor user, and persists the session user cache.
- Replacing or branching inside the server action for a dev-only shortcut would create more auth-risk than needed.

## Best Solution

Use a dedicated dev-only button that explicitly does **not** submit the form and reuses the existing `actionLogin()` server action with fixed development credentials.

Recommended shape:
- keep `Sign In` unchanged
- set `Dev Login` to `type="button"`
- have `handleDevLogin()` call the same login execution path used by `handleSubmit()`
- gate the button behind the existing development-only environment check

## Why This Is The Best Fit
- Smallest change set
- No backend contract changes
- No changes to session/cookie authority
- No mock token or fake session introduction
- Existing production submit path remains intact
- Dev-only path becomes explicit and isolated

## Safer Implementation Pattern

Refactor the client component so both handlers reuse one local helper, for example:
- `runLogin(loginData)`
- `handleSubmit(data) => runLogin(data)` or existing prod override logic if intentionally retained
- `handleDevLogin() => runLogin(devCredentials)`

Important detail:
- `Dev Login` must be `type="button"` to avoid unintended form submission.

## What To Avoid
- Do not create a fake local session or hardcoded token. That would violate auth invariants in `MEMORY/invariants.md`.
- Do not add development credential overrides inside shared session helpers or axios utilities.
- Do not make the normal `Sign In` path always overwrite user-entered credentials in development unless that behavior is explicitly desired.

## Recommended Next Change
- Minimal code fix in `/Users/apache/techbizz/bazzarify-vendor/src/modules/guest/components/client/login/LoginForm.tsx`
  - add `type="button"` to the dev button
  - move shared login request/toast/error handling into a reusable helper
  - call that helper from `handleDevLogin()` with the development credentials
