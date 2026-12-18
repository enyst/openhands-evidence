# PR20884 genuine live typography evidence

AI-generated verification on behalf of Engel. This is a scoped visual/computed-style check, not an implementation review or merge approval. No fabricated DOM, CSS, events, API responses, synthetic render probe, model execution or credentials were used.

Baseline: `7eb3c2b833966dd0c5032196379f40b03c039b49`, `/Users/enyst/.codex/worktrees/agentic-lint-dec18-audit/odie`.
Head: `cc74ce818508bdc82de5c5ed53b43f5057ce9aa6`, `/Users/enyst/.codex/worktrees/agentic-lint-dec18-body-typography/odie`.
Consumer inventory read from complete PR range `9d5d4e29b648a780639d4b846a8d294998778039..cc74ce818508bdc82de5c5ed53b43f5057ce9aa6`; see `changed-paths.txt`, `consumer-diff.txt`. Read-only verification/frontend skills and affected maps informed selection. The baseline is the requested pre-change worktree, not the PR base.

Result: 22 matched changed-consumer scenarios passed; 0 failed. Six additional matrix cells are explicitly not counted as passes: four editor-top captures contain unchanged plain paragraph/label text, and two Application-phone captures hide the changed desktop settings sidebar/badge. No app errors, page errors or warnings were observed in either run (`base-errors.json`, `head-errors.json`). Neither viewport had document horizontal overflow. These passes do not certify every changed consumer or complete feature families.

## Genuine user entry points and changed source

Each row was driven on baseline and head at 1440×1000 desktop and 390×844 phone, Paper and OpenHands-DeepSea (dark), except the desktop-only settings text. `focused-comparison.json` is the authoritative denominator and result table; `changed-text-metrics.json` contains before/after actual text and properties, not generated expected styles.

| Changed source / role | Natural entry point | Observed baseline = head | Paired checks |
|---|---|---|---|
| `home/llm-not-configured-banner.tsx`, Text sm/medium | Home `/`, genuine fresh no-key state | “Your LLM isn't set up yet…”: span, 14px, 500, 20px line height | 4 pass |
| `chat/components/chat-input-agent-model-picker.tsx`, Text menuCaption/semibold/uppercase/wide/leading4 | Home → Agent Profile: default button → real profile popup | “Agent Profile”: span, 11px, 600, 16px line height, 0.275px spacing, uppercase | 4 pass |
| `routes/agent-settings.tsx`, Text sm/xs | Sidebar Agents → Edit default → expand Secrets and MCP servers | Labels 14px/400/20px; default-secret note, no-MCP note and default-MCP guidance 12px/400/16px | 4 pass |
| `routes/agent-settings.tsx`, Text sm/xs | Same editor → expand Agent behavior → scroll System prompt hint | “System prompt”: span 14px/400/20px; built-in instruction hint span 12px/400/16px | 4 pass |
| `settings/settings-desktop-sidebar.tsx` and `backend-synced-settings-badge.tsx` | Settings → Application `/settings/app` | “Settings”: span 14px/400/20px; backend-sync text span 11px/500/20px | 2 desktop pass; 2 phone not-run |
| `routes/verification-settings.tsx` and `settings/sdk-settings/field-help.tsx`, Text xs + Paragraph xs/leading5 | Settings → Verification `/settings/verification`, real schema field | Per-profile critic note span 12px/400/16px; “Require user confirmation before executing risky actions.” p 12px/400/20px | 4 pass |
| Editor-top sanity capture | Agents → Edit default | Plain profile-name/LLM text is outside this PR's migrated body calls | 4 not-run for changed-consumer proof |

All selected nodes additionally matched font family, font style, text decoration, letter spacing, casing, white-space, word-break, overflow-wrap, color, tag, rendered width and height. Only the local port is normalized in text identity for the backend-sync badge (18820 vs 18830); its style/color/geometry are compared unmodified. Full family strings and actual RGB colors are retained per scenario. Example phone wrapping: MCP guidance remains 305×48px; built-in system-prompt hint 305×32px; confirmation help paragraph 299×40px on both revisions. Paper/dark colors compare within the same theme.

## Honest scope boundaries

The complete changed inventory also includes conversations, tool/activity/task tracking, planning/delegated conversation surfaces, Markdown/code-block previews, hooks/skills/plugins/system-message dialogs, context-menu descriptions, Cloud git-repository selection, ACP credentials and discovery, subscription auth, profile scoping/available-LLM lists and exceptional load/error states. Those consumers were not exercised. Real conversation/event fixtures or a model would be needed for many; Cloud/account/subscription and authenticated ACP paths need their genuine prerequisites. The credentials-free paths were selected for useful coverage rather than synthesizing those states. No fake replies, credential setup or paid-provider calls were made.

