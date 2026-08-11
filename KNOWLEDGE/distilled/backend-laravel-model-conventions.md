# Backend Laravel Model Conventions

## Static Table Name Resolution

The Laravel backend has an established reusable pattern for resolving model table names:

- `Modules\Core\Traits\HasStaticTableName::getTableName()` returns the table name from a model instance.
- `Modules\Core\Models\BaseModel` uses that trait, so backend domain models extending `BaseModel` expose `Model::getTableName()`.
- `Modules\AuthManagement\Models\User` extends Laravel's `Authenticatable` rather than `BaseModel`, but explicitly uses `HasStaticTableName`; it therefore follows the same convention.
- Migrations and query code should call `Model::getTableName()` for models that use this trait. Do not replace the pattern with literal table names or add a second table-name helper.
- Before changing a migration or introducing a helper, inspect the target model's inheritance and trait list and search existing sibling migrations for the established usage. Add the trait to a non-`BaseModel` model only when that model is intentionally part of this convention.

## Why This Is Durable Knowledge

This is a backend-wide implementation convention, not a vendor-onboarding-only detail. The onboarding migration exposed the distinction between `BaseModel` models and the `User` authentication model. The current feature branch resolves that distinction by applying the existing trait to `User`; the migration remains on the shared `getTableName()` pattern.

An older incident record says that `User::getTableName()` was invalid and was replaced with a literal table reference. That record is historical and immutable; it is superseded for current work by the live model source and this note.

## Source Anchors

- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Traits/HasStaticTableName.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Core/app/Models/BaseModel.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Models/User.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/database/migrations/2026_08_10_120000_create_vendor_onboardings_table.php`
- `REPORTS/TASK-backend-model-convention-persistence-verification.md`
