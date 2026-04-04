---
name: react-native-best-practices
description: Provides React Native and Expo best-practice guidance for performance, rendering, lists, animations, startup time, memory, bundle size, and native interop. Use when working on React Native or Expo codebases, especially when reviewing or improving recently modified app code or debugging jank, re-renders, slow startup, or bundle issues.
---

# React Native Best Practices

Apply React Native and Expo best practices with a strong bias toward measurable performance and maintainable app code.

Based on Callstack's React Native optimization guidance, adapted into a concise Cursor skill.

## Goals

1. Improve runtime performance without changing intended behavior.
2. Favor measured optimizations over guesswork.
3. Keep React Native code clear, idiomatic, and easy to debug.
4. Prefer platform-native or framework-native solutions when they are the better fit.

## When To Use

- React Native or Expo performance debugging
- UI jank, dropped frames, or animation issues
- Excessive re-renders or expensive component trees
- Slow startup or poor time-to-interactive
- Large JS bundle or app size concerns
- Memory leak investigation
- Review or cleanup of recently modified React Native code

## Optimization Workflow

Use this cycle whenever possible:

1. Measure the current issue first.
2. Apply the smallest targeted optimization.
3. Re-measure using the same method.
4. Keep the change only if it improves the metric or clearly reduces risk.

## High-Value Areas

### Rendering

- Prefer `FlatList` or `FlashList` over large `ScrollView` content.
- Reduce unnecessary parent-driven re-renders.
- Use stable props, keys, and callbacks when they materially reduce churn.
- Avoid premature memoization; measure first.

### State And Computation

- Keep state as local as practical.
- Avoid broad state updates that force large subtree re-renders.
- Defer or move expensive work off urgent interaction paths.
- Use React concurrency primitives when they improve responsiveness.

### Animations

- Prefer `react-native-reanimated` worklets for complex motion.
- Keep animation work off the JS thread when possible.
- Avoid heavy synchronous JS during active gestures or transitions.

### Startup And Navigation

- Treat cold start separately from warm navigation.
- Reduce work done during initial mount.
- Prefer native-backed navigation primitives when available in the stack.
- Preload only when it measurably improves perceived latency.

### Bundle Size

- Avoid barrel imports that pull unnecessary code into bundles.
- Review dependencies for size and runtime cost.
- Prefer tree-shakeable imports and smaller abstractions.
- Re-check bundle size after meaningful dependency or import-pattern changes.

### Native Interop

- Keep native-module work asynchronous where possible.
- Avoid blocking the JS thread with expensive bridge or module calls.
- Push performance-critical native work to appropriate background or native execution paths.

## Guardrails

- Do not apply performance advice blindly; measure first when feasible.
- Do not trade readability for micro-optimizations without evidence.
- Do not broaden focused fixes into architecture churn unless the user asks.
- Do not introduce native complexity when a simpler JS or framework-level fix is sufficient.

## Good Triggers

Use this skill when the user asks to:

- improve React Native performance
- fix janky scrolling or animations
- reduce re-renders in Expo or React Native
- review a mobile screen or component for best practices
- improve startup time, memory use, or bundle size
- polish recently modified React Native code without changing behavior
