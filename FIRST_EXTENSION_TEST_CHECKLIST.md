# Sign-All — First Installed Extension Test Checklist

Follow the sequential gates in [CODEX_BUILD_REQUEST.md](CODEX_BUILD_REQUEST.md) and see [the gate progress ledger](docs/GATE_STATUS.md). Use each installed gate artifact in order. Codex's automated evidence is separate from these owner observations. Check a box only after actually observing a pass; FAIL / BLOCKED / NOT TESTED are distinct. Early reader/editor builds are useful, but not the complete product. Use only **synthetic or disposable PDFs**, never confidential documents, real private keys or the only copy of a contract.

## Gate 0 — verify preflight and GitHub progress

- [ ] Check recorded exact PDFCraft and SignPDF baseline commits, selected technical architecture, license/security inventory and synthetic fixtures.
- [ ] Confirm the development branch has a distinct preflight commit and that the gate ledger records actual baseline/build/test outcomes, not assumed passes. No runnable ZIP expected at Gate 0.

## Common installation and repeat checks — starting at Gate 1, repeat for each new gate

- [ ] Verify the artifact belongs to the stated gate, source commit, CI run, version and SHA-256. The previous passed artifact is still identifiable.
- [ ] Extract the actual extension ZIP (if GitHub supplies an outer ZIP, extract its inner `Sign-All-foundation-unpacked.zip` too); `manifest.json` is at the selected directory root.
- [ ] Go to `chrome://extensions`, enable Developer mode, click **Load unpacked** and select the directory containing `manifest.json`. Use a fresh directory/profile as appropriate to avoid loading a stale build.
- [ ] No manifest errors, unexpected permission warnings or unexplained extension errors. Verify the actual permissions against documentation.
- [ ] Pin Sign-All. On an ordinary tab, click its action. Local `chrome-extension://` editor opens while the original tab stays intact.
- [ ] No native companion, terminal server, account, original PDFCraft website or external asset service needed.
- [ ] From fresh launch with network disconnected, the current gate's introduced functionality and earlier smoke workflows still work. Inspect network/errors if available; no unexpected external requests (including CDN, fonts, IP lookup, update, support or telemetry). Do not change administrator policies or browser security settings.
- [ ] The actual package and source provenance, licenses, limitations, privacy and permission details are available in About/Transparency.
- [ ] This gate's distinct source commit has been pushed to `sign-all-extension`; compare with the ledger, CI/artifact status and checksum. If Codex could not push or CI was blocked, do not assume remote qualification.

Linux example (adjust path and filenames per actual downloaded gate):

```bash
sha256sum ~/Downloads/Sign-All-foundation-unpacked.zip
unzip ~/Downloads/Sign-All-foundation-unpacked.zip -d ~/Downloads/Sign-All-extension
find ~/Downloads/Sign-All-extension -name manifest.json
```

## Gate 1 — Open and Read

Use single-page and multipage text PDFs, mixed portrait/landscape/rotated pages, and scanned/color/font fixtures.

- [ ] Open local PDF; filename, count and visible contents correct. Drag/drop if provided.
- [ ] Navigate previous/next, direct page jump, thumbnails/page numbers, scroll, keyboard, zoom and fit page/width.
- [ ] Select/copy original embedded text, search a known word and navigate multiple matches. Scans honestly lack searchable text without OCR.
- [ ] Compare representative PDF images, text/local and non-Latin fonts, JPEG 2000/JPX, JBIG2 scans and CMYK/ICC color with a known-good independent viewer; no omitted images, blank/misleading rendering or silent decoder failures. Required fixtures work offline.
- [ ] Review package/runtime dependency and no-WASM evidence; no unapproved WASM execution or WASM-specific CSP. Workers and local font/decoder assets resolve.
- [ ] Corrupt/non-PDF input produces clear error and allows recovery. Cancel import preserves current document.
- [ ] Open 10-page and 100-page synthetic documents; controls remain responsive and memory/time limits are safe and documented. Zoom/page switching does not leave stale images.
- [ ] Resize window and try Chrome zoom (80%, 100%, 125%, 150%); essential controls remain reachable.
- [ ] Reader-only gate has no misleading edit or signing controls. Original PDF is unchanged.

**Pass condition:** actually installed, offline, usable PDF reader. A viewer-only ZIP is a qualified Gate 1 checkpoint, not a completed Sign-All.

## Gate 2 — Edit

Repeat Gate 1 smoke before proceeding. Use a text PDF with existing unrelated annotations and editable form fields.

- [ ] Add positioned text and an image; move/resize/delete applicable additions.
- [ ] Highlight actual selected text and add freehand ink annotation. Move/remove applicable pending marks, undo/cancel pending edits.
- [ ] Export a new PDF and independently reopen it. Verify added text/images, highlight and ink at intended positions, original text still selectable, existing annotations and form fields intact and editable.
- [ ] On 0°, 90°, 180°, 270° rotations with mixed sizes and at least one nonzero crop-box origin, add distinct marks at intended positions across zoom changes; export and inspect the resulting positions.
- [ ] Reopen saved output, make a second edit, export again; first marks remain.
- [ ] Original PDF hash/bytes unchanged. Cancel export and file picker, recover after invalid input; do not lose current document.
- [ ] Try replacing a document with unsaved edits; clear warning or documented safe behavior. Pending edits can be canceled.
- [ ] Rapidly switch pages, zoom, open a new file, and place a mark; no stale document/render/marks. Two editor tabs stay isolated.
- [ ] Unsupported encrypted/restricted or digitally signed PDF refuses unsafe mutations; no silent invalidation of protection. No claim that an overlay edits existing text or provides redaction.
- [ ] Repeat editing/export/reopen offline. Gate 1 remains usable.

