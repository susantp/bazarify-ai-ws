# cleared 

# TASK.md — INVESTIGATION (STORE↔CATEGORY ASSIGNMENT + STORE-SCOPED PRODUCT CREATION CONTRACT)

## Objective
Confirm and document the CURRENT implementation state for:
1) Store ↔ Category assignment (store allowed-categories)
2) Enforcement points (backend + vendor UI) that restrict product creation to store-assigned categories
3) Admin workflow vs vendor workflow (today) so future automation/subscription work can build on correct invariants

This is INVESTIGATION ONLY. No code changes.

We already know:
- Product ownership is currently user-based (`products.user_uuid`)
- Store exists (`stores.user_uuid`) but is not part of product ownership chain
- Categories are global (tree) with product categorizables pivot

New business rule to validate:
- Store has a set of “assigned categories”
- Vendor may only create products in assigned categories
- Super-admin assigns categories to store manually today
- Later: store creation auto-assigns default categories (OUT OF SCOPE)

Deliverable: a precise report that proves where this rule exists (or is missing) and what tables/endpoints implement it.

---

## Scope

### Backend/API
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/**`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/**`

### Vendor frontend
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/**`

Mobile/consumer: ignore unless a contract reference is unavoidable.

---

## Phase 0 — Preflight
Read (names only in report):
- `MEMORY/invariants.md`
- `MEMORY/behavior-anchors.md`
- `MEMORY/change-log.md`
- `INDEX/README.md`
- `MAP/behavior-map.md`
- The prior store current-state report you just produced (reference it)

---

## Phase 1 — Data Model: Store↔Category Assignment

### 1) Locate persistence for store-assigned categories
Search migrations/models for any of:
- `store_categories`
- `category_store`
- `store_uuid` in any category pivot
- `assigned_categories`
- `allowed_categories`
- `permitted_categories`
- `store_category`
- `categorizables` extensions
- role/capability mapping that references categories

For each match:
- Identify table name, columns, FKs, unique constraints
- Identify Eloquent relations on Store and Category (hasMany/belongsToMany/etc)
- Confirm whether assignment is:
  - many-to-many (store_categories pivot)
  - json column on stores
  - “capability” system mapping categories
  - something else

Output a text ER snippet ONLY for the store-category linkage.

---

## Phase 2 — Backend Enforcement: Where the Rule is Applied

### 2) Identify endpoints used by super-admin to assign categories to stores
From Vendor module routes/controllers/services:
- Find store endpoints related to categories assignment:
  - assign
  - sync
  - attach/detach
  - update allowed categories
- Document:
  - route path
  - controller action
  - request payload shape
  - authorization (admin-only? role gate? middleware?)
  - underlying DB write behavior

### 3) Identify endpoints used by vendor to fetch “available categories”
In ProductManagement/Category controllers:
- Determine how vendor UI loads categories:
  - does it fetch global categories?
  - does it fetch store-scoped categories?
  - does it fetch all then filter client-side?

Document:
- endpoint path(s)
- query params (if any)
- server scoping logic (if any)

### 4) Identify enforcement in product creation/update
Trace product create/update path end-to-end:
- Controller validation rules
- Service-layer checks (if any)
- Where category assignment to product occurs (pivot write)
- Determine if backend checks that chosen category is assigned to vendor’s store.

If there is NO enforcement:
- explicitly state “rule is not enforced server-side”
- show evidence (where checks would be expected but absent)

---

## Phase 3 — Vendor Frontend Behavior

### 5) Vendor UI category selection mechanics
Trace:
- category list fetch
- category dropdown/selector component
- form schema validation (zod)
- payload mapping to API

Answer:
- Does vendor UI only show store-assigned categories today?
- If yes: is it because API returns filtered list, or because UI filters?
- If no: does UI allow selecting any global category?

Document file paths + function names.

---

## Phase 4 — Authority + Risk Summary

### 6) Produce the “Assignment Authority Matrix”
| Concern | Canonical authority today | Evidence | Risk |
|---|---|---|---|
| Who assigns categories to store? | ? | routes/controllers | unauthorized assignment? |
| Who validates product category is allowed? | ? | controller/policy/service | bypass via API? |
| Where is store context derived? | ? | auth user -> store | missing store edge? |

### 7) Identify the missing invariants
Based on findings, propose (PLAN ONLY) the minimum invariant set needed for correctness:
- store must exist for vendor to create products
- product category must be in store-assigned set
- admin can manage all assignments
But DO NOT implement anything yet.

---

## Deliverables

### A) Create report
`MEMORY/behavioral-inconsistencies/store-category-assignment-current-state-diagnostic-2026-02-22.md`

Must include:
- Date, scope, preflight list
- Store↔category persistence (table/model)
- Assignment endpoints (admin)
- Category fetch endpoints (vendor)
- Enforcement points (create/update)
- Vendor UI behavior
- Authority matrix
- Risks + confirmed gaps
- Suggested invariants (plan only)

### B) Update change log
Append in `MEMORY/change-log.md`:
- “Added store-category assignment current-state diagnostic (no code changes).”

---

## Constraints
- Investigation only.
- No code edits.
- No invariant edits unless strictly proven and required; otherwise only propose in report.

---

## Cleanup
- Do NOT clear TASK.md (investigation phase).