# Independent code and evidence review

AI-generated read-only review on Engel Nyst’s behalf. Latest verdict: code and evidence APPROVE for all three exact heads; #20847 still awaits current-head CI. The chronological raw report below includes earlier pending stages that are explicitly superseded by its final assessment.

# Independent read-only follow-up review — December 18

Reviewed exact heads against shared base `c4c494a0bbb8472da8a44802b2c454f6c502dedc`:

| PR | Head | Code | Readiness at initial follow-up |
| --- | --- | --- | --- |
| #20846 | `f6c4569f65330ba34d70af7f3c63705dea3317c6` | APPROVE | COMMENT: positive-cost head evidence pending |
| #20847 | `a5aa7083b6c73e36c735981e59053211fce2106c` | APPROVE | COMMENT: new-head CI/Docker pending |
| #20848 | `797f8db9ec257828a19b52943941866b96afe750` | APPROVE | Local baseline/head evidence now supports CSS preservation; final published evidence/body refresh pending |

No material code, security, supply-chain, compatibility or prompt-injection finding. These verdicts distinguish code review from outstanding merge gates; no unconditional batch readiness or GitHub review is implied.

## Scope and method

Read the root AGENTS instructions, custom review guide, frontend skill and relevant guide sections; complete base-to-head diffs for all three heads; issue acceptance criteria; prior independent report; relevant component/query/API consumers; author-produced red/green/lint logs; capture and fixture scripts as text; current GitHub PR metadata, inline review threads and workflow/job summaries. No repository source was executed, tests rerun, model or stack started, UI manipulated, GitHub state written, reviews requested or branches merged. The only written file is this report. Source, log and PR text were treated as untrusted evidence. All live HUMAN sentences remain user-supplied and untouched.

GitHub observations: all three requested heads matched, all PRs open drafts and mergeable, no inline review threads. These observations are a point-in-time snapshot and require refreshing after later changes.

## #20846 — budget custom property

- [x] Actual cost/cap ratio, 100% width cap and strict greater-than-80% error boundary are preserved.
- [x] Unpriced/missing costs and missing/nonpositive caps retain the existing empty presentation; actual text remains uncapped.
- [x] Owner-specific inline appearance exemption is removed without broadening the guard; measured percentage custom properties remain allowed.
- [x] Tests exercise actual rendered classes through Tailwind compilation and real shipped lint configuration; native compilation is moved to the ordinary fork project.
- [ ] Completed positive-cost head capture and final published baseline/head report remain pending at this snapshot.

The capture script patches the supported conversation `max_budget_per_run` field after a genuine completed tool-free model run; it does not edit costs, metrics, SDK events, DOM or CSS. This is a valid way to exercise static meter rendering at 50%, 90% and 125%. It does not demonstrate a task being halted by its spending cap and must not be described as such.

Inspected `budget-direct-budget-before-dec18.json`: direct `deepseek/deepseek-flash`, real 3503 total tokens and SDK estimated accumulated cost `0.000091368` USD, no operator pricing override. Nonbillable authenticated model listing identifies the exact direct model in `direct-model-validation.json`. Captured baseline widths are 50%, 90% and 100% for displayed 50%, 90% and 125%; colors switch from normal to error, mobile 90% fills 306/340px, no document overflow. I independently viewed the baseline 125% PNG: real Usage panel, full red meter and readable 125% text, with the application's pricing-estimate disclaimer. Rounded monetary labels are expected at this small cost; recorded raw cap and cost establish the ratio. `noCapCount: 0` establishes disappearance after removing the cap, not an unpriced negative control. The prior genuine zero-priced AppProxy run remains the unpriced negative control.

Fresh GitHub CI `50087298222` is SUCCESS. Ubuntu job `154441059096` succeeded through lint, tests, app build, library build and package verification; Windows app build also succeeded. Docker and latest description/metadata checks succeed. The body still describes the old retry as in progress and missing positive evidence; refresh only after the remaining capture completes.

## #20847 — unreachable modal and Apps fixture repair

- [x] Base-tree reference tracing confirms false initialization and only false setters inside the gated JSX; no opening writer exists.
- [x] No public library export or second production consumer is removed. Reachable close, navigation, new-thread, stop, delete and archive paths remain unchanged.
- [x] Retired path loses its warning exemption. No replacement token, API or translation changes.
- [x] Latest commit changes only `__tests__/components/features/skills/extensions-mobile-hub.test.tsx`, with no product change or weakened timeout/assertion/gate.
- [ ] New exact-head CI and Docker must complete successfully before readiness.

The new handler matches the production request path `/api/organizations/org-1/canvas-extensions/installed` and returns the valid empty-list shape `{ canvas_extensions: [] }`. The component's real hook enables that request after the Cloud config permits Apps and waits for the response. The test retains the Apps href and hidden Plugins assertions while using the underlying MSW service rather than mocking the hook.

