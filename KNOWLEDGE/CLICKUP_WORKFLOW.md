# ClickUp Delivery Workflow

## Delivery taxonomy

Use the repository delivery taxonomy when creating or reconciling ClickUp work:

`Epic -> Story / User Story -> Work Item`

Use `Bug` for defects at the appropriate level. Do not introduce a generic user-facing `Task` level merely because ClickUp's API calls every object a task. Model hierarchy with real ClickUp parent/subtask relationships.

Every item must belong to a real ClickUp List. Resolve the accessible Space, Folder, and List before creating it, and keep parent and child items in the same List unless the active workspace explicitly supports another arrangement. Do not simulate hierarchy with names, tags, descriptions, or guessed custom fields.

## Repository and release boundary

ClickUp records intent, acceptance criteria, dependencies, ownership, and delivery evidence. Git branches, commits, tests, merges, and release decisions remain governed by the brain lifecycle and the owning repository. Completing implementation does not imply production release.

## Reconciliation and closure

Close an item only after implementation and verification are evidenced. Reconcile its status, due date, body, dependencies, and in-scope children. Align the due date with the actual completion date when closing. Close only completed children; leave unfinished children and broader parent work open. Preserve the original requirements while adding durable completion evidence.

Add a concise comment when the active ClickUp connector exposes a working comment capability. If comments are unavailable, record the evidence in the body and disclose the connector limitation.

## Connector safety

The active ClickUp MCP descriptor is the source of truth for tool names, arguments, enums, and response shapes. Inspect it before each new tool type. Do not infer arguments from public REST documentation or fabricate unsupported capabilities.
