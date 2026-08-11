# Active Task

## Title
Persist backend model table-name convention

## Status
Complete

## Notes
- Confirmed the backend already uses `HasStaticTableName::getTableName()` through `BaseModel` and explicitly on `User`.
- Persisted the convention in durable backend knowledge, routed it from the backend map, and added a do-not-repeat pointer.
- The historical incident mentioning a literal `users` table reference remains immutable and is explicitly marked as superseded for current code.

## Reports
- `REPORTS/TASK-backend-model-convention-persistence-verification.md`
