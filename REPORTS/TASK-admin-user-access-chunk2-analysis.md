# Task Report

## Title
Admin user access roadmap chunk 2 backend authorization tightening

## Phase
Analysis

## Problem Statement
The accepted access matrix says global user-directory visibility belongs to `super-admin` by default, while vendor actors should not have a platform-wide directory and the `Consumers` surface should be actor-scoped. The current implementation still exposes the backend index to both `super-admin` and `admin`, and the `Consumers` page requests the broad `users` contract without a consumer-only filter.

## Confirmed Facts
- `AdminUserIndexController` currently allows both `super-admin` and `admin`.
- The backend index currently returns mixed-role users.
- The vendor/admin `Consumers` page currently passes only name/store/status filters.
- The admin sidebar currently shows `Consumers` for any non-`vendor.` host.
- Backend canonical entity naming should remain `users`.

## Risks
- Tightening backend access without adjusting the `Consumers` page will turn the page into a 403 surface for actors that still see the navigation entry.
- Narrowing the page to consumer-only data only at the UI layer would leave the backend contract broader than the accepted policy.
- Broadening this slice into detail-page work would mix list-authorization and drill-down concerns.

## Recommended Direction
- Make the backend global user index `super-admin` only for now.
- Add a role filter to the backend list contract and use it from the `Consumers` page.
- Hide the `Consumers` navigation entry unless the current shell is the platform-admin surface.
- Keep this chunk focused on list authorization and actor scoping, leaving detail surfaces for later chunks.
