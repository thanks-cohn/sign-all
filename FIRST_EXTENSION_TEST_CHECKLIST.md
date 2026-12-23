# Sign-All — First Installed Extension Test Checklist

Owner-facing qualification for the first downloadable foundation and focused product candidate. Follow the tiers in [CODEX_BUILD_REQUEST.md](CODEX_BUILD_REQUEST.md). A = first usable offline foundation; B = polished viewer/editor/signer candidate; C (advanced tools, payments, OCR/Office conversions/certificates) is deferred. Keep this separate from Codex's automated acceptance report. Test with **synthetic or disposable PDFs**, never confidential documents or the only copy of a signed contract. Check a box only after observing the expected result. Record unavailable features as NOT OFFERED, not PASS.

## 1. Download and installation

- [ ] Record the artifact URL/run, build commit, version and SHA-256; compare the ZIP hash to Codex's published checksum.
- [ ] Extract the actual extension ZIP. If the download is an outer Actions ZIP, extract the inner `Sign-All-foundation-unpacked.zip` too. Confirm `manifest.json` is directly inside the selected extension directory.
- [ ] On Chrome/Chromium, open `chrome://extensions`, enable Developer mode, click **Load unpacked**, and select the directory containing `manifest.json`.
- [ ] Sign-All installs without manifest errors or unexpected permission warnings. Check Details/Errors; verify any actual permissions against the documented manifest.
- [ ] Pin Sign-All to the toolbar. Open an ordinary tab, then click Sign-All's extension action. A local `chrome-extension://` editor opens; the original tab stays intact.
- [ ] No developer server, terminal process, account sign-in, native companion or original PDFCraft website is required.

Linux example (adjust the filename if downloaded under another name):

```bash
sha256sum ~/Downloads/Sign-All-foundation-unpacked.zip
unzip ~/Downloads/Sign-All-foundation-unpacked.zip -d ~/Downloads/Sign-All-extension
find ~/Downloads/Sign-All-extension -name manifest.json
```

## 2. Core workflow — required for checkpoint A

Use a simple one-page PDF and a multi-page PDF with portrait and landscape/rotated pages and known selectable text. Keep originals unchanged.

- [ ] Open a local PDF using the file picker. Filename, page count and visible page content are correct.
- [ ] Drag/drop import if provided; PDF opens correctly. Page navigation, scrolling and zoom work.
- [ ] Create a drawn signature, place it on a page, move and resize it; controls feel predictable. No clipping or stray overlay.
- [ ] If offered, separately test typed and image-upload signatures, initials and date/text.
- [ ] Move the signature while zoomed, switch pages and change zoom; the signature remains on the intended page and location.
- [ ] If rotate, delete/cancel or undo/redo are offered, try them and verify the on-page result.
- [ ] Place different marks on two different pages, including a landscape or rotated page.
- [ ] Export/download a new PDF. No silent overwrite of the source; the original file remains unchanged.
- [ ] Open the exported file in Chrome's regular PDF viewer (or another independent PDF reader). The marks are embedded in the file, not just displayed by Sign-All; correct placement, page count, order, orientation, original text and visible content survive.
- [ ] Reopen the exported PDF in Sign-All, make a second edit and export again; the first marks and document contents remain.
- [ ] Close/reopen editor or create a second document. No marks, data or images unexpectedly leak between documents.

## 3. Offline and privacy — required

- [ ] Close the editor, disconnect the network, and start Sign-All again using the Chrome extension toolbar.
- [ ] Repeat local open → draw signature → place → export → independently reopen. Rendering fonts/workers and downloads work offline.
- [ ] No login request, external website, blank fonts, missing worker dialog or online-only dependency appears.
- [ ] Check DevTools Network and extension Errors if possible: no unexpected external requests; report URL/domain and error text, without including document data.
- [ ] If signature persistence is offered, it is explicit, and deleting saved signatures removes them from the app. New documents do not unexpectedly reuse a signature.
- [ ] No claim that a visual signature is a cryptographic certificate signature. No hidden upload or background document processing.

## 4. Focused viewer/editor/signer — required for product candidate B

A passing checkpoint A is useful even if B is still being developed. Run the following on a text PDF with a known word and an unrelated annotation/form field.

- [ ] Select and copy original embedded text, then search for the known word. Selection/search actually works, rather than only a raster preview. An image-only scan has an honest limitation.
- [ ] Page navigation, thumbnails/page numbers, zoom and fit controls are comfortable. The app has a coherent View/Edit/Sign workflow.
- [ ] Add positioned text and a highlight/annotation; move/resize/delete added content where supported and export. Independently reopen and verify their content or appearance and location.
- [ ] Draw and import a signature image, place each successfully and export. Typed signatures, dates, initials and other offered tools work as labeled.
- [ ] Confirm text overlays are not advertised as unrestricted editing of existing text; visual signatures are not described as verified digital signatures.

