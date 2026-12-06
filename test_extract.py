import extract

def test_extracts_last_object():
    text = "Answer text.\n{\"memory\": {\"facts\": [\"a\"]}}"
    result = extract.extract(text)
    assert result == {"memory": {"facts": ["a"]}}

def test_returns_none_when_missing():
    assert extract.extract("no json here") is None
