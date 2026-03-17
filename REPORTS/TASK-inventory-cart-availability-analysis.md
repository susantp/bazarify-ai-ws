# Inventory Cart And Checkout Availability Analysis

## Goal
- precheck cart add/increment against variant available-to-sell quantity
- keep checkout as the final authority while normalizing inventory failures into the API envelope the consumer app already proxies

## Current Integration Reality
- consumer app cart and checkout APIs proxy upstream backend responses directly
- backend now owns reservation and oversell logic, but cart add/increment still allow impossible quantities
- checkout oversell errors can currently leak as raw validation exceptions instead of clean `metaData.error` responses

## Decision
- add one reusable backend inventory availability guard
- use it for cart add and increment
- keep checkout final-authoritative in `Creator`, but normalize `ValidationException` in `PlaceController`
- do not duplicate inventory policy in the consumer app
