# Inventory Cart Availability Alignment Analysis

## Problem
- Expo cart rows could only react after increment failure.
- Inventory authority already existed in backend, but cart responses did not carry a read-only availability snapshot.
- The consumer proxy boundary had to remain intact.

## Decision
- Enrich cart responses on the backend read path instead of persisting volatile inventory into cart storage.
- Project a minimal cart-item inventory snapshot:
  - `available_to_sell`
  - `max_quantity`
  - `can_increment`
- Propagate that contract through the consumer proxy schema and Expo app cart schema.

## Consequence
- Cart UI can disable invalid increment actions before request.
- Backend remains the only inventory authority.
- Consumer API/proxy remains the only app-facing boundary.
