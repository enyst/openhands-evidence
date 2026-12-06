# name settings control weight and menu width

PR: https://github.com/OpenHands/OpenHands/pull/20380

The actual Model Router actions menu stays 160px wide on desktop and phone, with keyboard navigation and Escape dismissal exercised. The beta weight becomes the standard font-medium token (500 by default); isBeta currently has no production caller, so that variant is covered by its existing component suite and shipped CSS rather than claimed as a reachable page.

- Before: `cb8ba6467e424327c8470bd59d700a93e78f11e9`
- After: `502a3a19eb1c64c3781925aade71f9ea582db845`
- Runtime: Agent Server 1.66.0 / automation 1.39.0, real isolated local services.
- View `index.html` for the before/after comparison, source links and computed observations.
- Download `comparison.mp4`; it uses real captures with Before/After titles and very quiet generated ambience.
