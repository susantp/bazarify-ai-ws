# Implementation

- Added an always-on brain rule in `/Users/apache/techbizz/bazarify-ai-ws/AGENTS.md` requiring agents to avoid deprecated APIs, libraries, framework features, and code paths when a supported replacement exists.
- Added the same governance expectation to `/Users/apache/techbizz/bazarify-ai-ws/GOVERNANCE.md` so deprecated usage is treated as migration work rather than optional cleanup.
- Updated `/Users/apache/techbizz/bazarify-ai-ws/TASK.md` so the active workspace record reflects the deprecated-code avoidance rule update.

# Outcome

- Future governed work should not introduce or preserve deprecated code by default.
- Deprecation warnings are now treated as mandatory design and implementation signals at the brain level, not low-priority polish.
