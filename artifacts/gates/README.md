# Sign-All gate archives

Each ZIP is directly installable after extraction. The source links identify the full repository snapshots, including the matching reader, tests, notices and lockfile. [SHA256SUMS](SHA256SUMS) covers all six ZIPs. The [gate ledger](../../docs/GATE_STATUS.md) records the original test runs.

| Gate | Download | Version | Bytes | Source commit |
|---|---|---|---:|---|
| 1 | [Sign-All-gate-01-viewer.zip](Sign-All-gate-01-viewer.zip) | 0.1.0 | 2,221,622 | [`8d7d9c62ab4a5c3d49209900492d3a99ad2c4a22`](https://github.com/thanks-cohn/sign-all/tree/8d7d9c62ab4a5c3d49209900492d3a99ad2c4a22) |
| 2 | [Sign-All-gate-02-edit.zip](Sign-All-gate-02-edit.zip) | 0.2.0 | 2,435,275 | [`22d254399500938c68948a7746b292aeb667a230`](https://github.com/thanks-cohn/sign-all/tree/22d254399500938c68948a7746b292aeb667a230) |
| 3 | [Sign-All-gate-03-sign.zip](Sign-All-gate-03-sign.zip) | 0.3.0 | 2,437,054 | [`89fcac0a032a5fa24469845484e9d6e8b530a3d3`](https://github.com/thanks-cohn/sign-all/tree/89fcac0a032a5fa24469845484e9d6e8b530a3d3) |
| 4 | [Sign-All-gate-04-pages.zip](Sign-All-gate-04-pages.zip) | 0.4.0 | 2,438,918 | [`e03a5f65268e017a671a0ff54828a343c4e3c2c6`](https://github.com/thanks-cohn/sign-all/tree/e03a5f65268e017a671a0ff54828a343c4e3c2c6) |
| 5 | [Sign-All-gate-05-forms.zip](Sign-All-gate-05-forms.zip) | 0.5.0 | 2,440,268 | [`28f0b9a4a3177e7f3dc78c581b6e4ee30bda3b1f`](https://github.com/thanks-cohn/sign-all/tree/28f0b9a4a3177e7f3dc78c581b6e4ee30bda3b1f) |
| 6 | [Sign-All-gate-06-candidate.zip](Sign-All-gate-06-candidate.zip) | 0.6.0 | 2,441,094 | [`ac3f892564ad1ead9b1c0430fa703ffc2d66f883`](https://github.com/thanks-cohn/sign-all/tree/ac3f892564ad1ead9b1c0430fa703ffc2d66f883) |

The [root ZIP](../../Sign-All-foundation-unpacked.zip) is identical to Gate 6. Its initial qualification used [e48b3aa](https://github.com/thanks-cohn/sign-all/tree/e48b3aa4cd0f5cf97d5f9318c88b4aacc2ca1b5e). The final candidate commit above changed documentation only and passed the installed checks with the same checksum.

## Verify and reproduce

From the repository root, run these checks with GNU coreutils.

```sh
sha256sum -c Sign-All-foundation-unpacked.zip.sha256
(cd artifacts/gates && sha256sum -c SHA256SUMS)
cmp Sign-All-foundation-unpacked.zip artifacts/gates/Sign-All-gate-06-candidate.zip
```

Use a clone with branch history, Node 24, npm 11, Python 3.12 and tar. This example rebuilds Gate 6 without changing the checkout. For earlier gates substitute the source commit and ZIP filename from the same row. npm requires registry access or a populated cache during installation. The extension works offline.

```sh
set -eu
ref=ac3f892564ad1ead9b1c0430fa703ffc2d66f883
zip=Sign-All-gate-06-candidate.zip
tmp=$(mktemp -d)
git archive "$ref" reader LICENSE | tar -xC "$tmp"
(cd "$tmp/reader" && npm ci --omit=optional --ignore-scripts && python build.py)
cmp "$tmp/build/Sign-All-foundation-unpacked.zip" "artifacts/gates/$zip"
```

See [testing](../../docs/TESTING.md) and the workflow in each snapshot for browser prerequisites. Keep the corresponding source and licensing notices with redistributed builds.
