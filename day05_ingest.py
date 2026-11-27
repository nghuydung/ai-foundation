import json
import logging
from text_utils import normalize_whitespace, normalize_document_text
from pathlib import Path
from ingest_utils import prepare_record
from io_utils import write_json

if __name__ == "__main__":
    path = Path("data") / "raw" / "documents.jsonl"
    cleaned_records = []

    with path.open("r", encoding="utf-8") as f:
        for line_number, i in enumerate(f, start = 1):
            if(i.strip() == ""):
                continue
            try:
                record = json.loads(i)
            except json.JSONDecodeError:
                logging.warning(f"dòng {line_number}: JSON sai cú pháp")
                continue

            if not isinstance(record, dict):
                logging.warning(f"dòng {line_number}: record phải là object json")
                continue
            
            text = record.get("text")
            if not isinstance(text, str):
                logging.warning(f"dòng {line_number}: text bị thiếu hoặc kh phải chuỗi")
                continue

            if text.strip() == "":
                logging.warning(f"Record ID {record['id']} : text rỗng")
                continue

            cleaned = prepare_record(record, str(path))
            cleaned["source_line"] = line_number
            cleaned_records.append(cleaned)
            print(cleaned)
            
            
        output_path = Path("outputs") / "day05" / "from_jsonl.json"
        output_path.parent.mkdir(parents=True, exist_ok=True)
                    
        report = {
            "total_records": len(cleaned_records),
            "records": cleaned_records
            }
                    
        write_json(report, str(output_path))
        print("Đã lưu:", output_path)