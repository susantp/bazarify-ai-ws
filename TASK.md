# Active Task

## Title
Replace Heroicons with Expo icon primitives in the mobile app

## Status
Completed

## Scope
- remove the `react-native-heroicons` dependency from the Expo app
- replace all Heroicons usages with Expo-supported icon components already available in the app toolchain
- keep the change behavior-preserving and limited to icon rendering, imports, and dependency cleanup
- verify the migration with targeted reference, formatting, and repo checks and record unrelated repo blockers

## Reports
- `REPORTS/TASK-mobile-expo-icon-migration-implementation.md`
- `REPORTS/TASK-mobile-expo-icon-migration-verification.md`
