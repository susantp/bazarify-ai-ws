# cleared
# TASK.md — INVESTIGATION (STORE-BASED MULTI-VENDOR OWNERSHIP: CURRENT STATE)

## Objective
Analyze the current Vendor + Backend implementation for store-based multi-vendor ownership and evolve the workspace brain with a deterministic current-state report and robust target plan.

Target domain intent (NOT fully implemented yet):
- Vendor must have a Store to create/upload products.
- Product belongs to a Store.
- Store owns Categories and Products (Store → Categories → Products).
- Each vendor currently has exactly ONE store (multi-store via subscription is OUT OF SCOPE).
- Admin can manage all products across all stores.

This is INVESTIGATION ONLY. No code changes.

---

## Scope

### Repositories
- Backend (Laravel/API):  
  `/Users/apache/techbizz/bazzarify-docker/src/backend`
- Vendor (admin frontend):  
  `/Users/apache/techbizz/bazzarify-vendor`

Mobile + consumer: read-only only if necessary to understand API contract (minimal).

---

## Brain Evolution Protocol (MANDATORY)

Follow system prompt workflow:

### Phase 0 — Preflight
Read (names only in report):
- MEMORY/invariants.md
- MEMORY/behavior-anchors.md
- MEMORY/change-log.md
- INDEX/README.md
- MAP/behavior-map.md
- Any previous reports mentioning vendor/product/store

Do NOT scan entire repos. Only open relevant modules.

---

## Phase 1 — Domain Model Investigation

### 1) Build Current ER Map (text-based)
Identify and document:

Backend:
- Migrations for:
  - stores
  - vendors
  - products
  - categories
  - users
- Eloquent Models:
  - Store
  - Product
  - Category
  - Vendor
  - User
- Relationships:
  - Product → Store? OR Product → Vendor?
  - Category → Store?
  - Vendor ↔ Store (1:1 or 1:N?)
  - Product ownership rule (created_by? vendor_id? store_id?)

Output:
- Text ER-style summary:
  - Entity
  - Key fields
  - Foreign keys
  - Relationships

No diagrams unless already used in repo style.

---

## Phase 2 — Authorization Flow Trace

For backend endpoints:

Investigate routes + controllers for:
- Product create
- Product update
- Product delete
- Product listing (vendor-specific vs global)
- Category create/update (if relevant)

For each:
- Where is authorization enforced?
  - Policy?
  - Gate?
  - Middleware?
  - Service-layer checks?
  - Query scoping?
- How does system determine “vendor can only update their own product”?
  - created_by?
  - vendor_id?
  - store_id?
- How does admin bypass restrictions?
  - Role check?
  - Permission?
  - Guard?

Produce an Ownership Matrix:

| Action | Layer enforcing rule | Field used for ownership | Admin override mechanism |

Use exact file paths + function names.

---

## Phase 3 — Vendor Frontend Assumptions

In vendor repo:
- Find product create/update forms.
- Inspect API payload for product creation.
- Check:
  - Is store_id sent explicitly?
  - Is vendor_id sent?
  - Is store context inferred?
- Determine:
  - Does vendor UI assume single store?
  - Is there store selection?
  - Can vendor without store create product?

Document:
- File paths (component + API client)
- Payload shape example

---

## Phase 4 — Gap Analysis vs Target Store-Based Model

Compare current implementation to intended model:

List concrete gaps, for example (validate with evidence, do not assume):
- Product missing store_id
- Categories not store-scoped
- Vendor without store allowed to create product
- No DB constraint tying product to store
- Listing endpoints not scoped by store
- Cross-store data leakage possible
- Store existence not enforced before mutation

Each gap must include:
- Evidence (file path + explanation)
- Risk (data leakage? inconsistent domain? future multi-store blocker?)

---

## Phase 5 — Industry-Standard Target Design (PLAN ONLY)

Produce ONE robust target design aligned with current backend pattern.

Must include:

### A) Canonical Ownership Rule
- Vendor must have exactly one store (for now).
- Product must belong to store.
- Category must belong to store.
- Vendor can only mutate products where product.store_id == vendor.store_id.
- Admin can mutate all.

### B) Enforcement Layer (single authority)
Choose ONE:
- Laravel Policy (preferred if repo already uses policies)
- OR Service-layer check if that is established pattern

Do NOT introduce competing checks across controller + service + policy.

### C) Data Model Adjustments
If required:
- store_id FK on products
- store_id FK on categories
- unique constraints if needed
- foreign key constraints
- backfill/migration plan

### D) API Contract Strategy
- store_id derived from authenticated vendor server-side (preferred)
- client must NOT be trusted for ownership

### E) Phased Rollout Plan
Step-by-step minimal migration path:
1. Add store_id non-breaking.
2. Backfill existing data.
3. Introduce scoped queries.
4. Enforce vendor must have store.
5. Lock down policies.

No code changes yet. Just plan.

---

## Deliverables

1) Create:
`MEMORY/behavioral-inconsistencies/store-ownership-current-state-report-2026-02-22.md`

Report must include:
- Date
- Scope
- System map (modules involved)
- Current ER model summary
- Authorization matrix
- Vendor UI/API assumptions
- Gap list
- Target design
- Phased rollout plan
- Drift checks performed

2) Update:
`MEMORY/change-log.md`
Append entry:
“Added store ownership current-state diagnostic report (no code changes).”

---

## Constraints
- Investigation only.
- No backend or vendor code edits.
- No invariant changes unless conclusively proven and justified in report.

---

## Cleanup
- Do NOT clear TASK.md (investigation phase).