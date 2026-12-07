# style MCP catalog badge colors and masks through variables

PR: https://github.com/OpenHands/OpenHands/pull/20429

All observed badge properties match across DeepSea, Neutral, Neo, Light+, Solarized Light and Paper, including Neutral/Paper phone views. GitHub/Resend retain theme-aware white-mark masking; Stripe retains its catalog image/background; Slack retains its bundled SVG and brand background. Mask image, contain sizing, no-repeat, centered position, ink, background and badge dimensions match. The install header is also opened and cancelled without installing integrations or submitting credentials. Missing/custom fallbacks and caller layout/color precedence are covered by the component suite and compiled scoped CSS. No LLM is used.

Before: `f21a48ed889767716a06bac8d69fcb9096a45be8`
Captured after: `69d1dec8b1f97cb93b16d92ca3cf1d41118f0005`
Current PR head: `3857fc12c6d561babdc54e8a7cdef45869e8e8cd`

Captured appearance source is byte-identical to the final head; intervening changes only relocate guide/guard registrations. See index.html, measurements.json and verification.json. Download comparison.mp4 for labelled Before/After slides with quiet ambience.
