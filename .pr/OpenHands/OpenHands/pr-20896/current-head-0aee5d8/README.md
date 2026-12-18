AI-generated verification on Engel Nyst’s behalf. Only two representative current-head screenshots are included in this public subset.

# Current-head event picker and extension smoke

2026-12-18; evidence only. Both requested heads pass representative real UI smoke. No product, skill, dependency, GitHub or Git changes; no model/key use. This supplements the full earlier baseline/head matrices; it does not replace them or claim a new baseline comparison.

| PR | Exact verified head | Build ID | Owned ingress |
|---|---|---|---|
| #20895 | `28b94f44aa2418d598847fb57c58b29e77d5a86a` | `853fb1d0cb60a9ef` | 18810 |
| #20896 | `0aee5d8b2bbebdf55cbfb945d88e4b43653491ad` | `8a7e0bb77477e2d9` | 18860 |

Each checkout's official `control-openhands` CLI rebuilt its actual head with pinned npm11.12.1, SDK1.73.1 and Google Chrome. Event used official `restart --rebuild` of its released owned run; extension used `launch --new --port18860 --run-id current-extension-smoke --sdk-version1.73.1 --build always` (flags separated normally in actual command). Initial sandbox restart could not read process descendants; rerunning the same official command outside sandbox succeeded without harness changes. Doctor receipts confirm current served build, unchanged build inputs, auth rejection/readability, compatible server, automation health and UI loading without page errors. Only warning: default model lacks an API key; no model needed or called.

Telemetry: extension explicitly answered first-run consent with `onboard --skip --analytics off`; event already retained its previous decline, so onboarding correctly did nothing. Both real settings UIs subsequently read unchecked, browser consent `denied`, server `misc_settings.app_preferences.user_consents_to_analytics:false`. See `*-consent-browser-proof.json`, `*-consent-server-proof.json`. Both observed PostHog/z.openhands.dev network counts are zero. No opt-in was performed.

## #20895 real event picker

Navigated to New Automation, selected actual Event radio and opened Browse events at1440×1000 and390×844, in Paper and OpenHands-Neutral. At phone the actual form was scrolled250px so the field and real All events option are above the persistent help dock. Escape closed the actual listbox each time. No save/run/automation creation occurred. The inherited selected issue_comment.created chip was inert and unchanged.

Phone trigger x41 y317 width297 height36; menu x41 y357 width297 height60; gap4px; computed maxHeight288px and overflowY auto. Trigger, input, option and menu centers pass actual hit testing. Phone computed style/geometry projection is exactly equal to the prior head's inspected phone evidence in both themes (`comparison.json`). Desktop/phone menu and field screenshots are clear and entirely in viewport. Page/app errors0.

| Theme | Desktop | Phone |
|---|---|---|
| Paper | `event-paper-desktop.png` (local only) | `event-paper-phone.png` (local only) |
| Neutral | `event-neutral-desktop.png` (local only) | `event-neutral-phone.png` (local only) |

Only the real supplied All events option exists locally. Long-list scrolling, additional viewport heights and selection-change behavior are outside this representative refresh; no fabricated options were inserted.

## #20896 real extension renderer

Read own first-party fixture and configured the owned standard loopback ingress using its official helper. Installed the previously reviewed root-owned portable macOS fixture `/tmp/agentic-lint-dec18/owned-macos-bridge-echo` through Apps, enabled its actual switch and confirmed trust. Supported prepare/start plus real rail navigation admitted an actual iframe: HTTP200 QA_HTTP_7731, no forwarded control key/cookie; real WebSocket negotiated qa.echo.v1 and returned QA_ECHO_7731. Stopped the owned backend with supported API, navigated away and reopened actual rail entry, yielding the genuine unavailable alert/Retry. Captured both viewports/themes, started the same revision and clicked the real Retry button, which recovered actual HTTP/WS results (`head-result.json`, `head-recovered-result.json`).

| State | Panel | Description color | Retry foreground/background |
|---|---|---|---|
| Paper desktop/phone |512×178 /294×202; rgb(10,10,10)|rgb(53,44,37)|rgb(248,240,225)/rgb(36,28,23)|
| Neutral desktop/phone |512×178 /294×202; rgb(10,10,10)|rgb(236,236,236)|rgb(24,24,24)/rgb(255,255,255)|

Retry68.4375×40px, radius8px, type14px/600. All panel/description/button rectangles lie in viewport. Computed projections match the prior head's full live evidence exactly after omitting class names (`comparison.json`). Paper's pre-existing hard-to-read dark description on near-black remains visible; this does not certify its contrast.

| Theme | Desktop | Phone |
|---|---|---|
| Paper | `head-paper-desktop.png` (local only) | [PNG](head-paper-phone.png) |
| Neutral | [PNG](head-dark-desktop.png) | `head-dark-phone.png` (local only) |

`extension-positive.png` (local only), `extension-recovered-screen.png` (local only). Fixture's plain diagnostic text is not a responsive-layout specification. Open in new tab was **not exercised**: supported stop rejects before session admission; that action needs post-admission error/timeout. No fake events, DOM/style changes, route interception, unsupported signals or alternative source execution used.

## Evidence and cleanup

All ten retained full-viewport PNGs were visually inspected; no credentials/session URLs observed. PNGs are exact official capture copies, unedited. Image hashes retained. Reproducible evidence-only orchestration is `event.py`, `extension.py`, `consent.py`; official command outcomes and doctor/build/cleanup receipts are adjacent. The event driver records calls in commands.jsonl; extension entries use the inherited recorder's name/argument format. The consent script's receipts are separately named. Early shallow consent API projections omitted value because the setting is nested; corrected nested API receipts above establish the actual false value.

Uninstalled only the owned extension through its real confirmation UI, installed list empty, restored ingress via official helper, restarted and passed doctor, asserted ingress null, then stopped owned extension run. Event also stopped. Both stop receipts show every owned port closed. Root18800, other agent18830 and Smolpaws untouched. No suspicious operative instructions encountered; no general internet or unrelated context used.
