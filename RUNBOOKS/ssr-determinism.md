# SSR Render Determinism

Triage for Next.js hydration mismatches in client components rendered SSR.

Related invariant: `KNOWLEDGE/INVARIANTS.md` -> `SSR Render Determinism`.

## The Rule

Pure derivation must be identical on server and client. Any function used during render (helpers feeding `dangerouslySetInnerHTML`, `className` switches, conditional JSX branches, text content) must produce byte-identical output given the same input on Node SSR and in the browser. A function that returns different results in the two environments guarantees a hydration mismatch.

## Banned Inside Render-Time Helpers

Module-level or called in the render phase:

- **Environment branches that change output** — `typeof window !== "undefined"` or `typeof document !== "undefined"` that produce different visible output. Acceptable only to guard side-effects (registering listeners in `useEffect`), never to branch render output.
- **Browser-only APIs** — `DOMParser`, `document`, `window`, `navigator`, `localStorage`, `IntersectionObserver`, `requestAnimationFrame`. Replace with environment-agnostic implementations (regex / string parsing / isomorphic libs).
- **Non-deterministic sources committed to rendered text/attributes** — `Date.now()`, `new Date()`, `Math.random()`, `crypto.randomUUID()`. Compute in `useEffect` and commit via state, or accept as a prop from a server component that captures once.
- **Locale-default formatters** — `toLocaleString()`, `toLocaleDateString()`, `Intl.*` with environment default. Pass an explicit locale + timezone, or defer formatting to `useEffect`.

## Diagnostic Signature

Next.js hydration error banner:

> A tree hydrated but some attributes of the server rendered HTML didn't match the client properties.

The `+ Client / - Server` block in the error points directly at the mismatched element. The offending component almost always contains either a browser-only API call or an undeclared environment branch inside a pure helper.

## Anti-Pattern

`if (typeof window === "undefined") return ""` inside a render helper IS the bug, not the fix. Server returns `""`, client returns real HTML, React aborts hydration. The fix is to remove the environment dependency, not to hide it.

## Fallback Pattern

When a browser API genuinely is required (canvas-based renderer, drag-drop preview), render a stable placeholder that is identical server/client, then upgrade to the real output in `useEffect` via state:

```tsx
const [html, setHtml] = useState<string | null>(null);
useEffect(() => {
  setHtml(computeBrowserOnly(input));
}, [input]);

return html === null
  ? <StablePlaceholder />
  : <div dangerouslySetInnerHTML={{ __html: html }} />;
```

Never branch the initial render itself.

## Composes With

- `KNOWLEDGE/INVARIANTS.md` -> `Edge-Layer Envelope Parity` — contract symmetry across the transport boundary.
- `KNOWLEDGE/INVARIANTS.md` -> `API Contract Parity` — shape symmetry at the data boundary.
- Together: server-to-client boundary must be deterministic at both the transport and the render layers.
