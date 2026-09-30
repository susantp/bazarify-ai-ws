# DO NOT REPEAT

Mistake ledger for agents. Check route-relevant entries during Intake. Incidents under `MEMORY/behavioral-inconsistencies/` remain immutable history; this file is the actionable rule surface.

---

## Index

- M-01: Treating `bazzarify-docker` as the backend
- M-02: Omitting `backend` from sibling enumerations
- M-03: Inferring sibling paths from repo names
- M-04: Treating `bazzarify-consumer` as the backend
- M-05: Treating Spring Boot `bazarify-backend` as the live backend
- M-06: Restating rule bodies in `AGENTS.md` or multiple files
- M-07: Creating in-repo `.cursor/` / shadow planning systems
- M-08: Skipping Verification Gate
- M-09: Shipping brain cleanup before user sign-off while holding code commits
- M-10: Direct `mobile → api` for governed consumer flows
- M-11: Emitting bare non-envelope JSON at edge layers
- M-12: Ignoring Octane/FrankenPHP reload after PHP edits
- M-13: Replacing the backend's shared model table-name convention without inspecting traits
- M-14: Leaving macOS `.DS_Store` noise in the workspace
- M-15: Embedding backend bootstrap logic in serving-container infrastructure
- M-16: Using GitHub publishing tooling for a plain commit-and-push request
- M-17: Placing module-owned backend artifacts outside their owning module
- M-18: Attempting persona browser login before reconciling seeded database state
- M-19: Calibrating from stale evidence or treating recency as authority
- M-20: Probing GitHub network access from the restricted shell first
- M-21: Stopping at the first in-app Browser connection refusal
- M-22: Treating the backend checkout as the Compose control point
- M-23: Repeating obsolete mobile simulator and Metro recovery steps
- M-24: Carrying forward superseded mobile lint failures
- M-25: Pushing a feature ref directly to story and release destinations
- M-26: Running Compose with an incomplete env file or stale service names
- M-27: Replacing Bun test APIs with Node test/assert modules
- M-28: Accepting an empty role-pivot snapshot as no-mutation proof

---

## M-01: Treating `bazzarify-docker` as the backend

**Mistake:** Git/commits/hooks targeted `bazzarify-docker` for Laravel application work.

**Rule:** Backend git root is `/Users/apache/techbizz/bazzarify/src/backend`. Docker is infra only. See `CORE/SOURCE_OF_TRUTH.md`.

---

## M-02: Omitting `backend` from sibling enumerations

**Mistake:** Lists of “all siblings” included vendor/consumer/app/docker but not `backend`.

**Rule:** Every sibling enumeration MUST include `backend` as a peer.

---

## M-03: Inferring sibling paths from repo names

**Mistake:** Guessed paths instead of consulting the sibling table.

**Rule:** Never invent paths. Open `CORE/SOURCE_OF_TRUTH.md` → Sibling Repository Layout.

---

## M-04: Treating `bazzarify-consumer` as the backend

**Mistake:** Consumer BFF confused with Laravel API authority.

**Rule:** Consumer proxies to backend; it is NOT the backend.

---

## M-05: Treating Spring Boot `bazarify-backend` as the live backend

**Mistake:** Migration-target Spring Boot path used as current API authority.

**Rule:** Live backend is Laravel at the `backend` sibling path in `SOURCE_OF_TRUTH.md`.

---

## M-06: Restating rule bodies in multiple files

**Mistake:** Parallel paragraphs of the same rule drifted across AGENTS / governance / distilled.

**Rule:** Authorship home only; elsewhere one-line anchors. See `CORE/SOURCE_OF_TRUTH.md` → Authorship Home.

---

## M-07: Creating in-repo `.cursor/` / shadow planning systems

**Mistake:** Tool-local plan dirs competed with `REPORTS/` and brain authority.

**Rule:** No `.cursor/`, `.ai/`, `.tmp/` in this brain. Plans go to `REPORTS/`.

---

## M-08: Skipping Verification Gate

**Mistake:** Agent self-advanced to cleanup/commit after Verification without same-session user affirmative.

**Rule:** Present outcomes and stop. See `CORE/TASK_LIFECYCLE.md` → Verification Gate.

---

## M-09: Uneven gated closeout

**Mistake:** Deleted plans / wrote brain while holding gated code commits (or reverse).

