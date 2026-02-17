# Behavioral Inconsistency Report

## Title
Missing transport-to-domain normalization boundary in auth lifecycle flows.

## Date
2026-02-18

## Summary
Previous OAuth instability, TS2322 type failures, and login race conditions shared the same root cause class: transport-layer input (callback URL params/query/header-derived values) was consumed too close to state mutation without a strict normalization boundary.

## Root Cause
Transport data entered auth/session mutation paths in raw or weakly normalized form. This allowed shape ambiguity and timing ambiguity to leak into domain state transitions (`authStatus`, token/user session atoms), producing:
- callback parsing fragility,
- type mismatch pressure (for example TS2322-style incompatibilities when transport value forms vary),
- ordering races between router mount, resolver transition, and auth state mutation.

## Why Prior Fixes Were Necessary But Incomplete
Resolver authority fixes, root ownership fixes, and mount-hold stabilization improved navigation ownership and timing. However, those changes primarily addressed control-flow ownership. They did not establish a universal architectural guarantee that transport input must be normalized before any domain mutation.

## New Invariant Protection
The Transport Boundary Rule formalizes a required boundary:
- external transport input must first become strict domain values/events,
- only normalized domain values may drive auth/session/application state mutation.

This prevents recurrence of the same bug class across OAuth, MFA, and session restoration flows by removing raw transport parsing from mutation edges.

## Applicability
This rule applies to deep links, URL query params, headers, cookies, and request payloads across hooks, services, interceptors, and components.
