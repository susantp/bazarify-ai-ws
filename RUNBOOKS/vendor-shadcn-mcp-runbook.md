# Vendor Shadcn MCP Runbook

Date: 2026-03-15

## Scope
- This runbook is vendor-repo specific.
- Use it when vendor/admin UI work needs help browsing, searching, or installing `shadcn` components, blocks, or registry items.
- Do not treat this as a global ecosystem rule for backend or mobile work.

## Why This Exists
- The vendor repo already uses `shadcn` conventions and has a valid `components.json` at `/Users/apache/techbizz/bazzarify/src/vendor/components.json`.
- For future vendor UI tasks, the `shadcn` MCP can help inspect registry items and installation options more accurately than ad hoc guessing.

## Canonical Source
- Official docs: [shadcn MCP](https://ui.shadcn.com/docs/mcp)

## Operational Rule
- Prefer the local vendor component system first.
- Use `shadcn` MCP when the task benefits from:
  - searching the registry for an existing component/pattern
  - checking install/add commands for a component or block
  - reviewing canonical usage for a `shadcn` UI pattern before custom composition
- Keep final implementation aligned with the vendor repo’s existing component architecture and styling choices.

## Codex Setup Rule
- For Codex, `shadcn` MCP is configured manually in `~/.codex/config.toml`.
- Canonical configuration shape from the official docs:

```toml
[mcp_servers.shadcn]
command = "npx"
args = ["shadcn@latest", "mcp"]
```

- Restart Codex after adding or changing the MCP server config.

## Registry Notes
- The standard `shadcn` registry works without extra `components.json` registry configuration.
- Additional registries, private registries, or authenticated registries rely on `components.json` and `.env.local` configuration in the project.
- For vendor work, read the local `/Users/apache/techbizz/bazzarify/src/vendor/components.json` before assuming registry aliases or styling defaults.

## Usage Guidance
- Use the MCP to discover or confirm:
  - component availability
  - block availability
  - install/add steps
  - canonical examples
- Do not blindly import registry patterns into the vendor repo if they conflict with current route ownership, domain boundaries, or the repo’s UX direction.

## Current Vendor Context
- Vendor repo path: `/Users/apache/techbizz/bazzarify/src/vendor`
- Existing `components.json` confirms:
  - style: `new-york`
  - CSS variables enabled
  - `slate` base color
  - aliases rooted under `@/components`, `@/lib`, and `@/hooks`

## Selection Rule
- If a vendor/admin UI task is small and the existing local primitives are already enough, do not introduce MCP dependency into the task unnecessarily.
- If the task depends on choosing or shaping a `shadcn` pattern well, consult MCP before inventing a custom UI interaction.
