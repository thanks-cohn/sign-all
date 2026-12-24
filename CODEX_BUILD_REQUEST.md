# Certified! — Campaign I: Cryptographic Trust and Institutional Readiness

**Canonical execution request — 2026-12-24**
- Repository: `thanks-cohn/sign-all`
- **Exclusive implementation branch: `certified-cryptographic-trust`**
- Parent: `sign-all-extension` at `d4779714140b413591115e1dce481f7519cfa7fc` (archived v0.6.0 handoff).
- Original qualified Gate 6 source: `e48b3aa4cd0f5cf97d5f9318c88b4aacc2ca1b5e`; matching final artifact source: `ac3f892564ad1ead9b1c0430fa703ffc2d66f883`.
- Golden ZIP: `artifacts/gates/Sign-All-gate-06-candidate.zip`, identical to `Sign-All-foundation-unpacked.zip`; SHA-256 `a68c46969962f5a4a39f86ca504caa922df8bb4233f0a9ceffb6a9d61a9c0851`.

## 0. Exclusive owner mandate

When the owner launches Codex for this campaign, implement **this request only**. This file supersedes the inherited Sign-All build request on this branch. Older README instructions, historical gate-ledger instructions, reference project roadmaps, pending issues and unrelated repository proposals are reference material, not additional assignments or permission to work on other branches. Retain their historical evidence intact. Follow applicable repository safety/build instructions; resolve any stale branch references in campaign documentation and CI without changing history or the parent.

Certified! is the provisional development brand. Deliver standards-based, local-first PDF cryptographic signing and independent verification, building on the already qualified viewer/editor/signer. Aim for interoperability and evidence suitable for evaluation by notaries, attorneys, businesses and institutional IT teams. Do not promise universal acceptance, certification or statutory notarial compliance.

**No scope creep:** no DOCX/Word editor, additional general PDF tools, OCR, redaction, design overhaul, new payment/license system, hosted signing service, proprietary CA, cloud account, Chutey/Atlas/ReDown integrations, telemetry, publishing, store submission, tags, PRs or merges. No real personal documents or professional production keys. No modifications to `main`, `sign-all-extension`, `pdfcraft-baseline`, `signpdf-baseline` or upstream repositories. No destructive history operations. $1.99 is the intended future product price only; do not implement checkout or payment gating. Do not publicly rebrand/release until owner approval and trademark clearance.

Implement Gates 6.5–15 in order on origin/certified-cryptographic-trust only. Continue autonomously after each checkpoint. Keep separate statuses for implementation, automated qualification, external interoperability, institutional review and owner acceptance. A blocked dependency prevents promotion of affected functionality. Continue all independent work, including later gates, and preserve the last good artifact. Never count unavailable checks as passes. Commit and push candidates for CI before qualification. Record verified results in a subsequent evidence commit referencing the tested source SHA.

## 1. Preserve and reproduce the foundation

Verify current HEAD, branch, ancestry and a clean worktree before edits; record exact source pins. Do not overwrite the six existing permanent gate archives, root v0.6.0 ZIP or their checksums. Reproduce the golden artifact from its matching source in an isolated checkout. Verify archived hashes (including SHA256SUMS), record exact versions/build commands, and run the original full scoped test suite. Record original performance, memory, package size, security/CSP/network status, known upstream failures and supported document boundaries. See `artifacts/gates/README.md`, `docs/GATE_STATUS.md`, `docs/TESTING.md`, and `docs/KNOWN_ISSUES.md`. The parent head is an archival handoff, not a substitute for the actual artifact source pin.

Use `reader/`, Node 24, locked npm dependencies and Python 3.12 as in the existing build. Start with `npm ci --omit=optional --ignore-scripts`, `python fixtures.py`, `python build.py`, `node geometry.mjs` and the existing installed-toolbar tests (`python test.py` per the existing CI instructions). Do not confuse component-only tests with installed qualification. Verify the actual extracted package in Chromium, including native toolbar launch. Preserve all existing ordinary PDF workflows, original bytes, visual signatures, text selection, forms and page operations; retain guardrails for malformed, encrypted, restricted, signed or otherwise unsupported documents.

