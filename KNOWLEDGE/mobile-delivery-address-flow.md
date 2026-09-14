# Mobile delivery-address flow

## Reconciliation status

This document preserves the useful planning knowledge from the former local
mobile artifact `src/mobile/action-plans/user-address.md`, reconciled into
Brain on 2026-09-15. The source artifact was a local, untracked plan and its
implementation-status claims are not current verification evidence. Re-check
the mobile code and backend contract before treating any implementation as
complete.

## Intent

Use one saved user address as the authoritative delivery address throughout
product browsing, cart, checkout, and order placement. A map or device
location may help the user discover or create an address, but an unsaved
geocoded location must not be sent as shipping information.

## Contract and ownership rules

- The selected delivery address should use the saved `TUserAddress` shape,
  not a mixed union with `LocationGeocodedAddress`.
- The selected saved address should be shared by product, cart, checkout, and
  payment flows; the server default is the fallback when no explicit address
  is selected.
- Payment/order placement must use the same selected-or-default saved address
  shown during checkout and must satisfy the backend shipping-information
  contract.
- Checkout/payment must stop with an actionable address-selection or
  address-creation path when no saved address exists.
- Map selection is a discovery/create-address aid. Reverse geocoding may
  prefill an address form, but the address becomes order-eligible only after
  server-backed save and selection.

## Original gap inventory preserved from the local plan

- Product/checkout address display and order placement previously used
  different address sources.
- The map-selected address lacked the identity fields required by the saved
  shipping-information contract.
- Checkout address changes were not consistently available to the user.
- Device geocoding and saved-address state created competing sources of truth.
- Only the cash-on-delivery path was recorded as placing an order; other
  payment paths required explicit verification.

## Expected interaction shape

1. The product, cart, or checkout surface opens one shared delivery-address
   picker.
2. The picker lists saved addresses, supports current-location/map discovery,
   and can reverse-geocode into a save form.
3. Saving an address selects it as the delivery address.
4. Checkout displays the selected address, falling back to the server default.
5. Payment submits that same selected address and redirects to address setup if
   no eligible saved address exists.

## Source plan’s reported implementation status (unverified)

The removed local plan claimed that a prior mobile slice had added a shared
delivery-address picker, saved-address and map choices, reverse-geocoded form
prefill, selected-address propagation into checkout/payment, current-location
entry, map search suggestions, visible search errors, and an
`extra.googleMapsApiKey` fallback. These are historical claims only; verify
the checked-out code before relying on them.

The source plan identified these likely touchpoints:

- `modules/cart/atoms/index.ts`
- `modules/checkout/hooks/useCheckoutScreenHook.tsx`
- `hooks/usePaymentScreenHook.tsx`
- `modules/product/hooks/useProductScreen.tsx`
- `components/product/ProductDeliveryDetails.tsx`
- `components/cart/checkout/CheckoutAddressComponent.tsx`
- `components/cart/CartHeader.tsx`

## Verification before future implementation or closeout

- Confirm the atom/state type is `TUserAddress | null` and has one owner.
- Confirm product, cart, checkout, and payment read the same selected/default
  address and the final order payload matches `TShippingInformation`.
- Confirm map reverse-geocoding and search failures are visible and do not
  silently submit unsaved data.
- Confirm every affected client Zod schema matches the backend envelope and
  payload leaves.
- Run mobile Android/iOS verification using the declared repository scripts;
  do not treat the consumer BFF or Expo web target as the native buyer UI.
