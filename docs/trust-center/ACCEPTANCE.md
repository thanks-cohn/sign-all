# Owner and external acceptance • pending

Test only in a disposable profile, on a copy. Record the source SHA, inner archive SHA-256, browser/OS, locale, display scale, viewer versions, date and results. Do not use customer certificates or documents.

- [ ] Extract the inner Certified ZIP into a new directory. Check SHA-256, manifest version, permission list, offline cold launch and native toolbar. Compare the previous [manual checklist](../../FIRST_EXTENSION_TEST_CHECKLIST.md).
- [ ] Navigate by keyboard, change zoom, check focus restoration, modal announcements, high contrast and screen reader output. Check small displays, cancel and retry. Confirm every label is understandable without color.
- [ ] Edit a synthetic AcroForm, add a visual signature and save. Review every page. Create a temporary identity, inspect the certificate and confirm the approval fingerprint and document digest. Verify the signed download and compare the prepared SHA-256. Retry and compare bytes.
- [ ] Add a second distinct signer before replacing the current tab. Inspect both revisions independently. Try switching tabs, canceling approval, closing and reopening. No key should survive. Check that external signed files cannot be edited.
- [ ] Complete [Acrobat checks](ACROBAT.md). Obtain an independent cryptography, PDF parser and browser security review. Test institutional credentials and policies only in a separately authorized assessment.
- [ ] Ask counsel and the intended institution to review exclusions, evidence needs and [Texas gaps](TEXAS.md). Owner approval, trademark clearance, legal review and release authorization remain separate.

## Upgrade and rollback

Save and verify all downloads, remove any remembered visual mark and lock credentials before updating. Back up the unpacked software directory separately from documents. Replace software only in the same path in a disposable profile, reload the extension, confirm version and repeat the checklist. Profile data is not a backup. For rollback remove the experimental extension, extract the preserved v0.6.0 ZIP in a separate directory and load unpacked. The older reader cannot cryptographically verify or co-sign. Preserve signed originals unchanged and use independent validators.
