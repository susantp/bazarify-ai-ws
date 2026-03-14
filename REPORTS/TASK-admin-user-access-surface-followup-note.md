# Task Note

## Title
Admin user access surface follow-up note

## Status
Deferred Follow-Up

## Reason
The current `Consumers` route name is too narrow for the actual platform-admin intent. Backend truth is canonical `users`, and the platform-admin list surface should likely return to a `users`-owned route with role/status filters rather than treating `consumer` as the route owner.

## Follow-Up Direction
- move the platform-admin list surface back toward `users`
- keep `super-admin` as the global authority
- use role/status/store filters inside the list instead of actor-specific route ownership
- keep actor-specific differences for later detail pages

## Not Part Of Current Chunk
- this note does not reopen or revert Chunk 3
- this note should be handled as a later IA/navigation correction
