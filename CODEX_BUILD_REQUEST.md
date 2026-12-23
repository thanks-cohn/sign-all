# Sign-All — PDFCraft Foundation to Local Chrome Extension: Codex Implementation Request

**Repository:** https://github.com/thanks-cohn/sign-all  
**Working branch only:** `sign-all-extension`  
**Immutable upstream reference:** `pdfcraft-baseline`, commit `702960e7ad162ca3d4297356245106c49391eb9a`  
**Starting merged adaptation branch:** commit `25edb5a48f8a1c3bd8f0aa650367d81fe18b46b4`  
**Actual upstream:** https://github.com/PDFCraftTool/pdfcraft  
**Secondary signing reference (read-only):** `signpdf-baseline` (imported; exact upstream commit verified), [Bros-AI/SignPDF](https://github.com/Bros-AI/SignPDF) pinned at `80dd00895ffb3e894d10fb5faaeae726e3d48825` (MIT).  
**Review exemplar:** https://github.com/thanks-cohn/paintx/blob/paintx-foundation/CODEX_REQUEST.md

## 0. Operating instruction and scope

**This file is a proposal for a future Codex execution; its creation does not start Codex.** When Codex is explicitly invoked, carry out the implementation in one comprehensive run, advancing through the evidence gates below without stopping after a plan. If required acceptance tests cannot be run or pass, report a provisional build, not a success claim. Do not modify or merge `main`, change either `pdfcraft-baseline` or `signpdf-baseline`, publish to the Chrome Web Store, add payments or ship releases without owner authorization.

**Do not rewrite the existing PDF editor from scratch.** Preserve and extract proven upstream PDF rendering, document editing, form, signing, import/export and tool implementations. Adapt the smallest viable subset first, then progressively enable safely working tools. Minimize new state systems, dependencies and interface redesign. Inspect the pinned SignPDF reference for proven visual-signature interaction and export techniques; reuse narrowly scoped, audited MIT code only where it improves or fills a demonstrated gap in PDFCraft. Do not merge the entire application or introduce a parallel editor. Preserve its notices, document each reused path and preserve the applicable AGPL obligations for the combined work.

**Order of priority:** PDF/user-document integrity > lawful distribution and source access > offline, self-contained functionality > genuine installed-extension operation > understandable interface > breadth of tools > cosmetic polish.

### Critical facts verified before authoring

1. This repository already contains a **Next.js 15 / React 19 / TypeScript PDFCraft application**, `package-lock.json`, numerous PDF unit tests, PDF.js assets, WASM assets and Tauri-related code. The package scripts include `npm ci`-compatible locked install, `npm run build`, `npm test`, `npm run lint` (validate actual scripts/config). Do not assume a standard static export or Tauri feature works in MV3 merely because it works on a website or desktop.
2. The imported root `LICENSE` is **GNU Affero General Public License v3 (AGPL-3.0)**, **not MIT**. The historical `extension/README.md` inaccurately says MIT. Correct this as part of the adaptation. A commercially sold AGPL-covered extension can be possible, but applicable copyleft, complete corresponding-source, copyright/notice, installation-information and other distribution obligations must be respected; do not promise a closed-source proprietary adaptation without a legally valid separate license or clean-room independent implementation. Flag licensing and dependency incompatibilities before public packaging.
3. The upstream `extension/` is a **website-link launcher**, not an offline PDF engine. Its `extension/background.js` opens `https://pdfcraft.devtoolcafe.com/en`; its popup opens website links. The existing `pdfcraft-extension.zip` cannot count as the target product. Build a separate genuinely local extension output from the application's actual usable code.
4. PDFCraft currently includes PDF.js, `pdf-lib`, `tesseract.js`, `zgapdfsigner`, frontend PDF editing modules and numerous tests. **Inspect code before claiming particular capabilities or security properties.** Do not call a plain drawn image a cryptographic digital signature.
5. The PaintX request succeeded as a method because it demanded **an immutable baseline, clean reproducible builds, a narrow MV3 checkpoint before redesign, real browser-origin/input/output tests, pinned artifacts and honest blocked/failed evidence**. Reuse that discipline, not image-editor-specific architecture.

### Secondary reference: SignPDF

Use the unmodified `signpdf-baseline` branch, now imported and verified on GitHub; verify it still points to upstream commit `80dd00895ffb3e894d10fb5faaeae726e3d48825`. If the branch has not yet been imported, inspect that exact upstream revision if accessible and record the missing reference honestly. Do not modify the reference branch.

SignPDF is a small HTML/CSS/JavaScript application with no build step, using PDF.js, Fabric.js and pdf-lib. Its upstream README describes drawn/imported signatures, initials, page-aware drag/resize/rotation, PDF-point coordinates and export by embedding overlay images rather than rasterizing entire pages. These are upstream claims, not passed tests. Prioritize inspecting `script.js` and `index.html` for the signature workflow and document-space coordinates, and `stamp.js` only if an authorized-use stamp tool is later in scope. Confirm in source and test real PDFs before adopting code. Its CDN dependencies must be bundled locally under the target MV3 CSP; omit optional IP-address lookup, external support/share links, and all network calls from the offline signing workflow. Do not automatically import saved signatures or personally identifying stamp data. Require explicit user consent for persistent signature storage and provide a clear deletion control. Do not create another organization's seal or represent visual marks as verified digital signatures.

Compare PDFCraft's existing signing implementation with SignPDF against the same synthetic PDF fixtures; choose the smallest correct implementation, keep a single application state/editor/export architecture, and record the decision in `docs/UPSTREAM.md` and `docs/FEATURE_MAP.md`. Keep both upstream license notices and audit transitive libraries. MIT code does not change PDFCraft's AGPL status.

## 0A. Execution mandate — fastest safe route to an installable extension

The owner's primary goal is a usable, downloadable Chrome extension in **one Codex run if technically possible**, following the successful PaintX strategy. This is an implementation task, not a research-only or planning task. Start from the current head of `sign-all-extension` and complete as much of the qualified product as the execution environment permits. Do not wait for another prompt between gates.

### Accelerate by aligning the two working foundations

- Both upstream histories are already inside this repository. Fetch the named branches from `origin` if the checkout is shallow or single-branch; inspect them via read-only worktrees or Git paths. No external re-clone or whole-tree unrelated-history merge is needed. Verify the pinned SHAs.
- First trace real working source for PDF open/render, signature capture, page-space placement, PDF writing, and page tools. Use existing source/tests instead of speculating or rebuilding functionality. Make a small evidence-based extraction map and begin implementation promptly.
- Prefer adapting PDFCraft's existing browser-capable components and libraries if its static/MV3 build can be made reliable quickly. If the full Next.js route graph, server dependencies or WASM pipeline blocks a rapid initial package, do **not** spend the run forcing it into MV3. Instead, evaluate SignPDF's much smaller browser-native HTML/CSS/JS workflow as the local editor shell, bundle its audited dependencies and selectively adapt proven PDFCraft client-side PDF modules. Choose one coherent UI, one authoritative document model and one export pipeline. No second embedded application, remote website, or duplicate engine. Maintain applicable AGPL/MIT and dependency notices and document why the chosen route won.
- Prefer existing tested PDF operations (PDF.js/pdf-lib and existing upstream code) over bespoke parsing, writing or graphics code. Fix narrow integration seams: asset paths, workers, CSP, UI events, extension entry points, zoom/rotation/page coordinates and export. Preserve original test assertions. Reuse shared dependencies rather than adding new packages for convenience.
- Build the smallest genuine offline MV3 package as early as possible, run the core import → sign → export → reopen path in the actual installed extension, checkpoint and retain that package. Then extend the same qualified build with verified PDFCraft operations in order of practical usefulness. Stop widening scope before destabilizing the core.
- Run independent baseline, build and regression checks concurrently where safe; avoid redundant full installs/builds or repetitive debugging work. Record failures promptly, isolate real blockers, and switch to a proven smaller route rather than pursue unbounded redesign. Never bypass CSP, license, privacy, document integrity or test requirements for speed.
- Aim for a single directly extractable ZIP and CI-tested commit in this run. Leave a last-known-good checkpoint after every significant verified improvement. If a complete one-run delivery is impossible, still produce the best genuinely runnable **provisional** package if available, plus its exact build command, last passing SHA, remaining failing tests, root causes and the smallest next engineering actions. Distinguish mandatory workflow failures from deferred optional features. Never claim success solely because the UI loads or a website demo works.

### Priority sequence and owner acceptance

1. **Must work:** load unpacked; toolbar opens local editor without replacing the current tab; open local PDF; render and navigate pages; create and position an electronic signature; export a new valid PDF; reopen and verify the actual mark and original document; repeat offline.
2. **Target in the same run:** draw, type and import signatures where upstream implementation supports them; resize/move/delete/undo; date/text/initials; page merge/split/extract/reorder/rotate/delete; save supported form fields; prove actual output for each exposed feature. Prioritize the tools with the most direct existing implementation and tests.
3. **After core stability:** other local PDFCraft functions only when adapted and independently qualified. No fake buttons or placeholder claims.
4. **Handoff:** read and maintain [FIRST_EXTENSION_TEST_CHECKLIST.md](FIRST_EXTENSION_TEST_CHECKLIST.md). Supply a direct link to the final ZIP or its exact Actions artifact and distinguish an outer Actions wrapper if present. Include sample synthetic PDFs or reproducible fixture-generation instructions. Record automated results separately from the owner's manual checks; do not mark owner-only checks as performed.

## 1. Qualification gates — separate auditable commits

### Gate 1 — Inventory and baseline: unmodified PDFCraft

- Inspect and record: source tree, Next.js routing and static output config, server components/actions/API routes, Next-specific image/font features, dynamic routes and unsupported runtime dependencies, PDF viewer/editing entry points, signing implementations, workers, WASM loading, iframe/sandbox arrangements, CSP needs, Tauri and desktop-only paths.
- Audit `LICENSE`, upstream notices, each dependency and bundled asset/font/WASM license, generated code and third-party copied directories; distinguish upstream, borrowed, modified and authored work. Record exact source SHAs, scope of AGPL obligations and issues needing professional review.
- In a separate checkout or worktree of `pdfcraft-baseline`, run clean `npm ci`, tests, lint and a fresh source build using compatible Node/npm versions; record actual pass/fail/skip counts, runtime memory/time constraints and any upstream failures without mutating baseline. Verify representative web flows from clean output.
- Build a feature-to-source and test inventory with categories: already works locally, adaptation needed, network/server/native dependent, unverified, excluded. Distinguish hundreds of listed routes from actually working tools.
- Establish and document baseline performance (open/view 1, 10, 100 pages; edit/export where supported) with repeatable synthetic test fixtures. Do not make unsupported quantitative claims.

**Gate 1 evidence:** `docs/BASELINE.md`, `docs/UPSTREAM.md`, `docs/FEATURE_MAP.md`, `docs/KNOWN_ISSUES.md` and reproducible commands/log summaries.

### Gate 2 — Smallest genuinely working Manifest V3 extension

- Make a **clean, separately generated** `build/sign-all/` extension, not a renamed upstream `extension/` launcher. Use packaged executable JS/CSS, PDF.js workers, fonts, CMaps, WASM and only necessary assets; no remote JS, CDN, `eval`, `new Function` or CSP weakening. Audit PDF.js viewer scripts and the Python/PyMuPDF WASM pipeline for actual MV3/COOP/COEP/worker compatibility; report blocked subsystems instead of silent fallbacks.
- Toolbar action opens a local `chrome-extension://...` application page in a new tab. Reuse the already-open tab only when clearly safe; never discard active work. Each page owns its own document. Avoid broad website access, browsing surveillance and content-script injection. Only request a Chrome permission if a real user-facing path requires it.
- First minimally qualifying end-to-end workflow: choose a local PDF file with a file picker or user drop; open/render pages; navigate, scroll and zoom; add a drawn, typed or imported **visual electronic signature** in a page-space-aware placement UI; export a valid **new** PDF file; reopen it and verify correct signature position, orientation, pages and visible content. Fail clearly, with no silent modification of the original.
- Preserve existing PDF document pages, orientation, annotations, text and forms to the extent the chosen operation allows; do not rasterize every document merely to place a signature. If upstream editing cannot preserve something, document and explicitly warn before destructive operation.
- Test the packaged extension, not a localhost development server. Start with an extension-origin headless/managed browser test, and run a *real unpacked extension install* in Chrome/Chromium with native toolbar action when the environment permits. Separate verified from simulated routes.

**Gate 2 evidence:** `docs/ADAPTATION.md` with screenshots or synthetic-fixture observations, manifest/CSP audit, actual browser logs, test outcome, network inspection, asset resolutions and explicit verification limits.

### Gate 3 — Useful local Sign-All foundation, not merely an empty viewer

Preserve and expose **verified** local upstream implementations for:

1. PDF import/view, thumbnails/page navigation, zoom/search and non-destructive download/export where supported.
2. User-positionable electronic signature (draw/type/upload), initials where supported, correct page/rotation placement, reposition/cancel/undo and final export.
3. Merge, split, extract, reorder, delete and rotate pages, with correct page indexes, labels/bookmarks/forms handling documented per operation.
4. Fill existing PDF form fields and save appropriately, without mislabeling appearance-only behavior.
5. Watermark, annotation or text/image placement only when proven to export and reopen reliably.
6. Other strictly local PDF tools, added gradually only after the first core workflow passes.

**Hard boundaries:** visual signatures are not certificate-backed digital signing; PDF encryption/password removal is not automatically security-grade; black rectangles are not true redaction. OCR, cryptographic signing and verification, full PDF text editing, conversion, compression, secure redaction and native Office/Tauri-related tools must each pass independent real-file checks before being exposed as working. Hide/disable unsupported features with an honest explanation; don't route to the old PDFCraft website as a fake local implementation.

For encrypted/signed/existing-form PDFs, define explicit refusal or safe handling. Preserve originals by default. Never silently invalidate a signature, remove rights restrictions, compromise metadata, or overwrite the user's only copy.

**Gate 3 evidence:** feature inventory with true pass/fail status, actual package execution, synthetic-fixture regression tests and explicit limitations.

## 2. UX and extension behavior

- Brand the UI **Sign-All**, with a clear *Open PDF*, *Sign*, *Pages*, *Forms* and *Export* workflow. Keep original provenance visible in About/Open Source. Do not remove third-party copyright notices.
- Use a full-page local app tab for document editing, not the tiny Chrome action popup. The popup may launch/open the editor, but should never hold the whole document or redirect users to a website.
- Visible selected signature box with drag/resize handles and page association; coordinates must map correctly across zoom, crop box, media box, rotation, device pixel ratio and scrolling. Keyboard alternatives, focus outlines and accessible labels where possible.
- Clearly show filename, page count, unsaved changes and operation progress; cancellation must not corrupt or alter the original. Ask before closing/replacing unsaved work where browser APIs allow. Exported bytes may differ from originals; do not promise byte-identical preservation.
- No required account, subscriptions, remote document transfer, telemetry or third-party network operation in the local foundation. No cloud, Chutey, ReDown, premium licensing or web-store publication at this stage.
- Appropriate offline fallback for website-only features: disabled with reason, rather than links that appear to be working local tools.

## 3. Core PDF architecture and data safety

Trace a command through **UI → handler → authoritative PDF document state → PDF operation → undo/cancel policy → export writer → saved PDF → reopened verification**. Document file byte ownership, in-memory copies, blob URLs, temporary storage, worker messaging, per-tab isolation and cleanup.

Prefer existing audited PDFCraft or SignPDF components selected by the fast-route evaluation; avoid creating a parallel PDF model. Define for each operation whether it preserves object structure, annotations, embedded fonts, forms, bookmarks, labels, metadata and cryptographic signature validity. For operations that cannot promise preservation, show contextual limitations. Use a secure parser boundary: malformed/corrupted/oversized PDFs, decompression bombs, embedded JS, attachments, links and external fetches must not trigger unintended execution/network requests. Do not use unrestricted URL open/import by default.

Pay particular attention to PDF coordinate systems, multiple page rotations, page boxes and output fidelity. A viewer overlay alone is **not** proof the exported PDF contains the edit. Always reopen and inspect emitted bytes, text/annotation/form state or rasterized visual output as appropriate.

## 4. Determinism, tests and acceptance

- Reuse and extend the existing upstream `src/__tests__` unit/integration suites. Preserve existing tests, distinguish upstream failures from new regressions and never weaken assertions to make CI green.
- Add deterministic synthetic PDFs: 1-page portrait and landscape, rotated pages, 10/100 pages, multipage mixed orientations, AcroForm fields, annotations, unicode text, PDFs with preexisting signatures, password-protected, malformed and reasonably large files.
- Test actual user gestures for draw/type/upload signature, position/resize, page switching, cancel/undo, reopen/reexport and re-import. Do not fake PDF edit state by mutating test-only app internals.
- Check outputs using PDF.js or independent PDF tools where licensed and available: valid %PDF signature and parse, page count, dimensions, original-content retention and signature visible at intended target. Compare semantic PDF content and bounded raster output where bytewise identity is not appropriate.
- Offline test: block all network from a cold-start install and exercise the complete core workflow. Log and fail on unexpected network requests. Validate MV3 manifest, permissions, CSP, worker, WASM, local asset URLs and absence of remote executable resources.
- Test desktop viewport matrix 1920×1080, 1280×720, 1024×768 and representative Chrome zoom levels. Include input/keyboard access, overlays and long-running operation progress.
- Run npm test/lint/build and appropriate existing PDF-specific regression tests. Record exact commands, versions, passed, failed, skipped, blocked and not-tested; compare baseline under same conditions. **An unavailable browser does not count as passing installed-extension verification.**
- Mandatory scenario: click toolbar → new local editor tab → upload local PDF → render correct pages → draw/type/upload signature → select page and place/resize/rotate as supported → save new PDF → reopen saved PDF → verify pages, signature and original contents → disconnect network and repeat. This must be genuinely executable before claiming success.

## 5. Documentation and transparency

Preserve upstream files and add discoverable documentation, keeping it authoritative rather than duplicative:

- `AGENTS.md`: entry point, exact development commands and project boundaries, links to the relevant upstream guidance.
- `docs/BASELINE.md`: pinned upstream state, unmodified test/build findings, environment.
- `docs/ADAPTATION.md`: MV3 and Next.js extraction decisions, local asset and worker constraints.
- `docs/PRODUCT_SCOPE.md`: exposed, hidden, conditional and excluded routes/tools, with reason.
- `docs/ARCHITECTURE.md`: PDF authoritative state, modules, data flow and risk boundaries.
- `docs/FEATURE_MAP.md`: UI→source→engine→export→tests per exposed feature, status.
- `docs/UPSTREAM.md`: **AGPL-3.0** notices, source references, hashes, third-party licenses, modified-file provenance and corresponding-source/access obligations. Correct contradictory preexisting extension README wording.
- `docs/PRIVACY_SECURITY.md`: no-upload evidence, permissions, local storage, encrypted PDFs, form/signature semantics, threat model and user-data deletion.
- `docs/TESTING.md`: verified tests and instructions to reproduce actual installed extension, plus performance method.
- `docs/KNOWN_ISSUES.md`: errors, blocked status, shortcomings, test gaps and manual verification steps.
- `docs/AGENT_AUTO_UPKEEP.md`: future agents must trace, understand, change, verify and document every relevant subsystem; no autonomous releases/merges.

For each meaningful adaptation, explain **what upstream did, why it was changed, where the new behavior lives, what test demonstrates it, what risks remain, and how to maintain or revert it**. Use status categories: automated verified, installed manual verified, inspection only, failed, blocked, not tested. Create a user-facing Transparency/About view with accurate license, source, permissions and privacy information.

## 6. Clean packaging and CI

- Build into **`build/sign-all/`** (or explicitly documented equivalent). The installable output directory must have `manifest.json` at its root and must not depend on project source files, `node_modules`, dev server, Tauri native binaries, remote hosting, or stale upstream extension assets.
- Bundle only runtime assets, all legally required notices/source-offer information and local workers/fonts/WASM. Use a tight allowlist/asset manifest where feasible. Validate every manifest-referenced path and JS/CSS dynamic chunk.
- Provide `Sign-All-foundation-unpacked.zip` with `manifest.json` at ZIP root; verify CRC, all entry paths, no symlinks or secrets, file signatures where useful, SHA-256 checksum and successful extraction/load. A source archive alone is **not** an installable extension.
- Build/publish the ZIP as a GitHub Actions artifact and provide a download route with run ID, artifact retention, checksum and exact unpacked installation steps. If GitHub's artifact UI adds an outer archive layer, explain accurately. Do not claim an action ran unless it did.
- Add a dedicated CI workflow that performs clean locked install, lint, tests, fresh extension build, archive verification, browser test where runner permits, and artifact upload. Keep native extension verification distinct from HTTP fixtures.
- Do not commit `node_modules`, secrets, source maps containing secret data, gratuitous giant generated assets or unrelated changes. Preserve app license files and corresponding source availability.

## 7. Strict exclusions and acceptance

Excluded from this first foundation: payment/subscription gating, cloud upload, external API access, telemetry, new accounts, Chutey integration, Adobe/DocuSign compatibility claims, guaranteed legal enforceability of visual signatures, full cryptographic signing certificates unless separately proven, and a complete reimplementation of PDFCraft.

**Definition of done:**

- [ ] Gate 1: pinned upstream and honest unmodified baseline, license/audit and feature map.
- [ ] Gate 2: genuine offline unpacked MV3 app using upstream PDF engine and reproducible source build.
- [ ] Gate 3: real import/view/sign/export/reopen, and approved local tools verified with nontrivial PDFs.
- [ ] PDF page coordinates, rotation, byte/export fidelity and original-file safety are verified.
- [ ] Manifest/permissions/CSP/offline/worker/WASM claims are evidenced, not asserted.
- [ ] No online-site shortcut presented as a local tool.
- [ ] AGPL-3.0 obligations, provenance, notices and source access are correctly maintained.
- [ ] Architecture, data flows, feature tests, privacy and known limitations are genuinely documented.
- [ ] CI and a verified ZIP with manifest at install root are produced.
- [ ] Final outcome reports commit SHA, exact artifact path/run URL, checksum, executed test counts, failures/blockers and reproducible manual installation steps.
- [ ] Work remains on `sign-all-extension`; no merge to `main` or Web Store publication.

**Final directive:** Do not optimize for the appearance of a complete PDF suite. Preserve what the upstream already does well, make fewer critical workflows genuinely work end-to-end, and demonstrate that a person can install, use and verify Sign-All from the very first real extension build. If a required workflow cannot be demonstrated, label the build provisional and identify the precise engineering blocker.