**Pass condition:** reader plus a meaningful editor that saves genuine PDF edits; still not full Sign-All.

## Gate 3 — Sign (A foundation qualifies only here)

Repeat earlier reader/editor smoke.

- [ ] Draw a signature; move/resize it without clipping or unintended changes.
- [ ] Type a signature and import an image signature; add initials and date. All three inputs are required.
- [ ] Place different marks on multiple pages, including landscape/rotated/cropped pages; resize, rotate and remove pending marks, undo/cancel.
- [ ] Place at known corners/positions on 0°, 90°, 180°, 270° pages with mixed sizes and nonzero crop/media origin; switch pages/zoom and confirm placement after export.
- [ ] Export new PDF; independently reopen. All marks really embedded, original text/images, page count/order/orientation and unrelated annotations remain.
- [ ] Sign a fixture with filled/editable AcroForm fields and unrelated annotations; check field values and interactivity, annotation content/flags and positions remain. No blanket flattening/locking.
- [ ] Preexisting cryptographically signed or unsupported encrypted/restricted PDFs cannot be silently mutated; unsigned signature fields are not confused with a document already signed.
- [ ] Reopen output, make a second edit, export and confirm previous content.
- [ ] Default session-only signature handling: close/reopen no remembered signature. If explicit persistence offered, confirm opt-in, deletion/clear of originals and variants, no unexpected placement on a new file.
- [ ] No claim of certificate-backed verification for a visual signature. No hidden upload. Original untouched.
- [ ] Repeat entire open → draw/type/import → place → export → independently reopen offline; previous viewer and editing paths remain good.

**Pass condition:** Gates 1–3 all verified: A QUALIFIED FOUNDATION. Preserve the GitHub artifact as page/form work continues.

## Gate 4 — Page management

Repeat earlier smoke. Use disposable ordinary text and scanned PDFs. Create a separate output for every operation.

- [ ] Merge two distinct PDFs; resulting pages and order correct, text/images retained.
- [ ] Split PDF and extract chosen pages; exact requested outputs, correct counts and content.
- [ ] Reorder and delete pages; output order/count correct.
- [ ] Rotate pages; final orientation correct, unaffected pages unchanged.
- [ ] Try sign/edit then reorder or delete before export; pending marks are applied/remapped correctly or the app asks to commit/cancel. No misplaced signatures, lost pending content or stale state.
- [ ] Unsupported complex forms/structures, signed/encrypted/rights-restricted cases are refused or clearly handled safely; no silent loss of fields or annotations.
- [ ] Independently inspect every output and repeat page tools offline; previous gates regressions pass.

## Gate 5 — Common forms

Repeat earlier smoke.

- [ ] Fill text, checkbox, radio selection and dropdown on an existing supported AcroForm.
- [ ] Save a copy and independently reopen; values and appearance correct, fields still editable, unrelated fields/annotations preserved.
- [ ] Repeat form edit on a PDF that also contains visual marks; verify both in exported output, no unintended flattening or protection changes.
- [ ] XFA and other unsupported types have clear limitations; refuse unsafe mutation. No promise of unsupported form processing or cryptographic verification.
- [ ] Form fill works offline. All prior gates remain available and functional.

## Gate 6 — Integrated product, stability and package handoff

- [ ] Every required operation in Gates 1–5 remains present in this final extracted ZIP; no deletion of core features to claim success.
- [ ] Full open/read/edit/sign/pages/forms workflows work offline from cold launch, including codec/font fixtures; no missing assets/worker errors or unauthorized network/WASM. Review measured runtime/dependency report and compressed/uncompressed ZIP size.
- [ ] Ten repeated open → sign → export → independently reopen flows including close/reopen, separate tabs and varied fixtures; no progressively degraded behavior, lost data or unexpected crash. Note actual timings, environment, sizes and errors rather than inventing benchmarks.
- [ ] Larger documents (10/100 pages), rapid zoom/navigation, errors, cancellation, and safe recovery behave reliably with documented resource limits; appropriate progress feedback, no persistent freeze.
- [ ] Smaller windows and browser zoom levels behave consistently with accessible controls; UI/labels honest, warnings understandable.
- [ ] Deferred features (OCR, Office conversion, advanced compression, full text replacement, true redaction, certificate signing, remote/cloud, paid licensing) are not presented as working tools.
- [ ] Final package fresh extraction test, source SHA, artifact URL/CI result, checksum, exact reproducible build and installation instructions, licenses, source and known limitations match ledger. Earlier qualified gate artifacts remain identifiable.
- [ ] No unexpected changes to main/baselines, external site, Chrome Web Store or production releases. Confirm only the dedicated branch is the work target.

**Pass condition:** B PRODUCT CANDIDATE only when all earlier gates and integrated qualification pass. A failing required B feature is not optional; record the affected gate, keep the last qualified checkpoint, and repair before calling the product complete.

## Record results per gate

- Gate ID and candidate status:
- Source commit, ZIP SHA-256, CI run/artifact URL:
- Browser version, OS, viewport, fixture names:
- Test counts: PASS / FAIL / BLOCKED / NOT TESTED:
- Unanticipated requests, errors or crashes (no private data):
- Reproduction steps and screenshots/console excerpt:
- Last qualified gate + commit/artifact; unresolved next gate and repair:

Owner verdict: **GATE 1 QUALIFIED / GATE 2 QUALIFIED / A QUALIFIED FOUNDATION (Gate 3 or later) / B PRODUCT CANDIDATE (Gate 6) / PROVISIONAL / BLOCKED / REJECTED**. A completed checklist is evidence of observations, not an automatic endorsement just because the file exists.
