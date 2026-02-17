# Authenticated Root Mount Target And Header Visibility Fix

Date: 2026-02-17
Scope: `/Users/apache/techbizz/bazzarify-app`

## Issue
After auth-tree split, startup showed warning:
- `[Layout children]: No route named "(app)" exists in nested children ... "(app)/(tabs)" ...`

This also caused root-stack screen options not to apply consistently, which surfaced as unexpected header visibility on home.

## Root Cause
`CoreProviders` authenticated root stack mounted the wrong route name:
- used `Stack.Screen name="(app)"`
- actual route is `"(app)/(tabs)"`

Because of this mismatch, routing fell back through implicit root resolution and header configuration could be inconsistent at startup.

## Fix Applied
Updated:
- `/Users/apache/techbizz/bazzarify-app/modules/core/providers/coreProviders.tsx`

Changes:
1. Authenticated root mount target corrected:
- `"(app)"` -> `"(app)/(tabs)"`

2. Root stack headers disabled explicitly:
- `Stack screenOptions={{ headerShown: false }}` for both authenticated and guest roots
- `+not-found` screen also set `headerShown: false`

## Runtime Verification (Android)
Command flow used:
- `bun start -c --port 8082`
- select Android via `A`
- choose `Pixel_3a_API_34_extension_level_7_arm64-v8a`

Observed logs after fix:
- `APP_LAYOUT_RENDER`
- `BOOTSTRAP_START`
- `TOKEN_TASK_START`
- `TOKEN_READ_RESULT present`
- `AUTH_STATUS_SET(authenticated)`
- `BOOTSTRAP_READY`
- `CORE_PROVIDERS_RENDER {"authStatus":"authenticated"}`
- `RESOLVER_RENDER ... "pathname":"/"`
- `RESOLVER_RENDER ... "pathname":"/account/profile"`

No `No route named "(app)" exists` warning appeared in this verification run.
