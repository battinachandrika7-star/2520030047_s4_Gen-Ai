"""Masking (Week 1). Restoration for allowed roles is added in Week 2."""
from .detector import Entity

ACTIONS = ("mask", "redact", "allow")


def mask(text, entities, actions=None, counters=None, vault=None):
    """Replace entities according to the action chosen for their type.

    mask   -> numbered placeholder such as [EMAIL_1]; the real value goes in the vault
    redact -> [REDACTED]; the value is not kept anywhere
    allow  -> value left untouched
    Returns (masked_text, vault).
    """
    actions = actions or {}
    counters = counters if counters is not None else {}
    vault = vault if vault is not None else {}
    for action in actions.values():
        if action not in ACTIONS:
            raise ValueError(f"Unknown action: {action}")
    out, pos = [], 0
    for e in entities:
        out.append(text[pos:e.start])
        pos = e.end
        action = actions.get(e.type, "mask")
        if action == "allow":
            out.append(e.value)
        elif action == "redact":
            out.append("[REDACTED]")
        else:
            counters[e.type] = counters.get(e.type, 0) + 1
            key = f"{e.type}_{counters[e.type]}"
            vault[key] = {"value": e.value, "type": e.type, "sensitivity": e.sensitivity}
            out.append(f"[{key}]")
    out.append(text[pos:])
    return "".join(out), vault
