def normalize_text(text: str) -> str:
    """ bỏ khoảng trắng hai đầu và viết chữ thường """
    return text.strip().lower()

def clean_names(names: list[str]) -> list[str]:
    """ chuẩn hóa tên và bỏ rỗng """
    names = [normalize_text(i) for i in names]
    res = []
    for i in names:
        if i != "":
            res.append(i)
    return res

