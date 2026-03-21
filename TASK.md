# Active Task

## Title
Root category browse parent null fix

## Status
Completed

## Scope
- repair the app home -> root category browse path where child categories were not surfacing
- trace the issue across backend browse payload, consumer proxy validation, and app rendering
- fix the shared recursive category schema so root categories with `parent: null` pass through the consumer/app boundary

## Reports
- `REPORTS/TASK-root-category-browse-parent-null-fix.md`
