# Active Task

## Title
Safer vendor password recovery

## Status
Completed

## Scope
- harden backend forgot-password authority around strict stored `email + phone` matching with no recovery-factor mutation
- complete the vendor SMS reset request and verification flow using reset-specific contracts and reusable verification form primitives
- keep admin self-service recovery blocked and record the manual-recovery stance in governed task artifacts

## Reports
- `REPORTS/TASK-safer-vendor-password-recovery-implementation.md`
- `REPORTS/TASK-safer-vendor-password-recovery-verification.md`
- `REPORTS/TASK-safer-vendor-password-recovery-cleanup.md`
