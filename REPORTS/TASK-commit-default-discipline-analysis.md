# Task Report

## Title
Commit-by-default discipline note

## Phase
Analysis

## Problem Statement
The brain already requires meaningful commits for clean slices, but it does not yet say strongly enough that agents should commit by default once a slice is lifecycle-complete and regression-clean, without waiting for the user to repeat that preference each time.

## Confirmed Facts
- Recent work has repeatedly benefited from committing immediately after analysis, implementation, verification, cleanup, and documentation closeout.
- Delaying clean commits increases drift risk and weakens the evolution history the brain is intended to preserve.

## Recommended Direction
- Make commit-by-default explicit once:
  - the slice has completed the lifecycle
  - verification is done
  - known regressions for that slice are resolved or explicitly documented
  - repository state is cleanly sliceable
