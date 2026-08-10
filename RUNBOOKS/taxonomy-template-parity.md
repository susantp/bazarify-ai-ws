# Taxonomy Template Parity

Triage for user-facing examples, sample payloads, and downloadable templates that reference taxonomy-owned keys/labels (category slugs, specification keys, attribute names, attribute value labels, tax rules, shipping classes, payment method codes).

Related invariant: `KNOWLEDGE/INVARIANTS.md` -> `Live-Catalog Sample Parity`.

## The Rule

A template, sample payload, or in-product example that hardcodes taxonomy-owned keys/labels as constants is a defect farm. The live system owns the truth (what specs ASUS Laptops has, what attribute values a category allows, what category slugs exist per store), and any constant captures a snapshot that silently goes stale the moment product ops add/rename/remove a value. Users who copy the template faithfully hit "not linked to the selected category" / "value is not valid" errors that the template itself implied were correct.

## Canonical Pattern

The sample generator receives the actor's resolved scope (store for vendor; `target_store_uuid`-gated store for admin) and queries the same models the validator queries — not a parallel constants file.

Bulk import example:
- `Store::sellableCategories()` -> first category
- `Specification::whereIn('uuid', $category->specifications)` for spec keys
- `Attribute::whereIn('uuid', $category->attributes)->with('attributeValue')` for attribute names + first-value-per-attribute

## Postel's Law At The Validator Boundary

User-entered taxonomy identifiers (spec keys, attribute names, attribute value labels) MUST be matched case-insensitively and whitespace-trimmed (`Str::lower(trim($input))`) against a normalized lookup map that preserves the system's canonical casing. The validator rewrites the user's payload keys to canonical casing after the match, so downstream processors see a consistent shape.

Strict equality on user-typed taxonomy is a UX defect, not a correctness requirement — the authoritative identifier is already a UUID-resolved value. Hard-matching string casing just punishes users for the template's own inconsistencies.

## Pre-Merge Checklist

For any `/template`, `/sample`, `/example`, or `/guide` endpoint returning taxonomy-bearing values:

1. Does the endpoint resolve the actor's scope (store / tenant / org) the same way the paired validator does?
2. Does the sample generator call the same models/tables the validator queries, or does it read from a `const` / `array` literal?
3. If an admin actor can hit the endpoint, does it require the same gating parameter as the companion catalog/export endpoint (`target_store_uuid`, `org_uuid`, etc.)?
4. Does the frontend disable the download button until the gating parameter is present, mirroring the catalog/export button's disabled state?
5. Does the `FIELD_GUIDE` / inline example block pull from the same generator as the downloadable template, so the on-page copy and the CSV file never disagree?

## Diagnostic Signature

User error: `"X is not linked to the selected category"` where `X` is a plausible real-world value (not a typo, not missing quotes) AND the CSV came from the system-provided template AND the category they selected exists. Almost always live-catalog-sample drift. Confirm by dumping the first sellable category's actual attribute/spec taxonomy and comparing to the template row.

## Composes With

- `KNOWLEDGE/INVARIANTS.md` -> `API Contract Parity` — endpoint envelope shape.
- `KNOWLEDGE/INVARIANTS.md` -> `Binary-Endpoint Middleware Allowlist Parity` — transport of the template artifact.
- This runbook governs semantic content inside the binary/JSON artifact.
