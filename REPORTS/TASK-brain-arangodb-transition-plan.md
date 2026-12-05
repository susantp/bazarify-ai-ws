# Bazarify Brain database-first transition

**Mode** PLAN_ONLY  
**Route** brain-governance / architecture-change  
**Decision state** Proposed design for review  
**Implementation scope** Brain first. Sibling repositories supply read-only Git evidence during development and validation.  
**Operating authority during migration** Existing Markdown Brain and its lifecycle, routing, verification gates, and task reports.

## Problem statement

Brain provides the engineering context for six Git roots, including Brain itself. Its Markdown holds operating rules, architecture, product intent, patterns, proposed evolution, incident evidence, and active task state. Resuming a task can require reading several historical files to identify the current checkpoint, exact Git comparison, or remaining proof. Database-first Brain should make those relationships addressable while preserving the full writing and its authority. Git remains authoritative for application code, commits, diffs and live refs. Agents continue to use Git or an authorized Git connector for Git work.

## Confirmed facts, assumptions, and root cause

- AGENTS.md routes through CORE/DIRECTIVES.md, CORE/TASK_LIFECYCLE.md and CORE/CONTEXT_ROUTER.md. CORE/SOURCE_OF_TRUTH.md owns sibling identity, route maps identify relevant sources, and current task state and historical checkpoints coexist in MEMORY/ACTIVE_CONTEXT.md.
- The observed repository documents cover principles, architecture direction, product goals, runtime knowledge, behavior semantics, practices, planned evolution, runbooks, skills, reports, immutable incidents, and calibration. Brain has executable hooks and tests alongside Markdown. The hook provides lifecycle cues and does not write memory.
- Brain records materially distinct delivery claims. An earlier Backend placement HTTP 200 and verified Android tracking did not establish that native checkout confirmation was observed. See the December 4, 2026 configurable-delivery checkpoint and the paired verification report.
- Underlying issue: free-form text encodes relationships, authority and time implicitly. The agent has to reconstruct them, and a historical observation can be carried forward as a current claim. Storage alone cannot correct misclassification, missing evidence, stale refs or weak retrieval.
- Proposed implementation assumes ArangoDB is accessible to the context service and that host bootstrap can invoke that service or explicitly fall back. Start with the Docker deployment below and pin the supported ArangoDB image in the first implementation slice. Validate transaction, index, backup and restore behavior on that topology before relying on it. No database, host or sibling changes are authorized by this plan.

## Design and source authority

- After cutover, ArangoDB authors Brain content. Markdown is a supported text format in a document field, so titles, rationale, tables, code blocks and exceptions can be edited directly through the Brain editor or write API. Machine-readable fields communicate status and relationships. A generated Markdown export is a read-only recovery and portability path.
- Git and authorized Git tools own repository contents, commit history, refs, comparisons and mutations. Brain stores pointers, branch observations, the reason a comparison matters and selected source excerpts where useful. Code, hook scripts, native hook configuration and tests remain executable project assets.
- Keep a small host bootstrap in Git or host-native configuration. It identifies Brain, supplies a narrow retrieval entry point and explains recovery if the service is unavailable. Brain policies and knowledge move to ArangoDB only after cutover. Preserve current canonical skill packages and generated host mirrors until package contents and delivery have passed parity checks.
- Keep policy authority, source provenance, workstream lifecycle and assertion verification as separate fields. A proposed idea may inform planning without overriding a binding directive. A test result pinned to a historic commit can remain valid evidence while its applicability to a new ref is unknown.

## ArangoDB setup and deployment

### Where it runs

