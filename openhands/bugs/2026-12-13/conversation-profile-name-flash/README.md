# Conversation "Add LLM Profile": name-taken error flashes after a successful add

Found by the verify-openhands daily map pass on OpenHands/OpenHands main@720355c9 (Agent Server 1.69.0).

- `flash-frame.png`: frame 4 (0.4 s after clicking Add LLM Profile) of `before-flash.webm`: the Profile Name field shows "An LLM profile with this name already exists…" for the profile that was just saved.
- `observe-before.json`: `control-openhands browser click 'testid=conversation-llm-submit-new' --observe 'testid=conversation-configuration-modal >> role=alert'`: the alert is present at 190 ms and gone at 577 ms.
- `after-submit.png`: the end state, "Added QA_flash_1 to this conversation."
