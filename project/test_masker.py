import pytest
from app.detector import detect
from app.masker import mask

TEXT = "Email ravi.kumar@acme.in, card 4111 1111 1111 1111, backup a@b.com"


def test_mask_uses_numbered_placeholders_and_hides_values():
    masked, vault = mask(TEXT, detect(TEXT))
    assert "[EMAIL_1]" in masked and "[EMAIL_2]" in masked and "[CARD_1]" in masked
    assert "ravi.kumar@acme.in" not in masked
    assert vault["EMAIL_1"]["value"] == "ravi.kumar@acme.in"


def test_redact_keeps_nothing():
    masked, vault = mask(TEXT, detect(TEXT), actions={"CARD": "redact"})
    assert "[REDACTED]" in masked
    assert not any(v["type"] == "CARD" for v in vault.values())


def test_allow_leaves_value():
    masked, _ = mask(TEXT, detect(TEXT), actions={"EMAIL": "allow"})
    assert "ravi.kumar@acme.in" in masked


def test_unknown_action_is_rejected():
    with pytest.raises(ValueError):
        mask(TEXT, detect(TEXT), actions={"EMAIL": "delete"})
