# Mobile design-system Slice 66 — Safe-area wrapper

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice66-safe-area`
Feature commit: `d23e619`
Story branch: `mobile-design-system/main`
Story merge: `5aade38`

## Problem statement

The shared safe-area wrapper still used NativeWind and a class-string API,
forcing direct callers to encode page sizing and backgrounds outside native
styles.

## Confirmed facts

- The wrapper composes the owned `PageShell` and renders arbitrary page
  children.
- Four direct callers supplied class-based styles for sizing or backgrounds.

## Assumptions

An owned `Box` content boundary and typed style prop preserve the wrapper’s
page sizing and caller customization.

## Root cause analysis

The wrapper predated the design-system boundary and encoded its inner column
layout through NativeWind.

## Affected modules

- `components/common/SafeAreaWrapper.tsx`
- `components/common/__tests__/SafeAreaWrapper.test.tsx`
- `modules/categories/components/CategoryBrowseScreen.tsx`
- `app/(private)/(tabs)/account/voucherCenter.tsx`
- `app/(public)/(tabs)/categories/flashDeal.tsx`
- `modules/core/components/MapView.tsx`

## Solution strategy

Use an owned `Box` inside `PageShell`, expose a typed native style prop, and
convert direct caller class styles to native style values or the existing
default surface.

## Side effects

No safe-area edges, page navigation, map behavior, or child rendering changed.

## Verification steps

See the paired verification report.
