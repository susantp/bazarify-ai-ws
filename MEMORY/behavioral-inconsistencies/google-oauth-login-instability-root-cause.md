# Google OAuth Login Instability Root Cause Report

Date: 2026-02-17
Scope: `/Users/apache/techbizz/bazzarify-app`
Type: Investigation only (no fixes implemented in this report)

## System Map (Key Modules)
- OAuth UI trigger: `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/LoginScreen.tsx:113`
- OAuth session client: `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:7`
- OAuth callback parsing/token extraction: `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:23`
- Login orchestration and auth-state mutation: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:27`
- Auth transition navigation authority (intended): `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:60`
- Root startup route owner: `/Users/apache/techbizz/bazzarify-app/app/index.tsx:6`
- Bootstrap lifecycle and token hydration: `/Users/apache/techbizz/bazzarify-app/modules/core/hooks/useBootstrapApp.ts:44`, `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts:18`

## OAuth Flow Trace — Scenario A (Device Number Confirmation Path Fails)
1. User taps Google sign-in button.
- Trigger: `/Users/apache/techbizz/bazzarify-app/modules/auth/screens/LoginScreen.tsx:116`

2. `handleOAuthLogin("google")` starts.
- Function: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:52`

3. OAuth session is opened with provider redirect URL and local callback URI.
- URL composition: `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:17`
- Callback URI: `Linking.createURL("guest/login")` at `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:16`
- Session open: `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:20`

4. Failure branch when session result is not success.
- Condition: `result.type !== "success"` -> throw `No success`
- File: `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:25`

5. Hook catch block executes toast + Sentry; no auth state mutation and no navigation side effect in hook.
- File: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:66`

Conclusion for Scenario A:
- This path is a real OAuth/provider/session completion failure path (or non-success callback outcome), not a post-auth local navigation race.

## OAuth Flow Trace — Scenario B (Normal Completion Then Invalid/Non-Existent Route)
1. Steps 1–3 are identical to Scenario A.

2. Success callback is received and parsed.
- Parse URL and query params: `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:30`
- Extract `token` and `success`: `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:38`

3. Token returned to login hook; post-login flow starts.
- Call site: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:54`
- `handleAfterLoginFlow(token)`: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:27`

4. Post-login writes and auth mutation order:
- Fetch user: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:28`
- Fetch orders: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:42`
- Persist token/user: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:44`
- Set atom token + `authStatus="authenticated"`: `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:46`

5. No explicit navigation in login hook after auth mutation.
- This is compliant with the exclusivity rule for auth-transition navigation.

6. Divergence appears at callback-route resolution/runtime ownership.
- Callback URI and route contract still originate from `guest/login` URI seed in OAuth service.

## Broken Route Identification (Exact Target + Ownership)
Primary non-canonical target source:
- `Linking.createURL("guest/login")`
- File: `/Users/apache/techbizz/bazzarify-app/modules/auth/services/oAuthLogin.ts:16`

Why it is problematic in current architecture:
- It is not group-qualified against current split-tree contract.
- It introduces callback-driven route ownership outside resolver-controlled auth-transition navigation.

Related stale path assumptions:
- Resolver guest-path reject logic still uses legacy `/guest` prefix checks in validation logic:
  - `/Users/apache/techbizz/bazzarify-app/modules/auth/components/AuthTransitionResolver.tsx:27`
- Axios redirect-intent filter also still assumes `/guest` prefix semantics:
  - `/Users/apache/techbizz/bazzarify-app/modules/core/utils/axios.ts:70`

Mounted navigator context at failure time:
- Runtime login success transitions to authenticated state via atom mutation.
- Callback path resolution can still race/compete with tree ownership before steady-state route settles.

## Auth State vs Navigation State Divergence
- Auth state is successfully established (token persisted + `authStatus` set to `authenticated`).
- Navigation can still fail or land on invalid/non-existent target because OAuth callback URI route ownership and resolver/root ownership are not strictly unified.
- Result: “auth success + navigation failure” in same runtime flow.

## Restart Reconciliation Explanation
Why restart lands correctly on Profile:
1. Token is already persisted (`AUTH_TOKEN_KEY`) during successful runtime login.
- `/Users/apache/techbizz/bazzarify-app/modules/auth/hooks/useLoginHook.ts:44`

2. On cold start, bootstrap reads token and derives auth status.
- Token read: `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts:23`
- Status derive/set: `/Users/apache/techbizz/bazzarify-app/modules/auth/utils/index.ts:26`

3. Root index route deterministically redirects by auth status.
- `/Users/apache/techbizz/bazzarify-app/app/index.tsx:13`

4. This startup reconciliation bypasses OAuth callback-time routing race entirely.

## Ownership Conflict Matrix
| Authority | Can Mutate Auth State? | Can Navigate? | Invocation Phase | Notes / Invariant Violations |
|---|---|---|---|---|
| `AuthTransitionResolver` (`/modules/auth/components/AuthTransitionResolver.tsx`) | No | Yes | Auth transitions | Intended exclusive auth-transition navigation authority. |
| Root index redirect (`/app/index.tsx`) | No | Yes (`<Redirect/>`) | Startup + root resolution | Additional navigation authority tied to auth state; can compete with resolver timing. |
| OAuth callback session (`openAuthSessionAsync` + redirect URI) (`/modules/auth/services/oAuthLogin.ts`) | No | Yes (callback route resolution) | OAuth completion | External callback navigation authority; outside resolver-only model. |
| Login hook (`/modules/auth/hooks/useLoginHook.ts`) | Yes | No (for auth-change transitions) | OAuth/credentials completion | Compliant in current implementation. |
| Bootstrap hydrate (`/modules/auth/utils/index.ts`) | Yes | No | Startup/resume | Compliant auth-state derivation only. |
| Axios unauthorized handler (`/modules/core/utils/axios.ts`) | Yes (clear session) | No | 401/interceptor path | Compliant for auth reset; path filter assumptions still legacy-prefixed. |

## Root Cause Summary
- OAuth callback URI contract (`guest/login`) is not aligned to the current split-tree, group-qualified routing contract and can resolve against incorrect runtime route ownership.
- OAuth callback completion introduces a navigation authority path outside `AuthTransitionResolver`, violating strict single-authority intent for auth-transition navigation.
- Persisted token allows cold-start bootstrap reconciliation to succeed, so restart appears to “fix” runtime OAuth navigation instability even when runtime callback routing is inconsistent.
