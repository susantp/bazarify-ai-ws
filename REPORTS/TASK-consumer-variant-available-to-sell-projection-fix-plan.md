# Plan

- remove `Variant::ATTR_AVAILABLE_TO_SELL` from the consumer product detail query select list
- rely on normal model appends to expose `available_to_sell` after hydration
- run the focused backend test and required backend Pint step in `frankenphp`
- if container execution is unavailable, record that verification gap explicitly instead of claiming completion silently
