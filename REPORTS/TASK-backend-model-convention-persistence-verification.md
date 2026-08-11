# Backend Model Convention Persistence Verification

## Problem statement

The backend's existing `HasStaticTableName::getTableName()` convention was not surfaced in durable brain knowledge. An older historical note contradicted the current feature branch, increasing the chance that a future agent would replace an established pattern unnecessarily.

## Confirmed facts

- `Modules/Core/app/Traits/HasStaticTableName.php` defines the shared `getTableName()` implementation.
- `Modules/Core/app/Models/BaseModel.php` uses the trait.
- `Modules/AuthManagement/app/Models/User.php` explicitly imports and uses the trait despite extending Laravel `Authenticatable`.
- Existing backend migrations consistently use model `::getTableName()` calls.
- The older incident file mentioning a literal `users` table reference is historical and immutable.

## Root cause analysis

The convention was present in application code but absent from the backend route map's durable knowledge entrypoints. The only brain search hit was the stale historical incident, so current code inspection was not guided toward the model trait pattern.

## Solution strategy

- Add a backend-wide distilled knowledge note with source anchors and reuse-first guidance.
- Add the note to the backend route map and distilled index.
- Add a concise `DO_NOT_REPEAT` entry pointing to the authoritative knowledge note.
- Record the correction in the change log without rewriting historical memory.

## Verification steps

- Confirm the new knowledge note names `HasStaticTableName`, `BaseModel`, `User`, and the onboarding migration.
- Confirm `CORE/ROUTE_MAP_BACKEND.md` points to the note.
- Confirm `MEMORY/DO_NOT_REPEAT.md` contains the new M-13 pointer.
- Run `git diff --check` and inspect the final brain status.
