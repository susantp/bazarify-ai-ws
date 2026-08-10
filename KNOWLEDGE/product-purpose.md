# Product Purpose

Bazarify is a multi-vendor commerce platform.

## Primary Purpose
- Let end users discover products from multiple vendors with low friction.
- Let vendors manage and sell inventory within clear store ownership rules.
- Let the platform enforce marketplace rules centrally through backend authority.

## User Experience Intent
- Browsing should be easy before login.
- Authentication should start only when ownership, checkout, order history, profile, or other user-specific capability begins.
- The system should feel like one product across mobile, consumer, vendor, and backend, not disconnected surfaces.

## What “Good” Looks Like
- Guests can discover products, stores, and categories without friction.
- Auth-required actions are clear, well-timed, and never surprising.
- Feedback is concise, actionable, and consistent across surfaces.
- Backend rules remain authoritative while frontend flows feel fast and coherent.
- New vendors should reach first-product readiness quickly after store setup, without hidden admin bottlenecks for baseline category access.
- Code changes should support that experience directly, not just satisfy local technical fixes.
- Implementation language, naming, and structure should help future engineers preserve the product’s intent.

## Source References
- `KNOWLEDGE/route-domain-model.md`
- `KNOWLEDGE/INVARIANTS.md`
- `REPORTS/TASK-mobile-guest-account-bootstrap-analysis.md`
