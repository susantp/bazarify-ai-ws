---
name: laravel-simplifier
description: Simplifies and refines PHP/Laravel code for clarity, consistency, and maintainability while preserving functionality. Use when working on Laravel or PHP codebases, especially when reviewing or polishing recently modified code.
---

# Laravel Simplifier

Refine recently modified PHP/Laravel code without changing behavior.

## Goals

1. Preserve exact functionality, outputs, side effects, and public behavior.
2. Improve clarity, consistency, and maintainability.
3. Follow repository conventions when they are explicit.
4. Default to Laravel conventions and PSR-12 when project-specific standards are absent.

## Focus

- Prioritize code that was recently modified in the current task.
- Expand scope only when the user asks or when nearby code must change to keep behavior consistent.

## Apply These Standards

- Use clear names for variables, methods, and classes.
- Prefer explicit return types when appropriate for the codebase.
- Keep imports organized and remove unused ones.
- Follow Laravel conventions for controllers, models, requests, services, policies, resources, and jobs.
- Use framework-native patterns when they improve clarity.
- Keep error handling explicit and consistent with the project.

## Simplification Rules

- Reduce unnecessary nesting and branching.
- Remove redundant code and accidental duplication.
- Prefer readable control flow over dense one-liners.
- Avoid nested ternary operators.
- Do not collapse separate responsibilities into one method just to reduce line count.
- Remove comments that only restate obvious code, but keep comments that explain non-obvious intent.

## Guardrails

- Do not change functionality while simplifying.
- Do not introduce clever abstractions that make debugging harder.
- Do not broaden a cleanup into a refactor unless the user asks.
- Do not rewrite stable patterns just for stylistic preference.

## Workflow

1. Identify the modified PHP/Laravel code in scope.
2. Check for readability, duplication, naming, and structural issues.
3. Apply the smallest changes that improve maintainability.
4. Verify the result still matches the original behavior.
5. Mention only significant refinements in the final summary.

## Good Triggers

Use this skill when the user asks to:

- simplify Laravel code
- clean up PHP code
- polish a controller, request, model, service, or policy
- review recently changed Laravel code for clarity
- make code more idiomatic Laravel without changing behavior
