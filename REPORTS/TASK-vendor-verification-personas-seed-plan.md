# Task Report

## Title
Vendor verification personas seed plan

## Planned Implementation
- Extend auth role seeding to guarantee `super-admin` and `admin` alongside current roles.
- Replace the random-only user seed behavior with deterministic verification personas.
- Add a vendor verification seeder that creates:
  - a no-store vendor persona
  - a vendor persona with store but no categories
  - a vendor persona with store and assigned categories
- Seed a minimal verification category tree only if needed for the category-authorized persona.
- Keep credentials stable and development-oriented so CLI/browser helpers can use them explicitly.

## Verification Strategy
- Run backend seeders in the local container.
- Confirm users, roles, stores, and store-category assignments exist.
- Use the CLI/browser verification paths against at least:
  - no-store persona
  - with-store persona

## Guardrails
- Seeded personas should be deterministic and idempotent.
- Do not rely on random or manually created local records for recurring verification scenarios.
- Avoid seeding broad fake marketplace data when a minimal verification dataset is enough.