**Rule:** Gate is symmetric across code, brain reconcile, and plan cleanup.

---

## M-10: Direct `mobile → api` for governed consumer flows

**Mistake:** Mobile bypassed consumer BFF.

**Rule:** `mobile → consumer → api` for consumer flows. See invariants Allowed Communication / Forbidden Patterns.

---

## M-11: Bare non-envelope JSON at edge layers

**Mistake:** Middleware/edge returned non-envelope JSON for governed API responses.

**Rule:** Edge-layer envelope parity — see `KNOWLEDGE/INVARIANTS.md` and `SKILLS/api-envelope-contract`.

---

## M-12: Ignoring Octane reload after PHP edits

**Mistake:** Assumed file save was live under FrankenPHP/Octane.

**Rule:** Reload workers per `RUNBOOKS/octane-reload.md` / Persistent-Worker Reload Parity.

## M-13: Replacing the backend's shared model table-name convention without inspecting traits

**Mistake:** Assumed `User::getTableName()` was unavailable and considered replacing it with a literal table name before checking the current `User` model and existing `HasStaticTableName` pattern.

**Rule:** For backend migrations and queries, inspect model inheritance and traits first; reuse `HasStaticTableName::getTableName()` when present. See `KNOWLEDGE/distilled/backend-laravel-model-conventions.md`.

## M-14: Leaving macOS `.DS_Store` noise in the workspace

**Mistake:** Treating Finder-generated `.DS_Store` metadata as application or repository content, allowing it to repeatedly pollute status output.

**Rule:** `.DS_Store` is disposable macOS filesystem noise. Ignore it globally for this brain, delete untracked instances during cleanup, and never commit it. See `CORE/DIRECTIVES.md` → Workspace & Brain.

## M-15: Embedding backend bootstrap logic in serving-container infrastructure

**Mistake:** Docker/infra commit `c423912` embedded `php artisan vendor:ensure-onboarding-bootstrap` in the FrankenPHP entrypoint, coupling backend business-data initialization to one deployment platform and repeating it on every serving-process restart.

**Rule:** Domain rules, database readiness checks, and seed/bootstrap commands belong to the backend. Infrastructure may invoke the backend command through a release/init/pre-deploy step, but serving entrypoints must only start the application. Require successful bootstrap completion before exposing the API, and verify the design against a non-Docker deployment target.

## M-16: Using GitHub publishing tooling for a plain commit-and-push request

**Mistake:** A plain user request to commit and push was treated as a request for GitHub publishing workflow, including searching for a publishing skill or attempting `gh`, instead of directly running normal Git commands.

**Rule:** “Commit and push” means `git add`, `git commit`, and `git push` from the correct repository root. GitHub connectors, `gh`, PR creation, or publishing workflows require an explicit GitHub/PR request. Phase merges also require an explicit user approval after the verification gate. Authoritative workflow rules: `CORE/DIRECTIVES.md`; product-specific execution: `REPORTS/TASK-product-authoring-pluggable-families-plan.md`.

## M-17: Placing module-owned backend artifacts outside their owning module

**Mistake:** ProductManagement authoring migrations and tests were added to the backend-level `database/migrations/` and `tests/Unit/` directories even though the module already owns its migration loader and test suites.

**Rule:** Apply the global module-first packaging invariant from `KNOWLEDGE/INVARIANTS.md` to every code edit in every sibling repository. This incident is one backend example; do not treat the correction as ProductManagement-only or backend-only.

## M-18: Attempting persona browser login before reconciling seeded database state

**Mistake:** Tested a local vendor verification persona from the frontend
login shortcuts before checking whether the live backend database had been
seeded from the current `VendorVerificationPersonaSeeder`. An `Unauthorized`
response was treated as a missing/invalid fixture even though the seeder was
present, wired through `VendorDatabaseSeeder`, and documented in the runtime
runbook.

**Rule:** Before any seeded-persona browser login, inspect the backend seeder
source and wiring, run the idempotent persona seeder when the live state is
absent or stale, and verify the expected user/store/onboarding state. Treat
`Unauthorized` for a canonical persona as a seed-state reconciliation signal
until that preflight is complete. Follow `RUNBOOKS/vendor-runtime-verification.md`.
“Idempotent” does not mean non-destructive: obtain approval before running the
seeder because it resets stores owned by fixture users.