The existing product deliberately refuses unsafe mutation of signed PDFs; allow new operations only via a verified signature-aware path. Keep signed-document verification read-only. Do not route signed bytes through a full-document pdf-lib rewrite. Keep one canonical document revision/session, isolated tabs and safe transaction boundaries.

## 2. Extract before building: mandatory source inventory

Use the **already imported reference branches** first. Fetch named refs read-only if necessary; verify exact commits and do not merge the full site histories:

| Reference | Frozen source | License |
| --- | --- | --- |
| PDFCraft | `pdfcraft-baseline`, `702960e7ad162ca3d4297356245106c49391eb9a`, https://github.com/PDFCraftTool/pdfcraft | AGPL-3.0 |
| SignPDF | `signpdf-baseline`, `80dd00895ffb3e894d10fb5faaeae726e3d48825`, https://github.com/Bros-AI/SignPDF | MIT |

Read relevant files, dependencies, fixtures, tests and history. Locate actual cryptographic PDF signing and validation, CMS encoding/decoding, certificate import (PFX/P12, PEM, X.509), certificate-chain trust, key management, appearance generation, digest/ByteRange handling, incremental revisions, multiple signatures, DocMDP/FieldMDP, timestamping, revocation and LTV. Distinguish real cryptographic signing from rasterized marks, detecting a signature field, preserving signed docs or flattening. Identify insecure code such as ignoreEncryption/bypass or destructive rewriting; do not import it.

Produce `docs/CRYPTO_EXTRACTION_INVENTORY.md`: capability, exact source path and commit, license, transitive dependencies, standards, actual behavior, relevant tests, security limitations, extension fit, extraction decision and gaps. Do not assume newer upstream features are present in the frozen branches. When absent/unsafe, investigate newer pinned upstream implementations first and document the reason; then consider focused established libraries (e.g., PKI.js/Web Crypto) or independently tested alternatives. pyHanko is already used for synthetic test fixtures; distinguish test-only from any newly proposed runtime dependency. No hand-rolled cryptographic algorithms, proprietary signature envelope or unsound parser shortcuts. Use established libraries; keep license notices and corresponding source with shipped builds.

Keep the existing lightweight static MV3 shell, one compatible PDF.js API/worker pair, local runtime assets and strict CSP. No wholesale website port, remote executable code, eval, CDN, telemetry or mandatory server dependency. Prefer JS/Web Crypto and preserve the existing zero-WASM policy; document a narrowly scoped exception and obtain owner approval before introducing WASM or relaxing permissions. Any optional trust-network feature requires specific permission/endpoint justification, explicit user initiation/consent and minimal data disclosure. No document or private key uploads. Audit dependency versions, lockfile, asset size, licenses and security advisories.

## 3. Sequential implementation and qualification gates

### Gate 6.5 — Reproduction, architecture proof and CI

Complete Sections 1–2 first. In an isolated proof using generated fixtures, demonstrate a signed PDF that an independent validator accepts for integrity, then append a second permitted signature and prove the first signed revision remains intact. Verify that a controlled change is detected. Document library versions, license, MV3 compatibility, memory and size costs, and blockers before product integration. Keep the proof separate from production code until Gates 9–10. If no suitable incremental writer exists, keep signed input read-only and continue independent verification work. Never weaken an existing guard to pass this proof.

