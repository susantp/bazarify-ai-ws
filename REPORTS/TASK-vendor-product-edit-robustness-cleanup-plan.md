# Plan

- Update vendor edit UI to show category reassignment as unavailable while keeping the current category readable.
- Track pending persisted image removals in vendor edit state for both product images and variant images.
- Extend backend update validation and persistence with explicit image-removal UUID arrays.
- Add focused backend tests for product-image and variant-image removal on update, then rerun vendor typecheck and backend product-update regression tests plus Pint.