MCP guidance in the actual agent form was tested; no MCP server was installed or invoked. Automation/Customize catalog surfaces were incidentally visible but are not claimed as changed-consumer proof. `Typography.CodeBlock`, mono, 3xs, base, menuDetail, metadata/label tracking and other unobserved combinations remain outside this live proof. This report does not replace source/tests for those combinations.

The `sdkhelp`-named extra captures attempted scrolling a schema control while its details panel was closed; they are retained as unsuccessful probe artifacts and do not prove that field. The actual shared FieldHelp paragraph is proved on the real Verification page. The initial Paper-desktop Home capture had checklist progress 0 vs 1 because head had been inspected first; `home-matched` captures supersede those initial Home frames. Neither unrelated checklist difference is a changed-text defect. Preliminary ledger rows for the unchanged editor-top label are superseded by appended not-run rows; do not aggregate raw append-only ledger rows as independent successful checks. Use `focused-comparison.json`.

## Reproduction and runtime identity

Both owned runs were launched with their own checkout's `.agents/skills/verify-openhands/scripts/control-openhands launch --new --port 18820|18830 --sdk-version 1.73.1 --run-id body-base-dec18|body-head-dec18`.
`PATH=/Users/enyst/.npm/_npx/79850f8a5cd3bbd8/node_modules/.bin:$PATH` pinned npm 11.12.1. Node v24.22.1; macOS 27.0.1 (26A434); explicit Google Chrome binary `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`, version159.0.8154.108. Browser user-agent/font-load status are recorded in each `*-browser-version.json`. SDK, tools, workspace and server 1.73.1; automation1.43.1. Served build IDs: baseline fa53ffbfe9c365b7, head c4b9be2b22eedc3f. Baseline reused its matching build; head built via `npm run build:app` (make-i18n, react-router build). No dependency changes.

Only two owned runs: baseline ingress18820/server18821/automation18822/frontend18823/editor19821; head ingress18830/server18831/automation18832/frontend18833/editor19831. Memory guard remained enabled. Telemetry was declined and introduction skipped with authorized `onboard --skip`. No LLM preset/login or API write was used. Theme preference changes were saved through the isolated UI.

Doctors passed using each run's own CLI, with exact served revision/build inputs unchanged. Earlier doctor calls from the original audit-oct20 CLI compared against the wrong checkout's current inputs and produced a spurious warning; corrected and final doctor JSON is retained. The only remaining doctor warning is the real no-key model configuration; no model was invoked.

`capture.py`, `extra.py` and `summarize.py` only orchestrate the existing purpose-built CLI, log each invocation, read actual styles with `browser eval`, copy evidence, and compare output. They do not patch product/harness code or supply test responses. `commands.jsonl` has UTC timestamps and exact commands/results; launch metadata and doctor results are separate JSON. Styling inspections are read-only.

All 72 original screenshots were visually inspected in `inspect-*.png` contact sheets (including discarded probes); no visible credential values were found. Only the auto-created automation secret's name/help is visible. The 56 selected/entry-context screenshots are copied under `screenshots/base` and `screenshots/head`; original screenshots remain under each owned run's `evidence/body-typography/`. Metrics/snapshot/screenshot metadata JSON files use `<base|head>-<paper|dark>-<desktop|phone>-<surface>-...` names. Root owns any external publication, CI or bot request.

## Teardown

Both owned runs were stopped successfully. `base-stop.json` and `head-stop.json` confirm each owned browser/launcher stopped and all owned ingress/server/automation/frontend/editor ports closed. No other processes or ports were touched. Screenshots remain readable after shutdown. Baseline checkout stayed clean; head stayed at the exact reviewed SHA with only its pre-existing untracked `node_modules` symlink. No source, tests, verification skills, dependencies, commits, GitHub data or other agents' runs were changed.

CLI capture interval: 2026-12-18T12:55:29Z–12:59:10Z (launch/doctors and final cleanup surrounding that interval). Baseline/head full SHAs were rechecked after shutdown. No new accepted baseline is proposed by this scoped evidence report.

## Public subset
Only eight inspected representative screenshots are published here, alongside the authoritative22-scenario comparison and48 text-pair measurements. Other screenshots and private run metadata remain local. The full matrix captured headcc74, before the ordinary main integration; it must not be described as a latest-head capture. Current-head smoke is being recorded separately.
