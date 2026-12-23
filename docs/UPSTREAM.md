Sign-All modifications under root AGPL-3.0. Starting tree c3e3a1174f3cbc6526f18877b61e8fd378c20d1a.
PDFCraftTool/pdfcraft pdfcraft-baseline 702960e7ad162ca3d4297356245106c49391eb9a (AGPL): adapt src/lib/pdf/loader.ts worker setup and later processors/merge.ts copyPages. Exclude SignPDFTool.tsx's signature-protection.ts (ignoreEncryption and flatten), conflicting .js loader vs scripts/sync-pdfjs-workers.js .mjs, website launcher and legacy 2.x alias.
Bros-AI/SignPDF signpdf-baseline 80dd00895ffb3e894d10fb5faaeae726e3d48825 (MIT): adapt index.html, styles.css and script.js single-page zoom model. Drop CDN 3.11.174 (CVE-2024-4367), Fabric, IP and persistent signature handling. Page height inversion fails for rotated crop boxes. Use viewport inverse instead.

ec832a4 ZIP inventory (raw/deflated bytes, excludes ZIP metadata). PDF.js Apache-2.0 API 474284/136605, worker 1271915/379538. Adobe CMaps 1167747/976758 (cmaps/LICENSE), standard Foxit and Liberation fonts 798046/544537 (standard_fonts/LICENSE_*), JBIG2 and OpenJPEG JS fallbacks 487711/138568 (decoders/LICENSE*). Shell and root notices 57519/20910. No other production npm dependency installed. Python, browser and X11 tools used only for testing.

Gate 2 adds pdf-lib 1.17.1 ESM bundle (MIT, includes standard-fonts 1.0.0 and upng 1.0.1 MIT, pako 1.0.11 MIT/Zlib, tslib 1.14.1 0BSD). Included licenses/ in package. npm audit --omit=optional zero. Adapted Bros-AI script.js placement cache and embedPng/drawImage loop in document.js, using PDF.js viewport basis instead of pageHeight subtraction. No flattening or ignoreEncryption.

Gate 4 adapts src/lib/pdf/processors/{merge,split,rotate,organize}.ts copyPages/addPage, range selection and rotation arithmetic. No worker pool, encryption bypass, or blanket annotation copying. Primary runtime dependencies unchanged.

Gate 5 adapts src/lib/pdf/processors/form-filler.ts setText, check/uncheck, select and appearance updates. No flatten option. ReportLab fixtures are test-only.
