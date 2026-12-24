Sign-All modifications under root AGPL-3.0. Starting tree c3e3a1174f3cbc6526f18877b61e8fd378c20d1a.

**Campaign I · synthetic evaluation only** — [Handoff and outstanding requirements](CAMPAIGN_I_HANDOFF.md) · [Regression evidence](REGRESSION_REPORT.md)
The campaign handoff supersedes earlier product descriptions below.
PDFCraftTool/pdfcraft pdfcraft-baseline 702960e7ad162ca3d4297356245106c49391eb9a (AGPL): adapt src/lib/pdf/loader.ts worker setup and later processors/merge.ts copyPages. Exclude SignPDFTool.tsx's signature-protection.ts (ignoreEncryption and flatten), conflicting .js loader vs scripts/sync-pdfjs-workers.js .mjs, website launcher and legacy 2.x alias.
Bros-AI/SignPDF signpdf-baseline 80dd00895ffb3e894d10fb5faaeae726e3d48825 (MIT): adapt index.html, styles.css and script.js single-page zoom model. Drop CDN 3.11.174 (CVE-2024-4367), Fabric, IP and persistent signature handling. Page height inversion fails for rotated crop boxes. Use viewport inverse instead.

ec832a4 ZIP inventory (raw/deflated bytes, excludes ZIP metadata). PDF.js Apache-2.0 API 474284/136605, worker 1271915/379538. Adobe CMaps 1167747/976758 (cmaps/LICENSE), standard Foxit and Liberation fonts 798046/544537 (standard_fonts/LICENSE_*), JBIG2 and OpenJPEG JS fallbacks 487711/138568 (decoders/LICENSE*). Shell and root notices 57519/20910. No other production npm dependency installed. Python, browser and X11 tools used only for testing.

Gate 2 adds pdf-lib 1.17.1 ESM bundle (MIT, includes standard-fonts 1.0.0 and upng 1.0.1 MIT, pako 1.0.11 MIT/Zlib, tslib 1.14.1 0BSD). Included licenses/ in package. npm audit --omit=optional zero. Adapted Bros-AI script.js placement cache and embedPng/drawImage loop in document.js, using PDF.js viewport basis instead of pageHeight subtraction. No flattening or ignoreEncryption.

Gate 4 adapts src/lib/pdf/processors/{merge,split,rotate,organize}.ts copyPages/addPage, range selection and rotation arithmetic. No worker pool, encryption bypass, or blanket annotation copying. Primary runtime dependencies unchanged.

Gate 5 adapts src/lib/pdf/processors/form-filler.ts setText, check/uncheck, select and appearance updates. No flatten option. ReportLab fixtures are test-only.

v0.6.0 payload e48b3aa, 213 files. API, worker, decoder, CMap and font sizes unchanged from Gate 1. Writer 523417/205670 bytes, additional licenses 4964/2954, app plus root notices 81476/30430 (raw/deflated). Writer SHA256 72c052d97b4d5d9fa6cdbdcb7ad709f03d4ddb1122390cb3afeba4d88651d969. No other npm packages shipped. JS decoder outputs SHA256 jbig2 70150223396487e1ccfef7eac61fc780074ad7fcc9e843b702a8a3bc23107494, openjpeg 2855f1590e7fd7abbbf204cd13a5c09d30c92fe2c9313fb72b64aa763fe8b4f3. Root LICENSE covers the combined adaptation. Supply matching branch source at the artifact commit when conveying binaries.
