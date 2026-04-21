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

## PHPDoc Conventions

- Any method whose body can propagate an unhandled `\Throwable` (directly thrown or bubbled from a called API) must declare it via a `@throws` PHPDoc tag. PHPStorm surfaces this via the "Unhandled \Throwable" inspection; treat that warning as a correctness signal, not cosmetic noise.
- Prefer specific exception classes in `@throws` (for example `@throws \Illuminate\Validation\ValidationException`, `@throws \League\Flysystem\FilesystemException`) over the base `\Throwable` when the call chain is statically determinable. Fall back to `\Throwable` only when the method intentionally propagates anything a downstream call might raise.
- A `@throws` tag replaces — not supplements — a narrative "why this can throw" comment. Do not add both.
- Do not add a method docblock solely to host narrative text about the method's intent. Only add a docblock when it carries at least one machine-readable tag (`@throws`, `@param` on complex array shapes, `@return` on non-trivial types, `@deprecated`, etc.).

### `@throws` Audit Checklist (mandatory before closing any PHP edit)

Treat this as a build step, not a polish step. For every method you touched, walk each call in the body and confirm the throw is either caught locally or listed in `@throws`. The following Laravel/PHP surfaces are the most commonly missed sources — memorize them:

- Cache / PSR-16: `Cache::get|put|set|has|delete|remember*|pull|increment|decrement`, `CacheManager::store()->...`, any `Illuminate\Contracts\Cache\Repository` call → `\Psr\SimpleCache\InvalidArgumentException` (and `\Illuminate\Contracts\Cache\LockTimeoutException` for `Cache::lock(...)->block()`).
- Queue / Bus: `dispatch`, `Bus::dispatch`, `Queue::push`, job `fail()` paths → `\Throwable` from the configured connector (Redis, SQS, database).
- HTTP client: `Http::get|post|...->throw()` → `\Illuminate\Http\Client\RequestException`, `\Illuminate\Http\Client\ConnectionException`.
- Filesystem: `Storage::disk()->...` → `\League\Flysystem\FilesystemException` (and adapter-specific subclasses).
- Validation / authorization: `validate(...)`, `$this->authorize(...)`, `Gate::authorize(...)`, `abort(...)` → `\Illuminate\Validation\ValidationException`, `\Illuminate\Auth\Access\AuthorizationException`, `\Symfony\Component\HttpKernel\Exception\HttpException`.
- Container: `App::make`, `resolve`, constructor injection of a bound abstract → `\Illuminate\Contracts\Container\BindingResolutionException`.
- Database: `DB::transaction`, `->save()`, `->firstOrFail()`, `->findOrFail()`, `lockForUpdate()` → `\Illuminate\Database\QueryException`, `\Illuminate\Database\Eloquent\ModelNotFoundException`, `\Illuminate\Database\UniqueConstraintViolationException`.
- JSON / serialization: `json_decode(..., flags: JSON_THROW_ON_ERROR)` or `Crypt::decrypt` → `\JsonException`, `\Illuminate\Contracts\Encryption\DecryptException`.
- Carbon / date parsing: `Carbon::parse($userInput)` → `\Carbon\Exceptions\InvalidFormatException`.

If a touched method uses any of the above and the exception is not caught locally, the `@throws` tag is mandatory. Re-run the checklist when you change the body of a method you already annotated — added calls may have introduced new throws.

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