- Separate capabilities for viewing, verification, ordinary editing, incremental signing and export. In reader/app/document.js retain writable() and ordinary serialize() restrictions. In reader/app/reader.js the current transaction reopens and requires current.safe before downloading. That flag denotes edit eligibility. Create a separate signed-output transaction. Bind approval to document digest, revision, field, credential and visible appearance. Cancel stale work when any changes. Stage output in isolation, verify the exact candidate bytes, check prior revisions, reopen read-only, then offer those same bytes for download. Retain the last good document and pending work on error. Distinguish prepared, requested and confirmed downloads. Prove completion in browser tests by reading the actual file. Support retry without re-signing.
- Keep ordinary editing disabled on signed PDFs and retain the existing hidden-edit assertion. Keep verification available independently. Distinguish unsupported, incomplete render, unsigned field, encrypted and genuinely signed states. Block signing on incomplete or ambiguous input.
- Fix branch CI before relying on it. The inherited sign-all.yml targets the parent with a 12-minute timeout and Gate 6 filenames. Scope the working copy to this branch. Separate build, baseline, crypto, interoperability, endurance and final checks. Start with 15/30/45/45/120 minute budgets respectively for the first five, measure and tune. Verify real push triggers. Pin validator/tool versions and record Chrome version. Retain installed-toolbar tests and stable selectors. Use one authoritative extension version, reconcile package metadata, and exercise upgrades with a persistent synthetic browser profile.
- Update reader/build.py and CI together. Its flat app enumeration fails on directories. Use a deterministic bundled entry or explicit recursive allowlist, reject path collisions, escapes, symlinks, secrets and missing imports. Match ZIP names, checksums, test extraction paths and upload paths. Reproduce ZIPs from two clean builds. Validate signed PDFs by content and signatures independently of variable signing times.
- Define test trust policies, supported profiles, expected verdicts and measured performance budgets before feature changes. Record comparable cold/warm baseline runs, p50/p95 latency, steady-state memory after cleanup, UI stalls and size. Fix numeric tolerances from measured variance before candidate testing. Fail unexplained breaches and sustained memory growth. Record repeat runs and never change thresholds merely to pass.

### Gate 7 — Independent read-only verification

Free/accountless verification in product design (do not build payments). Verify embedded signatures and signed revisions; separate cryptographic validity, content integrity, post-signature modifications, signer certificate/issuer, key use, chain and trust anchor, validity periods, revocation status, timestamp trust and identity assurance. Distinguish unsigned, valid but untrusted/self-signed, trusted under the selected policy, invalid and indeterminate/unsupported. Never infer independent identity from the PDF appearance or a self-signed certificate. Validate signed ranges and revision structure safely; reject ambiguity. Do not change bytes while opening/verifying. Honor existing signed-input mutation protection. Produce a human-readable and machine-readable verification report tied to exact document digest, policy and check time, without private keys or document contents by default. Reports are evidence of checks, not guarantees of legal validity. Name the trust policy, anchor source, version and check time. Never auto-trust embedded or imported signer certificates or test roots. Separate user-local and institutional trust. Require deliberate policy changes and invalidate cached verdicts on policy, document, revision, evidence or time changes. Reports must identify engine version, certificate fingerprints, signed revision, whole-file digest, limits and steps to repeat the check. Explain that reports can be edited and must be checked against the original PDF.

### Gate 8 — Professional digital identities and key protection

Support compatible password-protected PKCS#12/PFX/P12 and PEM certificate/private-key import, X.509 inspection, matching key/certificate validation, appropriate key use and local identity generation where safe. Distinguish self-issued credentials from independently authenticated identities. Use session-only signing credentials for Campaign I. Keep these separate from the existing remembered visual PNG. No automatic signing, cross-tab sharing or reuse after a switch, reload, restart, update or crash. Require explicit confirmation per operation. Lock on inactivity and manual request, discard references on lock/close and document browser memory limitations. Explain shared-profile risks, lost-key recovery limits and compromise response. Defer persistence to a separately reviewed design covering protected storage, deletion, migration, backup and recovery. No plaintext private key/password in ordinary storage, logs, telemetry, test artifacts or diagnostics. Do not claim hardware/OS-backed storage unless implemented and qualified; evaluate professional hardware-backed credentials as a documented integration path. Use vetted key generation and password protection; fail closed for malformed or unsupported containers/algorithms. No production CA or secret issuance service.

### Gate 9 — Extract and qualify cryptographic signing

Use the Gate 6.5 inventory and integrate the best proven implementation into the existing PDF workspace. Produce interoperable PDF signatures using CMS and appropriate PAdES structures (target B-B; claim conformance only on evidence), standard PDF ByteRange/Contents, SHA-256 or stronger permitted algorithms (e.g. RSA or ECDSA with documented restrictions), visible/invisible signature appearance, local signing and preserved originals. Establish clear signing intent and exact revision preview/confirmation. Use synthetic credentials for first tests; independent validators must verify actual output. Do not mark visual signing as cryptographic. Do not use homemade signing formats or silent flattening. Refuse unsafe/unsupported inputs.