## 5. Additional targeted PDF tools — test only those offered

Create/download a separate output for each test. Inspect it independently, not merely via the editor preview.

- [ ] Merge two distinct PDFs: pages and their order match the expected output.
- [ ] Split/extract pages: output contains exactly the requested pages.
- [ ] Reorder/delete pages: output order and count are correct.
- [ ] Rotate page: correct final orientation, unaffected other pages.
- [ ] Fill an existing AcroForm field: saved value is visible and retained when reopened.
- [ ] Add ordinary text/image/annotation/watermark if offered: correct position and contents on export.
- [ ] Other compression, OCR, conversion or signing/verification features: test only when explicitly qualified and record independent evidence. Do not test with real private keys or sensitive documents during the first test.
- [ ] Unavailable features are hidden or clearly explained instead of appearing to work.

## 6. Reliability and usability

- [ ] Test a 10-page PDF and a larger synthetic PDF; no persistent freeze, lost edits or unexpected crash. Long work has clear progress or understandable feedback.
- [ ] Try a non-PDF or corrupted PDF: clear error, recover by opening a valid PDF.
- [ ] Try a disposable password-protected or pre-signed PDF; clear safe handling/refusal. No silent removal or invalidation of an existing signature or protection.
- [ ] Try canceling the file picker and canceling an export; current document is preserved.
- [ ] Try replacing a document with unsaved changes; warning or clear documented behavior.
- [ ] Resize Chrome to a smaller window and try browser zoom (e.g. 80%, 100%, 125%, 150%): controls remain reachable, page/signature layout does not break.
- [ ] Close and reopen the app several times. Normal operations do not generate new uncaught errors.
- [ ] About/Transparency identifies the actual upstream projects, licenses and source, with documented privacy and limitations.

## 7. Inherited-risk regression checks (required for affected workflow)

Use the supplied or generated **synthetic** fixtures, not live confidential contracts.

- [ ] A document already has a filled/editable form and unrelated annotations. Add a signature and export; independently reopen, check field value and interactivity and unrelated annotations are unchanged. No blanket flattening or locking.
- [ ] Use a four-page PDF with 0°, 90°, 180° and 270° rotation, mixed page dimensions and at least one nonzero crop-box origin. Place distinct marks at known corners/locations at different zooms and then export. Check placement and orientation in the independent reader.
- [ ] On a synthetic pre-signed or unsupported encrypted/restricted PDF, editor refuses mutations clearly instead of saving changes that silently invalidate protections. If view-only operation is supported, original stays unchanged.
- [ ] Quickly switch pages and zoom, import a new PDF, then place marks. Old images/signatures/rendering must not appear on the new page/document. Open two editor tabs and verify isolation.
- [ ] If page operations are enabled, try adding a pending signature then reordering/deleting pages; the app safely commits/remaps or asks to cancel, never shifts a mark to the wrong page. Reopen output.
- [ ] Save a signature only if explicitly opted in; verify Clear/Delete removes both original and processed saved signatures, including across restart. Without opting in, close/reopen and confirm no remembered signature.
- [ ] On an offline fresh launch, verify no worker errors or fallback requiring remote assets. Developer Tools/extension errors are clear; no unexpected external calls (IP lookup, CDN, support, update or telemetry).
- [ ] About/feature labels match the actual installed package, including explicit exclusions (no payments, cloud service or unverified advanced tools).

## 8. Owner verdict

**A QUALIFIED FOUNDATION:** installation, core signing/export/reopen, offline use and required integrity regressions pass. **B PRODUCT CANDIDATE:** A passes plus the minimum B viewer/edit/sign checks; list exactly which optional page/form tools passed. **PROVISIONAL / BLOCKED:** any mandatory A check fails or is unavailable. An optional feature that fails must be disabled or corrected before advertising it. Record observed results, not assumptions.

Record:
- Build/version/commit and ZIP SHA-256:
- Browser version, OS and display size:
- Mandatory tests: PASS / FAIL / BLOCKED
- Additional features: PASS / FAIL / NOT OFFERED / NOT TESTED
- Unexpected requests, errors or crashes:
- Repro steps and synthetic fixture name:
- Screenshots or console excerpt (sanitize sensitive data):
- Overall: B PRODUCT CANDIDATE / A QUALIFIED FOUNDATION / PROVISIONAL / BLOCKED / REJECTED

Do not treat this checklist as completed just because it exists. Codex may produce separate automated evidence, but the owner should mark these manual observations after using the actual downloaded build.
