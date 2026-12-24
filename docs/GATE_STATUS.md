# Sign-All — Gate status and last known good builds

This ledger is the live GitHub handoff for [CODEX_BUILD_REQUEST.md](../CODEX_BUILD_REQUEST.md). Initialize from the current actual branch head. Do not mark a gate passed without the required evidence. Each gate must have its own source commit and immediate push to `origin/sign-all-extension`, with per-gate artifact/CI details when available. Continue to the next gate without waiting for the owner when the gate passes. Do not modify the reference branches or main.

| Gate | Scope | Status | Verified source commit | CI / installed ZIP / checksum |
| --- | --- | --- | --- | --- |
| 0 | Preflight / source and architecture | PASS | 6341642 | — |
| 1 | Open and read | PASS | 8d7d9c6 | [artifact](https://github.com/thanks-cohn/sign-all/actions/runs/51455830695/artifacts/17713008792) |
| 2 | Edit | PASS | 22d2543 | [ZIP](https://github.com/thanks-cohn/sign-all/actions/runs/51456854933/artifacts/17713504668) |
| 3 | Sign (A foundation) | PASS | 89fcac0 | [ZIP](https://github.com/thanks-cohn/sign-all/actions/runs/51457307049/artifacts/17713254580) |
| 4 | Page tools | PASS | e03a5f6 | [ZIP](https://github.com/thanks-cohn/sign-all/actions/runs/51457796552/artifacts/17713759991) |
| 5 | Forms | PASS | 28f0b9a | [ZIP](https://github.com/thanks-cohn/sign-all/actions/runs/51458365640/artifacts/17715204646) |
| 6 | Integrated B product candidate | PASS | e48b3aa | [ZIP](https://github.com/thanks-cohn/sign-all/actions/runs/51459023564/artifacts/17715387904) |

**Last qualified gate:** 6.
**Last known-good installed package:** e48b3aa, see table.
**Next:** Owner manual checklist. No release.

Use PASS only for completed required gate checks; use IN PROGRESS, FAILED, BLOCKED or NOT TESTED as appropriate. A local-only success must be explicitly distinguished from remote CI and installed-extension evidence. Gate 0 has no package; for Gates 1–6 retain distinct artifact run references and hashes without overwriting prior passing packages. Report any push, artifact-upload or CI limitation honestly.

## Gate history

Append an entry for each gate attempt and every requalification. Keep earlier failures and historical results intact; update the table to reflect latest verified status. A gate's qualification commit cannot contain its own future SHA: record the source commit used for the build and verification; a follow-up evidence commit (if needed) may add the actual CI URL/hash without relabeling the built SHA. Push it promptly too. No release or tag is required.

Template:

### Gate <number> — <scope>

- Status / date:
- Previous qualified gate and source commit:
- Source commit tested and remote push confirmed:
- Exact tests, fixtures, browser and environment:
- Counts: passed / failed / skipped / blocked / not run:
- Baseline vs new issues:
- ZIP name, size, SHA-256 and direct artifact/run URL:
- Native toolbar and extracted package evidence:
- Network/CSP/dependency/codec and performance evidence:
- Limitations / remaining risks:
- Next gate or concrete repair:
- Owner manual checks: not tested until owner reports observations.

If interrupted or blocked, push a safe report/checkpoint to the development branch before stopping when possible, preserving the earlier qualified build. Never label a later gate passed before earlier required gates pass. See [owner test checklist](../FIRST_EXTENSION_TEST_CHECKLIST.md).
## Gate 0 — preflight
From c3e3a11. See BASELINE, UPSTREAM and ARCHITECTURE for scope and test plan. In reader/ npm ci --omit=optional --ignore-scripts and npm audit --omit=optional passed, python fixtures.py (PyMuPDF 1.26.6) passed 3/3 round trips, generated corrupt input. Full site suite unrun. No ZIP yet.

## Gate 1 — provisional attempt after 4bb77a5
reader/ python fixtures.py && python build.py && python test.py --component: one component suite passed, 1/10/100 pages, selection, navigation, search, zoom, malformed recovery, six image pages and Greek. SHA256 2bce2012cbc56da5fd6a359d998853c8c376a3ed4534269b99bd07042ee15550. Local managed Chromium 156 denied unpacked loading; separate Playwright browser download HTTP 403. Native qualification pending CI. Do not advance.

ec832a4 [CI 51455469119](https://github.com/thanks-cohn/sign-all/actions/runs/51455469119) setup failed, native test and upload skipped. Split setup for diagnosis. No runtime changes.

a54fb82 [CI 51455681581](https://github.com/thanks-cohn/sign-all/actions/runs/51455681581) npm audit, lint and Python dependencies passed. Playwright browser install exited 1 before test. Switch to Chrome for Testing via setup-chrome. Locally git archive HEAD reader LICENSE reproduced identical ZIP and component suite passed again.

## Gate 1 — installed reader
8d7d9c62ab4a5c3d49209900492d3a99ad2c4a22 [run](https://github.com/thanks-cohn/sign-all/actions/runs/51455830695) PASS, one native suite, no skipped steps. Same v0.1.0 payload as ec832a4, local ZIP hash above. Fresh Xvfb Chrome for Testing, actual toolbar menu, original retained, offline chooser, 1/10/100, thumbnails, search and text selection, zoom, error recovery, six codecs/colors, Greek and real worker. Owner checks pending. Follow-up tightens clipboard and diagnostic assertions with unchanged package.

cb5ec11 [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51456056382) failed to locate toolbar menu before exercise. Same payload. Retain 8d7d9c6, retry with native Escape and cropped sparse OCR. Enhanced clipboard/CSP component checks passed.

9e720b0 [installed regression passed](https://github.com/thanks-cohn/sign-all/actions/runs/51456334514), including paste verification and console checks. [Reader ZIP](https://github.com/thanks-cohn/sign-all/actions/runs/51456334514/artifacts/17714776322).

## Gate 2 — local suite passed, native pending
Same commands plus fields.pdf and mark.png. Fixed triple-click highlight selection after initial failure. One local suite passed including two exports independently reopened with PyMuPDF, green image placement at four rotations with crop offset, field, annotation and text preservation. 0.2.0 local 4795561/2435275 bytes, SHA256 6e92f9e276f11746ea8cbee9099b088962d5efeed43acd502375548e2aca2833.

016dec6 [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51456633630) installed reader passed, upload test raced prior text selection. Wait for mark count increment before drag. Added 12 passing transform units via node geometry.mjs. Last good 9e720b0.

Gate 2 PASS at 22d2543 [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51456854933), one installed suite and 12 transforms passed, artifact 17713504668. Reader regression and both independent reopens passed. Same payload as 016dec6.

## Gate 3 — installed checks requested
0.3.0 4799683/2437054 bytes SHA256 76ccea27e5282db0efa541c7821c85039671a04790c3b27e8620854d68388e1d. Same local suite passed, including five signature/date appearance pages, rotation, deletion and persistence. Added test-only pyHanko 0.31.0. pdfsig on synthetic signed.pdf reported valid signature, unknown self-signed issuer. Actual signed and password-protected inputs refused, unsigned field distinguished. Last good 22d2543.

925ff3b follow-up [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51457065424) toolbar locator matched Chrome profile Sign in instead of Sign-All and navigation assertion failed. No app execution. Narrow to hyphenated extension name and scan extra positions. Prior 22d2543 installed result retained.

Gate 3 PASS at 89fcac0 [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51457307049), one installed suite and 12 transforms passed, artifact 17713254580. A qualified foundation. All edit and sign checks passed offline. Owner tests pending.

## Gate 4 — native requested
0.4.0 4804424/2438918 bytes SHA256 ba8d34e7987401644c95330b1fbf853733fc39fb10a0f40ecfb47b49495acd91. python build.py and test.py --component passed, including all prior checks and independent rotate, move, delete, extract, append, both split downloads, marked page identity, pending and form refusals. Last good 89fcac0.

Gate 4 PASS at e03a5f6 [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51457796552), one installed suite and 12 transforms passed, artifact 17713759991. All page outputs independently opened and Gates 1–3 regressed.

## Gate 5 — native requested
0.5.0 4807824/2440268 bytes SHA256 b2b7090c63a1d3e8d11d271eb55e3f4c2a0146438aa3ee77834408c7a1600896. Component suite passed. registration.pdf (ReportLab 4.4.9) independently reopened with all five widget appearances changed, expected values, annotation, editable and resaved text field. xfa.pdf blocked. Prior checkpoint e03a5f6.

Gate 5 PASS at 28f0b9a [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51458365640), one installed suite and 12 transforms passed, artifact 17715204646. Gates 1–4 and all form checks passed, owner manual checks pending.

## Gate 6 — integrated CI requested
0.6.0, 4809560/2441094 bytes, local SHA256 a68c46969962f5a4a39f86ca504caa922df8bb4233f0a9ceffb6a9d61a9c0851. python build.py, node geometry.mjs and python test.py --component passed, 10/10 end-to-end cycles. See TESTING and BASELINE for metrics and six upstream failures. Last qualified 28f0b9a.

## Gate 6 PASS — B PRODUCT CANDIDATE
e48b3aa4cd0f5cf97d5f9318c88b4aacc2ca1b5e [installed CI](https://github.com/thanks-cohn/sign-all/actions/runs/51459023564) [artifact](https://github.com/thanks-cohn/sign-all/actions/runs/51459023564/artifacts/17715387904). All workflow steps passed. Inner ZIP checksum matches clean local archive above. One integrated installed suite, 12 coordinate cases and 10/10 signing cycles. No skipped extension checks. Upstream-only failures documented separately. Manual owner checks pending. No release.

## Permanent v0.6.0 handoff

Use the [repository ZIP](../Sign-All-foundation-unpacked.zip) and [six permanent gate archives](../artifacts/gates/README.md) for downloads. Historical CI links above document qualification. All six locked builds reproduced the recorded hashes. The root ZIP matches the Gate 6 ZIP byte for byte. No extension code changed.

## Campaign I · Gate 6.5 baseline request
Clean start df56d343cf6a7cd9db1bf978baa9bf19890f4f4c descends from d4779714140b413591115e1dce481f7519cfa7fc. Golden source ac3f892564ad1ead9b1c0430fa703ffc2d66f883, qualified e48b3aa4cd0f5cf97d5f9318c88b4aacc2ca1b5e. All seven archive paths passed sha256sum -c. See prior TESTING, KNOWN_ISSUES and BASELINE for historical timings, limitations and six unrelated upstream failures. Native rerun pending. No campaign promotion.

ac951b8 [golden installed rerun](https://github.com/thanks-cohn/sign-all/actions/runs/51566204043) passed. Node 24.22.3 Python 3.12.14 isolated git archive ac3f892 reader LICENSE, npm ci --omit=optional --ignore-scripts, python fixtures.py, python build.py, cmp golden, node geometry.mjs (12 passed), python test.py --component (10 repeat cycles, diagnostic only). Installed 10-cycle median/max ms open 159/380, navigation 138/151, export 184.5/195. Heap 8.95–11.72 MB, no long tasks. Prior CI median/max 142/154, 144.5/147, 199/302. Before feature changes freeze review thresholds for comparable installed 10-cycle runs: 2x slower historical medians or maxima (p95 nearest rank N=10 is maximum), heap peak 24 MB or monotonic growth over 10 samples, main thread task over 250 ms, compressed 5 MiB. Investigate any breach, no automatic promotion. Separate crypto timings.

6.5 proof from reader/campaign: npm ci --omit=optional --ignore-scripts, python proof.py after fixtures. LibPDF 0.5.4, PKI.js 3.4.3, ASN1js 3.1.0, no additional runtime code shipped yet. Node RSS 64.5/66.6 MB, output 31738/56929 bytes. First signature intact at original and extended revisions, second entire file. pyHanko 0.31.0 with explicit fixture leaf pins and Poppler pdfsig 25.03 -nocert independently accepted all three intact checks and rejected both changed digests. Browser compatibility pending. Policy: no anchors by default, embedded identity untrusted, no revocation or TSA presumption, ambiguous structures indeterminate. New 0.6.5 build candidate 2441094 bytes SHA256 7ea0807c7104de2a6919ed9f6e9fdd920bd5c0a1961753b9506c201d6492e7c6. Gate remains provisional.

4c3c2df [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51566611679): build, baseline and installed passed. Crypto job failed after pyHanko rejected changed.pdf because runner pdfsig returns 1 for invalid signatures. Retain exact invalid verdict assertions for both signatures and allow 0/1 only on the negative subprocess. Installed Chrome 159.0.8154.112, median open 403 ms breached 318 ms review threshold even though only manifest version changed. Reruns required. No gate promotion.

## Gate 7 · read-only candidate
0.7.0 b64e07c5d2718a536d6f2af2ddfe3ea967ec6e5679ec1d42949bf3409b1dcd20, 2716213 bytes. Node checks.mjs on proof.py output passed six cases. Component report downloads matched signed and unsigned fixture SHA256. No chain trust, revocation or timestamps claimed. Later revisions reported separately without permission classification. Only detached SHA-256 profiles. Coverage of ambiguous layouts pending external review.

d015574 [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51567023631) proof corrections passed. Gate 8 0.8.0 local e71d4e2a6323deaf971084578f499ca1bb783cb36c150af3f1df82c6bfe817fd 2719487 bytes. reader/campaign python proof.py passed P12 and encrypted PKCS#8 PEM, wrong-password and truncated-input pairs. Component unlock and manual lock passed. RSA 2048–4096, signing KeyUsage required. Local self-issued RSA 3072 session only. Lock on hide/pagehide/document switch or three-minute deadline. No hardware guarantee or secure browser erasure. Installed result pending.

Gate 7 d015574 all four jobs passed, installed median open 407.5 ms over threshold, provisional. Gate 8 7470302 [run](https://github.com/thanks-cohn/sign-all/actions/runs/51567323951) build and proof passed, installed pending.

## Gate 9 · provisional
0.9.0 e8dd61a4c5b8532c225e28ba2c501da1258aece93f0ba8bc7b4ca2d943f488ac 2720937 bytes. Synthetic component sign/verify/retry passed after moving synchronous pyHanko out of Playwright's event loop. Exact output 24f43ae75045fc6692ec89e79245b18dd1d92b6fd8967a961177f0b88aa25ad7 passed pyHanko and pdfsig. Separate invisible detached signature transaction. Commit any visible mark first. PAdES B-B is a target only. No authentication claim.

7470302 all four jobs passed. Gate 9 e632bf9 [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51567609583) build and proof passed, native pending.

## Gate 10 · bounded co-signing candidate
0.10.0 f4488e08cb9076b7701dacb1d7be606d3e138f58edcd83902bb9ffe7575bea14 2721146 bytes. Only append to an exact tab-prepared digest with a distinct signer, maximum four. No external signed mutations. Reject Lock, FieldMDP and seed restrictions. Local component downloads passed both independent validators, earlier prefix equality and field preservation. Signed output 989bcb8c4e39db75de142b424e510cdbe4fa1a7b9da717a883901e9c781c83c6. External policy semantics still unsupported.

Gate 9 e632bf9 all four jobs passed. Gate 10 6cc2b52 [run](https://github.com/thanks-cohn/sign-all/actions/runs/51567765106) requested.

## Gate 11 · unchanged Gate 10 runtime
reader/campaign python interop.py passed four synthetic samples (four intact signature checks, two invalid per engine). Exact files and hashes in docs/trust-center/samples. Acrobat review pending. Separate independence of signer identity, time and integrity per ACROBAT.md.

79a5eac Gate 11 [run](https://github.com/thanks-cohn/sign-all/actions/runs/51567941154) all five jobs passed. Open median 271 ms vs matching baseline 267.5. Earlier slow median also observed in version-only candidate. Keep performance investigation open.

## Gate 12 · offline evidence candidate
0.12.0 e7535b5f287dab5c7878f243c2d3a6380b0cf15d26bfd244d2e9ae7526ca79bf 2722377 bytes. reader/campaign python policy.py passed controlled 2026-12-24 12:05 UTC independent issuer, fresh/revoked/stale/missing CRL, different root, expired and future dates, pyHanko synthetic RFC3161 and PKI.js path/imprint comparison. Explicit one-check DER issuer only. No institutional enrollment, OCSP, live requests, timestamp issuance in product, archival profile or Trusted Sign promotion. Identity remains unverified.

Gate 10 6cc2b52 all four CI jobs passed. Gate 12 79f9ec0 [run](https://github.com/thanks-cohn/sign-all/actions/runs/51568236221) installed/crypto/interoperability and build passed.

## Gate 13 · seeded matrix request
Runtime frozen at 79f9ec0. Nine independent seeds with 112 mixed installed cycles each requested, 50 independent offline timestamp/CRL/date challenge sets and 50 synthetic credential pairs. See reader/endurance.py and campaign/volume.py. Component diagnostics are not counted.

Preflight component tab switch retained Lock / Identity in headless Chromium. Explicitly focus the second tab and additionally lock an active worker on window blur. Supersede the proposed freeze with 0.13.0 SHA256 02f95d733453734e4b1f9786f5e7a26292911ed03b652f2e690bdf69081295cf (2722386 bytes). Repeat all checks against these bytes.

2ba16da [matrix](https://github.com/thanks-cohn/sign-all/actions/runs/51568681439) failed the existing tab-lock assertion at reader/endurance.py:163, including seed 1229 cycle 5. Do not use 0.13.0. Add tab activation revocation and a same-origin lock-only signal on editor startup, no credentials transferred. Fresh matrix and same-path persistent profile checks requested on 0.13.1 de5fe982fba98fd4a0119615a6574fa46e15a47f9273fc1beeaf81e9b206e18f (2722632 bytes).

9aa299c [run 51569051170](https://github.com/thanks-cohn/sign-all/actions/runs/51569051170) all 19 jobs passed, nine installed sessions of 112 cycles, 25 synthetic profile upgrades and 50 restarts. Separate controlled proof and interoperability jobs passed. No institutional qualification. External audit pending.

## Gate 14 · institutional evaluation
0.14.0 71ef4ecbbfbf1d940e21233578b3d1ffbdcdbd3af7b91aa46cce24d275611836 2723013 bytes. About provenance, focus and visible staged checksum added. Two-signature component smoke independently verified. Local loopback responder.py passed 50 DER OCSP comparisons, 50 connection closures and consent refusal. Test harness only, no extension network support. See trust-center/TEXAS.md for dated professional gaps. Gate 15 must rerun full matrix on these bytes.

## Gate 15 · immutable engineering trial requested
Gate 14 8438be6 [CI](https://github.com/thanks-cohn/sign-all/actions/runs/51569678800) build passed, remaining checks in progress at request time. No runtime change. Verify 71ef4ecbbfbf1d940e21233578b3d1ffbdcdbd3af7b91aa46cce24d275611836 across installation, endurance, upgrade and build. Independent package audit passed locally for 228 files. Qualification withheld pending coverage and external work detailed in the handoff.

## Handoff snapshot
Gate 14 finished with five passes and two skips. [Gate 15](https://github.com/thanks-cohn/sign-all/actions/runs/51569841828) source 85d4dea45efb5ce0132cb0b92b22047243e3d88e passed all 20 jobs including the aggregate check on 1,008 cycles across nine seeds. Qualification remains withheld. See [regression evidence](REGRESSION_REPORT.md) and [remaining work](CAMPAIGN_I_HANDOFF.md).
