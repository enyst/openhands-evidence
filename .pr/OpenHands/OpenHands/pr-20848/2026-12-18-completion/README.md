# Corrective nudge: same 5px offset

AI-generated verification on Engel Nyst's behalf, 2026-12-18.

PR: https://github.com/OpenHands/OpenHands/pull/20848 · Issue: https://github.com/OpenHands/OpenHands/issues/20845

Baseline `c4c494a0bbb8472da8a44802b2c454f6c502dedc`; current source `797f8db9ec257828a19b52943941866b96afe750`.

Genuine baseline/head SDK corrective nudges in standalone Canvas, Agent Server/SDK 1.71.1, installed Google Chrome, Paper theme. Both use `openhands/deepseek-v4.1-flash` through App Proxy with the same confined, tool-free request. A supported provider stop sequence `QA_NUDGE_STOP` and a request to disable thinking are supplied through `litellm_extra_body`; the prompt requests exactly that stop text. The real provider returns turns with no final message/tool call; the SDK itself emits the two corrective notes. Reported reasoning-token counts do not establish that the proxy honored the thinking setting. No provider response, assistant event, metrics or DOM is fabricated. A prior natural empty-response prompt returned text and was not accepted as nudge evidence.

The two-iteration limit deliberately ends the fixture in Error after those empty turns; this is not a product regression or a failed styling assertion. The $0.02 cap, tools=[], and fixed public QA prompt bound the task. Profile setup was completed before the final baseline capture; earlier setup-banner captures are not used here.

| Observation | Baseline | Head |
|---|---|---|
| Note role | note | note |
| Icon top margin | 5px | 5px |
| Icon size | 14×14px | 14×14px |
| Muted color, Paper | rgb(97,84,72) | rgb(97,84,72) |
| Desktop / phone | 1440×1000 / 390×844 | 1440×1000 / 390×844 |
| Page overflow | none | none |

## Desktop: before / after
![Before: arbitrary class, 5px](before-desktop.png)
![After: named utility, same 5px](after-desktop.png)

## Phone: before / after
![Before: phone](before-phone.png)
![After: phone](after-phone.png)

The source replaces `mt-[5px]` with `corrective-nudge-icon-offset`; the utility retains literal `margin-top:5px`. No change to note text, accessibility, icon sizing or layout. Local 203 focused tests and full lint passed at this unchanged head. The existing CSS contract compiles the actual rendered class and retains the absolute-pixel declaration. This capture proves the observed 16px-root desktop/phone behavior, not an unperformed custom-root-font live test.
