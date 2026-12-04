# Restore shared runtime defaults

PR: https://github.com/OpenHands/OpenHands/pull/20336

2026-12-05. AI-generated verification report on Engel Nyst's behalf.

Before: main `1abf5908ce42999f761258d5c1694b37483a2373`. After: `ee9f3e1d1de282cba00570b971176062d39cf137`.

The 1.49.0 release commit `e46e827bb7` deleted the runtime settings while updating the Canvas version. Unconfigured main fails to import telemetry (`defaults.telemetry.posthogApiKey`) and cannot prerender the app. Actual command failures are retained in [test import output](before-test-import-failure.txt) and [build output](before-build-failure.txt). Before screenshots cannot be produced because that revision does not build; no substitute UI is presented as baseline evidence.

After restoration, the same committed dependency lock builds the real app and the repository's read-only `verify-openhands` launcher starts it on isolated ports. `doctor` passes: authenticated and unauthenticated API behavior, served revision, Agent Server 1.66.0 pin and minimum, automation health, web bridge and UI probe. Canvas 1.49.0 and automation 1.39.0 are retained. The restored public telemetry key/host, package and image names, Python request, state paths, ports and editor path are copied from the pre-release configuration; version pins and minimum version are copied from current main.

[Desktop after](after-desktop.png) and [phone after](after-phone.png) show actual Google Chrome at 1440x1000 and 390x844, Paper theme, real Local Agent Server. The expected LLM-not-configured banner remains visible; no model execution or credentials are required for startup verification. The UI was reached with `control-openhands doctor`, `onboard --skip`, `browser goto /`, `browser viewport` and `browser screenshot`. No verification skill, mock response or DOM styling was modified.

Existing regression suites: `dev-safe`, `dev-with-automation`, `package-library`, and `services/telemetry`: **229 passed, 1 skipped**. Full lint, typecheck and formatting pass with 123 existing warnings and zero errors. The isolated production build and live launch pass with the restored defaults.

This verifies source/static startup and existing launcher/telemetry consumer behavior. Docker packaging, a new published release, actual DigitalOcean provisioning, Cloud authentication, Electron startup and ingestion into PostHog were not exercised. This PR does not change those flows; it restores their existing configuration inputs.

Reproduce with Node 24, the committed lock (`npm ci --ignore-scripts`), `npm run make-i18n`, the four suites above, and `control-openhands launch --new --mars-web`. Use isolated state/ports and stop only the run you created. No private run state, keys or raw conversations are published.
