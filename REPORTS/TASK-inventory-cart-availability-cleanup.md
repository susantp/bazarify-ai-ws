# Inventory Cart And Checkout Availability Cleanup

## Notes
- backend remains the stock authority
- consumer app continues to surface backend-provided inventory failures through the existing proxy layer
- explicit UI availability presentation remains a later slice if we want richer stock messaging before the user interacts
- checkout keeps final-authoritative oversell protection even after cart prechecks
