# INDEX

Navigable catalogue for the Bazarify brain. Prefer this over scanning the whole tree.

## Kernel

| Doc | Role |
|---|---|
| `AGENTS.md` | Entry + layout |
| `CORE/DIRECTIVES.md` | Binding rules |
| `CORE/TASK_LIFECYCLE.md` | Lifecycle + Verification Gate |
| `CORE/CONTEXT_ROUTER.md` | Route classification |
| `CORE/SOURCE_OF_TRUTH.md` | Sibling paths + conflict hierarchy |
| `HELP.md` | Short help |

## Route Maps

| Map | Sibling / scope |
|---|---|
| `CORE/ROUTE_MAP_BACKEND.md` | Laravel `backend` |
| `CORE/ROUTE_MAP_VENDOR.md` | `bazzarify-vendor` |
| `CORE/ROUTE_MAP_CONSUMER.md` | `bazzarify-consumer` |
| `CORE/ROUTE_MAP_MOBILE.md` | `bazzarify-app` |
| `CORE/ROUTE_MAP_INFRA.md` | `bazzarify-docker` |
| `CORE/ROUTE_MAP_ARCHITECTURE.md` | Brain harness |

## Knowledge

| Doc | Role |
|---|---|
| `KNOWLEDGE/INVARIANTS.md` | Detailed invariants |
| `KNOWLEDGE/engineering-principles.md` | Engineering principles |
| `KNOWLEDGE/architecture-direction.md` | Direction |
| `KNOWLEDGE/product-purpose.md` | Product purpose |
| `KNOWLEDGE/route-domain-model.md` | Mobile route domain model |
| `KNOWLEDGE/product-sku/` | SKU architecture set |
| `KNOWLEDGE/distilled/` | Distilled navigation aids |
| `KNOWLEDGE/brain-self-update-policy.md` | Brain self-update |
| `KNOWLEDGE/ops-sync.md` | Ops sync notes |

## Memory (episodic)

| Doc | Role |
|---|---|
| `MEMORY/ACTIVE_CONTEXT.md` | Current task |
| `MEMORY/DO_NOT_REPEAT.md` | Mistake ledger |
| `MEMORY/change-log.md` | Chronology |
| `MEMORY/behavioral-inconsistencies/` | Immutable incidents |
| `MEMORY/.memory-baseline` | Sibling commit baseline |

## Skills & Runbooks

- Skills registry: `INDEXES/skills.md`
- Skills payloads: `SKILLS/<id>/SKILL.md`
- Runbooks: `RUNBOOKS/`
- Behavior radar: `MAP/behavior-map.md`

## Other

| Doc | Role |
|---|---|
| `TEMPLATES/` | Mode templates |
| `REFERENCE/GOVERNANCE.md` | WHY (no new rules) |
| `CORE/DIGESTION_PROTOCOL.md` | Digestion |
| `CORE/ARCHITECTURE_CHECKLIST.md` | Structural checklist |
| `CORE/RECONCILIATION_PROTOCOL.md` | Drift reconciliation |
| `REPORTS/` | Task artifacts |
| `INDEXES/` | Secondary indexes |

## TASK MODE quick order

1. Drift check `MEMORY/.memory-baseline`
2. Kernel + route map
3. Relevant `KNOWLEDGE/` / `RUNBOOKS/` / `SKILLS/`
4. `MAP/behavior-map.md` anchors
5. Minimal mapped sibling code only
