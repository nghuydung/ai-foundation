from text_utils import normalize_document_text


def prepare_record(record: dict, source_file: str) -> dict:
    """Chuẩn hóa record đã kiểm tra và bổ sung đường dẫn nguồn."""
    t = record.copy()
    t["text_original"] = record["text"]
    t["text"] = normalize_document_text(record["text"])
    t["source_file"] = source_file
    return t