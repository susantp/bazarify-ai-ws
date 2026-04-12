# Plan

- Add shared submit-in-flight state to vendor product authoring and disable create/edit submit while requests are running.
- Relax vendor create SKU validation to match backend create and omit blank SKU from multipart submission.
- Reuse rich-text-content validation for create description.
- Gate backend authoring-context reads with the same `assignCategory` authorization used by product mutations.
- Add focused backend tests for vendor denial and admin access, then verify vendor types and backend formatting/tests.
