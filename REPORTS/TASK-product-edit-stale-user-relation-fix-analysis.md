# Product Edit Stale User Relation Fix Analysis

## Problem
- Editing an existing product failed with:
  - `Call to undefined relationship [user] on model [Modules\ProductManagement\Models\Product]`
- The edit hydration path still referenced the removed `user` relationship after product ownership moved to store authority plus explicit audit relations.

## Decision
- Replace the stale edit eager load with `createdBy` and `updatedBy`.
- Do not reintroduce `user` as pseudo-ownership just to satisfy the old path.
