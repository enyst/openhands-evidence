# Planning surface color roles

PR: https://github.com/OpenHands/OpenHands/pull/20376

Real DeepSeek V4.1 Flash plans were generated independently on the exact baseline and PR head through the App Proxy. On desktop (1440×1000) and phone (390×844), plan-card and composer borders remain rgb(89,127,244); Read more remains rgb(74,103,189). Read more opens the actual Planner tab on both revisions. Generated wording, wrapping and scroll position naturally differ between independent model runs; they are not claimed to be pixel-identical. The Cloud-only mode pill was not exercised live; its disabled, hover and mode branches are covered by the focused component suites and compiled scoped CSS contracts.

Model: `openhands/deepseek-v4.1-flash` via App Proxy `https://llm-proxy.app.all-hands.dev`.

Before: `cb8ba6467e424327c8470bd59d700a93e78f11e9`
After: `6f19f22062f41c5109a9d37a96bd4b42f767e6c2`

See `index.html` for the six matching color measurements and real desktop/phone captures. Download `comparison.mp4` for labelled Before/After slides with quiet generated ambience. The four `*-interaction.mp4` files show actual Read more → Planner transitions.