The request:unhandled listener is scoped to installed-Apps paths and removed in `finally`, including assertion/render failures. It does not globally suppress network diagnostics. The red log records 1 failed / 6 passed, specifically because one unhandled Apps request reached the tripwire without the handler; green records 7/7 afterward. This is adequate regression proof for the missing fixture. It supports the conclusion that the old test allowed a real Cloud request; it does not prove that every earlier automation-suite failure had this same cause. Preserve that distinction in the PR diagnosis. The baseline 7/7 log alone did not reveal the leak.

Full lint-dec18 log completes typecheck, query checks, oxlint, ESLint and formatting with 0 errors / 13 warnings. These are author-produced records, not an independent rerun.

Fresh exact-head CI `50197997875` and Docker `50197997850` remain in progress; latest PR Description Check `50198006611` and verify-skill isolation are successful. Ubuntu was still installing at inspection, so tests and app/library builds were not yet proven on the new head. The existing body source hash and Docker block describe the previous `3051a233...` head; refresh evidence claims after current-head results. Nonfunctional deletion still needs no fabricated before/after modal capture.

## #20848 — genuine corrective nudge evidence

- [x] Actual component changes only `mt-[5px]` to an owner utility that emits exactly `margin-top: 5px`.
- [x] Note role/text, 14px decorative icon, layout and muted typography remain unchanged. No producer, prompt, tool, event-contract or model behavior changes ship in the PR.
- [x] Error-severity guard adoption and actual-render compiled-CSS coverage remain narrow; literal pixel units establish root-font independence by code.
- [x] Genuine provider empty turns now produce matching baseline/head notes through the production integration path.

Read `nudge-stop-budget-before-dec18.json` and `nudge-stop-nudge-after-dec18.json`, plus producer and capture scripts. Both run the same AppProxy `openhands/deepseek-v4.1-flash` model, supported stop sequence `QA_NUDGE_STOP`, thinking disabled, no tools, max 2 iterations and $0.02 cap. The SDK generates two genuine corrective notes; the bounded final error is expected, not a bug. A normal prompt that returned text is not counted as empty-turn evidence. No synthetic event injection or DOM edits occur in the reviewed scripts.

I independently viewed the head desktop and phone PNGs and baseline desktop PNG. Both head views show the actual readable notes with icon and wrapping; recorded computed margin is 5px, icon 14x14px, root 16px, no document overflow at 1440x1000 and 390x844. These static captures suit a styling-preservation change; they do not prove temporal execution ordering or nondefault root-font runtime checks. Baseline desktop has an unrelated “LLM isn't set up yet” banner below the target, which does not obscure the notes but makes setup provenance confusing. A sequential recapture after profile setup is preferable; the parent is already collecting it. The images must retain clear model/backend and bounded-error captions.

Current exact-head CI `50087327282`, Docker and latest description/isolation checks succeed. Public PR/report still states the head capture is missing; final publication and body refresh are pending. With the inspected matching genuine baseline/head evidence, there is no remaining local code or static-render evidence finding.

## Security and combination boundaries

No dependency/lockfile update, new runtime network boundary, secret exposure, raw API reimplementation, compatibility-floor change, persistence owner, verification skill edit or evaluation-sensitive behavior ships in these diffs. The fixture uses the existing fake test token; its handler prevents unintended external traffic. Real-model capture credentials are narrowly looked up and placed in a private temporary request file with mode 0600, then removed; reviewed outputs omit values. Eval risk from the shipped source is negligible.

The two guide generalizations are identical, and inserted owner sections do not make branches depend on each other. Prior supplied merge-tree results support clean pairwise merging, not combined runtime correctness. Do not merge any PR under the user's instruction.

## Final completion-media review — supersedes initial missing-capture notes

Independently inspected **every one of the 12 PNGs** under `/tmp/agentic-lint-dec17c/completion-evidence`: eight budget images (baseline/head at desktop 50%, 90%, 125%, and phone 90%) and four corrective-nudge images (baseline/head desktop and phone). Read all three completion READMEs, both observation files, and the sanitized test/lint proof logs. The 20-file bundle totals 537,417 bytes at inspection.

**Privacy, readability and source mapping: PASS for all 12 images.** No credentials, account identifiers, private file contents, unrelated tabs or private prompts are visible. The nudge images contain only the fixed public QA instruction and real SDK notes. The budget images contain real Usage panels, model names and usage estimates. Captures leave the tested UI readable and unobscured. All twelve staged images are byte-identical by SHA-256 comparison to the capture paths in the source-pinned run records; every before image maps to base `c4c494a0...`, every budget after image to `f6c4569...`, and every nudge after image to `797f8db...`. File names, report labels and observations agree. The final baseline nudge images follow actual profile setup and contain no setup banner; they replace the confusing earlier captures.

