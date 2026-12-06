# move model picker scrolling into named classes

PR: https://github.com/OpenHands/OpenHands/pull/20386

All 13 target observations match exactly: 18rem list caps, overflow-y:auto and overscroll-behavior:contain; measured profile-menu caps of 548px, 506.4px and 253px. Provider/model lists and the real home profile popover are exercised. Free-model badges are absent from this catalog state; the measured badge offset is covered by the existing model-selector suites plus the shipped scoped left-variable contract.

- Before: `cb8ba6467e424327c8470bd59d700a93e78f11e9`
- After: `01d8974a56c3b4179c8a839b83dec98cc1a09310`
- Runtime: Agent Server 1.66.0 / automation 1.39.0, real isolated local services.
- View `index.html` for the before/after comparison, source links and computed observations.
- Download `comparison.mp4`; it uses real captures with Before/After titles and very quiet generated ambience.
