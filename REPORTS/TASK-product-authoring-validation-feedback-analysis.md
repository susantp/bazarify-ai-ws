# Product Authoring Validation Feedback Analysis

## Problem
- Product edit submit could fail with the generic summary `Please fix the highlighted fields.`
- The form had partial inline error rendering, but no field-level feedback arrived from backend validation failures.

## Root Cause
- Product create/update server actions flattened backend validation into `{ error: string }`.
- Global backend validation rendering in `/Users/apache/techbizz/bazzarify-docker/src/backend/bootstrap/app.php` converted `ValidationException` into a single message string instead of preserving `errors()`.
- As a result, vendor product forms could not map backend failures back to specific paths such as `base_price` or `variants.0.price`.

## Consequence
- Users saw only a toast/banner summary.
- The product form could not visually highlight the failing field or section even though the UI already had most of the rendering hooks.

## Direction
- Preserve Laravel field-keyed validation bags through the backend exception envelope.
- Preserve that structured bag through vendor server-action transport.
- Keep form rendering data-driven off the feedback map instead of inventing a separate client-only validation layer.
