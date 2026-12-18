# Local Apps navigation context — test-only fixture repair

2026-12-18. **Unchanged Local UI context only.** This image does not prove a Cloud mock repair, a production behavior change, or a before/after UI difference. The change from base `00a0d4d` to head `de160dc78c57d9609db7fee8db46f9984c89219c` modifies only `__tests__/components/features/skills/extensions-navigation.test.tsx`; no production/UI source changed.

The parent reports primary automated evidence: TDD red22pass/1fail (no-unhandled assertion), fixture suite23passes, related61passes. This QA pass did not rerun those tests; it supplies the separately required running-Canvas navigation context.

[Inspected unchanged Local Customize → Apps screenshot](unchanged-local-apps-context.png)

Used this checkout's read-only verify-openhands skill and official control-openhands CLI. Fresh private run `apps-nav-test-context` at18940, SDK1.73.1, Google Chrome, Paper1440×1000. Launcher rebuilt exact head `de160dc78c57d9609db7fee8db46f9984c89219c`, buildId `c21dd3df610b8027`; explicit build PATH uses npm11.12.1. Initial and final doctors passed: exact served build/unchanged inputs, auth rejection and readable local settings, compatible server, healthy automation and UI without page errors. Default unconfigured LLM warning irrelevant to this no-model context.

Actual user path: clicked sidebar Customize (`sidebar-skills-link`), which landed on `/apps`; inspected and clicked actual Apps navigation link (`sidebar-extensions-/apps`) with href `/apps` and aria-current `page`. Apps for Agent Canvas rendered its trust notice, Add app control and empty Installed apps section. Real authenticated read-only installed-list endpoint returned `canvas_extensions:[]`. No installation, route interception, state or DOM injection, fake event, Cloud/auth service or model call occurred; no credentials loaded. Run-generated local session authentication is handled privately by the official CLI.

Onboarding explicitly declined analytics (`--analytics off`); browser consent `denied`, server saved consent false, observed PostHog/z.openhands.dev network requests0. Page/app errors0 and warnings0. Fresh private browser has no historical conversation titles or signed-in private accounts. The full1440×1000 PNG was visually inspected; no credentials/session URLs observed. Exact unmodified official capture copy,93664bytes, SHA256 `009b6296154ed7a5ae6fabb018365429874b1589eb8c57992eb4809eb3e0336c`.

Reproduction and receipts: `drive.py` only orchestrates official CLI calls; `commands.jsonl`, `doctor.json`, `final-doctor.json`, `navigation.json`, `apps-link.json`, `layout.json`, `installed.json`, consent/error/network receipts and `build-identity.json` retain results. The official evidence ledger labels this Local context explicitly. No source, fixture, skill, dependency, Git or GitHub changes made by QA. The existing shared node_modules symlink was used without installation/resolution.

Cleanup used official `stop --purge-private` on only this owned run; see `stop.json`. Root18800 and Smolpaws untouched. This is navigation context QA, not merge review.
