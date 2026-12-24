# Campaign I regression report

[Gate 15 installed run](https://github.com/thanks-cohn/sign-all/actions/runs/51569841828) tested source 85d4dea45efb5ce0132cb0b92b22047243e3d88e. The handoff adds documentation, records and a copy of that package. See the [gate inventory and outstanding acceptance work](CAMPAIGN_I_HANDOFF.md). Qualification remains withheld.

## Historical results

Each row links to job outcomes and available annotations. Skipped jobs give no evidence. The initial negative control required handling Poppler’s nonzero exit as well as checking invalid digests. Earlier open medians of 407 and 403 ms exceeded the historical 318 ms review threshold. Gate 13 exposed tab locking under focus emulation. After the activation and lock broadcast fix, 9aa299c passed its own 1,008 cycles. Those cycles are excluded from final counts. The inherited upstream run of 1,104 passes and six failures was not repeated. See the [ledger](GATE_STATUS.md).

| Source | Passed | Failed | Skipped |
|---|---:|---:|---:|
| [ac951b8](campaign/ac951b8.json) | 1 | 0 | 0 |
| [4c3c2df](campaign/4c3c2df.json) | 3 | 1 | 0 |
| [d015574](campaign/d015574.json) | 4 | 0 | 0 |
| [7470302](campaign/7470302.json) | 4 | 0 | 0 |
| [e632bf9](campaign/e632bf9.json) | 4 | 0 | 0 |
| [6cc2b52](campaign/6cc2b52.json) | 4 | 0 | 0 |
| [79a5eac](campaign/79a5eac.json) | 5 | 0 | 0 |
| [79f9ec0](campaign/79f9ec0.json) | 5 | 0 | 0 |
| [2ba16da](campaign/2ba16da.json) | 5 | 9 | 0 |
| [9aa299c](campaign/9aa299c.json) | 19 | 0 | 0 |
| [8438be6](campaign/8438be6.json) | 5 | 0 | 2 |
| [85d4dea](campaign/85d4dea.json) | 20 | 0 | 0 |

## Final installed matrix

Each seed ran a shuffled mixture of workflows. Times include automation and verification. Heap samples follow a standard document reload and explicit collection every 16 cycles. They cannot exclude retained secrets or native memory growth.

| Seed | Cycles | Median ms | p95 ms | First / last cleaned heap bytes | Issues |
|---|---:|---:|---:|---|---|
| 701 | 112 | 559.5 | 5765 | 5417092 / 6375912 | None |
| 809 | 112 | 409.0 | 5072 | 5625616 / 6383428 | None |
| 919 | 112 | 423.0 | 4758 | 5617296 / 6341660 | None |
| 1021 | 112 | 404.0 | 4796 | 5794856 / 6361552 | None |
| 1123 | 112 | 405.5 | 4652 | 5682988 / 6380396 | None |
| 1229 | 112 | 560.0 | 5531 | 5515460 / 6378088 | None |
| 1327 | 112 | 401.0 | 4528 | 5780552 / 6383872 | None |
| 1429 | 112 | 423.5 | 4960 | 5675072 / 6383828 | None |
| 1531 | 112 | 414.0 | 4856 | 5590124 / 6369896 | None |

Across 1008 completed cycles, overlapping counters were 108 annotation, 108 form, 162 interop, 54 multi, 432 read, 108 reopen, 162 sign, 54 structure, 54 switch, 108 tamper, 108 undo, 108 visual.

## Scope and limits

Five lifecycle jobs exercised 25 upgrades and 50 restarts with synthetic data, including closures before and after consent. Actual mid-write interruption remains unproven. Installed signing checks used pyHanko and Poppler pdfsig. The crypto suite exercised 50 temporary identities with encrypted PEM and PFX, wrong passwords and malformed inputs, plus 50 synthetic policy cases. The separate loopback harness exercised 50 OCSP responses, 50 disconnects and refusal. No live trust service was tested.

The seeded workloads include reading, form and visual edits, undo, structure operations, signing, second signers, reopening, recovery, scans and tab changes. They cannot establish general PDF safety, accessible operation with assistive technology, long-term validity or vendor compatibility. Independent Acrobat, security, legal and institutional reviews remain outstanding.
