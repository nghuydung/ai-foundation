from ingest_utils import prepare_record
def test_prepare_record_normalizes_unicode():
    record = {
    "id": 1,
    "text": "  Tie\u0302\u0301ng   Vie\u0323\u0302t  ",
    "source": "synthetic"
    }
    result = prepare_record(record, "data/raw/test.jsonl")
    assert result["text"] == "Tiếng Việt"

def test_prepare_record_preserves_input_and_metadata():
    record = {
    "id": 2,
    "text": "  Học   AI  ",
    "source": "synthetic"
    }
    res = prepare_record(record, "data/raw/test.jsonl")
    assert res["text_original"] == "  Học   AI  "
    assert record["text"] == "  Học   AI  "
    assert res["source"] == "synthetic"
    assert res["source_file"] == "data/raw/test.jsonl" 