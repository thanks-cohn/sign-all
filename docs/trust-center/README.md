# Certified! • technical evaluation only

Open mechanics. Private documents. Independent verification.

This is an experimental offline branch for disposable test data. Never submit production keys, private records or live notarizations. [Texas review](TEXAS.md) · [Independent samples](ACROBAT.md) · [Acceptance](ACCEPTANCE.md) · [Regression ledger](../GATE_STATUS.md).

## What happens to a file

```text
Local file → immutable tab snapshot → PDF.js worker → visible pages
                         ├→ Verify → detached CMS + issuer checks → JSON
                         ├→ ordinary edit guard → pdf-lib → new working copy
                         └→ reviewed saved bytes + explicit approval
                               ↓
Local key → isolated worker → incremental PDF revision
                               ↓
                compare prefix + verify revisions + reopen
                               ↓
                       request signed download
```

Simple Sign places a visual image. Save visible marks, form values and page changes first. Reopen the saved revision and review every page before signing. Identity accepts a synthetic password-protected PKCS#12 bundle or a combined PEM certificate and encrypted PKCS#8 key. The profile is RSA 2048–4096 with signing KeyUsage. A locally generated 3072-bit identity is self-issued for 24 hours. Names are certificate claims. Secure Sign binds a fingerprint, digest, field and invisible appearance. Confirm each signing separately. Only the same tab's prepared revision can take another distinct signer, up to four. Reopened signed files remain read-only. This conservative boundary avoids editing arbitrary certification and field locks.

A prepared file is in memory. Download is a request, not proof of completion. Retry the same bytes before leaving the tab. Independently compute the downloaded SHA-256 and compare the Verify JSON. The signed download is a standard PDF with SHA-256 and detached CMS in an ETSI.CAdES.detached signature. Other tools can verify it without our server. No blanket PAdES B-B, B-T, B-LT or B-LTA conformance claim. No live timestamps, archival maintenance, or general DocMDP/FieldMDP permission analysis.

## Reading results

Verify works without an account or signing credential. It inspects the loaded bytes, excluding uncommitted marks. For supported SHA-256 detached signatures it compares the PDF range gap to Contents, checks signed prefix boundaries, digests and CMS, and reports later bytes. Integrity of one revision does not authorize later changes. Unsupported layouts and incomplete results require independent review. Do not treat absence of detected signatures as proof of absence. Reports are editable and may include certificate names and PDF field labels. Protect reports accordingly. Verify the original file again at decision time.

No roots are trusted by default. For a single comparison, select an independently obtained DER CA and optionally a simple complete DER CRL. This is a user-local comparison, not an institution-managed approval. Direct issuer only. A missing entry is limited to that list. Missing, stale or unsupported evidence is uncertain. Local certificate dates depend on your clock. RFC 3161 comparisons check timestamp imprint, token signature and path where supported. TSA status remains unknown. Trusted Sign and institutional green verdicts are withheld. No OCSP, issuer retrieval, external endpoints, credential uploads or telemetry. No network permission changes. Live services and network-loss trials remain outside this offline profile.

## Key safety and disclosure

Import and generation are session-only. The worker checks key possession and certificate constraints. Manual lock, tab changes, a new document, page exit, timeout and signing completion discard the active worker. Reimport for another signature. Local identities have no export or recovery. Browser memory, swap, crash dumps, extensions, shared profiles and accessibility tooling can expose sensitive information. Terminating a worker cannot guarantee physical zeroization. The optional visual PNG is separate profile storage. Delete it from Simple Sign before leaving a shared workstation. Never rely on browser storage for professional key custody.

For suspected exposure, stop use, lock, isolate the profile, inform the credential issuer and institutional security team, seek revocation and re-evaluate prior signatures at their validation times. Production hardware keys would need a separately approved OS or token bridge with non-exportable handles, per-operation consent, authenticated messaging and independent testing. No such bridge ships here.

Treat PDFs, certificates, reports and filenames as untrusted. Risks include ambiguous or hidden revisions, conflicting parser interpretations, decompression and expensive key-container work, forged identities and misleading clock data. Prefer a second parser and offline cross-check. The extension is not a sanitizer. Do not rely on it for security decisions pending independent review. Report issues privately to the repository owner through an agreed secure channel. Send version, hashes, expected behavior and a synthetic reproducer only. No public exploit samples, personal documents or keys. No external audit has been completed.