## M-19: Calibrating from stale evidence or treating recency as authority

**Mistake:** Answered current project state from cached brain/report context, repo-name inference, or a single default branch without first refreshing the routed upstream evidence; alternatively treated the newest commit as automatically authoritative even when active story/phase work, ownership, or merge state said otherwise.

**Rule:** Follow the `calibrate` directive in `CORE/DIRECTIVES.md` and the execution/authority procedure in `CORE/RECONCILIATION_PROTOCOL.md`. Refresh the relevant evidence first, then resolve authority from task context, ownership, branch purpose, merge state, contracts/tests/runtime evidence, and explicit in-progress work.

## M-20: Probing GitHub network access from the restricted shell first

**Mistake:** Treated `Could not resolve host: github.com` from the default managed shell as a transient host DNS failure and retried there, even though the sandbox blocks network access. GitHub operations succeeded when requested with elevated access.

**Rule:** For GitHub network commands in this managed shell, request `require_escalated` on the first attempt, following `CORE/DIRECTIVES.md` → Git & Closeout. Do not probe the default sandbox first. If escalation is rejected, report the rejection and do not route around it.

## M-21: Stopping at the first in-app Browser connection refusal

**Mistake:** Treated `ERR_CONNECTION_REFUSED` from one in-app Browser tab as
the end of UI verification, even though the tab can be a stale error
interstitial and the package-script server/listener had not been rechecked.

**Rule:** Persist through the Browser recovery sequence before declaring a UI
gate blocked: confirm the vendor process is running from the declared
`bun run dev -- --port 3001` script, verify the listener and backend/API
preconditions, discard the stale error-interstitial tab, open a fresh tab in
the same in-app Browser binding, and retry the canonical
`http://vendor.larashops.local:3001` route. If the fresh tab still refuses the
connection, inspect the dev-server output and hostname mapping, correct the
environment issue, and retry once before recording a limitation. See
`RUNBOOKS/vendor-runtime-verification.md` → Browser connection-refusal
recovery. Do not create or report a fixture until this recovery sequence has
been attempted and its result is recorded.

## M-22: Treating the backend checkout as the Compose control point

**Mistake:** Started or described ecosystem runtime commands from the backend
Git root, even though infra owns the Compose interface and the developer may
need only a selected subset of services.

**Rule:** Run Compose lifecycle and service commands from
`/Users/apache/techbizz/bazzarify/infra`. Pass explicit service names for
selective execution; omit them only when the full stack is intended. Keep
backend Git operations in the separate backend root.

## M-23: Repeating obsolete mobile simulator and Metro recovery steps

**Mistake:** After the host moved to macOS 27 Device Hub, searched for the old
standalone Simulator app, started duplicate Metro processes, or kept retrying
UI automation after the host reported locked. Later, treated a Device Hub
accessibility timeout as if the Mac or iOS simulator could not be inspected.

**Rule:** Follow `RUNBOOKS/local-sibling-runtime.md` → Reuse the running native
runtime. Reuse Metro and press `r` for JavaScript changes; use Device Hub for
the existing iOS device. If an OS prompt or locked host blocks inspection,
request the specific user action once and resume. Keep a visual check
unverified until the changed screen is actually visible. If Device Hub alone
times out, use the host `simctl` screenshot path in the runbook and keep the
accessibility issue separate from Expo launch and simulator health.
For required taps, follow the tested host input procedure in that same runbook:
capture current window bounds, verify permission and foreground focus, activate
and click in one process, then inspect a native screenshot. A command returning
success alone does not prove that the intended device received the input.

## M-24: Carrying forward superseded mobile lint failures

**Mistake:** Repeated the historical ESLint 9/AJV `missingRefs` /
`defaultMeta` failure as a current per-slice blocker, despite the later SDK 57
full-lint result.

**Rule:** Use the current Bun package script and current installed dependency
state. The latest full mobile check passed with zero lint errors and Expo
Doctor 18/18. If a failure returns, reproduce it with `bun run lint` and
diagnose the current toolchain; do not copy an old failure forward as a waiver.
See `RUNBOOKS/local-sibling-runtime.md` → Mobile tooling baseline.

## M-25: Pushing a feature ref directly to story and release destinations

