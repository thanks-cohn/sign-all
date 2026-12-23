Work only on sign-all-extension. Keep baselines and main untouched. Follow CODEX_BUILD_REQUEST.md in order, synthetic data only. Use reader/ for the extension. Run npm ci --omit=optional --ignore-scripts there and python fixtures.py. Never ship the site launcher.

Build from reader/ with python build.py and node geometry.mjs. Use the exact test packages and Xvfb setup in .github/workflows/sign-all.yml. Run python fixtures.py then the installed test.py. See docs/TESTING.md. Keep the release ledger append-only for historical evidence and never substitute --component for toolbar verification.
