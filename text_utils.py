import unicodedata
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

def normalize_whitespace(text:str) -> str:
    """bỏ khoảng trắng thừa và nối các từ bằng 1 khoảng trắng"""
    words = text.split()
    return " ".join(words)

def normalize_document_text(text:str) -> str:
    """ chuẩn hóa unicode and khoảng trắng, giữ dấu và hoa"""
    text = unicodedata.normalize("NFC", text)
    return normalize_whitespace(text)
