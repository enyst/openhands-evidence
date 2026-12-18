# Exit-modal cleanup: CI fixture repaired

AI-generated verification on Engel Nyst's behalf, 2026-12-18.

PR: https://github.com/OpenHands/OpenHands/pull/20847 · Issue: https://github.com/OpenHands/OpenHands/issues/20844

Baseline `c4c494a0bbb8472da8a44802b2c454f6c502dedc`; current source `a5aa7083b6c73e36c735981e59053211fce2106c`.

The original nonfunctional removal remains unchanged: the exit-modal state starts false, has no true writer, and its sole unexported component is unreachable. The parent evidence directory preserves source reachability proof, 241 focused checks and genuine baseline New Chat context. No screenshot of an unreachable modal is invented.

The new source commit adds a test-only CI fix. `ExtensionsMobileHub`'s Cloud Apps case mocked the configuration flag but omitted the organization-approved Apps-list response. Its real service request therefore escaped MSW and reached the public Cloud endpoint. Local success could depend on an external failure settling before the UI wait expired; CI's one-second UI wait could expire first. This fixture gap is proven; the diagnosis does not claim that every historical CI failure had this cause.

The scoped `request:unhandled` tripwire fails **1/7** before the new handler: the Apps request is unhandled once. Supplying the actual organization list HTTP response makes all **7/7** pass, retaining the original Apps href and hidden Plugins assertions. The listener is removed in `finally`. No hook/service stub, longer timeout, weakened gate or production behavior change.

Full lint/typecheck passes: zero errors and 13 existing warnings. The original automation-events failures and the later Apps failure remain historical failures; the new head gets its own full CI run. Current CI/merge gates remain on the PR; this report does not relabel an old failure or claim a pending library build passed.
