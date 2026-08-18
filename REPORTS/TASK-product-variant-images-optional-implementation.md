# Product variant images optional — implementation evidence

Date: 2026-08-18
Status: implemented and locally verified; browser retry pending

## Problem statement

The vendor retail authoring form says internal SKU/variant images are optional when product images are present, but a create request without variant images fails with `The variants.0.images field is required.`

## Confirmed facts

- The vendor optionless SKU editor explicitly presents variant images as optional and says product images remain the fallback.
- The vendor create schema allows `variants[].images` to be omitted.
- `CreateProductRequest` incorrectly requires `variants.*.images` on create.
- `UpdateProductRequest` already treats `variants.*.images` as optional.
- `RetailVariantOps` and `RetailProductStrategy` already skip variant-image persistence when the field is absent or empty.
- Product-level images remain required for retail creation.

## Assumptions

- The locked retail authoring contract applies the optional-image rule to create payloads as well as updates.
- No new product family or image capability semantics are introduced by this correction.

## Root cause analysis

The UI and TypeScript boundary were updated to permit an optionless variant without images, but the Laravel create FormRequest retained the older mandatory `variants.*.images` rule. The request therefore fails before the existing strategy can use the product images.

## Affected modules

- Backend `Modules/ProductManagement/Http/Requests/CreateProductRequest.php`
- Backend product create validation feature tests
- Brain evidence and active task state

## Solution strategy

Change only the create rule for `variants.*.images` from `required` to `sometimes`, preserve its array and maximum-count constraints, and add a regression test proving a product with product images and no variant images is created successfully. Do not weaken the product-level image requirement or alter persistence behavior.

## Side effects

Variant-specific image uploads remain validated when present. Existing update, import, SKU, authorization, and product-image behavior remain unchanged.

## Verification steps

- Run the focused product create validation and management tests in the Dockerized backend runtime.
- Run containerized Pint for touched PHP files.
- Run focused PHPStan if the repository’s existing verification workflow requires it.
- Run `git diff --check` in backend and brain repositories.
- Reload FrankenPHP after the backend edit before any live browser retry.

## Verification evidence

Passed:

- Focused product management and create-validation suite: 7 tests, 23 assertions.
- Regression: product creation succeeds with product images and no variant images; the variant persists with zero variant images.
- Containerized Pint for the touched request and regression test.
- Focused PHPStan for `CreateProductRequest`: no errors with the explicit 512 MB CLI memory limit.
- FrankenPHP worker reload completed after the PHP edit.
- `git diff --check` passed in backend and brain repositories.

The initial PHPStan run used the container default 128 MB worker limit and crashed before analysis; the explicit memory-limit rerun completed successfully for the touched production request. The regression test file also contains pre-existing Pest trait-method PHPStan false positives outside this correction’s production code.

## Browser follow-up

Retry the interrupted retail create flow with product images uploaded and the optional internal SKU/variant images left empty. Expected result: no `variants.0.images` validation error and successful product creation. Product-level images must still be supplied.
