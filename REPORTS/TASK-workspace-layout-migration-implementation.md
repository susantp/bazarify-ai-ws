# Workspace Layout Migration — Implementation Checkpoint

## Problem statement

Consolidate the Bazarify sibling repositories under one local project root
without changing repository history, branches, remotes, or application code.

## Pre-move confirmed facts

Captured on 2026-09-14 before filesystem changes:

| Repository | Current root | Branch | HEAD | Upstream | Ahead/behind |
| --- | --- | --- | --- | --- | --- |
| Brain | `/Users/apache/techbizz/bazarify-ai-ws` | `main` | `0373767dc5d3e4bca0b8339c14994ba3deb5c0e7` | `origin/main` | `0/0` |
| Infra | `/Users/apache/techbizz/bazzarify-docker` | `bazzarify-config` | `8b5322b940ec82ccb8b02e660400e178a1e03077` | `origin/bazzarify-config` | `0/0` |
| Backend | `/Users/apache/techbizz/bazzarify-docker/src/backend` | `product-authoring-pluggable-families/p7-commerce-contract-gate` | `469dd37f509257fd1bbb2b66cb7c13b65f441030` | `origin/product-authoring-pluggable-families/p7-commerce-contract-gate` | `0/0` |
| Vendor | `/Users/apache/techbizz/bazzarify-vendor` | `product-authoring-pluggable-families` | `aa323ce4a3c417db2562201f689208d4b843d089` | `origin/product-authoring-pluggable-families` | `0/0` |
| Consumer | `/Users/apache/techbizz/bazzarify-consumer` | `product-authoring-pluggable-families/p7-commerce-contract-gate` | `a2337ac33e288058215f656f4318db62ea1ea09b` | `origin/product-authoring-pluggable-families/p7-commerce-contract-gate` | `0/0` |
| Mobile | `/Users/apache/techbizz/bazzarify-app` | `product-authoring-pluggable-families/p7-commerce-contract-gate` | `e87a90e2fe56dedf4724c4998ec24aff7e3589b6` | `origin/product-authoring-pluggable-families/p7-commerce-contract-gate` | `0/0` |

All six repositories had only their primary worktree. Consumer had existing
untracked `AGENTS.md` and `CLAUDE.md`; mobile had existing untracked
`action-plans/` and `codex-resumes.txt`. The target root did not exist. Docker
compose had no running Bazarify services, and no Bazarify-related local process
was using the old roots.

## Rollback mapping

The filesystem rollback is the inverse of the planned moves:

```text
bazzarify/brain       -> /Users/apache/techbizz/bazarify-ai-ws
bazzarify/infra       -> /Users/apache/techbizz/bazzarify-docker
bazzarify/src/backend -> /Users/apache/techbizz/bazzarify-docker/src/backend
bazzarify/src/consumer -> /Users/apache/techbizz/bazzarify-consumer
bazzarify/src/vendor  -> /Users/apache/techbizz/bazzarify-vendor
bazzarify/src/mobile  -> /Users/apache/techbizz/bazzarify-app
```

Rollback is a filesystem move only; Git metadata and branch topology remain
inside each moved repository.

## Implementation plan

1. Move the backend out of infra's co-located `src/backend` directory.
2. Move all repositories into `/Users/apache/techbizz/bazzarify`.
3. Update only current Brain operational references and tracked infra path
   configuration; leave secrets and historical evidence untouched.
4. Validate Git identity/preservation, active path references, compose config,
   and declared web/mobile runtime scripts.
5. Commit and push Brain on `main` and infra on `bazzarify-config` separately.

## Verification requirements

The post-move verification must confirm each repository's Git root, branch,
HEAD, remote, upstream synchronization, and preserved untracked files; audit
active Brain references for stale roots; validate compose configuration and all
relative build/env/volume paths; and ensure no secrets are staged.

## Status

Pre-move evidence captured. Filesystem relocation and post-move updates are in
progress.


## Post-move verification checkpoint

The filesystem move completed on 2026-09-14. New Git roots resolve as:

- Brain: /Users/apache/techbizz/bazzarify/brain — main @ 0373767dc5d3e4bca0b8339c14994ba3deb5c0e7
- Infra: /Users/apache/techbizz/bazzarify/infra — bazzarify-config @ 8b5322b940ec82ccb8b02e660400e178a1e03077
- Backend: /Users/apache/techbizz/bazzarify/src/backend — product-authoring-pluggable-families/p7-commerce-contract-gate @ 469dd37f509257fd1bbb2b66cb7c13b65f441030
- Vendor: /Users/apache/techbizz/bazzarify/src/vendor — product-authoring-pluggable-families @ aa323ce4a3c417db2562201f689208d4b843d089
- Consumer: /Users/apache/techbizz/bazzarify/src/consumer — product-authoring-pluggable-families/p7-commerce-contract-gate @ a2337ac33e288058215f656f4318db62ea1ea09b
- Mobile: /Users/apache/techbizz/bazzarify/src/mobile — product-authoring-pluggable-families/p7-commerce-contract-gate @ e87a90e2fe56dedf4724c4998ec24aff7e3589b6

All moved repositories still have their original upstreams and report 0/0 ahead/behind. Consumer AGENTS.md and CLAUDE.md, plus mobile action-plans/ and codex-resumes.txt, remain present and untracked. Infra compose/build configuration now resolves backend context and env files from ../src/backend; the ignored local infra .env uses API_SRC=../src/backend. The old infra src directory was empty after moving its backend and its disposable .DS_Store was preserved at infra/.DS_Store.

Known pre-existing optional configuration gap: build-image.sh retains a postgres18 case, but this infra checkout has no postgres18/ directory or tracked postgres18 files. The case was path-updated only and no service or directory was invented.

Status: relocation and required path/config verification complete; no application repository was modified.

## Active-reference follow-up (2026-09-18)

A follow-up audit found stale active operational references that the original
move verification had missed. Brain's behavior map, backend test runbook,
API-envelope/deprecation/residue guidance, invariant notes, and ops-sync note
now resolve sibling roots through `CORE/SOURCE_OF_TRUTH.md` and use the current
Compose path. The backend `.codex/config.toml` and onboarding runbooks now use
`../../infra/docker-compose-dev.yaml` from the backend root.

The remaining old roots occur in dated pre-move and implementation/verification
records. They document the location and commands used at the time and remain
historical evidence; use `CORE/SOURCE_OF_TRUTH.md` for all current paths. The
backend Boost `AGENTS.md` remains framework guidance and does not define a
second workspace map.


## Follow-up cleanup (2026-09-14)

The stale postgres18 build-image case was removed after confirming that infra contains no postgres18 service, directory, or tracked Dockerfile. From the relocated infra root, `bash -n build-image.sh` passed and `./build-image.sh postgres18 arm` exited with the intended unsupported-service error before any Docker build.
