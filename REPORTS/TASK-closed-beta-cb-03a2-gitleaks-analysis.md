# CB-03A2 Gitleaks rollout — analysis

## Problem statement

Prepare a safe implementation plan for approved Gitleaks coverage across Brain, Backend, Vendor, Consumer and Mobile. This is planning only: no scan, scanner installation, repository hook, workflow, or code change is authorized in this slice.

## Confirmed facts

- CB-03A policy selects Gitleaks for all five repositories, including local pre-commit scanning and required GitHub Actions checks on push and pull request. Unresolved findings block merge.
- The user alone approves exclusions during beta. Allowed baseline categories are verified false positives, safe fixtures, remediated history, or a specific user-approved exception; every baseline receives mandatory expiry and quarterly review.
- CB-03A1 source cleanup is pushed to Backend and Consumer feature branches, but the owner-led incident assessment remains open. No credential was tested or validated.
- Prior static source review found no tracked Gitleaks configuration/script or secret-scanning workflow in the four application repositories. Brain scanner coverage was not established. This finding does not rule out external host controls.
- Full-history scan results, repository-wide ref coverage, CI required-check enforcement and sanitized output behavior are not yet verified.

## User-approved CB-03A2 decisions

1. Brain is the canonical security policy/config-template authority. Each of Brain, Backend, Vendor, Consumer and Mobile receives an independently executable local Gitleaks config derived from that authority; a repo’s scan must not depend on reading another checkout at runtime. The user is the sole exclusion approver during beta. Exclusions require quarterly review and mandatory expiry, with a centralized sanitized Brain exception register. Agents cannot approve or broaden exclusions.
2. All five repos use the exact same approved Gitleaks version locally and in CI; mismatches block the gate. GitHub Actions references pin full commit SHAs and verify checksums. Upgrades are manual, reviewed monthly, expedited for security updates, and require synthetic regression tests plus owner approval. Brain tracks the approved version, upgrade history and rollback instructions.
3. Redact findings fully before any shared output. Brain stores sanitized metadata only, with random unique IDs that are not derived from secrets. Raw reports may be reviewed only in a restricted authorized location; do not persist raw artifacts or emit detailed automatic PR comments. Remove task-created temporary reports securely. Distinguish a completed scan that detects a finding from scanner execution or output-sanitization failure; both finding and failure outcomes block the relevant gate, and sanitization failure stops further output.
4. Scan every branch in all five repos. Direct feature-branch pushes remain allowed, with post-push scans; controlled feature-to-story delivery requires passing checks. Application `release-next` and production branches are PR-only with required checks and no direct pushes. Brain direct pushes to `main` remain allowed during beta. GitHub protections require separate explicit owner authorization. Existing unmerged features, including CB-03A1, must pass before promotion. Verify private-repository capability before proposing protection settings. A post-push check reports failure after an allowed feature or Brain `main` ref can already advance; it does not alone prevent that push or establish a protected merge gate. Do not represent planned policy as enforced.

The approved workflow targets do not establish current Gitleaks installation, branch protection, required-check settings, private-repository feature availability or scan coverage. No scan or GitHub setting change occurred in this planning update.

## Assumptions

Implementation will follow the five repository roots resolved from Brain at execution time and reconcile all branch refs first. The governance decisions above are fixed; scanner configuration format, hook/workflow implementation, verified private-repository protection capability and designated operators remain implementation details. No version or GitHub control is represented as selected or enforced.

## Root cause analysis

There is no verified, consistent repository-level scan gate or full-history evidence across the five approved roots. Existing application changes do not provide secret-scanning enforcement. This is an evidence and control gap, not proof that no organization-level scanner exists.

## Affected modules

Brain plus Backend, Vendor, Consumer and Mobile repository hooks, scanner configuration, CI workflows, required-check settings and sanitized finding/baseline records. No runtime application behavior is in scope.

## Solution strategy

Design a staged rollout with a canonical Brain policy/config template, exact-version parity, sanitized synthetic canaries and per-repository executable configs first; then local and Actions gates; then a separately controlled full-history scan after all-branch coverage and output handling are reviewed. Keep scan evidence and exception records sanitized; route actual findings to the user/platform owner without showing values in CI artifacts or Brain. Preserve the distinction between allowed feature pushes, controlled story delivery, PR-only application release/production branches and Brain main pushes.

## Side effects

False positives can block contributor workflows; unsafe suppression can hide findings. Scanner output may itself disclose credential material. Full-history results may trigger owner-led incident decisions or separately authorized history remediation. No automatic revocation, rotation or rewrite is included.

## Verification steps

The implementation plan must prove positive detection and clean-pass behavior using synthetic canaries, sanitized output and exact-version parity; local pre-commit and required push/PR Actions checks in all five repos; all-branch/full-history coverage; merge/promotion blocking on findings or execution/sanitization failures; and a single owner-controlled Brain exception register with random opaque IDs, mandatory expiry and quarterly review. It must separately verify branch protection capability and enforcement after explicit owner authorization. No scan, installation, settings change or such verification was performed while preparing this analysis.
