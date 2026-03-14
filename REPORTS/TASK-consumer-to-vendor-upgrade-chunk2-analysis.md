# Task Report

## Title
Consumer to vendor additive upgrade roadmap chunk 2 entry policy

## Phase
Analysis

## Problem Statement
The backend can eventually support additive `consumer + vendor`, but the flow still needs an explicit entry policy. Without that, implementation will drift between guest signup, authenticated upgrade, and duplicate-account conflict handling.

## Confirmed Facts
- The current vendor registration experience is guest-first and phone-based.
- The current vendor setup flow expects a newly authenticated vendor session after signup verification.
- Existing consumer identity is not communicated as reusable or upgradeable anywhere in the current vendor registration UI.
- The intended product direction is one canonical user identity with additive roles, not separate consumer and vendor accounts.

## Decision
- Support both entry paths:
  - authenticated consumer upgrade
  - guest vendor signup that resolves into upgrade when the submitted phone belongs to an eligible existing user
- Treat authenticated upgrade as the preferred product path when the user is already signed in.
- Treat phone ownership plus OTP verification as the linking authority for the guest upgrade path.

## UX Rule
- Do not present the outcome as creating a new account when identity already exists.
- User-facing copy must explicitly say the account already exists and vendor access is being added.

## Why This Fits Bazarify
- It preserves one identity across buying and selling.
- It does not force consumers to understand backend account linking details.
- It keeps the current phone-OTP vendor acquisition model usable while removing duplicate-user conflict behavior.
- It aligns with the existing additive multi-role reality already present for `super-admin + vendor`.
