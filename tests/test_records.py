from day02_records import clean_records, deduplicate_records

def test_clean_empty():
    result = clean_records([])
    assert result == []
def test_clean_missing_category():
    records = [
        {"id": 1, "text": "Python", "source": "synthetic"}
    ]
    res = clean_records(records)
    assert res == []
def test_deduplicate_keeps_first():
    records = [
        {"id": 1, "text": "Python"},
        {"id": 1, "text": "AI"},
        {"id": 2, "text": "SQL"}
    ]

    result = deduplicate_records(records)

    assert result == [records[0], records[2]]
def test_clean_unknown_category():
    records = [
        {"id": 1, "text": "Python", "category": "unknown"}
    ]

    result = clean_records(records)
    assert result == []

def test_clean_preserves_original():
    records = [
    {"id": 1, "text": "  Python  ", "category": "ai"}
    ]
    result = clean_records(records)
    assert result[0]["text"] == "Python"
    assert records[0]["text"] == "  Python  "