- **First deployment:** run one official ArangoDB Docker container on the operator's existing Bazarify development machine, from the canonical Brain Git root identified by CORE/SOURCE_OF_TRUTH.md. Use Docker Compose with a small Brain-owned, standalone Compose file proposed at `deploy/arangodb/compose.yaml`. Start it from the Brain root with `docker compose -f deploy/arangodb/compose.yaml up -d`. This is isolated from the application runtime Compose project.
- **Host storage:** create `<brain-root>/var/arangodb/data/` and bind mount it into the container as `/var/lib/arangodb3`. Mount the database **directory**, since ArangoDB manages multiple files there. This is the only ArangoDB host mount. Resolve it with an explicit repository-root-relative path in the Compose file, such as `../../var/arangodb/data:/var/lib/arangodb3` from `deploy/arangodb/`. Keep runtime data and local secrets out of Git, the Brain importer and generated exports. Container removal or recreation must leave the host database directory intact. Provision the directory for the pinned image's runtime user and verify it survives restarts.
- **No host database installation:** ArangoDB, its administrative CLI, and backup and restore commands run inside Docker. Use the official single-server image. Start evaluation on the documented 3.12 line and pin a supported patch version and digest in Slice 1 after checking the host architecture, support and license terms. Keep the proof of that selection in the verification report.
- **Shared access, if required at rollout:** first prove the local setup. If agents need unattended or remote access, deploy the same container layout on a dedicated operator-controlled Linux Docker host, with a durable Brain-root-relative data directory. Keep ArangoDB on a private Docker network. Publish only the authenticated Brain MCP service over TLS if remote clients need it. No host provider or external service purchase is selected by this plan. A single node has no failover, so confirm the operator's downtime tolerance and measured recovery before cutover.

### How it starts and connects

1. Use a persistent database directory and a non-committed root credential for first boot. Keep root available for bootstrap or authorized maintenance. Configure the image from injected secrets. Keep local port `8529` loopback-only when needed for development, or leave the database port unpublished when the service is on the same Docker network. Give agents the MCP service URL and a scoped credential. Never give them the database root credential.
2. Apply a versioned, idempotent bootstrap from an ephemeral Docker command or a one-shot service. Create the Brain database, collections and graph edge definitions, unique indexes, and schema version record. Provision separate migration/admin and service identities. Assign read and write permissions per operation through the service. Verify unauthenticated access fails and the read identity cannot write. Put sample credentials and settings in an example file with placeholders only.
3. Start the Brain context service after the authenticated database readiness check passes. For local Codex, call that service via the configured local MCP transport. For a remote host, verify client support and reachability for the authenticated MCP endpoint explicitly. Verify service readiness with a minimal context query, and verify versioned write operations independently. A successful container health check alone does not establish agent readiness.
4. Import the first pinned Markdown snapshot after bootstrap, verify counts, and keep the database as a read-only Brain projection until the editing and freshness pilot. Retain the original snapshot and pinned image reference. Keep database growth, free disk, container health, restart count, query failures and backup age visible in the slice scorecard.

### Persistence, recovery, and rollout checks

- Verify persistence by writing a fixture, stopping and recreating the container, then reading the same fixture from the bind-mounted directory. Test an empty-dir bootstrap and a rerun against existing data. Prove that runtime files are ignored by Git and excluded from the content importer independently of Git ignore rules.
- Run `arangodump` and `arangorestore` in Docker and move backup artifacts to protected storage off the running database's disk. The live bind mount is not a backup. Before cutover, restore to a separate disposable container and data directory, then verify schema version, content hashes, revisions, edges and active checkpoint pointers. Document the operator, cadence, measured recovery time and acceptable recovery point in Slice 1, and run a later restore drill before production use.
- Deliver the setup in slices: Slice 1 records the pinned image, target host and storage layout. Slice 2 builds and tests Compose, bootstrap, backup/restore and import. Slice 3 connects supported agents to the read path. Slice 4 validates write identities and editing. Slice 5 uses the proven recovery path before switching authority. Each slice follows Markdown Brain approvals and records exact start, health-check, restore and shutdown instructions in a Brain deployment runbook.

