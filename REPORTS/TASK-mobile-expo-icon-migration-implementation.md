# Task Implementation

## Title
Replace Heroicons with Expo icon primitives in the mobile app

## Changes Applied
- Removed `react-native-heroicons` from `/Users/apache/techbizz/bazzarify-app/package.json` and updated `bun.lock` to reflect the dependency removal.
- Replaced Heroicons imports/usages across the touched mobile surfaces with Expo-supported icon components from `@expo/vector-icons`.
- Standardized the replacements on icon families the app already ships through Expo, primarily `Ionicons`, with `MaterialCommunityIcons` used where the payment iconography was a better fit.
- Updated icon usages in navigation-adjacent UI, form inputs, cart/payment flows, account/profile surfaces, vendor/product details, and FAQ/settings surfaces without changing route behavior or component responsibilities.

## Implementation Notes
- Kept the slice intentionally narrow: no route restructuring, no visual redesign, and no component API changes beyond icon imports and icon name props.
- Chose Expo-managed icon primitives for long-term support within the existing Expo toolchain instead of keeping a separate Heroicons package dependency.
- Left existing `expo-symbols` dependency untouched because it is already part of the repo and was not required to complete the Heroicons removal slice.