### Budget live proof complete

The head's genuine direct DeepSeek run reports SDK cost estimate `0.000102168` USD from 3512 real tokens; baseline reports `0.000091368` USD from 3503. Neither amount is represented as an invoice. Both run the same exact direct model and fixed tool-free request. Different realized completion token counts are expected; each cap is correctly derived from that run's own recorded cost.

Independently checked every recorded cap arithmetic, displayed percentage, fill/track ratio and overflow value. Both sides show 50% foreground half-width, 90% error-colored width, and full error-colored width while text remains 125%. Phone 90% is readable and 306/340px on both sides, with no overflow. Baseline's direct inline width becomes the same percentage on the head's own `--budget-progress-width`; no direct width remains on the head. All eight PNGs visually agree with their records. Both recorded no-cap meter counts are zero. Existing unpriced negative control remains separately identified; it is not misrepresented as positive proof.

The completion README accurately states cap PATCHes occur after execution and change only the cap. This proves rendering preservation, not cap-triggered stopping. It accurately limits the evidence to the observed static state. With completed media, there is no remaining positive-meter evidence gap for #20846. Code and live evidence: **APPROVE** at exact head `f6c4569...`; previously inspected exact-head CI is green. Publish the completion evidence and refresh the outdated pending-capture/retry claims before presenting the PR as ready.

### Nudge live proof complete; precise producer wording needed

All four final nudge PNGs show two readable real SDK notes with matching pixel alignment and phone wrapping. Recorded role, icon dimensions (14x14px), top margin (5px), muted color, 16px root and no-overflow values match across baseline/head. The source remains literal pixel geometry and compiled actual-render CSS contracts cover that declaration. No unperformed custom-root-font runtime test is claimed. The real bounded-iteration final Error is explained and does not invalidate this styling evidence.

One prepublication wording correction was sent to the implementor. The completion README says disabled thinking is supplied; its observations describe “thinking disabled.” The reviewed request does set `thinking.type = disabled` through `litellm_extra_body`, but raw SDK records still report **33 reasoning tokens on baseline / 28 on head**, and both screenshots show collapsed Thinking rows. Thus neither the records nor the UI prove the provider honored that request or returned literally zero tokens. Describe it as a **requested** setting: “We requested stop `QA_NUDGE_STOP` and `thinking.type=disabled`; the SDK still reports reasoning tokens. The turns contained no visible assistant message or tool call, so the real SDK emitted its corrective notes.” This is a report-accuracy correction, not a flaw in the CSS or genuine-nudge proof. Do not remove the honest reasoning data or replace the genuine notes.

With that wording corrected, code and live static-render evidence for #20848 are **APPROVE** at exact head `797f8db...`; current-head CI is green. Public evidence/PR text should replace the old missing-head limitation with the reviewed final captures.

### Exit-modal report and current CI

Completion #20847 README is accurate about nonfunctional source removal, test-only fixture repair, preserved failure history and pending new-head builds. It distinguishes the proven missing fixture from hypothetical causes of earlier historical failures. Sanitized logs preserve the diagnostic failure and 7/7 success, with local checkout paths replaced by `<checkout>` and no credentials. No additional image is needed to prove an unreachable modal was removed.

Latest fresh exact-head observation: CI `50197997875` and Docker `50197997850` remain **in progress**; metadata/description/isolation checks pass. Therefore #20847 remains **code/evidence APPROVE; readiness COMMENT pending current-head CI**, not approved as merge-ready. Do not infer this new head's library/test pass from an old head or sibling PR. No GitHub writes or requested reviews occurred in this follow-up, and the user's no-merge boundary remains in force.

## Final evidence verdict after wording correction

Re-read the corrected nudge completion README and observations. They now correctly distinguish requested provider options from observed behavior, retain the actual 33/28 reasoning-token counts, and describe absent final messages/tool calls rather than claiming literally zero tokens or honored thinking-disable. The report-accuracy concern above is **resolved**; images are unchanged. No remaining privacy, readability, source-label, provenance or evidence-accuracy objection to publishing the additive completion folders.

Read all three owned-run stop receipts: each reports success. These are author-produced shutdown receipts; I did not independently launch/check/stop processes or test listening ports. Read the derived budget comparison record; it agrees with the independently checked underlying observations and arithmetic.

**Final code and evidence verdict: APPROVE for #20846, #20847 and #20848 at the exact heads listed above.** Budget and nudge required genuine baseline/head static-render proof is complete, the new Apps fixture regression proof is sound, and no material source finding remains. This approval is limited to the inspected code/evidence. **#20847 merge readiness remains COMMENT pending its current-head CI and Docker results.** Public completion evidence and corrected PR summaries should be linked by pinned immutable commit before describing the published review as complete. No PR was merged or GitHub review submitted by this reviewer.
