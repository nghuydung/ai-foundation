from text_utils import normalize_text, clean_names
from io_utils import read_json, write_json
import json
import argparse
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Đọc báo cáo thống kê record."
    )
    parser.add_argument(
        "--input",
        default="day02_report.json",
        help=" Đường dẫn file báo cáo JSON"
    )
    parser.add_argument(
        "--output",
        default="day03_report.json",
        help="Đường dẫn lưu báo cáo JSON"
    )
    args = parser.parse_args()
    print(normalize_text("  PYTHON   "))
    print(clean_names([" AN ", " ", " Bình    "]))

    try:
        report = read_json(args.input)
    except FileNotFoundError:
        print("Không tìm thấy file báo cáo.")
    except json.JSONDecodeError:
        print("File báo cáo không đúng định dạng JSON.")
    else:
        print("Tổng số record:", report["total_records"])
        print("Số record nhóm ai:", report["counts_by_category"]["ai"])
        write_json(report, args.output)
        print("Đã lưu báo cáo:", args.output)