### Gate 10 — Multiple signers and safe incremental revisions

Use proven incremental PDF updates, preserve prior revision bytes and earlier signature integrity, allow sequential independent signers on supported documents, respect applicable DocMDP/FieldMDP certification/field-lock restrictions, detect disallowed post-signing changes and separate allowed modifications from invalidation. Validate each signature independently and the latest revision, not just the first. Do not rewrite a signed PDF with ordinary serialization or add unsigned content invisibly. Refuse unsupported combinations and preserve original/last good bytes if interrupted.

### Gate 11 — Interoperability

Verify both directions: Certified! signs and independent tools verify; external tools sign and Certified! verifies. Use pyHanko and Poppler/pdfsig where their capabilities apply; test Adobe Acrobat Reader where available, with documented manual instructions/results otherwise. Include external fixtures and distinct trusted/untrusted roots, independent verification and tamper tests. Record whether cryptographic validity, certificate trust, document modification status and timestamp status agree or differ, and why. Unavailable mandatory validators are BLOCKED, not passed. No claim of Acrobat interoperability without evidence. Require automated independent validation using pyHanko and pdfsig within their supported roles. Acrobat is a separate manual external acceptance track. Provide exact fixtures, checksums, expected results, version and trust settings for a Windows or macOS reviewer. An unavailable Acrobat installation leaves that track pending without blocking engineering gates.

### Gate 12 — Professional trust policies and timestamps

Implement or qualify clearly scoped support for independently issued certificates and configurable institutional trust anchors/policies, RFC 3161 timestamps, OCSP/CRLs and certificate-chain validation. Assess and target PAdES B-B/B-T/B-LT/B-LTA as appropriate, including long-term validation evidence, trusted time versus local time, validation-time distinctions, offline/cached revocation semantics and uncertainty. Do not represent stale/unavailable revocation as a clean bill of health. Disclose optional external requests (destination, data, purpose and failure), require permission/consent, avoid uploading PDF content or keys, and offer offline operation with explicit indeterminate statuses. Use synthetic local test responders or approved test endpoints only; no purchases, enrollment, live notarizations or production secrets. If a level is unavailable, label it explicitly and withhold that claim; document blockers instead of faking support. Preserve the default offline manifest (connect-src 'self') and offline=True suite. Exercise network behavior separately against controlled responders in an isolated test configuration. Never automatically contact document-supplied URLs. Require approved endpoints, bounded timeouts, response sizes and redirects, explicit consent and no silent fallback. If production access would require unapproved permissions, keep it disabled, document the gap and distinguish simulated from live evidence.

### Gate 13 — Security, reliability and regression qualification

Run the entire matrices in Section 4 with independently generated positive/negative fixtures, actual extracted MV3 packages, deterministic seeds, repeatability and separate validator evidence. Threat model document/credential input and extension privilege boundaries. Test adversarial PDFs (ByteRange ambiguity, wrapping/shadow attacks, unsupported structures, malformed incremental updates, malicious active content), hostile certificates, wrong passwords, expiry, untrusted roots, revocation, timestamps, race/cancellation, interrupted exports, corrupt inputs, memory exhaustion and credential leakage. Do not weaken existing checks or call the editor a sanitizer. Fix all regressions before accepting. Document any independent external security audit still required; a self-review is not certification.

### Gate 14 — Institutional readiness and transparent handoff

Research current authoritative requirements for general e-signatures, cryptographic signatures, independently authenticated identity, electronic notarization and remote online notarization (initial jurisdiction Texas, other jurisdictions clearly out of scope unless evaluated). Map requirements to measured evidence, unsupported capabilities, external credentials/services, and professional/legal review. Determine whether institutions can evaluate standard signed files without trusting our server. Include trusted third-party credentials, seals, identity verification, audit/journal requirements, recordings and any regulated workflow obligations as relevant; do not imply local cryptography alone satisfies them. Build the Trust Center materials in Section 5. No public website edit or legal approval claim. Provide final integrated candidate and owner acceptance checklist; distinguish technical qualification from external legal/professional acceptance and manual owner sign-off.

