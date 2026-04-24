# Binary Downloads

Triage for backend routes that return non-JSON content.

Related invariants: `MEMORY/invariants.md` -> `Binary-Endpoint Middleware Allowlist Parity`, `Binary Response Discipline Under Octane`.

## Symptom Matrix

| Symptom | Root cause | Fix |
|---|---|---|
| Browser: "unsupported format" / "not a PDF" / "corrupt archive" | One of the three failure modes below | Diagnostic recipe below |
| `curl` direct to backend returns JSON envelope (`{"metaData":{"error":"JSON request required.","errorCode":400}}`) instead of binary | Accept-gating middleware blocked the route before dispatch | Add to allowlist; see Middleware Allowlist below |
| `curl` direct to backend returns corrupt bytes (wrong magic number) | Controller uses `streamDownload` on binary under Octane | Switch to `response()->download(...)`; see Response Discipline below |
| `curl` direct returns correct bytes; Next.js proxy returns corrupt | Proxy stream-passing `ReadableStream` | Buffer via `arrayBuffer()`; see Proxy Discipline below |

## Diagnostic Recipe

1. `curl` the backend endpoint directly, bypassing Next.js / BFF. Compare file bytes and magic number:
   - `xxd file.zip | head -2` -> expect `504b 0304` for ZIP.
   - `xxd file.pdf | head -2` -> expect `2550 4446` for PDF.
   - `xxd file.png | head -2` -> expect `8950 4e47` for PNG.
2. If direct-`curl` returns JSON envelope -> middleware bypass (allowlist miss).
3. If direct-`curl` bytes are wrong -> backend is using `streamDownload` on binary; migrate to `response()->download(...)`.
4. If direct-`curl` bytes are correct but proxy returns corrupt -> proxy stream-passing; migrate to `arrayBuffer()`.
5. Inspect the builder output in isolation via `php artisan tinker` / `ZipArchive::open()` to confirm the source file is itself valid before concluding transport is broken.

## Middleware Allowlist (Accept-Gating)

A middleware that short-circuits non-JSON requests with an envelope-wrapped 400 is the correct default posture (blocks accidental browser navigation, enforces content contract), but becomes a defect farm when the binary-route exemption is expressed as a path-string allowlist: every new binary download must be manually added, and the omission is invisible from the controller.

Canonical fixes, in order of structural strength:

1. **Tactical (ship-now)** — add the new path to the middleware's allowlist using the same matcher style (`$path->contains('product-imports/catalog')`). Same PR as the new endpoint, not a follow-up.
2. **Structural (recommended)** — refactor the allowlist from path-string matching to `Accept`-header matching. Pass when `$request->wantsJson()` is true OR `Accept` names `application/zip`, `application/pdf`, `application/octet-stream`, `text/csv`, `application/vnd.openxmlformats-officedocument.*`, `image/*`. Every future binary endpoint then works automatically; `text/html` from browser navigation still gets blocked. Industry-standard content-negotiation shape.
3. **Defensive** — move binary routes into a dedicated route group that does NOT apply the Accept-gating middleware. Cleanest when there are few binary endpoints and many JSON endpoints.

Audit steps for a new binary endpoint:
- `rg "wantsJson|expectsJson|acceptsJson" backend/ --type php` — list middleware gating on content negotiation.
- For each, open `handle()` and confirm the new path OR MIME is covered.
- Reproduce via `curl -H 'Accept: application/zip'` (or target MIME) and confirm first 4 bytes match the target magic.

Current Accept-gating middleware: `backend/Modules/AuthManagement/Http/Middleware/EnsureAcceptJson` (rooted at the `backend` sibling; absolute `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/Http/Middleware/EnsureAcceptJson`).

## Response Discipline Under Octane

`response()->streamDownload(fn() => echo $bytes, ...)` is text-payload-only under Octane/FrankenPHP. The streaming callback's `echo` output flows through PHP output buffering; binary bytes (null, `\x80-\xFF`, control characters, multi-byte sequences) are normalized / re-encoded / dropped. CSV and plain text survive; ZIP/PDF/image/Office payloads are corrupted at the first non-ASCII byte and arrive with a wrong magic number.

Canonical pattern:

```php
return response()->download($path, $filename, ['Content-Type' => '<mime>'])
    ->deleteFileAfterSend();
```

Under the hood this uses Symfony `BinaryFileResponse`, shipped via `X-Sendfile` / `fpassthru` semantics without PHP's output buffer. `BinaryFileResponse` also sets `Content-Length` correctly, which some clients (macOS Archive Utility, some proxies) require to treat the response as non-chunked binary.

Text payloads (CSV, plain text, JSON-L) may continue to use `streamDownload`.

## Proxy Discipline

Client-side proxies (Next.js route handlers, Cloudflare Workers, any BFF re-emitting upstream binary) must buffer:

```ts
const upstream = await fetch(backendUrl, { ... });
const buffer = await upstream.arrayBuffer();
return new NextResponse(buffer, {
  headers: {
    'Content-Type': upstream.headers.get('Content-Type') ?? 'application/octet-stream',
    'Content-Length': String(buffer.byteLength),
    'Content-Disposition': upstream.headers.get('Content-Disposition') ?? `attachment; filename="${filename}"`,
  },
});
```

Never stream-pass the raw `ReadableStream` for binary. Chunk boundaries, `Content-Encoding` reinterpretation, and fetch's auto-decompression combine to deliver slightly-different bytes to the browser. For payloads < a few MB, buffering is strictly safer and has no meaningful performance cost. Text passthrough via ReadableStream remains fine.

## Composes With

- `MEMORY/runbooks/octane-reload.md` — after switching from `streamDownload` to `response()->download`, reload workers before re-testing.
- `MEMORY/runbooks/envelope-schema-debugging.md` — middleware bypass on binary endpoints is the binary-parity version of edge-layer envelope bypass.
