---
name: nextjs-best-practices
description: Provides Next.js and React best-practice guidance for App Router patterns, server and client component boundaries, data fetching, bundle size, rendering performance, re-renders, and load-time optimization. Use when working on Next.js codebases, especially when reviewing, refactoring, or improving recently modified app code without changing intended behavior.
---

# Next.js Best Practices

Apply Next.js and React best practices with a bias toward measurable performance, correct server/client boundaries, and maintainable code.

Derived from Vercel's React and Next.js performance guidance, adapted into a concise Cursor skill.

## Goals

1. Improve performance and clarity without changing intended behavior.
2. Prefer App Router and server-first patterns when they fit the task.
3. Eliminate avoidable waterfalls, overfetching, and unnecessary client work.
4. Keep bundles smaller and rendering paths simpler.

## When To Use

- Reviewing or polishing recently modified Next.js code
- Improving App Router structure or server/client component boundaries
- Refactoring data fetching in pages, layouts, routes, or server actions
- Reducing bundle size or load-time regressions
- Investigating slow rendering, re-renders, or hydration issues
- Improving React/Next.js performance without changing product behavior

## High-Value Areas

### Server And Client Boundaries

- Keep components server-side by default unless client interactivity is required.
- Minimize data passed from server components into client components.
- Avoid turning large subtrees into client components without need.
- Keep server actions authenticated and scoped like other mutation surfaces.

### Data Fetching

- Start independent async work early and await late.
- Parallelize independent fetches instead of serial waterfalls.
- Use Suspense and streaming boundaries where they improve perceived speed.
- Avoid duplicate fetches and duplicate serialization across component boundaries.

### Bundle Size

- Avoid barrel imports that pull unnecessary modules into the bundle.
- Use dynamic imports for heavy, non-critical client components.
- Load third-party code only when needed and as late as practical.
- Watch for accidental client-only dependencies leaking into broad surfaces.

### Rendering And Re-renders

- Keep expensive work out of hot render paths.
- Avoid unnecessary effects for derived state.
- Prefer stable dependencies, functional state updates, and event-local logic.
- Extract expensive or static subtrees when it clearly reduces churn.

### Hydration And UX

- Prevent avoidable hydration mismatches by keeping server and client output aligned.
- Suppress mismatches only when the divergence is intentional and understood.
- Prefer loading and transition patterns that preserve responsiveness.

## Optimization Workflow

1. Measure or identify the concrete problem first.
2. Apply the smallest targeted improvement.
3. Re-check the same surface for regressions or improvement.
4. Keep the change only if it improves behavior, clarity, or measurable performance.

## Guardrails

- Do not force client components when server components are sufficient.
- Do not apply memoization or caching blindly without a reason.
- Do not broaden focused cleanup into architecture churn unless the user asks.
- Do not trade readability for micro-optimizations without evidence.

## Good Triggers

Use this skill when the user asks to:

- improve a Next.js page, layout, route, or server action
- review Next.js code for best practices
- optimize bundle size, waterfalls, or load time
- fix React re-renders or hydration issues in Next.js
- polish recently modified Next.js code without changing behavior
