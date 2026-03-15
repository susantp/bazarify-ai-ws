# Vendor Design Consistency Note

## Rule
- When changing vendor or admin UI, preserve the established design system and brand token usage already present in the vendor repo.
- CTA styling should follow the existing vendor component language and color semantics instead of introducing one-off visual treatment.
- Primary actions in shared vendor/admin surfaces should use the established brand CTA treatment; utility actions such as clear/reset/secondary controls should stay visually subordinate.

## Reason
- The vendor repo already has a visual system and recognizable brand behavior.
- Architectural cleanup should not create UX drift while normalizing behavior.
