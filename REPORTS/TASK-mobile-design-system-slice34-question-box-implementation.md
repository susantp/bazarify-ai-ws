# Mobile design-system Slice 34 — Question box implementation

Date: 2026-09-23
Repository: `/Users/apache/techbizz/bazzarify/src/mobile`
Feature branch: `codex/mobile-design-system-slice34-question-box`
Feature commit: `78bdc27`
Story branch: `mobile-design-system/main`
Story merge: `e401e14`

## Problem statement

The product question prompt still used raw views, NativeWind classes, and a
touchable wrapper outside the owned design-system boundary.

## Confirmed facts

- The component owns a local question SVG and a sign-in prompt.
- No question submission callback exists yet; the current prompt is a
  presentation boundary only.

## Assumptions

- The existing SVG remains the visual asset boundary.
- The sign-in prompt remains a pressable affordance without adding navigation
  behavior in this styling slice.

## Root cause analysis

The question prompt retained a parallel layout, typography, border, and color
implementation after adjacent product panels moved to owned contracts.

## Affected modules

- `components/product/AskQuestionBox.tsx`
- `components/product/__tests__/AskQuestionBox.test.tsx`

## Solution strategy

- Replace layout wrappers with `Box` and theme-backed border spacing.
- Replace raw text with semantic `Text` variants/colors.
- Use `Pressable` for the existing prompt affordance.
- Preserve the inline SVG and visible copy.

## Side effects

The question prompt no longer contributes NativeWind classes. No route, API,
dependency, or native-module behavior changed.

## Verification steps

See the paired verification report for executed checks.
