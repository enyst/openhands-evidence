# Verification ledger — run 2026-12-05T0916-30850b

Revision `2b936d8ed400690411f725ed335487c011f9e7c2`, local mode, Agent Server 1.66.0, base http://127.0.0.1:18800.

Checks: 6 — pass 4, fail 1, blocked 0, not-run 1, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 2 | 0 | 0 | 1 | 0 | 0 |
| F06 | 1 | 1 | 0 | 0 | 0 | 0 |
| F26 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.hook-events | UserPromptSubmit additionalContext | prompt above its hooks; deny blocks the prompt → With additionalContext the hook group renders above the prompt live and after reload; the SDK re-creates the MessageEvent with a new id+timestamp, so Canvas timestamp sort puts it after hooks, and a deny in the same group is bypassed (blocked_messages keyed on the old id; agent runs -> status error). | fail |  | `evidence/F06.hook-events/ctx-deny-after-reload.png` |
| F05.dictation | Desktop app dictation | Electron app: mic only with endpoint → No verb/env sets window.desktopShell before load (browser-daemon init scripts: toasts, theme, media only). Post-load browser eval of window.desktopShell + client-side nav hides mic without endpoint and shows it with one (not proof, a stand-in for the preload). Real check needs Electron + mic. | not-run |  |  |
| F05.dictation | Conversation composer mic | denied toast / endpoint failure toast, label resets → media --voice microphonePermission denied; SpeechRecognition error not-allowed; toast 'Microphone access was denied. Allow it for this app in your browser or system settings.'; aria-label 'Start dictation'. With baseUrl http://127.0.0.1:9/v1: getUserMedia NotFoundError, toast 'Dictation failed. Check microphone access and your voice input settings.', aria-label 'Start dictation'. Endpoint cleared. | pass |  | `evidence/F05.dictation/denied-toast-desktop.png` |
| F05.plus-menu | chat-plus-button | show-hooks-button only in active/finished states → finished conv: macros, show-skills, show-hooks, show-agent-tools, add-secret, add-mcp, add-llm, add-files; error conv (dummy key): same without show-hooks-button. Home menu: Switch agent profile, Macros, Show Available Skills, Add Files and Images; macros submenu 4 items; Escape -> focus chat-plus-button | pass |  | `evidence/F05.plus-menu/menu-finished.png` |
| F06.hook-events | qa-hooks / qa-hooks-fold | map recipe → Ran a hook + failed + blocked rows, margins 8px/0px x3, expand texts match; contrast labels 6.08 Neutral/Neo, 8.80 DeepSea, 7.00 Light+, 6.14 Solarized; badges/values Neutral 4.92-9.03, Light+ 4.99-6.1 (Output pre 6.31), Solarized 5.03-6.5; phone Light+ same, inside viewport. fold: Ran 2 hooks, 0 titles collapsed, amber rgb(201, 185, 116). Restored OpenHands-Neutral. | pass |  | `evidence/F06.hook-events/neutral.png` |
| F26.service-restart | loopback launcher 18960-18963 foreground | restart x3 then fatal exit 1 → ingress kill: 000 then 200 at t+2s, [ingress] Restarting (1/3)...; static: 18963 200 at t+2s, [static] Restarting (1/3)...; then (2/3),(3/3), '✗ The ingress exited 4 times (last: signal SIGKILL). Its [ingress] log lines show why.', agent-server/automation/static Stopping..., nothing else; L gone, 4 ports closed; exit=1 | pass |  |  |
