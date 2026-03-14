# Task Report

## Title
Vendor shadcn MCP runbook note

## Phase
Analysis

## Problem Statement
Future vendor UI work can benefit from `shadcn` MCP, but the brain did not yet record when or how that MCP should be used. Without a scoped note, future agents may either ignore the MCP entirely or apply `shadcn` guidance too broadly across non-vendor repos.

## Confirmed Facts
- Official docs live at `https://ui.shadcn.com/docs/mcp`.
- The official docs state Codex requires manual MCP configuration in `~/.codex/config.toml`.
- The vendor repo already has a valid `components.json` at `/Users/apache/techbizz/bazzarify-vendor/components.json`.
- The user explicitly wants future `shadcn` work to remember MCP as a helpful tool.

## Recommended Direction
- Record a vendor-scoped runbook note.
- Keep the note operational:
  - what MCP is for
  - when to use it
  - how Codex is configured
  - how it relates to the vendor repo’s existing `components.json`
