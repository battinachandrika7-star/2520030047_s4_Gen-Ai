from app.detector import detect


def types(text):
    return [e.type for e in detect(text)]


def test_email_and_phone():
    assert types("Mail ravi.kumar@acme.in or call +91 98765 43210") == ["EMAIL", "PHONE"]


def test_aadhaar_spaced_and_unspaced():
    assert types("ID 2345 6789 0123") == ["AADHAAR"]
    assert types("ID 234567890123") == ["AADHAAR"]


def test_pan_is_case_insensitive():
    assert types("PAN ABCDE1234F and abcde1234f") == ["PAN", "PAN"]


def test_card_is_not_mistaken_for_aadhaar():
    assert types("Card 4111 1111 1111 1111") == ["CARD"]


def test_api_key_and_name():
    assert types("Ravi Kumar uses sk-test9f8a7b6c5d4e3f2a1b") == ["NAME", "API_KEY"]


def test_clean_text_has_no_entities():
    assert detect("Please summarise the meeting notes.") == []
    assert detect("") == []
