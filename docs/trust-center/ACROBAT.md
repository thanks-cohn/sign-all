# Independent review • pending

Use a disposable Windows or macOS profile with a current Acrobat Reader. Record exact OS, Reader version, UTC clock, certificate preferences, trust stores and update settings. Disconnect networking. Do not add test certificates to trusted identities. Verify samples/SHA256SUMS first. No production credentials.

Open each sample without saving. Open the signature panel, validate all signatures and inspect the signed revisions, certificate fingerprints, coverage, modifications and reported time. Record each result separately, including unknown trust and expiration warnings. Compare against Verify in the extension. Report differences before adoption.

| Sample | Expected integrity | Issuance |
|---|---|---|
| external.pdf | One intact revision | pyHanko fixture |
| signed-1.pdf | One intact revision | Component download |
| signed-2.pdf | Two intact signatures. First followed by a signing revision. Compare its signed bytes to signed-1.pdf | Two local identities |
| modified.pdf | Both invalid after fixed-length content change | Negative control |

All identities are disposable, self-issued and short-lived. There is no independent identity or trusted time. Expiry is expected after the initial day. Use current and historical checks separately. Do not change system trust to obtain a positive result.

From reader/campaign run python interop.py. pyHanko uses explicit synthetic leaf pins for integrity tests, never for production. Poppler pdfsig -nocert checks cryptography without chain trust. The extension defaults to no anchors. These checks are not equivalent to trusted time, independent identity or legal review.
