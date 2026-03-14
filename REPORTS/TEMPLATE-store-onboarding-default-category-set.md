# Store Onboarding Default Category Set

Status: Locked
Owner: User
Lock State: Locked

## Objective
Define the onboarding-category behavior for new stores before implementation.

## Decision 1: Source Of Truth
Question:
- What is the live authority for onboarding default categories?

Answer:
- explicit DB-backed config/set scoped by store type

Constraint:
- Prefer explicit config/set authority, not per-category flags.

## Decision 2: Set Cardinality
Question:
- Is there exactly one global onboarding default set for now, or do we want the design to tolerate multiple sets later?

Answer:
- multiple onboarding default sets by store type; one applicable set per selected store type

Constraint:
- Even if only one set exists now, avoid naming that makes later extension awkward.

## Decision 3: Empty Set Behavior
Question:
- What should happen if no onboarding default set is configured?

Options To Consider:
- Block store creation
- Allow store creation but block product authoring
- Allow store creation and show explicit pending state

Answer:
- do not allow creation of a new store type option unless it has an onboarding set; legacy or misconfigured zero-category stores should be treated as incomplete setup and routed to a remediation/completion state, not product authoring

## Decision 4: Snapshot Semantics
Question:
- When should categories be assigned to the store?

Options To Consider:
- Inside store creation transaction
- Immediately after store creation in the same application service
- Async job

Answer:
- immediately during store creation in the same application service so the store leaves creation already usable

Constraint:
- Avoid temporary empty-category state unless explicitly accepted.

## Decision 5: Vendor Preview UX
Question:
- What exactly should the vendor see during store creation?

Options To Consider:
- Category names only
- Full category tree path
- Summary + expandable list

Answer:
- Summary + expandable list

## Decision 6: Post-Creation UX
Question:
- After store creation, where should the vendor go and what should they see?

Answer:
- if store creation was triggered from an interrupted protected flow, return to that intended route; otherwise go to a short store-created success screen showing assigned categories for the selected type with primary CTA to product creation and secondary CTA to manage store or dashboard

## Decision 7: Admin Management UX
Question:
- What controls should superadmin have over the onboarding default set?

Options To Consider:
- Create/update one active set
- Preview impacted future stores only
- Explicit bulk apply tool for existing stores

Answer:
- create/update onboarding set per store type, assign categories to that set, preview included categories, keep one active set per store type, and expose an explicit bulk-apply action for existing stores separately; normal edits affect future stores only

## Decision 8: Existing Store Behavior
Question:
- If onboarding defaults change later, what happens to already-created stores?

Answer:
- onboarding default changes do not affect existing stores automatically; existing stores change only through explicit per-store edits or explicit bulk-apply action

Constraint:
- Prefer explicit non-retroactive behavior unless bulk apply is intentionally triggered.

## Decision 9: Per-Store Override
Question:
- Can superadmin add/remove categories per store after onboarding assignment?

Answer:
- superadmin can add categories per store later; for removals, use inactive/disabled state rather than destructive removal once assignment is in use

## Decision 10: Product Authoring Guard
Question:
- Should product authoring remain blocked whenever a store has zero assigned categories, even if the store exists?

Answer:
- yes; zero-category store is incomplete setup and product authoring remains blocked; legacy zero-category stores should go to a completion/remediation state, not back to store creation

## Decision 11: Operational Ownership
Question:
- Who is responsible for curating onboarding defaults?

Answer:
- superadmin

## Decision 12: Future Extension
Question:
- What future extension do we want to preserve without implementing now?

Options To Consider:
- Multiple onboarding sets
- Store-type-based assignment
- Category access requests
- Bulk apply defaults to selected stores

Answer:
- store-type-based assignment, category access requests, and explicit bulk apply to selected existing stores

## Decision 13: Admin Visibility And Data Grid
Question:
- How should admin discover store onboarding status in the UI, and what are the grid expectations?

Answer:
- surface store status from the existing `/users` path with filters for users with stores and clear store/onboarding state; implement the grid/filter pattern as a reusable data-grid capability and migrate existing screens toward it without breaking current behavior

## Open Risks
- store type taxonomy may be too coarse early on and require refinement
- badly curated onboarding sets can still create weak first-product UX
- inactive category behavior must stay consistent in vendor UI, backend policy, and app visibility
- reusable admin data-grid work can sprawl if not bounded to current use cases
- legacy zero-category stores need a clean remediation path to avoid stranded accounts

## Final Policy Summary
Write the final desired policy in 5-10 lines once decisions above are filled.

- onboarding default categories are DB-backed and scoped by store type
- vendor must choose a store type during store creation
- the UI previews the categories granted for that type
- store creation snapshots that type’s onboarding set into `store_categories`
- interrupted flows return to intended route after store creation
- direct store creation lands on a success screen with assigned categories and CTA to create product
- superadmin manages one active onboarding set per store type
- changes to onboarding defaults affect future stores only unless explicitly bulk-applied
- per-store category removal uses inactive/disabled semantics, not destructive removal
- product authoring remains blocked for zero-category stores, including legacy stores until remediated

## Lock Instruction
When ready, tell the agent: `questionnaire completed`.
At that point the answers should be converted into governed memory/reporting and this draft should be treated as locked input.