**Mistake:** Pushed the Mobile feature commit directly to remote story and
`release-next` refs while checked out on the feature branch, then reported that
the local story and release branches had been merged. The remote refs advanced
but the local branches remained behind. I later used `git branch -f` to move
the local pointers instead of recording normal fast-forward merges. The report
confused remote push success and pointer alignment with local merge execution.

**Rule:** Perform each approved promotion as a local merge from the destination
branch, push that destination branch, and verify local, tracking, and live
remote SHAs before claiming completion. Reconcile a lagging local branch with
`git merge --ff-only origin/<branch>`, not a forced pointer move. Follow
`RUNBOOKS/git-branch-promotion.md`; never push a source branch refspec directly
to a destination ref.

## M-26: Running Compose with an incomplete env file or stale service names

**Mistake:** Used `env/.infra/.env` alone and obsolete service/helper names from
an outdated Brain route map. Compose could not interpolate required variables,
and the cited helper does not exist.

**Rule:** Start in the infra repository root, load `.env` followed by
`env/.infra/.env`, and inspect the selected Compose file for its actual service
names. Use the commands in `CORE/SOURCE_OF_TRUTH.md`,
`CORE/ROUTE_MAP_INFRA.md`, and the relevant runbook. Do not assume
`prepare_context.sh` exists. Before any `up`, identify which Compose file owns
the already-running container: `docker-compose-dev.yaml` mounts the backend
checkout at `/app`, while `docker-compose.yaml` uses the production image
without that source mount. They share container names; using the wrong file can
replace a healthy development container with one that cannot find `artisan`.
For a targeted start that must preserve running dependencies, use the selected
file with `--no-deps` and `--no-recreate` where the target container already
exists, then verify every requested service's health and HTTP response.

## M-27: Replacing Bun test APIs with Node test/assert modules

**Mistake:** Added `node:test` and `node:assert` to tests run by Bun, then
treated Node compatibility as an acceptable substitute for the project's
native test API. On 2026-09-27, the same mistake resurfaced as a proposed
Node assertion API instead of Bun's test modules, despite this entry and the
binding directive already existing. In this continuation, a `bun -e` runtime
probe also used `process.exit` in its failure branch; Bun ran the command, but
that Node-compatible global was unnecessary and violated the Bun-native rule.

**Rule:** Use Bun's `bun:test` APIs and Bun-declared scripts for JavaScript and
TypeScript tooling. Node-compatible test APIs are never an acceptable
substitute, even if Bun can execute them. Tests must import their test and
assertion APIs from `bun:test`; do not import `node:test`, `node:assert`,
`node:assert/strict`, or Node's bare `assert` module. Do not invoke Node.js or
npm/npx equivalents to inspect, test, lint, build, or format a sibling. Use
Bun itself or read manifests as text. Check Bun's own `bun:test` API before
claiming an assertion/test capability is missing; if an exact convenience API
is absent, keep the test on `bun:test` and report the limitation rather than
importing a Node compatibility module or inventing a package substitute.
“Use a Node assertion” is the same prohibited substitution: do not use
`node:assert`, `node:assert/strict`, bare `assert`, or an equivalent Node API
inside a Bun test. Keep both test and assertion APIs in `bun:test`.
When a Bun inline script needs to fail, use a thrown error or a Bun-native API;
do not reach for Node-compatible globals such as `process.exit` as a shortcut.
During the 2026-09-26 continuation, `node -e` was mistakenly used to inspect
the vendor scripts; no project files were changed by that command. The
correction is to use Bun-only commands from the start. See
`CORE/DIRECTIVES.md` and `RUNBOOKS/local-sibling-runtime.md`.

---

## M-28: Accepting an empty role-pivot snapshot as no-mutation proof

**Mistake:** A multi-tenant store-creation denial test queried Spatie's
polymorphic role pivot with a nonexistent `model_id` column and `User::class`
instead of the configured morph key and mapped user morph type. SQLite
returned zero rows before and after the requests, so the assertion passed
without proving the two existing role assignments were preserved.

**Correction:** In permission-pivot tests, resolve the configured morph key
and model morph type, assert the expected baseline rows and identities exist,
then compare exact persisted snapshots after each denied transition. Check
other affected domain rows rather than relying on counts or stale model
instances. The R5 proof and outcomes are in the paired multi-tenant
promotion-readiness remediation reports.
