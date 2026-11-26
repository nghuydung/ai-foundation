import logging
from pathlib import Path
def read_note(path: Path)-> str | None:
    """Đọc ghi chú, trả về None nếu k tìm thấy file"""
    try:
        content = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        logging.error(f"Không tìm thấy file: {path}")
        return None
    if content.strip() == "":
        logging.warning(f"file rỗng: {path}")
    else:
        logging.info(f"đọc file thành công: {path}")
    return content

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )
    folder = Path("outputs") / "day04"
    empty_path = folder / "empty.txt"
    empty_path.write_text("", encoding="utf-8")
    read_note(empty_path)
    read_note(folder / "note.txt")
    read_note(folder / "missing.txt")