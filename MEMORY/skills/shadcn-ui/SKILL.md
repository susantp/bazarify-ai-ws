---
name: shadcn-ui
description: Install, compose, and customize shadcn/ui components in sibling Next.js/React repositories using the shadcn CLI as the source of truth. Use when a task involves adding, upgrading, editing, or composing any component under `@/components/ui/*`, adding a new primitive from the shadcn registry, or touching `components.json`. Do not hand-author shadcn primitives; run the CLI so config, icon library, aliases, and file style stay canonical.
---

# shadcn/ui

Canonical policy for any sibling repository that has a `components.json` at its root (currently `bazzarify-vendor`; applies to future Next.js repos adopting shadcn/ui).

Source of truth: [`https://ui.shadcn.com/docs/skills`](https://ui.shadcn.com/docs/skills), [`https://ui.shadcn.com/docs/cli`](https://ui.shadcn.com/docs/cli), [`https://ui.shadcn.com/docs/mcp`](https://ui.shadcn.com/docs/mcp).

## Core rule

When a task needs a shadcn-owned primitive (Accordion, Collapsible, Dialog, Sheet, Sidebar, Form, Combobox, Toast/Sonner, etc.), install it via the shadcn CLI. Do not reach directly for `@radix-ui/*` packages and hand-write a wrapper that duplicates what `components/ui/<name>.tsx` would contain. Hand-authoring bypasses:

- the project's configured `style` (`default` vs `new-york`) encoded in `components.json`
- the project's icon library (`lucide` vs `radix-icons`)
- the project's Tailwind/base alias set (`@/components`, `@/lib/utils`, `@/hooks`)
- the shadcn canonical file layout (`data-slot` attributes, `asChild` patterns, class variants)

A hand-written wrapper that happens to match shadcn's output today will drift the next time shadcn updates the primitive (new slots, new variants, new accessibility wiring). Treat shadcn components as vendored-but-CLI-managed code: they live in your repo, but regenerate through the CLI.

## When to use the CLI

- Adding a new primitive: `npx shadcn@latest add <name>`
- Checking for upstream drift before upgrading: `npx shadcn@latest diff <name>`
- Searching the registry: `npx shadcn@latest search <query>`
- Reading official docs for a component from the terminal: `npx shadcn@latest docs <name>`
- Inspecting project config as the agent: `npx shadcn@latest info --json`
- Initializing in a new repo: `npx shadcn@latest init`

Run the CLI inside the target repository root (where `components.json` lives). Use `--overwrite` only when intentionally regenerating a hand-edited file; shadcn's "smart merge" mode handles most in-place updates without clobbering.

## When hand-authoring IS acceptable

- Composite components that are NOT in the shadcn registry and live outside `@/components/ui/` (e.g. your own `SidebarMenuGroup` that composes `Collapsible` + `Sidebar*`). These are application components that *consume* shadcn primitives; they are not shadcn primitives themselves.
- Thin application-layer wrappers in feature modules (e.g. `modules/<feature>/components/*`).
- Re-exports from a module index.

The dividing line: if a file belongs at `@/components/ui/<name>.tsx` and maps 1:1 to a shadcn registry entry, the CLI owns it. Otherwise you own it.

## Install-time checklist (mandatory before closing any shadcn-touching edit)

1. **`components.json` exists and is readable.** If absent, run `shadcn init`; do not hand-roll a `components/ui/` folder.
2. **Primitive comes from the registry.** Before hand-writing `@/components/ui/<name>.tsx`, check `npx shadcn@latest search <name>` or browse `https://ui.shadcn.com/docs/components/<name>`. If a registry entry exists, use `shadcn add`.
3. **Package is declared as a direct dependency.** `shadcn add` will add peer deps (e.g. `@radix-ui/react-collapsible`, `cmdk`, `vaul`) to `package.json` automatically. If you hand-authored, add the direct dependency yourself — relying on transitive `node_modules` resolution is fragile and breaks in hoisted/pnpm-strict repos.
4. **File style matches sibling components.** If `accordion.tsx` uses `data-slot="accordion"`, `asChild` slots, typed via `React.ComponentProps<typeof Primitive.Root>`, and a `"use client"` directive at the top, a hand-authored `collapsible.tsx` in the same folder must use the same idioms. The CLI guarantees this; skipping it invites style drift.
5. **Icon library is respected.** Do not import `react-icons/*` into a `components/ui/*` primitive when `components.json` declares `"iconLibrary": "lucide"`. The CLI picks the right library per project.

## Good triggers

Use this skill when:

- adding a primitive that is available in the shadcn registry (search `shadcn/ui docs components`)
- editing or extending a file under `@/components/ui/*`
- onboarding a new Next.js/React sibling repository to shadcn
- the user asks about theming, variants, CSS variables, base colors, or `components.json`
- an agent is about to hand-write a thin `@radix-ui/react-*` wrapper

## Bad triggers (skip this skill)

- Application components composed *from* shadcn primitives that live outside `@/components/ui/` — those are regular app code.
- Non-shadcn third-party UI kits (Ant Design, MUI, Chakra).
- Pure styling tweaks that do not touch `@/components/ui/*`.

## Related brain references

- `MEMORY/skills/nextjs-best-practices/SKILL.md` → "Server / Client Boundary Audit Checklist" (shadcn primitives under `components/ui/*` that carry state must begin with `"use client"`).
- `MEMORY/invariants.md` → "Navigation Information Architecture" (shadcn Sidebar composition is the reference implementation for object-action nav groups).

## Optional: MCP / cursor skill installation

The canonical AI-side integration is the [`shadcn/ui` skill](https://ui.shadcn.com/docs/skills) and the [MCP server](https://ui.shadcn.com/docs/mcp). Install per-project when you want the agent to auto-discover `shadcn info --json` context and fetch registry docs without round-tripping through the browser:

```bash
npx skills add shadcn/ui
```

This is a per-project convenience; the mandatory rules above apply with or without the MCP/skill installed.
