# Certified! Campaign I • engineering handoff

**Provisional, synthetic evaluation only. Full qualification is withheld.** Work is isolated to `thanks-cohn/sign-all` on `certified-cryptographic-trust`. No public release, new legal status, payment, professional endorsement or deployment. Retain the original Sign-All v0.6.0 as the last pre-campaign qualified product. It lacks cryptographic verification and signing.

## Which files to use

- **Trial package** — [ZIP](../artifacts/campaign/Certified-gate-15-85d4dea.zip), [checksum](../artifacts/campaign/Certified-gate-15-85d4dea.zip.sha256), [Gate 15 run](https://github.com/thanks-cohn/sign-all/actions/runs/51569841828), [tested source](https://github.com/thanks-cohn/sign-all/tree/85d4dea45efb5ce0132cb0b92b22047243e3d88e). Version 0.14.0, 2,723,013 bytes, 228 entries, 5,867,304 expanded bytes. Gate 14 and 15 build inputs produce the same bytes. Use the inner Certified ZIP. SHA-256 `71ef4ecbbfbf1d940e21233578b3d1ffbdcdbd3af7b91aa46cce24d275611836`.
- **Recovery build** — [preserved v0.6.0](../Sign-All-foundation-unpacked.zip), SHA-256 `a68c46969962f5a4a39f86ca504caa922df8bb4233f0a9ceffb6a9d61a9c0851`. All six historical archives and checksums remain in [artifacts/gates](../artifacts/gates/).
- **Evidence** — [builds](campaign/builds.json) maps gates to source, local archive name, version, size and digest. [Campaign job records](campaign/) give GitHub run, job and artifact links by short source SHA. CI generates a versioned inner ZIP. Local archive filenames include the gate and SHA. Compare inner hashes, never the outer Actions digest. [Regression report](REGRESSION_REPORT.md) gives counts, limits and exceptions. [Ledger](GATE_STATUS.md) retains prior failures. Actions retention is finite. The pinned repository source and lockfiles allow reconstruction.
- **Review kit** — [source inventory](CRYPTO_EXTRACTION_INVENTORY.md), [Trust Center](trust-center/README.md), [Acrobat samples](trust-center/ACROBAT.md), [Texas mapping](trust-center/TEXAS.md) and [owner checklist](trust-center/ACCEPTANCE.md). The branch README supersedes inherited website instructions.

## Install, reproduce and verify

Extract the inner ZIP once. Select its manifest-containing directory in Chrome Developer mode with Load unpacked. Use a disposable profile. Click the extension toolbar item. Open a synthetic file, finish ordinary changes, save and independently inspect that copy. Open Identity only after opening the PDF. Create a temporary test identity or use the documented synthetic RSA import profile. Review all pages, the displayed fingerprint, revision digest and invisible field before confirming Secure Sign. Compare the prepared checksum with the downloaded file. Before leaving the tab, optionally add a different second signer. Independently inspect every revision. Close or lock credentials before changing workstations.

Clean Linux x86-64 reproduction, Node 24, npm 11, Python 3.12, from repo root with the source commit present:

```sh
set -eu
tmp=$(mktemp -d)
git archive 85d4dea45efb5ce0132cb0b92b22047243e3d88e reader LICENSE docs/trust-center | tar -xC "$tmp"
cd "$tmp/reader"
npm ci --omit=optional --ignore-scripts
(cd campaign && npm ci --omit=optional --ignore-scripts)
python build.py
node geometry.mjs
python campaign/audit.py
sha256sum ../build/Certified-0.14.0.zip
```

For exact browser, validation and volume commands see [branch CI](../.github/workflows/sign-all.yml). Use the synthetic test dependencies in a separate Python environment. Run python fixtures.py first. The test paths use /tmp/sign-all-tests, so use isolated runners. From reader/campaign run python proof.py /tmp/independent, node checks.mjs /tmp/independent, python interop.py, python policy.py 50, python volume.py and python responder.py. Installed test.py requires headed Chrome for Testing, Xvfb, X11 input, tesseract and pdfsig. The --component diagnostic cannot establish a toolbar pass. The [endurance] commit marker requests the long matrix on a campaign push. Any runtime change requires a new checksum and review of the audit pin, then a complete rerun. Never alter the golden assertions to clear failures.

## Gate-by-gate status and unfinished work

| Gate | Delivered | Still open |
|---|---|---|
| 6.5 | Verified ancestry and archives, isolated reproduction, real toolbar baseline, extraction inventory, two-signature proof, deterministic campaign builds and isolated CI jobs. | Version metadata synchronized manually and checked at build. No cross-platform bundler qualification. The worker uses a Linux x64 build tool. Investigate early slow-open runs on matched hardware before a performance guarantee. |
| 7 | Offline Verify, SHA-256, CMS and per-revision results, signer dates, fingerprint, usage, byte changes, exportable JSON and untrusted default. | Limited detached signatures, one CMS signer per field, up to eight fields, 25 MiB verification limit. No universal revision/MDP classification or assurance against conflicting parser interpretations. No complete explicit status taxonomy for every malformed or encrypted input. Profile labels and certificate names are claims. |
| 8 | Password-protected PFX/P12 and combined encrypted PKCS#8 PEM, key-match proof, signing usage and date checks, temporary self-issued identities, worker isolation and lock controls. | Restricted RSA profile. No OS/hardware attestation, professional enrollment, durable backup, recovery, EC signing or tested coverage of all vendor containers. Review KDF/resource bounds, multiple-key containers, critical extensions and institution-specific EKUs. No assurance of memory erasure or forensic leak freedom. |
| 9 | Explicit intent, incremental SHA-256 detached CMS, staged verification, read-only reopen, checksum and retry. | Cryptographic field is invisible. Simple Sign can commit a separate visible mark beforehand. No visible cryptographic widget or dedicated frozen multipage preview in the confirmation dialog. No independent PAdES conformance certification. Browser download completion must be checked on disk. |
| 10 | Exact earlier prefix comparison, recheck of prior signatures, different credential for each signer, up to four in one tab. | External or reopened signed files remain read-only. General DocMDP/FieldMDP, field lock semantics and cross-session or distributed co-signing require a validated revision-policy engine. No support for adding a signature to an externally prepared unsigned signature field. |
| 11 | pyHanko and Poppler checked synthetic downloads. The extension worker checked externally signed files. Four public samples include a modified negative control. | Independent Acrobat Windows/macOS review and additional third-party signer/validator combinations remain pending. The committed samples are synthetic and short-lived. |
| 12 | User-selected direct DER issuer and simple CRL comparison. Offline synthetic timestamp/path checks, simulated OCSP and network failure in an isolated harness. | No institution-managed trust store, policy provisioning, Trusted Sign mode, general intermediate discovery, live or cached OCSP service, delta/indirect CRL, online timestamp issuance, trusted TSA revocation or LTV renewal. No B-B/B-T/B-LT/B-LTA assurance. The loopback responder is test-only. |
| 13 | Installed signed/download/reopen and mixed workflows, negative tests, tab lock fix, controlled synthetic PKI and profile migration/restart tests. | No comprehensive shadow/wrapping, duplicate-object, malformed incremental revision, hostile-container, memory exhaustion, crash/kill or adversarial parser audit. Controlled shutdown alone does not prove mid-write interruption handling. No independent audit. See regression gaps. |
| 14 | Texas and federal comparison, architecture, key lifecycle, source decisions, disclosure guidance and acceptance procedures. | Counsel to review current rules, transaction-specific exclusions and records law. Notary, issuer, records custodians, accessibility specialists and institutional IT must evaluate independently. No website deployment. No other jurisdiction assessed. |
| 15 | Pinned installation build, audit script, handoff and source-linked evidence. | No full technical sign-off until missing mandatory cases pass. No owner, customer, legal, institutional, external security or release approval. |

## Recommended order for the next engineering team

1. **Keep the trial isolated.** Commission independent review of PDF revision interpretation, ambiguous signed ranges and field permissions. Review the distinction between integrity and authorization for every verdict. Require fail-closed fixtures for unsupported inputs before expanding supported PDFs.
2. **Close custody and cancellation gaps.** Instrument the worker at pre-sign, post-CMS, staged and download boundaries. Force interruptions at each boundary and compare exact recovered documents. Audit browser storage, logs, memory and process termination with synthetic canaries. Add vendor identity, multi-key and key-use negative cases.
3. **Qualify policy and evidence.** Obtain a written institutional policy, pinned anchors and approved test responders. Add independently tested path building, freshness, OCSP, timestamp issuance and renewal. Preserve the offline default. Review destination allowlists, consent and minimum disclosures before any permission change. Withhold Trusted Sign until independently verified.
4. **Finish presentation and interoperability.** Bind a visible cryptographic widget to the confirmed revision if required. Complete keyboard, focus, high-contrast and screen reader assessment. Verify both directions with Acrobat and institutional tools. Document the exact accepted profile and evidence retention.
5. **Rerun the entire acceptance plan against a new immutable SHA.** Compare like-for-like costs, collect exact case IDs, review all anomalies and obtain separate audit, institutional, legal and owner decisions. Do not treat a passing CI job as approval to deploy.
