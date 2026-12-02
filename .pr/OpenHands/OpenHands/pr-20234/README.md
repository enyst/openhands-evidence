# Image preview bounds

PR: https://github.com/OpenHands/OpenHands/pull/20234

Date: 2026-12-02. AI-generated verification report on Engel Nyst's behalf.

Baseline: `2b2e57ec8ce5d1196e5c355fd136f19e7e09a9a3`. After: `8de63c23389f5c76e593faeba6622294d7121c31`. Both exact revisions were built and launched separately with the repository's read-only `verify-openhands` CLI, real Google Chrome and real Local Agent Server **1.64.1**, selected with the documented `--sdk-version` override. This exceeds Canvas's minimum 1.63.1; the default pin is 1.65.0. All screenshots use the Paper theme.

## Observed results

Desktop 1440x1000, phone 390x844, short phone 390x600: before and after measurement JSON matches exactly. Two large disposable images (landscape 1800x1200 and portrait 1200x1800) were placed in a real idle conversation using the Agent Server initial-message API with `run: false`. This is precondition arrangement, not proof of sending through the composer or successful model execution. Then Canvas's actual thumbnail buttons opened the lightboxes. Escape, the close button and backdrop dismissal succeeded. At desktop, the landscape image measured 1296x864 and the portrait 600x900; the 90vw and 90vh bounds each constrain an image. Phone images stay inside the corresponding viewport limits. The selected local model is pointed at unused loopback port 9; no paid or external model was used. A model's image-support warning may be visible behind the overlay and is outside this layout check.

[Before / After video](before-after.mp4) contains actual desktop recordings, labels and a quiet generated ambience tone. Screenshots cover all three viewport sizes.

Focused tests: **74 passed**. Compiled-library CSS and ESLint ownership are exercised by existing functional-contract suites. Full local lint and formatting passed with zero errors and **132 warnings** (134 on baseline); final contract relocation was rechecked with the focused suites. Both production app builds passed. The two independent branches combine cleanly via merge-tree.

## Reproduce and limits

Use the committed lockfile (`npm ci --ignore-scripts`), `npm run make-i18n`, and the focused `arbitrary-values-lint.test.ts` / `vite-config.test.ts` suites plus image-preview.test.tsx. Launch each revision with `control-openhands launch --new --sdk-version 1.64.1`, run `doctor`, then `onboard --skip`. Use `browser viewport` for the stated sizes. Create two images with `control-openhands fixture image --width 1800 --height 1200` and `--width 1200 --height 1800`. Arrange a disposable conversation with `api POST /api/conversations --write`, a local workspace, an Agent with no tools and a local-only LLM, and `initial_message` containing the two image data URLs with `run: false`. Open `/conversations/<id>`, click each `testid=expand-image-button`, read computed bounds on `testid=image-lightbox >> img`, and dismiss through Escape, close, and backdrop.

Cloud, ACP model execution, other themes and an embedded host were not exercised. These changes only name exact CSS values; no API, dependency, color or state behavior changed. The library stylesheet is covered by the compiled/scoped CSS test.

The verification harness currently generates a hex `OH_SECRET_KEY` rejected by secret serialization in both attempted Agent Server 1.65.0 and 1.64.1 runs. Secret-bearing profile setup therefore failed before these captures. No verification files were modified to work around that mismatch; the image fixture uses the ordinary idle-conversation API without saving secrets. No run state, keys or raw conversation export is published.
