import json
from pathlib import Path
from text_utils import normalize_document_text
from ingest_utils import prepare_record
from io_utils import write_json
if __name__ == "__main__":
    path = Path("data") / "raw" / "documents.json"

    with path.open("r", encoding="utf-8") as f:
        records = json.load(f)

    cleaned_records = []

    for record in records:
        cleaned = prepare_record(record, str(path))
        cleaned_records.append(cleaned)
        print(cleaned)

    output_path = Path("outputs") / "day05" / "from_json.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    report = {
        "total_records": len(cleaned_records),
        "records": cleaned_records
    }

    write_json(report, str(output_path))
    print("Đã lưu:", output_path)