from pathlib import Path

if __name__ == "__main__":
    folder = Path("outputs") / "day04"
    print("trước khi tạo", folder.exists())
    folder.mkdir(parents= True, exist_ok= True)
    print("sau khi tạo", folder.exists())
    print("là thư mục ? :", folder.is_dir())

    report_path = folder / "report.json"
    print("File báo cáo tồn tại:", report_path.exists())

    note_path = folder / "note.txt"
    note_path.write_text("Hôm nay học pathlib", encoding="utf-8")
    content = note_path.read_text(encoding="utf-8")
    print("nội dung học hôm nay:", content)
    print("file ghi chú tồn tại", note_path.exists())