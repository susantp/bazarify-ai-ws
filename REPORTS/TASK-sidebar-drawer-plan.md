# Task Report

## Title
Sidebar drawer behavior cleanup

## Phase
Plan

## Planned Steps
1. Adjust the shared desktop sidebar primitive so it no longer reserves content width through the gap element.
2. Keep the desktop sidebar fixed and toggled visually over the page instead of shifting the page layout.
3. Update the auth layout wrapper so the main content area has a stable full-width frame.
4. Verify static checks and runtime behavior on a real vendor page with the sidebar trigger.

## Constraints
- Keep mobile sheet behavior unchanged.
- Avoid a broad redesign of the whole sidebar primitive.
- Keep this slice focused on desktop layout behavior.
