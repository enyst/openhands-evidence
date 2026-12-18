AI-generated verification on Engel Nyst’s behalf. Only two inspected representative screenshots and this PR’s selected metrics are published in this subset; the full matrix remains revision-pinned separately.

# Current-head live UI smoke: PRs #20881, #20892, #20884

AI-generated, genuine live verification on behalf of Engel, 2026-12-18 13:18–13:22 UTC. **12 bounded Paper/viewport/surface scenarios passed; no exercised regression found.** This is a current-head smoke supplement to the older full matrices, not a merge review or a claim that every consumer was exercised.

| PR | Exact checked-out and served SHA | Fresh served build inputs | Owned run |
|---|---|---|---|
| #20881 Dropdown | `f7d903147470247ee1f15ebf957273ac0561a7ad` | `42ebc21fd96f3b67` | `/tmp/agentic-lint-dec18-dropdown-evidence/runs/head` (18830) |
| #20892 Input | `c82eb245d500ba9f422a0a40ec44b0abaa482055` | `2ebedc9e412271c1` | `/var/folders/15/pyrd6jhs3tnd259qd39xsplm0000gn/T/openhands-verify/2026-12-18T1249-e3804a` (18840) |
| #20884 Body Typography | `69dbd161360036e29648e8ed0aacf6e2772c76ad` | `3c71eaebfa28d3f5` | `/var/folders/15/pyrd6jhs3tnd259qd39xsplm0000gn/T/openhands-verify/body-head-dec18` (18830, after Dropdown stopped) |

Each original owned run was restarted with **its exact checkout's** `control-openhands restart --rebuild`. This ran the production `npm run build:app`, retained isolated state, and updated actual build/source identity. Browser start/reload and initial/final doctor followed before/after driving. Every doctor returned `ok:true`, no failed checks, matching current source/build inputs, healthy authenticated API/automation, and Agent Server/SDK 1.73.1. The sole doctor warning was the expected default model without an API key. npm 11.12.1 was selected explicitly through its existing installed PATH. No dependency installation occurred.

Browser: explicitly `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`, repository-managed isolated Chromium browser, scale factor1. Paper theme was selected through Settings > Application. Desktop1440×1000 and phone390×844 were both driven. Existing consent/onboarding state was retained; no telemetry setting was changed during this supplement. The parent-owned baseline18800 and other agents' runs were never touched.

## Dropdown: 2 scenarios, 10 measured states

Natural entry: home > sidebar Local selector; phone opens the real mobile sidebar first. Real hover opens the menu, selecting `Connected Local` closes it and retains Local, clicking the combobox opens it, Escape closes it. All expected open/closed state waits passed at both widths.

The trigger measured235×40px with15px input text at both widths. The open menu measured279×134.265625px and ended exactly4px above the trigger: desktop trigger y952/menu y813.734375; phone trigger y796/menu y657.734375. Trigger/menu stay inside viewport/sidebar. Paper ink, hover background, placeholder italics, borders and geometry are preserved.

`dropdown/previous-head-comparison.json` compares all captured fields against the prior Paper evidence at `4a0c03b60bdc1ac4f2051fc8bf7fe0e3d904ec67`: **zero differences across all 10 state observations**, including full declared computed-property projections and bounding rectangles. This is comparison with saved QA artifacts; no baseline run was restarted or driven.

Selected screenshots: `screenshots/dropdown/dropdown-desktop-closed.png` (local only), `screenshots/dropdown/dropdown-desktop-open.png` (local only), `screenshots/dropdown/dropdown-phone-closed.png` (local only), `screenshots/dropdown/dropdown-phone-open.png` (local only).

## Input: 4 scenarios

Real home contenteditable composer filled with an unsent sample containing two explicit newlines and a216-character uninterrupted token. At both widths the actual editable node computes16px font/20px line height, `block`, `pre-wrap`, `overflow-wrap:anywhere`, `word-break:break-word`. Focus remains in the editable node. The longer smoke sample gives five visual lines/742×100px desktop and eight visual lines/332×160px phone; client and scroll dimensions match, with no horizontal page overflow. The sample differs from the earlier full-matrix sample, so those heights are not presented as an exact before/after sample comparison.

Actual SayHelloStep through the existing supported `/?previewOnboardingStep=3` route (`data-preview=true`): native INPUT,16px/20px,548×20px desktop and259×20px phone, focused after filling, normal white-space/word-break/overflow-wrap. Its unsent long sample scrolls internally (2198px scroll width) and stays single-line; the document has no horizontal overflow. The input's `text` metric uses `innerText` and is consequently empty for a native INPUT; actual filled content is established by the logged real fill action and inspected screenshot, not by that field.

