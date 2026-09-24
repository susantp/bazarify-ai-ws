# Mobile theme cohesion — implementation

Date: 2026-09-24

## Problem statement

System appearance selected light or dark content colors, but navigation chrome and the buyer tab bar used fixed light styling. Dark mode therefore showed inconsistent header and bottom navigation surfaces.

## Confirmed facts

- Owner: mobile Expo app at `/Users/apache/techbizz/bazzarify/src/mobile`.
- Feature branch: `codex/mobile-theme-cohesion`, based on the SDK 57 upgrade commit `5f91c4a`.
- The system color scheme drives both `BazarifyThemeProvider` and React Navigation.
- Header, search, location strip, tab bar, and selected text colors previously drew from unrelated or hardcoded values.

## Assumptions

- Light mode retains the established orange brand header and white content/tab surfaces.
- Dark mode uses coordinated dark navigation, content, and tab surfaces, with the existing orange accent.

## Root cause analysis

The buyer tab layout used hardcoded white surfaces and a light blur. Shared app bars reused the CTA primary token in both modes, and the dark location bar used an inverted text token that resolves to a low-contrast foreground.

## Affected modules

- Theme provider and semantic tokens.
- Public buyer tabs and shared navigation compositions.
- Home, account, cart, vendor banner, and payment confirmation chrome.

## Solution strategy

Keep one system scheme as the authority. Add semantic navigation foreground/background, search input, and location foreground colors for both palettes; apply them to shared chrome and dependent screen headers. Preserve routes and actions. Fit the location-error text and refresh action in its row.

## Side effects

- Dark mode now changes the header, search, location, content, and tab surfaces together.
- Light mode retains its orange header, navy location strip, and white content/tabs.
- The location-error state is concise and remains actionable after permission denial.

## Verification steps

- `bunx tsc --noEmit`.
- Full Jest suite, followed by focused tests after final UI polish.
- `bun run lint`, touched-file Prettier, and `git diff --check`.
- Native iOS and Android light/dark appearance checks on Home and Account.
- See `REPORTS/TASK-mobile-theme-cohesion-verification.md` for results.
