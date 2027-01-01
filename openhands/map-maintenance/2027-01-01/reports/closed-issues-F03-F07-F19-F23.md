# Verification ledger — run 2027-01-01T0903-4e0f38

Revision `ba7a227536bb400627a9e1d92a7ec10bf81e7684`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 5 — pass 3, fail 2, blocked 0, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 1 | 0 | 0 | 0 | 0 | 0 |
| F07 | 1 | 0 | 0 | 0 | 0 | 0 |
| F19 | 1 | 2 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F19.enabled-autoload | /launch?plugin_source=<own dir with invalid .plugin/plugin.json> > trust > Start Conversation > send first message (qa-loop profile, base_url http://127.0.0.1:9) | broken optional plugin skipped/reported; initialization continues (SystemPromptEvent persisted, loopback model error reached) → run 1 (attempt 1): creation -> idle conversation e04398f9; after send, banner 'Invalid JSON in …/qa-f19-bad-plugin/.plugin/plugin.json: Expecting property name enclosed in double quotes: line 2 column 1 …', 'Sending...' row and toast stay; SystemPromptEvent count 0, total events 0; status idle for >60 s. software-agent-sdk#5718 still reproduces on 1.73.1 although the issue is closed | fail | Agent Server 1.73.1 | `evidence/F19.enabled-autoload/malformed-plugin-run1.png` |
| F19.enabled-autoload | same as attempt 1, after control-openhands restart (fresh server process), new launch | as attempt 1 → attempt 2: conversation f4683484 idle after creation; after send the same 'Invalid JSON in …/qa-f19-bad-plugin/.plugin/plugin.json: Expecting property name enclosed in double quotes: line 2 column 1 (char 43)' banner, 'Sending...' row and toast; SystemPromptEvent 0 / total events 0; status idle for ~60 s | fail | sdk#6439 (which closed #5718) skips broken auto-loaded marketplace plugins and installed extensions but keeps explicitly attached plugins failing on purpose; this recipe attaches the plugin explicitly via plugin_source | `evidence/F19.enabled-autoload/malformed-plugin-run2.png` |
| F03.cancel-in-flight-run | Home > Automations row menu > Cancel run (scripted QA_F03 Sleep514, run started from detail page Run now) | toast Automation run cancelled, run CANCELLED (Cancelled by user), no python3 worker.py with this run's cwd within 5 s (automation#514 fixed) → toast 'Automation run cancelled'; run 03660e0f CANCELLED error_detail 'Cancelled by user' completed 09:04:45.374Z; sh wrapper 14230 and python3 worker.py 14240 (children of agent-server 12341) gone at t+0s and still gone at t+9s; pgrep finds no worker.py; row 'Just now · Cancelled' after reload | pass | Agent Server 1.73.1, automation 2.4.0; process trees in evidence/F03.cancel-in-flight-run/before-cancel-tree.txt and after-cancel-tree.txt. Pong steps of the bullet not driven (only the #514 Sleep514 sub-step). | `evidence/F03.cancel-in-flight-run/after-cancel.png` |
| F07.download-zip | Conversation header menu > Download (download-trajectory-button) during 3-client 20 s overlap (download-trajectory-overlap.py, SDK 1.73.1 python/httpx 0.29.0, via ingress 127.0.0.1:18810) | overlapping receivers get valid ZIPs (no corrupt 200s, 500s, 502s) and the Canvas click during the overlap saves a valid ZIP (sdk#5539 fixed by sdk#5766) → run 1: 1128 attempts, 1128 http_200, 1125 valid_zip, 3 unverified_deadline, 0 broken_zip/500/502/transport errors; click saved 121436-byte ZIP, 27 members, testzip OK, no toast. run 2: 1036 attempts, 1036 http_200, 1033 valid_zip, 3 unverified_deadline, 0 corrupt/500/502; click saved 127114-byte ZIP, 33 members, testzip OK, no toast | pass | Agent Server 1.73.1; summaries evidence/F07.download-zip/trajectory-overlap-5539-summary{,-2}.json; second screenshot during-overlap-2.png | `evidence/F07.download-zip/during-overlap.png` |
| F19.enabled-autoload | Plugins > Install magic-test (card), then corrupt all three manifests in private/plugins/installed/magic-test, start Home chat (qa-loop loopback profile) | broken installed+enabled plugin is skipped; conversation initializes (sdk#6439) → conversation 87ef68b7 went running at once; SystemPromptEvent persisted (total 4 events: SystemPromptEvent, MessageEvent, 2 state updates); no error banner; skills list has no magic-word | pass | supplementary check beyond the written recipe | `evidence/F19.enabled-autoload/broken-installed-plugin.png` |
