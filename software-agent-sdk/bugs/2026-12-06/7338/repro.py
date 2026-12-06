"""#7338: overlapping secret occurrences are left partly in cleartext."""
from openhands.sdk.conversation.secret_registry import SecretRegistry

cases = [({"A": "abcd", "B": "cdef"}, "token=abcdef"),
         ({"A": "ab", "B": "bc"}, "-abc-"),
         ({"A": "00"}, "-000-")]
bad = 0
for secrets, text in cases:
    r = SecretRegistry(); r.update_secrets(secrets)
    out = r.mask_secrets_in_output(text)
    leaked = out.replace("<secret-hidden>", "").strip("-").replace("token=", "")
    bad += bool(leaked)
    print(f"{secrets} {text!r} -> {out!r}  cleartext left: {leaked!r}")
print("REPRODUCED:", bad == len(cases))
