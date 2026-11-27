import csv
import logging
from text_utils import normalize_document_text
from pathlib import Path
from ingest_utils import prepare_record
from io_utils import write_json

if __name__ == "__main__":
    path = Path("data") / "raw" / "documents.csv"
    cleaned_records = []

    with path.open("r", encoding="utf-8", newline = "") as f:
        reader = csv.DictReader(f)
        for i in reader:
            try:
                i_id = int(i["id"])
            except ValueError:
                logging.warning(f"id k chuyển được thành số {i['id']}")
                continue

            clean = prepare_record(i, str(path))
            clean["id"] = i_id
            cleaned_records.append(clean)
            print(clean)

        output_path = Path("outputs") / "day05" / "from_csv.json"
        output_path.parent.mkdir(parents=True, exist_ok=True)
                    
        report = {
            "total_records": len(cleaned_records),
            "records": cleaned_records
            }
                    
        write_json(report, str(output_path))
        print("Đã lưu:", output_path)
