from collections import Counter, defaultdict
import json

def count_by_category(records):
    cnt = Counter([r["category"] for r in records])
    cnt = dict(cnt)
    return cnt
def clean_records(records):
    cleaned = []

    for r in records:
        item = r.copy()
        item["text"] = item.get("text","").strip()

        if item["text"] != "" and item.get("category") in {"ai", "code", "data"}:
            cleaned.append(item)

    return cleaned
categories = ["ai", "code", "data"]

def deduplicate_records(records):
    seen_ids = set()
    unique = []
    for i in records:
        if i["id"] not in seen_ids:
            unique.append(i)
            seen_ids.add(i["id"])
    return unique

def group_ids_by_category(records):
    groups = defaultdict(list)
    for i in records:
        groups[i["category"]].append(i["id"])
    return dict(groups)

if __name__ == "__main__":
    records = [
        {
            "id": i,
            "category": categories[(i - 1) % 3],
            "text": f"  Tài liệu số {i}  ",
            "source": "synthetic"
        }
        for i in range(1, 101)
    ]


    records[9]["text"] = ""
    records[19]["text"] = "   "
    records[29]["id"] = records[0]["id"]
    del records[39]["category"]

    print("Số record:", len(records))
    print("Record đầu:", records[0])
    print("Record cuối:", records[-1])
    cleaned = clean_records(records)

    print("Số record sạch:", len(cleaned))
    print("Text sạch:", repr(cleaned[0]["text"]))
    print("Text gốc:", repr(records[0]["text"]))
    unique = deduplicate_records(cleaned)

    print("Sau loại trùng:", len(unique))
    print("Record đầu được giữ:", unique[0])
    counts = count_by_category(unique)
    print("Số record theo category:", counts)
    print("Tổng số đã đếm:", sum(counts.values()))
    groups = group_ids_by_category(unique)

    print("Số ID nhóm ai:", len(groups["ai"]))
    print("Ba ID đầu nhóm ai:", groups["ai"][:3])

    # Sắp xếp theo category, rồi ID
    ordered = sorted(
        unique,
        key=lambda r: (r["category"], r["id"])
    )

    report = {
        "total_records": len(ordered),
        "counts_by_category": counts,
        "ids_by_category": groups,
        "records": ordered
    }

    with open("day02_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print("Đã xuất day02_report.json")
