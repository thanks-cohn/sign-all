# Certi-Signed! & Certified! — Commercial roadmap

December 24, 2026 | Tinker & Co. | Planning document, not release authorization

**Type. Sign. CERTIFIED!**

## Product identity and goals

- **Certi-Signed!** (browser extension; Certi-Sign as informal shorthand): approachable everyday PDF utility, independently useful without a desktop installation.
- **Certified!** (desktop application): flagship local-first PDF signing and verification utility.
- **Certified! Complete** (proposed bundle name): one $6.99 USD annual subscription covering both applications, replacing earlier one-time price proposals. Clearly disclose annual renewal, cancellation and paid features before checkout.
- Compete on intuitive workflows, friendly branding, privacy, affordability, reliability and support, not claims of unique cryptography or universal legal acceptance. Open-source alternatives already exist.
- Default workflow: open, type/fill, sign, save. Advanced certificate tools are discoverable but do not overwhelm beginners. Explain verification outcomes in plain language.
- Documents and private keys stay local in supported workflows; licensing and optional online trust checks are separate, disclosed network operations.
- No claims of notarization, government approval, independent certification, universal legal validity, or unqualified security. Brand name is not a trust verdict. Distinguish handwritten marks, cryptographic integrity and independently trusted identity.

## Campaign I — preserved baseline

Source branch: certified-cryptographic-trust; handoff commit 0d09efe37fc847ecac2cc152ebf393bb35a1bfe4; tested source 85d4dea45efb5ce0132cb0b92b22047243e3d88e. See [handoff](CAMPAIGN_I_HANDOFF.md) and [regression report](REGRESSION_REPORT.md).

Implemented in the tested scope: local PDF reading, annotations, forms, handwritten signatures, supported certificate import (restricted RSA profiles, encrypted PFX/P12 and supported encrypted PEM), incremental CMS signing, signed-content change detection, JSON verification reports and offline workflows. Independent synthetic pyHanko/Poppler checks; 20/20 CI jobs and 1,008 installed cycles reported, including 162 signing and 108 tamper cases (overlapping counters). This is provisional synthetic evaluation only; full qualification withheld. No public release authorization. Preserve baseline artifacts and evidence.

## Campaign II — commercial qualification (1–2 weeks indicative)

- [ ] Independently audit private-key custody, leakage, worker isolation, lock and cleanup; document residual memory risks.
- [ ] Test hostile/malformed PDFs, ambiguous revisions, signature wrapping, MDP/field locks, resource limits and fail-closed behavior.
- [ ] Test interrupted signing, writes, recovery, atomic output, original-byte preservation and repeated restarts.
- [ ] Verify supported signatures in Acrobat on Windows/macOS and independent validators; clearly report unsupported cases and trust limitations.
- [ ] Review permissions, packaged code, privacy disclosures, accessibility and dependencies, including inherited PDFCraft AGPL-3.0 obligations; do not assume proprietary redistribution rights.
- [ ] Rerun regression suite, record reproducible evidence and resolve release-blocking findings.
Exit: documented security and general-purpose release qualification; disable unqualified functionality rather than relying on disclaimers.

## Campaign III — Certi-Signed! consumer experience (1–2 weeks indicative)

- [ ] Apply extension branding, consistent icons, onboarding, simple Type/Sign/Save flow and accessible controls.
- [ ] Explain visual vs digital signatures, integrity vs identity trust, supported formats and limits.
- [ ] Prepare accurate Chrome Web Store listing, screenshots, privacy policy, permissions justification and paid-feature disclosure.
- [ ] Submit only qualified features; store acceptance is not guaranteed and does not imply legal approval.
Exit: independently useful extension with evidence-backed claims and tested user journey.

## Campaign IV — Certified! desktop (2–4 weeks indicative)

- [ ] Evaluate reuse of qualified engine versus established libraries (e.g. pyHanko/JSignPdf) and Rust/C++ native integration; choose based on security, licensing, interoperability and maintenance, not language preference alone.
- [ ] Proposed initial targets Windows and Linux; macOS later subject to demand and qualification.
- [ ] Build consistent UI, drag/drop, file associations, certificate management and verification reports.
- [ ] Test clean installation, updates, rollback, uninstall, offline behavior, accessibility and platform-specific key custody.
Exit: reproducible qualified installers, verified signing workflows and documented support matrix.

## Campaign V — commercial infrastructure (1–2 weeks indicative)

- [ ] Official product website with accurate capabilities, support, privacy, terms, pricing and download pages.
- [ ] Stripe $6.99/year checkout with clear recurring terms; reuse appropriate ReDown architecture only after review.
- [ ] Signed webhook verification, idempotent fulfillment, shared entitlement, secure extension activation, email recovery and optional desktop download.
- [ ] Redirect after payment to a confirmation/download page; never treat redirect alone as proof of payment. Handle delayed webhooks and duplicate events.
- [ ] Test renewals, cancellations, refunds, expired entitlements, offline grace policy, recovery and device policy; preserve access to existing documents and free features.
- [ ] Sandbox qualification before live activation; no artificial live charges.
Exit: verified purchase-to-activation and lifecycle tests; owner approves live launch.

## Campaign VI — launch (1–2 weeks indicative)

- [ ] Publish qualified extension and desktop installers; do not sell unavailable desktop features.
- [ ] Demonstration videos, store assets, website and optional cross-promotion with ReDown and Chutey.
- [ ] Support, bug reporting, security disclosure and incident/rollback procedures.
- [ ] Measure installs, activation, conversion, renewals, refunds, reliability and support burden with privacy-preserving metrics.
Exit: owner-approved commercial launch with operational support.

Indicative overall schedule: 6–12 weeks with possible overlap; not a commitment. Security findings and store reviews may extend it.

## Proposed free/paid split (owner confirmation required)

Free extension: reading, forms, annotations, handwritten signatures, local saving and basic verification. Paid bundle: desktop application, qualified certificate signing, advanced verification and reports, updates. No arbitrary document quotas proposed. Exact feature gating, offline entitlement grace, device limits, renewal/cancellation policies and desktop architecture remain decisions. No forced desktop installation or duplicate purchase.

## Business goals and illustrative economics

First milestones: 100, 1,000 and 10,000 active paid subscribers; track retention and customer satisfaction rather than promise sales. At $6.99/year these correspond to $699, $6,990 and $69,900 annual gross revenue; 100,000 subscribers would be $699,000. These are scenarios, not forecasts; deduct payment/billing fees, refunds, taxes, support and development costs. Validate willingness to pay against free competitors.

## Post-launch research (not initial release promises)

Campaign VII: advanced PAdES and independent standards validation. VIII: trusted timestamps, revocation and long-term validation. IX: hardware tokens and OS-backed keys. X: institutional workflows. XI: jurisdiction-specific notarial research and legal review. XII: optional Tinker & Co. document ecosystem integration. No professional or government endorsement implied.

## Change control

This branch begins as documentation only. Do not alter the Campaign I baseline, rename runtime packages, publish releases, activate payments, or claim completed qualification based on this roadmap. Each campaign requires evidence, explicit exit gates and owner review. The proposed bundle name, feature split, platform order and schedule are planning assumptions; the $6.99 annual direction and product branding are the current owner direction.
