---
name: clickup-story
description: Use when creating or updating a ClickUp story, task, ticket, work item, bug, or user story from requirements, notes, or a feature request. Guide repository-aware hierarchy, acceptance criteria, metadata, due dates, status, and ClickUp MCP submission.
---

# ClickUp Story Creator

Use this skill to turn requirements into a well-formed ClickUp work item and submit it through the enabled ClickUp MCP tools.

## Process

1. Gather context: destination List, work-item kind, parent, raw requirements, repository, and release scope.
2. Draft title, description, scope, and independently testable acceptance criteria.
3. Confirm metadata: assignee, priority, tags, status, due date, and supported custom fields.
4. Inspect the active MCP descriptor before calling each new ClickUp tool type.
5. Create or update the item, then verify its ID, List, parent, status, due date, and body.

Ask only for information that cannot be resolved from the request, repository brain, or ClickUp workspace.

## Delivery hierarchy

Use the repository delivery taxonomy:

Epic -> Story / User Story -> Work Item

- Epic: broad capability or outcome; normally a top-level ClickUp task.
- Story / User Story: independently testable user or system acceptance criteria.
- Work Item: bounded technical implementation and verification slice under a Story.
- Bug: a defect represented at the appropriate level.

Do not introduce a generic user-facing delivery level called Task merely because the ClickUp API calls every object a task. Use real ClickUp parent/subtask relationships; do not simulate hierarchy with names, tags, descriptions, or guessed custom fields.

Stories belong under an Epic when the workflow requires one. Work Items belong under Stories. Verify parent and child use the same ClickUp List before creation.

Do not assume custom task types named Epic, Story, Work Item, or Bug exist. Use one only when the active workspace and MCP descriptor explicitly support it.

Repository branch, merge, and release policy remain governed by the brain workflow. Implementation completion does not automatically mean production release; use the exact valid ClickUp status for the destination List.

## Workspace and MCP rules

A ClickUp item must have a home List. If the List is unknown, inspect the active workspace-hierarchy descriptor and resolve the accessible Space, Folder, and List. Do not replace ClickUp hierarchy with Jira terminology.

Before a new MCP tool type:

- inspect its active descriptor/schema;
- use only the actual tool name, required fields, enums, and response shape;
- do not infer arguments from public ClickUp REST documentation;
- do not fabricate unavailable capabilities.

Use markdown_description when the active create/update tool supports it. Use normal Markdown, not Jira wiki syntax, Atlassian Document Format, inlineCard, taskList, or taskItem.

## Story drafting

Title:

- Keep it action-oriented and preferably under 80 characters.
- Prefer Verb + object + qualifier.
- For bugs, use a clear defect-oriented title.

Description:

- Overview: what is changing and why.
- Background or context: only when it affects implementation.
- Scope: included and explicitly excluded work.
- Acceptance Criteria: observable, independently testable outcomes.
- Verification: intended tests, smoke checks, or runtime evidence.
- Dependencies and risks: only confirmed items.

Do not duplicate every Story criterion into each Work Item; Work Items collectively satisfy the Story.

## Completion and updates

When closing a completed item:

- verify implementation and tests from the repository;
- update status only to the destination List's valid completion status;
- align due date with the actual completion date when the task is being closed;
- update the body with durable completion evidence while preserving original requirements;
- inspect and close only completed child Work Items;
- leave unfinished children and broader parent work open;
- add a concise comment when the active connector exposes a working comment tool;
- if comments are unavailable, record completion evidence in the body and report the limitation.

Never close a parent merely because one child passed. Reconcile all child statuses, due dates, bodies, dependencies, and comments that are in scope.

## Response

Return the ClickUp task name, ID, URL, status, due date, parent/child changes, and any connector limitation. For created items, include the resolved hierarchy and acceptance-criteria summary.
