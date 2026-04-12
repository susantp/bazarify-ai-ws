# Active Task

## Title
Brain update for Eloquent appended-attribute projection boundary

## Status
Completed

## Scope
- persist the rule that appended/accessor Eloquent attributes must not be selected as physical SQL columns
- anchor the rule with the `available_to_sell` projection bug on `Variant`
- prevent repeated confusion between `COL_*` persistence fields and `ATTR_*` serialized/derived fields

## Reports
- `REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-analysis.md`
- `REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-plan.md`
- `REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-implementation.md`
- `REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-verification.md`
- `REPORTS/TASK-brain-eloquent-appended-attribute-projection-boundary-cleanup.md`
