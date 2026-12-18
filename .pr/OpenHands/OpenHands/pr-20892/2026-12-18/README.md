# Fixed input typography — exact-head real Canvas

Upstream https://github.com/OpenHands/OpenHands/pull/20892. AI-generated report on Engel Nyst's behalf,2026-12-18. Baseline7eb3c2b833966dd0c5032196379f40b03c039b49; head6a5f52536abbcb8ade0b53b0ffc21f4ade5d70c1. Both realCanvas+SDK1.73.1/Chrome. Originalhead64f captures were preserved locally; these HEAD images are fresh at6a5 after the test-only sibling-scale addition.

## Reproduce
Eachcheckout's own control-openhands launch --new --sdk-version1.73.1,doctor,onboard skip analytics off. Through Application settings choose Paper or OpenHands-Neutral. Open/conversations,fill testid=chat-input with unsent multiline/long-token sample,capture/read actualcomputedstyles; clearwithoutsubmit. For real supportedSayHelloStep preview go /?previewOnboardingStep=3,fill testid=onboarding-hello-input,capture withoutsubmit. Repeat1440x1000 and390x844. Read-onlyDOMmetrics; no style/event/response/backendfabrication, credentials ormodelcalls. Onlyownedheadstopped; baselinepreserved.

All8 headstates match recordedbaseline contract:16pxfont/20pxleading;composerwrapper0pxleading/pre-wrap/anywhere/break-word,desktop742x80/fourlines,phone332x140/sevenlines; nohorizontalpageoverflow. Onboarding remains native single-line input548x20 desktop259x20 phone; long sample scrolls internally1664px. Actualroot16px. Missing-model-key banner on head moves absolutecomposerY+82desktop/+126phone; size/wrapping/ink unchanged and this setupdifference is preserved, not hidden.

Scope limits: no actualsubmit/modelresponse/started-conversation head, physicaliOSor live20pxhost. Separate configuredChromiumCSSregression checked actualrenderedmarkup at16/20pxroots and foundfixed16px/unchangedflow; that is regressioncontract evidence, not liveCanvas. CompiledCSS andconsumer/policytests160passed, including allsixsiblingfixedscales/defaultremtext-base andcnprecedence. FullsourceCI/lint/app/librarybuild gates are checked separately atcurrenthead.

Callertextcolor,focus,disabled,editing/IME/submissioncode are unchanged; source-only independentreviewapproved exact6a5. This evidence proves boundedpresentation parity, not unexecutedpaths. No Notebook/release artifacts.
