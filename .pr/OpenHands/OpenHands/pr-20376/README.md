# name planning surface color roles

PR: https://github.com/OpenHands/OpenHands/pull/20376

PARTIAL LIVE VERIFICATION. The actual idle plan-mode composer retains its 1px rgb(89,127,244) border on desktop and phone. No prompt is sent. The generated plan preview and Cloud-only mode pill are not demonstrated here. DeepSeek rejected the verification call with Insufficient Balance. This PR stays draft pending the remaining evidence; the compiled CSS and focused component suites pass.

- Before: `cb8ba6467e424327c8470bd59d700a93e78f11e9`
- After: `6f19f22062f41c5109a9d37a96bd4b42f767e6c2`
- Runtime: Agent Server 1.66.0 / automation 1.39.0, real isolated local services.
- View `index.html` for the before/after comparison, source links and computed observations.
- Download `comparison.mp4`; it uses real captures with Before/After titles and very quiet generated ambience.
