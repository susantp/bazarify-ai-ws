# Task Report

## Title
Chunking-by-default policy note

## Phase
Analysis

## Problem Statement
Large changes in this workspace have repeatedly needed to be broken into slices, but the brain does not yet state that larger work should default to chunked execution without waiting for the user to restate that preference each time.

## Confirmed Facts
- The store-onboarding rollout was completed successfully through explicit chunks.
- Chunked execution improved verification quality, reviewability, commit history, and rollback safety.
- Current lifecycle/governance text supports clean task slices and meaningful commits, but does not yet say “default to chunking when the task is large, cross-cutting, or high risk.”

## Recommended Direction
- Make chunking the default for larger non-trivial work.
- Keep chunking tied to clean verification and commit boundaries, not just arbitrary splitting.
