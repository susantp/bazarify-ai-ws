# Mobile design-system Slice 37 — Product reviews implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice37-product-reviews`
Feature commit: `cc6792b`
Story branch: `mobile-design-system/main`
Story merge: `e650088`

## Problem statement

The product review carousel duplicated hardcoded review-card markup, used
NativeWind/raw primitives, and generated a new random key for every render.

## Confirmed facts

- The carousel displays eleven demonstration review cards horizontally.
- Each card has the same image, reviewer, four-star rating, and review copy.

## Assumptions

- The current demonstration collection remains local display data until a
  review API contract is introduced.
- Stable local IDs are the correct structural keys for this collection.

## Root cause analysis

Repeated JSX and unstable keys made the carousel difficult to maintain and
could cause unnecessary remounts during rerenders.

## Affected modules

- `components/product/ProductReviewBox.tsx`
- `components/product/__tests__/ProductReviewBox.test.tsx`

## Solution strategy

- Define one typed review collection and map it into a shared card component.
- Use owned `Box`, `Image`, `Text`, and `Icon` contracts.
- Preserve the horizontal `ScrollView`, visible copy, four-star rating, and
  image asset while replacing random keys with stable IDs.

## Side effects

The review surface no longer contributes NativeWind classes and no longer
remounts cards from random keys. No route, API, dependency, or native-module
behavior changed.

## Verification steps

See the paired verification report for executed checks.