### Gate 15 — Integrated candidate and owner handoff

Run final qualification against one immutable packaged build. Confirm its exact digest across jobs and publish only branch CI evidence. Re-run after any runtime or packaging change. Provide Section 7 deliverables, an external audit review package (source, dependencies, threat model, findings and reproduction steps), manual upgrade/rollback and Acrobat checklists and separate pending decisions. Keep technical results separate from legal review, purchaser acceptance, owner approval and release. No deployment.

## 4. Mandatory regression testing (every gate, not only the final run)

Freeze the golden baseline test inventory and never delete, relax, skip or substitute assertions simply to obtain passing results. Compare like-for-like workloads, record hardware/browser/build versions, timing distributions, memory growth, package sizes, startup, resource usage and any justified variance. At Gate 6.5 run the baseline alongside the isolated proof. Gate 7 and later must pass the original applicable Gate 1–6 regression suite plus every previously qualified campaign feature, installed integration and new targeted cases before promotion. Execute the full volume/endurance matrices by Gate 13 and repeat affected cases after any subsequent code change; run the complete required final acceptance suite on final runtime SHA.

### Existing product regression matrix — minimum counts
| Function | Minimum successful challenge cycles/cases |
| --- | ---: |
| PDF open/render | 100 |
| Text selection/search | 50 |
| Zoom/rotation/navigation | 100 |
| Visual signature placement | 100 |
| Annotations/overlays | 100 |
| Form filling | 100 |
| Merge/split/extract | 50 |
| Page reorder/delete | 50 |
| Save/export/independent reopen | 100 |
| Undo/revision behavior within supported baseline scope | 50 |
| Offline functionality | 50 |
| Original document byte preservation | Every applicable case |

Cover portrait/landscape, nonzero crop boxes, four rotations, mixed dimensions, Unicode and embedded fonts, JPEG/PNG, JPX/JBIG2 and CMYK/ICC fixtures, transparency, text/scans, 1/10/100-page and large documents, common AcroForms, unrelated annotations, pending marks, unsigned signature fields, signed/restricted/encrypted/malformed input, rapid navigation/opening, keyboard/focus, varying viewport/device scales, tab isolation, safe cancellations and failure recovery. Existing unsupported formats must continue to refuse safely, not silently corrupt or misrepresent.

### Cryptographic regression matrix — minimum counts
| Function | Minimum challenge cycles/cases |
| --- | ---: |
| Local cryptographic signing | 100 |
| Certificate importing | 50 |
| Independent signature verification | 100 |
| Tampering detection | 100 |
| Multiple sequential signers | 50 |
| Previous signed revision preservation | Every applicable case |
| Invalid certificate handling | 50 |
| Incorrect password handling | 50 |
| Interrupted signing recovery | 50 |
| Credential leakage prevention | Every applicable case |
| Trusted timestamp validation | 50 |
| Certificate revocation handling | 50 |

Use independent generators/validators, synthetic keypairs/certs and calibrated expected outcomes. Negative cases pass only when the correct refusal/status occurs. Use positive and negative fixtures for each applicable policy and algorithm; repeated identical inputs alone do not establish coverage. Label unsupported/unimplemented/blocked cases honestly. Test every trust claim with independent evidence, including untrusted-but-mathematically-valid signatures, modified vs intact revisions, allowed vs disallowed changes, timestamp token mismatch, response freshness, path-building and missing trust data.

Record a controlled verification clock, issuance dates and trust material. The original fixture expires about one day after creation. Preserve that test and add deterministic scenarios for valid, expired, future, revoked, untrusted and missing-intermediate certificates, both current and historical validation times. Include a trusted timestamp versus unverified local time and missing/stale evidence. Generate ephemeral keys during testing. Never ship test roots or key material in runtime bundles.

Additional minimum regression cases, tracked individually by scenario ID. A run may satisfy several separately asserted requirements. Report unique cycles separately.

