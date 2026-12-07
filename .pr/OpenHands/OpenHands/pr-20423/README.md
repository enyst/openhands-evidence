# keep settings menu placement in CSS variables

PR: https://github.com/OpenHands/OpenHands/pull/20423

All eight menu observations match exactly across LLM profiles, agent profiles, provider connections and model routers at desktop and phone sizes. Measured fixed coordinates, the 8px anchor gap, z-index 9999, widths and initial focus are preserved. The existing provider-connection first-action focus bug (#18204) remains unchanged: focus stays on its trigger on both revisions. Unanchored rendering and action/disabled/keyboard paths are also covered by the focused suites. Local provider fixtures use a harmless dummy key and a refused loopback URL; no model is called.

Before: `f21a48ed889767716a06bac8d69fcb9096a45be8`
Captured after: `3076429edbbbd8b4b9f688e1554bce40568967f8`
Current PR head: `a2333f0082927882ab7b37b553574246e1fd3a48`

Captured appearance source is byte-identical to the final head; intervening changes only relocate guide/guard registrations. See index.html, measurements.json and verification.json. Download comparison.mp4 for labelled Before/After slides with quiet ambience.
