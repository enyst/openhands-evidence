# use named automation activity bar geometry

PR: https://github.com/OpenHands/OpenHands/pull/20384

Actual script automations are imported through the UI and dispatched, using the official print-pong tarball. Runs are cancelled where still pending/running to keep the check bounded. Unhovered, hovered, and keyboard-focused states are measured separately on desktop and phone. Radius stays 1px; scale stays 1.4 x 1.15; the 100ms transform transition and actual bar navigation are retained. Bar height and status come from real runs and are not an assertion that independent runs have identical durations. No LLM is used.

- Before: `cb8ba6467e424327c8470bd59d700a93e78f11e9`
- After: `f913926418137f10f5e566bd91bd17da2d7f4e62`
- Runtime: Agent Server 1.66.0 / automation 1.39.0, real isolated local services.
- View `index.html` for the before/after comparison, source links and computed observations.
- Download `comparison.mp4`; it uses real captures with Before/After titles and very quiet generated ambience.