| Scenario | Minimum |
|---|---:|
| Actual signed download verified byte-for-byte against staged output | 100 |
| Previously signed PDF readable | 100 |
| Prohibited ordinary edits rejected | 100 |
| Independent reopening preserves signatures | 100 |
| Credential switching between tabs | 50 |
| Restart during credential use | 50 |
| Upgrade and settings migration | 25 |
| Certificate expiry and controlled time transitions | 50 |
| Network loss during optional checks | 50 |
| Report matches exact document and revision | 100 |
| Interrupted incremental signing recovery | 50 |
| Existing form values survive signing | 100 |
| Independent validator agreement under matched policies | 100 |
| No unintended credential or signature reuse | 100 |

### Cross-feature scenarios
- Open and annotate, fill forms, visually sign, cryptographically sign, save and independently verify. Preserve original text/images/fields/annotations where supported and verify placement/rendering after reopening.
- Read/verify externally signed PDFs without byte mutation; verify all revisions and multiple signatures; confirm correct response to prohibited modifications.
- Switch signed and unsigned files/tabs repeatedly; race-safe async state, no cross-document marks/key reuse, no stale callback writes.
- Interrupt signing mid-operation, restart, recover safely, prove no truncated/incorrect success output.
- Sign and verify offline, inspect extension-origin network/CSP/worker logs; optional online checks transparently opt-in and narrow.
- Import/delete/lock credentials; search storage, network and logs for secrets. Test no private key or sensitive document bytes in reports or artifacts.
- Compare rendering/geometry, file integrity and observed form states independently, rather than only checking UI success.

### Endurance
At least **1,000 mixed-operation cycles total**, in at least three independent installed-extension sessions using different recorded deterministic seeds (report counts per seed; repeat with more if problems are found). Mix small/large files, tabs, visual/digital signing, verify/export/reopen, offline operation, browser restarts, controlled errors and recovery. Track crashes, memory trends, timing distributions, UI responsiveness, corruption, incorrect trust verdicts, recovery and leaked credentials. Use the actual packaged extension, not only components or direct localhost navigation.

### Acceptance and test evidence
- Zero newly introduced failures in prior passing tests, zero silent corruption, zero unexpected invalidation of previous signatures, zero leaked credentials, zero unresolved critical/high security findings, zero unexplained material performance/memory regressions.
- No false-positive trusted verdicts for negative/indeterminate fixtures; no unresolved trust misclassification.
- All applicable mandatory tests run; tests blocked by missing external tools/credentials/owner input are listed as BLOCKED and cannot be counted as PASS. Baseline-only failures reported distinctly with proof of no new failures. No arbitrary performance claims or unmeasured tolerances.
- Include test source/fixtures, commands, seeds, exact versions, expected/actual results, pass/fail/blocked/skipped counts and artifact/run URLs. Retain machine-readable results and a human-readable `docs/REGRESSION_REPORT.md`.
- At each gate, clean-build, validate/extract ZIP, test actual installed extension and run the applicable prior/new regression suite. Before declaring the final candidate, complete the full matrices and final installed integration. If time or infrastructure prevents a required check, preserve last qualified checkpoint, not false completion.

## 5. UX and Trust Center

Integrate three clear modes within the current PDF workspace, with minimal changes outside signing/verification:
- Simple Sign — existing visual e-signatures, honestly labeled.
- Secure Sign — standard cryptographic signing with a local credential.
- Trusted Sign — compatible third-party credential under explicitly selected trust policy; no automatic trust claim.
- Read-only verification panel with the distinct statuses described above, an exportable report, accessible feedback, intent confirmation and sensitive-key controls. Never silently apply a remembered credential or signature.

Keep verification independent of sign-in, licensing and vendor availability. Future commercial code must have no key access or control over document recovery. Avoid alarmist or misleading trust badges. Review keyboard navigation, focus restoration, accessible status announcements, legibility, zoom, cancellation and actionable retry states in the installed extension. Test the complete open → inspect → sign → verify → export journey with no dead controls, stale verdicts or false success messages.

