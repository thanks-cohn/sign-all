# Sign-All — First Installed Extension Test Checklist

Owner-facing qualification for the first downloadable foundation. Keep this separate from Codex's automated acceptance report. Test with **synthetic or disposable PDFs**, never confidential documents or the only copy of a signed contract. Check a box only after observing the expected result. Record unavailable features as NOT OFFERED, not PASS.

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

## 2. Core workflow — required for first acceptance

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

## 4. Additional PDF tools — test only those offered

Create/download a separate output for each test. Inspect it independently, not merely via the editor preview.

- [ ] Merge two distinct PDFs: pages and their order match the expected output.
- [ ] Split/extract pages: output contains exactly the requested pages.
- [ ] Reorder/delete pages: output order and count are correct.
- [ ] Rotate page: correct final orientation, unaffected other pages.
- [ ] Fill an existing AcroForm field: saved value is visible and retained when reopened.
- [ ] Add ordinary text/image/annotation/watermark if offered: correct position and contents on export.
- [ ] Other compression, OCR, conversion or signing/verification features: test only when explicitly qualified and record independent evidence. Do not test with real private keys or sensitive documents during the first test.
- [ ] Unavailable features are hidden or clearly explained instead of appearing to work.

## 5. Reliability and usability

- [ ] Test a 10-page PDF and a larger synthetic PDF; no persistent freeze, lost edits or unexpected crash. Long work has clear progress or understandable feedback.
- [ ] Try a non-PDF or corrupted PDF: clear error, recover by opening a valid PDF.
- [ ] Try a disposable password-protected or pre-signed PDF; clear safe handling/refusal. No silent removal or invalidation of an existing signature or protection.
- [ ] Try canceling the file picker and canceling an export; current document is preserved.
- [ ] Try replacing a document with unsaved changes; warning or clear documented behavior.
- [ ] Resize Chrome to a smaller window and try browser zoom (e.g. 80%, 100%, 125%, 150%): controls remain reachable, page/signature layout does not break.
- [ ] Close and reopen the app several times. Normal operations do not generate new uncaught errors.
- [ ] About/Transparency identifies the actual upstream projects, licenses and source, with documented privacy and limitations.

## 6. Owner verdict

**Accept the first foundation** only if installation, core signing/export/reopen, offline use and basic document safety all pass. A failed mandatory item means the build is provisional. Additional feature failures should be recorded and corrected or the features disabled before claiming them as supported.

Record:
- Build/version/commit and ZIP SHA-256:
- Browser version, OS and display size:
- Mandatory tests: PASS / FAIL / BLOCKED
- Additional features: PASS / FAIL / NOT OFFERED / NOT TESTED
- Unexpected requests, errors or crashes:
- Repro steps and synthetic fixture name:
- Screenshots or console excerpt (sanitize sensitive data):
- Overall: ACCEPTED FOUNDATION / PROVISIONAL / REJECTED

Do not treat this checklist as completed just because it exists. Codex may produce separate automated evidence, but the owner should mark these manual observations after using the actual downloaded build.