ArangoDB references: [Docker installation](https://docs.arango.ai/arangodb/stable/operations/installation/docker/), [Single instance deployments](https://docs.arango.ai/arangodb/stable/deploy/single-instance/), [Backup and restore](https://docs.arango.ai/arangodb/stable/operations/backup-and-restore/).

## Data model

Use one document collection for typed entities and one edge collection for typed relations. Use separate immutable collections for content versions and observations, plus source artifacts and import runs. Keep identifiers stable across title or file moves and scope them to the workspace. Use explicit IDs for workstream, repository and route. Validate type and endpoint combinations in the write service.

| Collection | Record kinds and important fields |
| --- | --- |
| entities | **Directive, Invariant, Principle, Goal, Decision, Proposal, RoadmapItem, CodingPattern, Behavior, Domain, Contract, Workflow, Mode, Route, Template, Skill, Runbook, Workstream, Checkpoint, Claim, Evidence, Incident, Mistake, Report, Repository, GitRef, Commit, CodeLocation, GitComparison, Index, Registry**. Common fields include stable key, kind, title, lifecycle status, authority class, workspace, owner and current version pointer where applicable. Immutable Git identities use repo-scoped commit SHA; code locations include repo, SHA, path, optional symbol and source span. GitComparison includes explicitly ordered base and head, comparison semantics, purpose and expected checks. |
| content_versions | Append-only subject ID, revision, format, full contentMarkdown, author, timestamps, reason, previous revision, authority at revision, exact source artifact and span if imported. Checkpoints have structured next action, verification state, open claim IDs, constraints and references alongside the complete text. Historical incidents preserve the authorable text as imported. |
| observations | Append-only observation ID, observedAt, recordedBy/tool, claim or ref ID, expected and observed values, execution environment, relevant repo/ref/SHA, result, evidence links and freshness scope. Distinguish observed branch head from expected task branch. |
| relations | Edge document with _from, _to, type, source version and span or evidence IDs, extraction method, verification state, effective interval if applicable, plus optional scope. Enumerate endpoint pairs and multiplicity per relation. |
| source_artifacts | Original Git repo, snapshot commit, path, blob ID, hash, format, size, byte-preserving payload or a verified chunk manifest, and import metadata. Preserve original file bytes, including non-Markdown files that affect parity. Use separate access controls for sensitive source material. |
| import_runs | Snapshot, input manifest, schema/parser version, file and relation counts, skipped/generated classifications, failures, unresolved references, import status and verification reports. |

| Relation | Direction and semantics |
| --- | --- |
| INFORMS / GOVERNS | Principle to Decision and Invariant to Domain respectively. A binding claim retains its source and authority. |
| MOTIVATES / DEPENDS_ON / EXTENDS | Goal to Decision, RoadmapItem to Capability (model as a Domain or Behavior initially), and proposal or roadmap item to the relevant decision or architecture. |
| ROUTES_TO / REQUIRES / TRIGGERS | Workflow or route to mode, policy or skill where appropriate. Preserve the original precedence and trigger predicate. |
| OWNED_BY / CONSUMES / PRESERVES | Domain to Repository, client/domain or code location to Contract, and CodeLocation or Decision to Behavior where substantive. |
| DEMONSTRATED_BY / IMPLEMENTED_BY | Pattern to CodeLocation, Decision or Workstream to Commit. Link only with evidence. |
| HAS_ACTIVE_CHECKPOINT / SUPERSEDES | Workstream to its single active Checkpoint; newer revision/checkpoint to prior one. |
| RELIES_ON / SUPPORTED_BY / CHECKED / AGAINST | Checkpoint to Claim; Claim to Evidence; Observation to Claim; Observation or Evidence to the pinned Git or runtime anchor. |
| POINTED_TO / INSPECT_COMPARISON | GitRef to Commit with observation provenance; Checkpoint to GitComparison with an explicit purpose. |
| DERIVED_FROM / REFERENCES | Typed provenance to a source revision or artifact, and generic navigation. An ordinary source link does not imply a semantic relationship. |

### Write consistency

Use append-only reportable history for observations, checkpoints and content revisions. A workstream has exactly one active checkpoint once activated. Advance that pointer with a compare-and-swap on the expected workstream revision in the same supported transaction that records the checkpoint and required evidence links. A uniqueness invariant enforces a single current relationship or a canonical single pointer with a transactional projection. On conflict, reread and preserve both authors' work rather than overwriting. Use idempotency keys for retryable writes and imports. Validate failure injection, restarts and concurrency on the selected ArangoDB topology. Test rollback and export before migration use.

### Git freshness and accuracy

A claim records the repo and SHA or runtime state it actually covers. A branch observation records branch identity, resolved SHA, observedAt, execution context and source. Track every comparison with its exact base, head and semantics, such as endpoint tree diff versus merge-base comparison. The agent uses the listed comparison with Git rather than treating a summary as the diff.

A retrieval result marks applicability as current, refresh required, historical or unknown. On resume or relevant repo/ref change, use authorized read-only Git tools to refresh moving refs when the next action depends on them. A change from A to B preserves proof about A. Assess affected paths and contracts before deciding which proof to rerun at B. A failed ref lookup leaves current applicability unknown. Runtime and test claims also record their environment and observation scope. A successful HTTP call at one hop proves only that hop.

### Agent access and editing

- Bootstrap calls a proposed read-only MCP tool, get_brain_context, at task start or resume. Use explicit task, workstream, workspace, repo and ref when known. Recheck on meaningful route or ref changes and after compaction. Keep credentials and database query access behind the service.
- Resolve task route and authority, load applicable directives and the active checkpoint, then traverse only allowed edge types with bounded depth and a retrieval budget. Combine graph matches with text search for unmapped content. Return concise passages, stable IDs, source revision, open proof and exact Git comparisons. Mark omissions and unknowns and support follow-up reads for full detail. Keep bindings and approval conditions intact when shortening.
- Provide separate authenticated writes for updating governed content, recording an observation/verification result and advancing a checkpoint. Apply current Brain review and approval rules through the transition. Make changes visible through revision diffs with author, time and reason.
- Context edits go to Brain after cutover. Application changes, Git reads, branch operations and merges continue through Git tooling. During migration, Markdown is authoritative and the database projection remains read-only for Brain content. Explicitly change source-of-truth mode at cutover.

## Inventory and migration mapping

| Current surface | Destination |
| --- | --- |
| AGENTS.md, HELP.md, INDEX.md, CORE/ and TEMPLATES/ | Workflows, modes, directives, routes, repository registry, templates and navigable indexes. Keep the minimal executable bootstrap path available. |
| KNOWLEDGE/, MAP/, REFERENCE/ and INDEXES/ | Domain, goal, invariant, decision, proposal, pattern, behavior and explanatory content with authority metadata. Preserve rationale and source spans. |
| MEMORY/ and RECONCILIATION/ | Workstreams, checkpoints, observations, mistakes, immutable incident and chronology records, calibration baseline and reports. Preserve historical provenance. |
| REPORTS/ and any archives | Full reports and evidence text linked to workstream, phase, claim and Git comparison. Preserve report pairs and retention semantics. |
| SKILLS/, RUNBOOKS/ and executable assets | Versioned content and package manifests with supporting files and links. Keep executable assets and generated mirrors available under their native delivery paths. |
| Unmapped tracked content | Preserve bytes and declare its disposition in the migration manifest. Classify each item before cutover rather than dropping it. |

## Solution strategy and phased delivery

1. **Inventory and baseline.** Enumerate the full tracked tree at a pinned Brain commit, including dotfiles, redirects, historical paths, archives and skill support files. Establish an authority manifest and baseline task suite. Use the Markdown workflow to track implementation and retain a recovery export.
2. **Schema and lossless import.** Build validators, indexes, relationship rules, repeatable import, and export. Import all source bytes, assign typed entities to documented surfaces, parse links and headings deterministically, and retain unmapped passages. Mark inferred edges proposed until reviewed. Capture import exceptions with traceable disposition.
3. **Read-only context pilot.** Compare with the existing Markdown path on checkout resumption, order-cancellation ownership and contract impact, vendor onboarding goals and proposals, prior incident recovery, and route/skill selection. Read pinned Git context using authorized tools. Fix omissions before expanding surface coverage.
4. **Editing and freshness pilot.** Implement versioned writes, observation and checkpoint operations, approval gating, drift and unknown handling, revision review, and backup/restore. Exercise concurrency, partial failures, permission boundaries and compaction recovery. Continue following Markdown Brain, devise parity tests for all canonical homes and record results in paired reports.
5. **Cutover.** Reconcile from a final pinned source snapshot, run the completeness and agent gates, freeze Markdown authoring at the approved cutover, promote the database to the authority, and switch the bootstrap lookup. Export a recovery snapshot and verify host-native skill and hook delivery. Use explicit approval for the authority switch. During rollback replay or export accepted DB edits into a reviewed recovery snapshot before reopening Markdown authoring, so no post-cutover data is lost.

## Affected modules and side effects

- Brain: policy routing, typed storage, import/export, context service, editor or write API, hosting integration, and evidence/report workflow. Exact implementation paths to be established in the inventory slice and recorded in the slice plan.
- Siblings: read-only evidence from authorized tooling during the migration. Application code, branch rules and release promotion stay with the owning repositories.
- Main tradeoffs: hosted dependency, operational backups, graph maintenance, duplicate authority during transition, document and index sensitivity, and risk that a short brief omits policy. Mitigate with single active authoring authority, versioned evidence, least-privilege access, coverage tests, explicit unknowns and usable export.

## Phase monitoring and success criteria

Verification gates decide whether a slice can advance. Monitoring shows whether the new workflow keeps working between gates and after cutover. Make measurements an explicit slice deliverable. Use the Markdown workflow as the baseline and keep phase monitoring results in the paired verification reports until the database is authoritative.

| Phase | Monitoring method | Signals and decisions |
| --- | --- | --- |
| Inventory and baseline | Run a repeatable task suite through the existing Markdown workflow. Include resume after compaction, contract impact, architecture guidance, and prior incident recovery. Record model, prompts, effort, tools, repo refs, and scoring rubric. | Record required rule and evidence recall, correct owner and refs, unsupported verification claims, successful task completion, total input tokens, time to usable context, and end-to-end latency. Establish baselines and agree measurable targets before the pilot. |
| Schema and import | Generate a manifest comparison and reconciliation report on every test import. Repeat an import and exercise round-trip export and restore. | Track unaccounted paths, byte or hash mismatches, unresolved required references, invalid edges, duplicate active checkpoints, and metadata validation failures. Preservation or authority mismatches block progression. |
| Read-only context pilot | Replay the same tasks with the database read path in a controlled comparison. On selected tasks, compare candidate graph results against Markdown evidence while Markdown still governs the work. | Track recall of binding rules and critical evidence, wrong repo/ref selections, useful versus irrelevant citations, missed or unsupported claims, input tokens per correctly completed task, tool calls, fallback frequency, and retrieval latency. Review missed facts by cause, including routing, stale observations, missing edges, text retrieval, and agent interpretation. |
| Editing and freshness pilot | Exercise controlled branch movement, unavailable Git, concurrent writers, retries, hook/resume misses, and deliberately stale checkpoints. Review audit samples and task traces. | Track time from a relevant ref change to detection, false-current claims, pending rechecks, observation age, bootstrap invocation rate, stale active pointers, write conflicts, idempotent retries, and audit trail completeness. A prior commit's valid historical proof must remain visible and be clearly scoped. |
| Cutover and stabilization | Run task canaries and database/export health checks at cutover and during an agreed stabilization window. Run a fresh-session resume test on each supported host and review real task samples. | Watch required-context omissions, authority drift, context tool availability and fallback success, retrieval and end-to-end latency, input tokens per correctly completed task, write failures, restore readiness, and unresolved freshness alerts. Retain a recovery snapshot until exit criteria and rollback readiness are confirmed. |

### Instrumentation and decision rules

- Assign a phase owner and reviewer during Slice 1. Record a versioned baseline, target thresholds, review cadence, sampling method, escalation path, and stabilization exit criteria in the active plan and verification reports. Keep the model, task set, Git refs, and scoring conditions comparable. Compare correctness alongside median and tail latency and total model input tokens. Keep failed and fallback tasks visible in the report.
- Attach a trace ID to each context request and linked verification write. Record host/model, route, workstream and repo scope, indexed or observed refs, retrieved entity and source IDs, response size, retrieval timing, freshness classification, fallback reason and result status. Use host usage telemetry for actual tokens when available. Label estimates and record unavailable data separately. Keep full prompts, credentials and raw private code out of monitoring logs by default.
- Use a simple phase scorecard that links results to the golden fixtures, trace or test run, baseline, target, decision, owner and follow-up. Review at every phase gate. Investigate regressions using the recorded evidence. Count unsupported claims separately from appropriate abstentions when source evidence is unavailable.
- Block advancement for missing binding context, byte loss, unsupported current-state or verification claims in critical fixtures, inconsistent active checkpoints, or failed recovery. For a cost or latency regression with correctness intact, tune retrieval and rerun before advancing. During stabilization, pause further rollout and reopen the retained Markdown recovery path if the database loses authoritative content, serves stale critical context as current, or cannot reliably resume work. Reconcile accepted database edits before reopening Markdown authoring.

## Verification and completion gates

| Gate | Acceptance evidence |
| --- | --- |
| Preservation | Every tracked input has a manifest disposition. Verify original bytes and hashes after round-trip restore, and preserve IDs or redirects, ordered sections, asset manifests and history. No unresolved required authoritative reference at cutover. |
| Semantic correctness | Golden fixtures check effective policy, exact route/skill triggers, durable product behavior, source authority, supersession, and open-versus-verified distinctions. Verify selected historical facts with original source. Inspect both exact comparison and ambiguous repo/ref cases. |
| Freshness and consistency | Reproduce a moving branch, stale cache, unavailable Git, superseded checkpoint, concurrent checkpoint writers, partial transaction failure and idempotent retry. Show previous evidence remains traceable and a stale result cannot be reported as current. |
| Agent parity and cost | Run identical tasks with the same model/version and comparable tool and effort limits. Record total input tokens including host instructions, tool definitions, tool results and retries, plus latency and correctness. Require full binding-rule/evidence recall on critical fixtures and no regression in correct repository/ref selection or approval behavior. Set token and latency targets against the measured baseline before cutover. |
| Operational readiness | Prove restoring and exporting a database backup, host access, scoped edit and read permissions, recovery behavior and the last Markdown checkpoint. Seek approval at each applicable Verification Gate and before cutover or promotion. |

### Worked query

For “resume configurable-delivery Slice F,” resolve the workstream and retrieve HAS_ACTIVE_CHECKPOINT, then follow RELIES_ON and INSPECT_COMPARISON. Return the exact Git comparisons and the distinct claims for tracking, Backend HTTP response and native confirmation. The agent reads the specified Git diffs, refreshes any relevant moving refs and checks whether the evidence still applies. A write records the new observation against its Git or runtime scope and advances the checkpoint only after the task's evidence and approval requirements are met. If the graph route is ambiguous, return candidate workstreams or use bounded text search and show the source references.

### Documentation impact

Maintain migration status in this report and the normal paired implementation and verification reports as slices proceed. Preserve the existing active checkpoint for unrelated delivery work. Update AGENTS.md bootstrap guidance, CORE routing and source authority, the index, the hook runbook and the new deployment/restore runbook within the slices that change those behaviors. Show what is authoritative in every stage, including the read-only export after cutover.

### Source anchors

- [Brain entry point](../AGENTS.md), [directives](../CORE/DIRECTIVES.md), [source of truth](../CORE/SOURCE_OF_TRUTH.md), [task lifecycle](../CORE/TASK_LIFECYCLE.md), [reconciliation](../CORE/RECONCILIATION_PROTOCOL.md)
- [Brain architecture route](../CORE/ROUTE_MAP_ARCHITECTURE.md), [architecture checklist](../CORE/ARCHITECTURE_CHECKLIST.md), [self-update policy](../KNOWLEDGE/brain-self-update-policy.md), [hook runbook](../RUNBOOKS/agent-context-hooks.md)
- [Active checkpoints](../MEMORY/ACTIVE_CONTEXT.md), [delivery verification](TASK-configurable-delivery-verification.md), [behavior map](../MAP/behavior-map.md), [report retention](README.md)
- [ArangoDB document model](https://docs.arango.ai/arangodb/stable/concepts/data-structure/) and [graph queries](https://docs.arango.ai/arangodb/stable/aql/graph-queries/)

## Next action

After plan review, take Slice 1 in PLAN_ONLY and then APPLY under the existing Markdown Brain workflow. Create the inventory and baseline against the exact Brain commit, pin the tested ArangoDB image and confirm the Docker host and bind mount and agree the measured acceptance criteria, monitoring scorecard, and review cadence. Keep implementation, verification, and rollback evidence in the normal REPORTS lifecycle until the cutover is verified.
