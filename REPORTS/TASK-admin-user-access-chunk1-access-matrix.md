# Task Note

## Title
Admin user access and detail-surface access matrix

## Status
Accepted

## Canonical Model
- Backend keeps `users` as the canonical entity.
- UI surfaces may be actor-scoped (`Consumers`, `Vendors`) when that improves clarity.
- List views are summary-first.
- Detail views are actor-specific and loaded on demand.

## Access Matrix

### Super Admin
- List visibility:
  - global user directory
  - may list all users across roles
  - role filters are first-class, not optional afterthoughts
- Detail visibility:
  - can open consumer detail
  - can open vendor detail
  - can open admin/super-admin detail if product policy allows
- Actions:
  - platform governance actions as allowed by product policy
  - not defined in this chunk beyond visibility and navigation authority

### Admin
- Preferred default:
  - reduced from `super-admin` unless product explicitly requires parity
- List visibility:
  - at minimum, actor-scoped operational lists explicitly allowed by product policy
  - do not assume global all-user visibility by default
- Detail visibility:
  - only for actor sets within allowed admin scope
- Actions:
  - limited to approved operational/admin tasks
- Open policy flag:
  - later chunk must decide whether `admin` equals `super-admin` for user visibility or remains reduced

### Vendor
- List visibility:
  - no global user directory
  - no global consumer directory
- Detail visibility:
  - only customer data required by the vendor’s own operational context
  - examples: order customer context, fulfillment recipient context, support context tied to the vendor’s own transactions
- Actions:
  - no platform-wide identity browsing or inspection

## Query Shape Rule
- List endpoints should return only fields needed for scanning, filtering, and navigation.
- Rich actor-specific data belongs on dedicated detail endpoints/pages.
- Do not over-hydrate list surfaces “just in case.”

## Current Bazarify-Fit Recommendation
- `super-admin`:
  - canonical all-users authority
  - role filter
  - summary list + detail drill-down
- `admin`:
  - keep reduced by default until product explicitly decides otherwise
- `vendor`:
  - transaction-scoped customer visibility only

## Follow-On Implication
- Later chunks should split global all-user authority from actor-specific UI surfaces:
  - `Consumers`
  - `Vendors`
  - optional internal all-users surface for `super-admin`
