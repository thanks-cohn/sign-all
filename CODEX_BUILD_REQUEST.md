# Codex build request — Sign-All Chrome Extension

## Mission

Implement a **working, installable, local-first Manifest V3 Chrome extension** on **this branch only** (`sign-all-extension`) in **one comprehensive Codex execution**. Do not stop at planning, scaffolding or documentation. Do not modify `main`. Do not merge without human approval.

## Source foundations

- Primary candidate: https://github.com/pdfcrafts/pdfcraft
- Secondary candidate for electronic-signing capabilities: https://github.com/Bros-AI/SignPDF

**First audit the exact repositories**, their current states, licenses, dependency licenses, assets, available features and technical compatibility. Do not assume an advertised feature works or that either foundation is legally or technically suitable. Record pinned upstream commit SHAs and preserve required notices. If a candidate fails the audit, explain the blocker and use compatible alternatives where feasible.

## Build requirements

1. Deliver a real Chrome MV3 extension, loadable via chrome://extensions **Load unpacked**.
2. Implement functional PDF opening, viewing and saving, alongside as many verified local PDF utilities as practical. Prioritize **draw/type/upload electronic signature**, accurate on-document placement, signatures/initials, saving a signed PDF, page merge/split/rotate/reorder, form filling, watermarking, and other supported utilities.
3. Do not falsely describe a visual electronic signature as a certificate-backed cryptographic digital signature. Certificate validation, remote signing, OCR and secure redaction must be implemented and tested before they are claimed. Failed or unavailable features should be visibly marked as such, not simulated.
4. Keep document contents local; no remote uploads, trackers, telemetry or undocumented network calls. Bundle runtime dependencies locally and meet MV3 CSP constraints; no remote executable code.
5. Minimal necessary Chrome permissions, clear permission/privacy explanations, offline operation for supported functions, accessible and understandable UI.
6. Clean, modular source with separation among UI, PDF operations, signing, storage and extension integration. Prefer readable code, avoid unnecessary architecture.
7. Comprehensive documentation: README, ARCHITECTURE, FEATURES (verified vs planned), PROVENANCE (source URLs/commit hashes), DEPENDENCIES, THIRD_PARTY_NOTICES, PRIVACY, SECURITY, LIMITATIONS, CHANGELOG, and repeatable build instructions.
8. Automated unit/integration tests with representative PDFs, checks of output PDF fidelity, and validation of `manifest.json`, CSP, bundled assets and extension packaging. When interactive Chrome testing is not available, state that explicitly; do not claim tests were run.
9. Produce a ZIP artifact named `Sign-All-extension.zip` with the extension's `manifest.json` at the root of the ZIP (not nested beneath a folder). Include a reproducible packaging script and SHA-256 checksum; commit source and publish downloadable build artifact if repository tooling supports it.
10. Commit and push all implemented work only to `sign-all-extension`, preferably in auditable checkpoints. Report actual build commands, test commands and results, remaining limitations and the exact artifact location.

## Definition of done

- A person can download/extract the ZIP, select its unpacked folder in Chrome, open a PDF, apply an electronic signature, save it and reopen the signed PDF.
- PDF operations demonstrated by automated tests run successfully.
- Document privacy and permissions are accurately documented.
- No unsupported claims, hidden placeholders or fabricated test evidence.
- The default branch remains separate and untouched by extension development.

**Execute now, with maximum implementation effort in this run.**