Prepare website-ready documentation (not a deployed website) under `docs/trust-center/`:
- Architecture and data flow diagrams; actual signature format and verification mechanics, no secret algorithms.
- Key lifecycle, storage, consent/deletion, limitations and threat model.
- Privacy/network behavior, exact optional destinations/request categories.
- Supported standards and evidence by profile/version; independent validation instructions and sample synthetic signed/tampered PDFs.
- Chain trust, self-signed vs trusted issuer, timestamps, revocation, validity/identity and policy distinctions.
- Reproducible build guide, source/asset/dependency/license provenance, public checksums, test evidence, known limitations, security disclosure policy and audit status.
- Institutional integration requirements and Texas notarial readiness matrix with dated authoritative citations; explicit unsupported/not-evaluated items, external professional review and services needed.

Principles: **Open mechanics. Private documents. Independent verification.** Document mechanisms and public synthetic certificates only, never customer data or real private credentials. Do not use misleading government approval, official certification, notary-ready or legally binding guarantees.

## 6. Branch-only CI, license, security and artifact discipline

Use existing `reader/` build and test infrastructure. Verify inherited workflow triggers and permissions before pushing; scope dedicated campaign CI to `certified-cryptographic-trust` only, no deployments/releases/production secrets. Keep branch's existing historical evidence and archives unchanged; append Gates 6.5–15 to `docs/GATE_STATUS.md` with exact source/test details and use a separate evidence index if useful. Update obsolete active branch instructions on this working branch only; retain prior gate history verbatim.

Preserve AGPL-3.0 corresponding-source and notices for the combined adaptation and MIT/Apache/other dependency notices; inventory both runtime and build/test dependencies, licenses and versions. Audit all new source and assets. Do not relicense upstream code or distribute noncompliant binaries.

For each gate candidate, commit source/tests/docs, push only to `origin/certified-cryptographic-trust`, confirm remote SHA and CI on that SHA, archive unique gate ZIP/checksum/size/source reference, and record actual run URL, pass/fail/blocked counts and limitations. Use a distinct campaign artifact name/version (e.g. Certified-gate-07-<shortsha>.zip); never overwrite the golden Sign-All v0.6.0 ZIP or the existing six archives. Package with manifest at root, locally bundled assets, no secrets/source-only placeholders or duplicate runtime engines; verify path safety, CRC, SHA-256, build reproducibility and fresh extraction/install. No promotion based only on component tests. For failures, report exact reproduction and retain last good checkpoint; no force-push or release. If interrupted, push safe progress/evidence to this branch only when possible, preserving the original default working behavior and reporting unqualified additions.

## 7. Final deliverables and stop conditions

- [ ] Golden baseline reproduction, actual branch/pin verification and preserved archives.
- [ ] Extraction inventory and exact provenance for both original projects; documented justified dependency exceptions.
- [ ] Integrated working extension with qualified signing and independent verification, separate trust statuses and key safeguards.
- [ ] Gate 6.5–15 ledger, security findings/threat model, independent interoperability evidence, signed revision and timestamp/revocation checks where supported.
- [ ] Full regression/endurance report and machine-readable test outputs, baseline deltas, final runtime SHA.
- [ ] Institutional readiness matrix and website-ready Trust Center docs with accurate scope and evidence.
- [ ] Updated architecture, known issues, privacy, dependency/license inventory and feature map for the campaign.
- [ ] Reproducible distinct installable campaign ZIP (manifest at archive root), SHA-256, size, source pin, CI/artifact link and installation instructions.
- [ ] Owner acceptance checklist (manual tests pending unless owner actually completes them), external audit/professional review requirements and residual blockers.
- [ ] Final GitHub commit links, qualified last-good gate/build and exact final branch SHA; no releases or modifications outside this branch.

Only call a technical candidate qualified if all required gates and mandatory checks are supported by evidence. Distinguish partial/provisional or blocked work from verified functions; institutional adoption remains dependent on their trust policies, applicable law and independent review. Deliver the highest qualified safe checkpoint if full completion is blocked. The target is not merely visually signed PDFs: it is **standards-based, independently verifiable document integrity and credential trust without dependence on our company**.