All home drafts were restored empty and the onboarding value restored to its original `Create a basic webpage explaining what OpenHands can do.` before leaving the preview. No submission, model setup or model call occurred. The missing-model banner remains visible and the phone home composer extends below the viewport, as already documented in the earlier full matrix; this supplement does not conceal or classify that existing layout state as a new regression.

Selected corrected screenshots: `screenshots/input/input-desktop-composer-2.png` (local only), `screenshots/input/input-phone-composer-2.png` (local only), `screenshots/input/input-desktop-onboarding-2.png` (local only), `screenshots/input/input-phone-onboarding-2.png` (local only).

One inspection mistake was corrected: the initial combined selector selected the home composer behind the onboarding modal. Those two invalid onboarding metrics are retained in `input/invalid-inspection/`; they are excluded from passes. The owned run was resumed with the same current build and the complete Input smoke repeated using explicit onboarding-first element selection. Corrected metrics identify `tag:INPUT`, preview=true, and focused=true. Initial screenshots were also inspected and retained in original run evidence; selected `-2` screenshots and final JSON are authoritative. Full command history retains both iterations.

## Body Typography: 6 surface scenarios, 8 changed-text observations

Natural entries were actual Home, Home > Agent Profile: default popup, and Settings > Verification. Each was driven at both widths. Selected changed nodes:

| Text role | Actual typography | Desktop geometry | Phone geometry |
|---|---|---|---|
| Missing-model warning | SPAN14px/500/20px |533.859375×20px|296×40px|
| Agent Profile menu caption | SPAN11px/600/16px; uppercase;0.275px tracking |91.734375×16px|91.734375×16px|
| Per-profile critic guidance | SPAN12px/400/16px |800×16px|347×32px|
| Confirmation field help | P12px/400/20px |344×20px|299×40px|

All eight selected nodes were in viewport. No document horizontal overflow was observed. `body/selected-metrics.json` records actual text/styles/geometry; `body/previous-head-comparison.json` finds **zero differences** from the prior `cc74ce818508bdc82de5c5ed53b43f5057ce9aa6` Paper observations for tag, size, weight, line height, tracking, casing, font style, color, width and height.

Selected screenshots: `screenshots/body/body-desktop-home.png` (local only), `screenshots/body/body-desktop-picker.png` (local only), `screenshots/body/body-desktop-verification.png` (local only), `screenshots/body/body-phone-home.png` (local only), `screenshots/body/body-phone-picker.png` (local only), `screenshots/body/body-phone-verification.png` (local only).

## Evidence, boundaries and cleanup

All14 selected screenshots plus the4 initial Input captures were opened with `view_image` and visually inspected. They contain stock local UI and unsent sample text; no visible credentials/key values or private conversation bodies were found. No publication occurred. The default profile and empty verification key field are real retained QA state.

Each per-PR directory contains exact-source/status JSON, complete timestamped CLI command stdout/stderr, initial/final doctor, measured JSON, screenshot metadata, error sweeps and stop confirmation. `screenshots.json` maps copied screenshots to original run evidence. `smoke.py` only orchestrates the existing purpose-built CLI; all eval expressions inspect actual DOM/computed styles/geometry, with a read-only drawer animation wait. No driver, fixture, verification skill, product source, tests or dependencies were changed. No DOM/CSS/storage/event fabrication, fake responses, interception, credential access, API write, model call, GitHub mutation, commit, push or merge occurred. `ledger-commands.json` records12 appended exact-current-source pass rows; older run ledger rows retain their historical source/build identities and must not be relabeled as current.

All viewport final error sweeps returned pageErrors0/appErrors0/warnings0. Final doctor passed for each run. Each owned browser/launcher was stopped with its own CLI; stop JSON confirms all owned ingress/server/automation/frontend/editor ports closed. Dropdown/Body reused18830 sequentially; Input used18840. Source SHA was rechecked after shutdown; each worktree has only its preexisting untracked linked `node_modules`, with no tracked changes. Evidence remains local. No new suspicious operative instructions were encountered or acted on.

This scope does not repeat the older multi-theme matrices, certify every Body consumer, exercise the unreachable default Dropdown production variant, perform model execution/submission, or cover Cloud/ACP/embedded hosts, changed host root size, physical mobile keyboards or iOS zoom. The prior full reports remain tied to their explicitly recorded older SHAs. This report supplies fresh served-source and representative actual-UI proof for the three exact current heads above and does not replace source/tests, CI, bot approval or the required independent merge review.
