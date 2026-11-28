from io_utils import read_json, write_json
import json
import pytest

def test_json_round_trip(tmp_path):
    path = tmp_path / "report.json"
    data = {"text" : "Tiếng Việt", "total_records": 2}
    write_json(data, str(path))
    actual = read_json(str(path))
    assert actual == data

def test_read_json_missing_file(tmp_path):
    path = tmp_path / "missing.json"
    with pytest.raises(FileNotFoundError):
        read_json(str(path))

def test_read_json_invalid_content(tmp_path):
    path = tmp_path / "invalid.json"
    path.write_text('{"text":}', encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        read_json(str(path))