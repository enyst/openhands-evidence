# Evidence: steer, queue or interrupt in Canvas

AI-generated on Engel's behalf, 2026-12-15. Canvas branch OpenHands/OpenHands claude/project-thread-il1vnw @7f00130 (first screenshots at @64de97a, before the menu got room for its Alt+Enter hint), Agent Server from OpenHands/software-agent-sdk#7596. Live runs with verify-openhands (control-openhands), real DeepSeek model (deepseek-flash), Paper theme.

1. The "Queue messages" switch on Settings > Experimental.
2. While the agent works, Send gets a menu: "Send when it finishes" (Alt+Enter) and "Stop and send".
3. Two messages queued (one from the menu, one with Alt+Enter) wait above the message box.
4. One removed.
5. When the turn ends, the queued message starts its own turn and is answered.
6. Send now steers a queued message into the running turn; the reply says STEERED.
7. After Stop, the held message explains it waits.
8. Edit puts the text back into the composer and takes it out of the queue.
9. Stop and send interrupts a 120 s command; the agent replies INTERRUPTED.
10. Switch off: plain Send, no menu, while the agent works.

walkthrough.mp4: narrated walkthrough (Kokoro af_heart narration, quiet pad; idle waits cut).
Not shown: an ACP agent (Send labeled "Send (stops the agent first)", menu without "Stop and send"), covered by unit tests only.
