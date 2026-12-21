# Verification ledger — run 2026-12-21T0910-aca57c

Revision `1c1d84fd99d6b84a45ebad15c2d7c48a44201b72`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18800.

Checks: 4 — pass 0, fail 0, blocked 4, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 0 | 0 | 3 | 0 | 0 | 0 |
| F28 | 0 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.all-hands-audit-log | Cloud part (via F25 Cloud backend) | per recipe → not reached: Cloud device flow could not be approved | blocked | Cloud device flow cannot be approved: the verify popup redirects to https://app.all-hands.dev/login?returnTo=/oauth/device/verify... (Log in with Bitbucket/GitHub/GitLab); the browser has no Cloud session and the proxy does not inject Cloud auth (curl https://app.all-hands.dev/api/organizations = 401 without a token, also 401 with $OPENHANDS_API_KEY). Needs a signed-in Cloud account. Beyond that: Cloud org with All Hands Mode on (instance feature_flags.enable_all_hands_mode absent=off; enable_service_accounts=false), an active service account, an automation running as it with all_hands_mode, a finished run's conversation opened by a Member (composer) and an Owner/Admin (audit log). | `evidence/F25.cloud-device-flow/popup.png` |
| F25.all-hands-follow-up | Cloud part (via F25 Cloud backend) | per recipe → not reached: Cloud device flow could not be approved | blocked | Cloud device flow cannot be approved: the verify popup redirects to https://app.all-hands.dev/login?returnTo=/oauth/device/verify... (Log in with Bitbucket/GitHub/GitLab); the browser has no Cloud session and the proxy does not inject Cloud auth (curl https://app.all-hands.dev/api/organizations = 401 without a token, also 401 with $OPENHANDS_API_KEY). Needs a signed-in Cloud account. Beyond that: Cloud org with All Hands Mode on (instance feature_flags.enable_all_hands_mode absent=off; enable_service_accounts=false), an active service account, an automation running as it with all_hands_mode, a finished run's conversation opened by a Member (composer) and an Owner/Admin (audit log). | `evidence/F25.cloud-device-flow/popup.png` |
| F25.cloud-device-flow | Add Backend > OpenHands Cloud > Connect (device flow approve) | popup shows Device Authorization Request / Authorize Device → popup lands on Cloud login page (Let's get started, Log in with Bitbucket/GitHub/GitLab); cancelled | blocked | Cloud device flow cannot be approved: the verify popup redirects to https://app.all-hands.dev/login?returnTo=/oauth/device/verify... (Log in with Bitbucket/GitHub/GitLab); the browser has no Cloud session and the proxy does not inject Cloud auth (curl https://app.all-hands.dev/api/organizations = 401 without a token, also 401 with $OPENHANDS_API_KEY). Needs a signed-in Cloud account. | `evidence/F25.cloud-device-flow/popup.png` |
| F28.all-hands-mode | Cloud part (via F25 Cloud backend) | per recipe → not reached: Cloud device flow could not be approved | blocked | Cloud device flow cannot be approved: the verify popup redirects to https://app.all-hands.dev/login?returnTo=/oauth/device/verify... (Log in with Bitbucket/GitHub/GitLab); the browser has no Cloud session and the proxy does not inject Cloud auth (curl https://app.all-hands.dev/api/organizations = 401 without a token, also 401 with $OPENHANDS_API_KEY). Needs a signed-in Cloud account. Beyond that: Cloud org with All Hands Mode on (instance feature_flags.enable_all_hands_mode absent=off; enable_service_accounts=false), an active service account, an automation running as it with all_hands_mode, a finished run's conversation opened by a Member (composer) and an Owner/Admin (audit log). | `evidence/F25.cloud-device-flow/popup.png` |
